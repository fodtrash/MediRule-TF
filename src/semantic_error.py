class SemanticError(Exception):
    """Representa un error semantico con la linea donde ocurrio."""

    def __init__(self, message: str, line: int):
        super().__init__(message)
        self.message = message
        self.line = line

    def __str__(self):
        return f"[Linea {self.line}] Error semantico: {self.message}"
