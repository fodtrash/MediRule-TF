from semantic_error import SemanticError


class Symbol:
    def __init__(self, name: str, type_: str, category: str, line: int):
        self.name = name          # nombre del identificador
        self.type_ = type_        # entero | decimal | texto | logico
        self.category = category  # "entrada" o "variable"
        self.line = line          # linea de declaracion
        self.used = False         # para advertencias de simbolos sin usar


class SymbolTable:
    """Tabla de simbolos de un protocolo. Entradas y variables comparten
    espacio de nombres, por lo que no pueden repetir nombre."""

    def __init__(self):
        self.symbols: dict[str, Symbol] = {}

    def declare(self, name: str, type_: str, category: str, line: int) -> Symbol:
        if name in self.symbols:
            previous = self.symbols[name]
            raise SemanticError(
                f"'{name}' ya fue declarado como {previous.category} "
                f"en la linea {previous.line}",
                line,
            )

        symbol = Symbol(name, type_, category, line)
        self.symbols[name] = symbol
        return symbol

    def lookup(self, name: str) -> Symbol | None:
        return self.symbols.get(name)

    def entries(self) -> list[Symbol]:
        return [s for s in self.symbols.values() if s.category == "entrada"]

    def variables(self) -> list[Symbol]:
        return [s for s in self.symbols.values() if s.category == "variable"]

    def unused_warnings(self) -> list[str]:
        warnings = []
        for symbol in self.symbols.values():
            if not symbol.used:
                warnings.append(
                    f"[Linea {symbol.line}] Advertencia: la {symbol.category} "
                    f"'{symbol.name}' se declara pero nunca se usa"
                )
        return warnings
