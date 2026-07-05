grammar MediRule;

// ============================================================
//  MediRule - Lenguaje para protocolos clinicos de diabetes
//  Teoria de Compiladores - UPC - Grupo 1
// ============================================================

// ==================== REGLAS DEL PARSER ====================

program
    : protocolDecl+ EOF
    ;

protocolDecl
    : PROTOCOLO ID LBRACE entradasSection variablesSection? reglasSection resultadoSection RBRACE
    ;

// ---- Seccion de entradas: datos clinicos del paciente ----

entradasSection
    : ENTRADAS LBRACE entradaDecl* RBRACE
    ;

entradaDecl
    : ID COLON type SEMI
    ;

// ---- Seccion de variables internas del protocolo ----

variablesSection
    : VARIABLES LBRACE variableDecl* RBRACE
    ;

variableDecl
    : ID COLON type (ASSIGN literal)? SEMI
    ;

// ---- Seccion de reglas de decision ----

reglasSection
    : REGLAS LBRACE ruleDecl* RBRACE
    ;

ruleDecl
    : SI condition ENTONCES block
    ;

block
    : LBRACE statement* RBRACE
    ;

statement
    : asignarStmt
    | recomendarStmt
    ;

asignarStmt
    : ASIGNAR ID ASSIGN expression SEMI
    ;

recomendarStmt
    : RECOMENDAR STRING SEMI
    ;

// ---- Seccion de resultado ----

resultadoSection
    : RESULTADO LBRACE ruleDecl* retornarStmt RBRACE
    ;

retornarStmt
    : RETORNAR expression SEMI
    ;

// ---- Condiciones (con precedencia: NO > Y > O) ----

condition
    : NO condition                      # NotCondition
    | condition Y condition             # AndCondition
    | condition O condition             # OrCondition
    | LPAREN condition RPAREN           # ParenCondition
    | comparison                        # ComparisonCondition
    ;

comparison
    : expression comparisonOperator expression
    ;

comparisonOperator
    : GT | LT | EQ | NEQ | GTE | LTE
    ;

// ---- Expresiones aritmeticas (con precedencia: * / > + -) ----

expression
    : expression op=(MUL | DIV) expression      # MulDivExpr
    | expression op=(PLUS | MINUS) expression   # AddSubExpr
    | LPAREN expression RPAREN                  # ParenExpr
    | ID                                        # IdExpr
    | literal                                   # LiteralExpr
    ;

// ---- Tipos y literales ----

type
    : ENTERO_TYPE
    | DECIMAL_TYPE
    | TEXTO_TYPE
    | LOGICO_TYPE
    ;

literal
    : INT
    | FLOAT
    | STRING
    | VERDADERO
    | FALSO
    ;

// ==================== REGLAS DEL LEXER ====================

// Palabras clave del lenguaje
PROTOCOLO  : 'protocolo';
ENTRADAS   : 'entradas';
VARIABLES  : 'variables';
REGLAS     : 'reglas';
RESULTADO  : 'resultado';
SI         : 'si';
ENTONCES   : 'entonces';
ASIGNAR    : 'asignar';
RECOMENDAR : 'recomendar';
RETORNAR   : 'retornar';

// Operadores logicos
Y  : 'y';
O  : 'o';
NO : 'no';

// Tipos de datos
ENTERO_TYPE  : 'entero';
DECIMAL_TYPE : 'decimal';
TEXTO_TYPE   : 'texto';
LOGICO_TYPE  : 'logico';

// Literales booleanos
VERDADERO : 'verdadero';
FALSO     : 'falso';

// Operadores de comparacion
GTE : '>=';
LTE : '<=';
EQ  : '==';
NEQ : '!=';
GT  : '>';
LT  : '<';

// Operadores aritmeticos
PLUS  : '+';
MINUS : '-';
MUL   : '*';
DIV   : '/';

// Simbolos de puntuacion y asignacion
ASSIGN : '=';
COLON  : ':';
SEMI   : ';';
LBRACE : '{';
RBRACE : '}';
LPAREN : '(';
RPAREN : ')';

// Literales
FLOAT  : [0-9]+ '.' [0-9]+;
INT    : [0-9]+;
STRING : '"' (~["\\\r\n] | '\\' .)* '"';
ID     : [a-zA-Z_][a-zA-Z0-9_]*;

// Espacios y comentarios (se ignoran)
WS      : [ \t\r\n]+ -> skip;
COMMENT : '//' ~[\r\n]* -> skip;
