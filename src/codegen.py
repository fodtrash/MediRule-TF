"""Generador de codigo LLVM (IR) para un protocolo MediRule."""

from llvmlite import ir

from generated.MediRuleVisitor import MediRuleVisitor
from symbol_table import SymbolTable

NUMERIC_TYPES = {"entero", "decimal"}

class CodeGenerator(MediRuleVisitor):
    def __init__(self, symtab: SymbolTable):
        self.symtab = symtab

        self.module = ir.Module(name="medirule")
        self.module.triple = ""

        self.t_i32 = ir.IntType(32)
        self.t_i8 = ir.IntType(8)
        self.t_i1 = ir.IntType(1)
        self.t_double = ir.DoubleType()
        self.t_i8ptr = self.t_i8.as_pointer()

        printf_ty = ir.FunctionType(self.t_i32, [self.t_i8ptr], var_arg=True)
        self.printf = ir.Function(self.module, printf_ty, name="printf")
        scanf_ty = ir.FunctionType(self.t_i32, [self.t_i8ptr], var_arg=True)
        self.scanf = ir.Function(self.module, scanf_ty, name="scanf")

        self.builder: ir.IRBuilder | None = None
        self.func: ir.Function | None = None

        self.slots: dict[str, ir.Value] = {}
        self._str_cache: dict[str, ir.GlobalVariable] = {}
        self._str_count = 0

    def _llvm_type(self, type_name: str) -> ir.Type:
        return {
            "entero": self.t_i32,
            "decimal": self.t_double,
            "logico": self.t_i1,
            "texto": self.t_i8ptr,
        }[type_name]

    def _global_string(self, text: str) -> ir.Value:
        if text in self._str_cache:
            gvar = self._str_cache[text]
        else:
            data = bytearray(text.encode("utf-8")) + b"\x00"
            arr_ty = ir.ArrayType(self.t_i8, len(data))
            gvar = ir.GlobalVariable(self.module, arr_ty, name=f".str{self._str_count}")
            self._str_count += 1
            gvar.linkage = "internal"
            gvar.global_constant = True
            gvar.initializer = ir.Constant(arr_ty, data)
            self._str_cache[text] = gvar

        zero = ir.Constant(self.t_i32, 0)
        return self.builder.gep(gvar, [zero, zero], inbounds=True)

    def _printf(self, fmt: str, *args):
        self.builder.call(self.printf, [self._global_string(fmt), *args])

    def _promote(self, value, from_type: str, to_type: str):
        if from_type == "entero" and to_type == "decimal":
            return self.builder.sitofp(value, self.t_double)
        return value

    def generate(self, protocol_ctx) -> ir.Module:
        main_ty = ir.FunctionType(self.t_i32, [])
        self.func = ir.Function(self.module, main_ty, name="main")
        entry = self.func.append_basic_block(name="entry")
        self.builder = ir.IRBuilder(entry)

        name = protocol_ctx.ID().getText()
        self._printf("============================================\n")
        self._printf(f"  MediRule - Protocolo: {name}\n")
        self._printf("============================================\n\n")

        self._emit_entradas(protocol_ctx.entradasSection())
        if protocol_ctx.variablesSection():
            self._emit_variables(protocol_ctx.variablesSection())

        self._printf("\n--- Evaluacion del protocolo ---\n")
        for rule in protocol_ctx.reglasSection().ruleDecl():
            self.visit(rule)

        resultado = protocol_ctx.resultadoSection()
        for rule in resultado.ruleDecl():
            self.visit(rule)
        self._emit_retornar(resultado.retornarStmt())

        self.builder.ret(ir.Constant(self.t_i32, 0))
        return self.module

    def _emit_entradas(self, ctx):
        self._printf("Ingrese los datos del paciente:\n\n")

        for decl in ctx.entradaDecl():
            name = decl.ID().getText()
            type_name = decl.type_().getText()
            slot = self.builder.alloca(self._llvm_type(type_name), name=name)
            self.slots[name] = slot

            if type_name == "entero":
                self._printf(f"  {name} (entero): ")
                self.builder.call(self.scanf, [self._global_string("%d"), slot])
            elif type_name == "decimal":
                self._printf(f"  {name} (decimal): ")
                self.builder.call(self.scanf, [self._global_string("%lf"), slot])
            elif type_name == "logico":
                self._printf(f"  {name} (1=si / 0=no): ")
                tmp = self.builder.alloca(self.t_i32, name=f"{name}_raw")
                self.builder.call(self.scanf, [self._global_string("%d"), tmp])
                raw = self.builder.load(tmp)
                as_bool = self.builder.icmp_signed("!=", raw, ir.Constant(self.t_i32, 0))
                self.builder.store(as_bool, slot)

    def _emit_variables(self, ctx):
        for decl in ctx.variableDecl():
            name = decl.ID().getText()
            type_name = decl.type_().getText()
            slot = self.builder.alloca(self._llvm_type(type_name), name=name)
            self.slots[name] = slot

            if decl.literal():
                value, value_type = self.visit(decl.literal())
                value = self._promote(value, value_type, type_name)
            else:
                value = {
                    "entero": ir.Constant(self.t_i32, 0),
                    "decimal": ir.Constant(self.t_double, 0.0),
                    "logico": ir.Constant(self.t_i1, 0),
                }.get(type_name)
                if value is None:
                    value = self._global_string("")

            self.builder.store(value, slot)

    def visitRuleDecl(self, ctx):
        cond = self.visit(ctx.condition())

        then_block = self.func.append_basic_block(name="regla.then")
        merge_block = self.func.append_basic_block(name="regla.fin")

        self.builder.cbranch(cond, then_block, merge_block)

        self.builder.position_at_end(then_block)
        self.visit(ctx.block())
        self.builder.branch(merge_block)

        self.builder.position_at_end(merge_block)

    def visitBlock(self, ctx):
        for stmt in ctx.statement():
            self.visit(stmt)

    def visitAsignarStmt(self, ctx):
        name = ctx.ID().getText()
        symbol = self.symtab.lookup(name)
        value, value_type = self.visit(ctx.expression())
        value = self._promote(value, value_type, symbol.type_)
        self.builder.store(value, self.slots[name])

    def visitRecomendarStmt(self, ctx):
        text = ctx.STRING().getText()[1:-1]
        text = text.replace("%", "%%")  # evita que printf interprete el %
        self._printf(f"  [RECOMENDACION] {text}\n")

    def _emit_retornar(self, ctx):
        value, value_type = self.visit(ctx.expression())

        self._printf("\n============================================\n")
        if value_type == "texto":
            self._printf("  RESULTADO: %s\n", value)
        elif value_type == "decimal":
            self._printf("  RESULTADO: %.2f\n", value)
        elif value_type == "logico":
            as_int = self.builder.zext(value, self.t_i32)
            self._printf("  RESULTADO: %d (1=si / 0=no)\n", as_int)
        else:
            self._printf("  RESULTADO: %d\n", value)
        self._printf("============================================\n")

    def visitNotCondition(self, ctx):
        value = self.visit(ctx.condition())
        return self.builder.xor(value, ir.Constant(self.t_i1, 1))

    def visitAndCondition(self, ctx):
        left = self.visit(ctx.condition(0))
        right = self.visit(ctx.condition(1))
        return self.builder.and_(left, right)

    def visitOrCondition(self, ctx):
        left = self.visit(ctx.condition(0))
        right = self.visit(ctx.condition(1))
        return self.builder.or_(left, right)

    def visitParenCondition(self, ctx):
        return self.visit(ctx.condition())

    def visitComparisonCondition(self, ctx):
        return self.visit(ctx.comparison())

    def visitComparison(self, ctx):
        left, left_type = self.visit(ctx.expression(0))
        right, right_type = self.visit(ctx.expression(1))
        op = ctx.comparisonOperator().getText()

        if left_type == "logico" and right_type == "logico":
            return self.builder.icmp_signed(op, left, right)

        if "decimal" in (left_type, right_type):
            left = self._promote(left, left_type, "decimal")
            right = self._promote(right, right_type, "decimal")
            return self.builder.fcmp_ordered(op, left, right)

        return self.builder.icmp_signed(op, left, right)

    def _arith(self, ctx):
        left, left_type = self.visit(ctx.expression(0))
        right, right_type = self.visit(ctx.expression(1))
        op = ctx.op.text

        if "decimal" in (left_type, right_type):
            left = self._promote(left, left_type, "decimal")
            right = self._promote(right, right_type, "decimal")
            ops = {
                "+": self.builder.fadd,
                "-": self.builder.fsub,
                "*": self.builder.fmul,
                "/": self.builder.fdiv,
            }
            return ops[op](left, right), "decimal"

        ops = {
            "+": self.builder.add,
            "-": self.builder.sub,
            "*": self.builder.mul,
            "/": self.builder.sdiv,
        }
        return ops[op](left, right), "entero"

    def visitMulDivExpr(self, ctx):
        return self._arith(ctx)

    def visitAddSubExpr(self, ctx):
        return self._arith(ctx)

    def visitParenExpr(self, ctx):
        return self.visit(ctx.expression())

    def visitIdExpr(self, ctx):
        name = ctx.ID().getText()
        symbol = self.symtab.lookup(name)
        value = self.builder.load(self.slots[name], name=name)
        return value, symbol.type_

    def visitLiteralExpr(self, ctx):
        return self.visit(ctx.literal())

    def visitLiteral(self, ctx):
        if ctx.INT():
            return ir.Constant(self.t_i32, int(ctx.INT().getText())), "entero"
        if ctx.FLOAT():
            return ir.Constant(self.t_double, float(ctx.FLOAT().getText())), "decimal"
        if ctx.STRING():
            return self._global_string(ctx.STRING().getText()[1:-1]), "texto"
        if ctx.VERDADERO():
            return ir.Constant(self.t_i1, 1), "logico"
        return ir.Constant(self.t_i1, 0), "logico"
