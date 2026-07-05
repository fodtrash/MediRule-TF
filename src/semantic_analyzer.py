from generated.MediRuleVisitor import MediRuleVisitor
from semantic_error import SemanticError
from symbol_table import SymbolTable

NUMERIC_TYPES = {"entero", "decimal"}

class SemanticAnalyzer(MediRuleVisitor):
    """Valida sobre el arbol de ANTLR: identificadores declarados, tipos
    compatibles, entradas de solo lectura y tipo del resultado."""

    def __init__(self):
        self.symtab = SymbolTable()
        self.errors: list[SemanticError] = []
        self.return_type: str | None = None

    def _add_error(self, message: str, ctx) -> str:
        self.errors.append(SemanticError(message, ctx.start.line))
        return "error"

    def _is_assignable(self, target: str, value: str) -> bool:
        # Tipos iguales o promocion entero->decimal; nunca decimal->entero
        # (perderia precision clinica).
        if value == "error" or target == "error":
            return True
        if target == value:
            return True
        if target == "decimal" and value == "entero":
            return True
        return False

    def visitProgram(self, ctx):
        for protocol in ctx.protocolDecl():
            self.visit(protocol)
        return self.errors

    def visitProtocolDecl(self, ctx):
        self.visit(ctx.entradasSection())
        if ctx.variablesSection():
            self.visit(ctx.variablesSection())
        self.visit(ctx.reglasSection())
        self.visit(ctx.resultadoSection())

    def visitEntradaDecl(self, ctx):
        name = ctx.ID().getText()
        var_type = ctx.type_().getText()

        if var_type == "texto":
            self._add_error(
                f"La entrada '{name}' no puede ser de tipo texto: las entradas "
                f"del paciente deben ser valores medibles (entero, decimal o logico)",
                ctx,
            )
            return

        try:
            self.symtab.declare(name, var_type, "entrada", ctx.start.line)
        except SemanticError as error:
            self.errors.append(error)

    def visitVariableDecl(self, ctx):
        name = ctx.ID().getText()
        var_type = ctx.type_().getText()

        try:
            symbol = self.symtab.declare(name, var_type, "variable", ctx.start.line)
        except SemanticError as error:
            self.errors.append(error)
            return

        # Si la declaracion trae valor inicial, debe coincidir con el tipo.
        if ctx.literal():
            literal_type = self.visit(ctx.literal())
            if not self._is_assignable(var_type, literal_type):
                self._add_error(
                    f"No se puede inicializar '{name}' de tipo '{var_type}' "
                    f"con un valor '{literal_type}'",
                    ctx,
                )

    def visitRuleDecl(self, ctx):
        self.visit(ctx.condition())
        self.visit(ctx.block())

    def visitAsignarStmt(self, ctx):
        name = ctx.ID().getText()
        symbol = self.symtab.lookup(name)

        if symbol is None:
            self._add_error(f"La variable '{name}' no fue declarada", ctx)
            self.visit(ctx.expression())
            return

        # Regla de dominio: los datos del paciente no se modifican.
        if symbol.category == "entrada":
            self._add_error(
                f"No se puede asignar a '{name}': las entradas del paciente "
                f"son de solo lectura",
                ctx,
            )

        symbol.used = True
        value_type = self.visit(ctx.expression())

        if not self._is_assignable(symbol.type_, value_type):
            self._add_error(
                f"No se puede asignar un valor '{value_type}' a '{name}' "
                f"de tipo '{symbol.type_}'",
                ctx,
            )

    def visitRecomendarStmt(self, ctx):
        # La recomendacion es un literal de texto; siempre valida.
        return None

    def visitRetornarStmt(self, ctx):
        self.return_type = self.visit(ctx.expression())

    def visitNotCondition(self, ctx):
        return self.visit(ctx.condition())

    def visitAndCondition(self, ctx):
        self.visit(ctx.condition(0))
        self.visit(ctx.condition(1))

    def visitOrCondition(self, ctx):
        self.visit(ctx.condition(0))
        self.visit(ctx.condition(1))

    def visitParenCondition(self, ctx):
        return self.visit(ctx.condition())

    def visitComparisonCondition(self, ctx):
        return self.visit(ctx.comparison())

    def visitComparison(self, ctx):
        left = self.visit(ctx.expression(0))
        right = self.visit(ctx.expression(1))
        operator = ctx.comparisonOperator().getText()

        if left == "error" or right == "error":
            return None

        both_numeric = left in NUMERIC_TYPES and right in NUMERIC_TYPES
        both_logico = left == "logico" and right == "logico"

        if both_numeric:
            return None

        if both_logico:
            if operator not in ("==", "!="):
                self._add_error(
                    f"El operador '{operator}' no se puede aplicar a valores "
                    f"logicos; solo se permite '==' o '!='",
                    ctx,
                )
            return None

        self._add_error(
            f"Tipos incompatibles en comparacion: '{left}' {operator} '{right}'",
            ctx,
        )
        return None

    def _visit_arithmetic(self, ctx):
        left = self.visit(ctx.expression(0))
        right = self.visit(ctx.expression(1))
        operator = ctx.op.text

        if left == "error" or right == "error":
            return "error"

        if left not in NUMERIC_TYPES or right not in NUMERIC_TYPES:
            return self._add_error(
                f"El operador '{operator}' solo acepta valores numericos, "
                f"se recibio '{left}' y '{right}'",
                ctx,
            )

        # Promocion: si alguno es decimal, el resultado es decimal.
        if "decimal" in (left, right):
            return "decimal"
        return "entero"

    def visitMulDivExpr(self, ctx):
        return self._visit_arithmetic(ctx)

    def visitAddSubExpr(self, ctx):
        return self._visit_arithmetic(ctx)

    def visitParenExpr(self, ctx):
        return self.visit(ctx.expression())

    def visitIdExpr(self, ctx):
        name = ctx.ID().getText()
        symbol = self.symtab.lookup(name)

        if symbol is None:
            return self._add_error(f"La variable '{name}' no fue declarada", ctx)

        symbol.used = True
        return symbol.type_

    def visitLiteralExpr(self, ctx):
        return self.visit(ctx.literal())

    def visitLiteral(self, ctx):
        if ctx.INT():
            return "entero"
        if ctx.FLOAT():
            return "decimal"
        if ctx.STRING():
            return "texto"
        return "logico"  # verdadero | falso
