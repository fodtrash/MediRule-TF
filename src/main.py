"""medirulec - Compilador de MediRule.

Uso:
    python src/main.py <archivo.mrl> [opciones]

Opciones:
    -o <ruta>     Ruta del ejecutable de salida (por defecto: build/<nombre>)
    --emit-ir     Solo genera el LLVM IR (.ll), sin producir ejecutable
    --check       Solo ejecuta analisis lexico, sintactico y semantico
    --tokens      Muestra la lista de tokens reconocidos por el lexer
    --tree        Muestra el arbol sintactico en formato LISP

Pipeline del compilador:
    fuente (.mrl) -> Lexer -> Parser -> Analisis semantico
                  -> Generacion LLVM IR -> Optimizacion -> Ejecutable
"""

import sys
from pathlib import Path

from antlr4 import CommonTokenStream, FileStream
from antlr4.error.ErrorListener import ErrorListener

from generated.MediRuleLexer import MediRuleLexer
from generated.MediRuleParser import MediRuleParser
from semantic_analyzer import SemanticAnalyzer

BASE_DIR = Path(__file__).resolve().parent.parent

class CollectingErrorListener(ErrorListener):
    def __init__(self):
        self.errors: list[str] = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append(f"[Linea {line}:{column}] Error sintactico: {msg}")

def parse_file(path: Path):
    input_stream = FileStream(str(path), encoding="utf-8")

    lexer = MediRuleLexer(input_stream)
    token_stream = CommonTokenStream(lexer)

    parser = MediRuleParser(token_stream)
    listener = CollectingErrorListener()
    parser.removeErrorListeners()
    parser.addErrorListener(listener)

    tree = parser.program()
    return tree, parser, listener.errors

def show_tokens(path: Path):
    input_stream = FileStream(str(path), encoding="utf-8")
    lexer = MediRuleLexer(input_stream)

    print(f"{'TOKEN':<20}{'TEXTO':<25}LINEA")
    print("-" * 55)
    for token in lexer.getAllTokens():
        name = MediRuleLexer.symbolicNames[token.type]
        print(f"{name:<20}{token.text:<25}{token.line}")

def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1].startswith("-"):
        print(__doc__)
        return 1

    source = Path(argv[1])
    if not source.exists():
        print(f"Error: no existe el archivo '{source}'")
        return 1

    flags = set(a for a in argv[2:] if a.startswith("--"))
    output = None
    if "-o" in argv:
        output = Path(argv[argv.index("-o") + 1])

    print("=" * 60)
    print(f"medirulec - compilando: {source.name}")
    print("=" * 60)

    if "--tokens" in flags:
        show_tokens(source)
        return 0

    tree, parser, syntax_errors = parse_file(source)

    if syntax_errors:
        print(f"\n[X] Analisis sintactico: {len(syntax_errors)} error(es)\n")
        for error in syntax_errors:
            print(f"  {error}")
        return 1

    print("[OK] Analisis sintactico")

    if "--tree" in flags:
        print("\nArbol sintactico:")
        print(tree.toStringTree(recog=parser))
        return 0

    analyzer = SemanticAnalyzer()
    analyzer.visit(tree)

    for warning in analyzer.symtab.unused_warnings():
        print(f"  {warning}")

    if analyzer.errors:
        print(f"\n[X] Analisis semantico: {len(analyzer.errors)} error(es)\n")
        for error in analyzer.errors:
            print(f"  {error}")
        return 1

    print("[OK] Analisis semantico")

    if "--check" in flags:
        print("\nEl programa es valido. (modo --check: no se genera codigo)")
        return 0

    # Import diferido para que --check funcione sin llvmlite instalado.
    from codegen import CodeGenerator
    from backend import compile_to_executable

    protocol = tree.protocolDecl(0)
    if len(tree.protocolDecl()) > 1:
        name = protocol.ID().getText()
        print(f"  Aviso: el archivo define varios protocolos; se compila '{name}'")

    generator = CodeGenerator(analyzer.symtab)
    module = generator.generate(protocol)
    print("[OK] Generacion de LLVM IR")

    if output is None:
        output = BASE_DIR / "build" / source.stem

    if "--emit-ir" in flags:
        ll_path = output.with_suffix(".ll")
        ll_path.parent.mkdir(parents=True, exist_ok=True)
        ll_path.write_text(str(module), encoding="utf-8")
        print(f"\nIR escrito en: {ll_path}")
        return 0

    exe_path = compile_to_executable(str(module), output)
    print("[OK] Compilacion nativa y enlace")

    print(f"\nEjecutable generado: {exe_path}")
    print(f"IR para inspeccion:  {exe_path.with_suffix('.ll')}")
    print(f"\nPara ejecutar el protocolo:  {exe_path}")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
