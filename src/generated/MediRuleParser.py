# Generated from grammar/MediRule.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,42,197,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,1,0,
        4,0,42,8,0,11,0,12,0,43,1,0,1,0,1,1,1,1,1,1,1,1,1,1,3,1,53,8,1,1,
        1,1,1,1,1,1,1,1,2,1,2,1,2,5,2,62,8,2,10,2,12,2,65,9,2,1,2,1,2,1,
        3,1,3,1,3,1,3,1,3,1,4,1,4,1,4,5,4,77,8,4,10,4,12,4,80,9,4,1,4,1,
        4,1,5,1,5,1,5,1,5,1,5,3,5,89,8,5,1,5,1,5,1,6,1,6,1,6,5,6,96,8,6,
        10,6,12,6,99,9,6,1,6,1,6,1,7,1,7,1,7,1,7,1,7,1,8,1,8,5,8,110,8,8,
        10,8,12,8,113,9,8,1,8,1,8,1,9,1,9,3,9,119,8,9,1,10,1,10,1,10,1,10,
        1,10,1,10,1,11,1,11,1,11,1,11,1,12,1,12,1,12,5,12,134,8,12,10,12,
        12,12,137,9,12,1,12,1,12,1,12,1,13,1,13,1,13,1,13,1,14,1,14,1,14,
        1,14,1,14,1,14,1,14,1,14,3,14,154,8,14,1,14,1,14,1,14,1,14,1,14,
        1,14,5,14,162,8,14,10,14,12,14,165,9,14,1,15,1,15,1,15,1,15,1,16,
        1,16,1,17,1,17,1,17,1,17,1,17,1,17,1,17,3,17,180,8,17,1,17,1,17,
        1,17,1,17,1,17,1,17,5,17,188,8,17,10,17,12,17,191,9,17,1,18,1,18,
        1,19,1,19,1,19,0,2,28,34,20,0,2,4,6,8,10,12,14,16,18,20,22,24,26,
        28,30,32,34,36,38,0,5,1,0,20,25,1,0,28,29,1,0,26,27,1,0,14,17,2,
        0,18,19,37,39,193,0,41,1,0,0,0,2,47,1,0,0,0,4,58,1,0,0,0,6,68,1,
        0,0,0,8,73,1,0,0,0,10,83,1,0,0,0,12,92,1,0,0,0,14,102,1,0,0,0,16,
        107,1,0,0,0,18,118,1,0,0,0,20,120,1,0,0,0,22,126,1,0,0,0,24,130,
        1,0,0,0,26,141,1,0,0,0,28,153,1,0,0,0,30,166,1,0,0,0,32,170,1,0,
        0,0,34,179,1,0,0,0,36,192,1,0,0,0,38,194,1,0,0,0,40,42,3,2,1,0,41,
        40,1,0,0,0,42,43,1,0,0,0,43,41,1,0,0,0,43,44,1,0,0,0,44,45,1,0,0,
        0,45,46,5,0,0,1,46,1,1,0,0,0,47,48,5,1,0,0,48,49,5,40,0,0,49,50,
        5,33,0,0,50,52,3,4,2,0,51,53,3,8,4,0,52,51,1,0,0,0,52,53,1,0,0,0,
        53,54,1,0,0,0,54,55,3,12,6,0,55,56,3,24,12,0,56,57,5,34,0,0,57,3,
        1,0,0,0,58,59,5,2,0,0,59,63,5,33,0,0,60,62,3,6,3,0,61,60,1,0,0,0,
        62,65,1,0,0,0,63,61,1,0,0,0,63,64,1,0,0,0,64,66,1,0,0,0,65,63,1,
        0,0,0,66,67,5,34,0,0,67,5,1,0,0,0,68,69,5,40,0,0,69,70,5,31,0,0,
        70,71,3,36,18,0,71,72,5,32,0,0,72,7,1,0,0,0,73,74,5,3,0,0,74,78,
        5,33,0,0,75,77,3,10,5,0,76,75,1,0,0,0,77,80,1,0,0,0,78,76,1,0,0,
        0,78,79,1,0,0,0,79,81,1,0,0,0,80,78,1,0,0,0,81,82,5,34,0,0,82,9,
        1,0,0,0,83,84,5,40,0,0,84,85,5,31,0,0,85,88,3,36,18,0,86,87,5,30,
        0,0,87,89,3,38,19,0,88,86,1,0,0,0,88,89,1,0,0,0,89,90,1,0,0,0,90,
        91,5,32,0,0,91,11,1,0,0,0,92,93,5,4,0,0,93,97,5,33,0,0,94,96,3,14,
        7,0,95,94,1,0,0,0,96,99,1,0,0,0,97,95,1,0,0,0,97,98,1,0,0,0,98,100,
        1,0,0,0,99,97,1,0,0,0,100,101,5,34,0,0,101,13,1,0,0,0,102,103,5,
        6,0,0,103,104,3,28,14,0,104,105,5,7,0,0,105,106,3,16,8,0,106,15,
        1,0,0,0,107,111,5,33,0,0,108,110,3,18,9,0,109,108,1,0,0,0,110,113,
        1,0,0,0,111,109,1,0,0,0,111,112,1,0,0,0,112,114,1,0,0,0,113,111,
        1,0,0,0,114,115,5,34,0,0,115,17,1,0,0,0,116,119,3,20,10,0,117,119,
        3,22,11,0,118,116,1,0,0,0,118,117,1,0,0,0,119,19,1,0,0,0,120,121,
        5,8,0,0,121,122,5,40,0,0,122,123,5,30,0,0,123,124,3,34,17,0,124,
        125,5,32,0,0,125,21,1,0,0,0,126,127,5,9,0,0,127,128,5,39,0,0,128,
        129,5,32,0,0,129,23,1,0,0,0,130,131,5,5,0,0,131,135,5,33,0,0,132,
        134,3,14,7,0,133,132,1,0,0,0,134,137,1,0,0,0,135,133,1,0,0,0,135,
        136,1,0,0,0,136,138,1,0,0,0,137,135,1,0,0,0,138,139,3,26,13,0,139,
        140,5,34,0,0,140,25,1,0,0,0,141,142,5,10,0,0,142,143,3,34,17,0,143,
        144,5,32,0,0,144,27,1,0,0,0,145,146,6,14,-1,0,146,147,5,13,0,0,147,
        154,3,28,14,5,148,149,5,35,0,0,149,150,3,28,14,0,150,151,5,36,0,
        0,151,154,1,0,0,0,152,154,3,30,15,0,153,145,1,0,0,0,153,148,1,0,
        0,0,153,152,1,0,0,0,154,163,1,0,0,0,155,156,10,4,0,0,156,157,5,11,
        0,0,157,162,3,28,14,5,158,159,10,3,0,0,159,160,5,12,0,0,160,162,
        3,28,14,4,161,155,1,0,0,0,161,158,1,0,0,0,162,165,1,0,0,0,163,161,
        1,0,0,0,163,164,1,0,0,0,164,29,1,0,0,0,165,163,1,0,0,0,166,167,3,
        34,17,0,167,168,3,32,16,0,168,169,3,34,17,0,169,31,1,0,0,0,170,171,
        7,0,0,0,171,33,1,0,0,0,172,173,6,17,-1,0,173,174,5,35,0,0,174,175,
        3,34,17,0,175,176,5,36,0,0,176,180,1,0,0,0,177,180,5,40,0,0,178,
        180,3,38,19,0,179,172,1,0,0,0,179,177,1,0,0,0,179,178,1,0,0,0,180,
        189,1,0,0,0,181,182,10,5,0,0,182,183,7,1,0,0,183,188,3,34,17,6,184,
        185,10,4,0,0,185,186,7,2,0,0,186,188,3,34,17,5,187,181,1,0,0,0,187,
        184,1,0,0,0,188,191,1,0,0,0,189,187,1,0,0,0,189,190,1,0,0,0,190,
        35,1,0,0,0,191,189,1,0,0,0,192,193,7,3,0,0,193,37,1,0,0,0,194,195,
        7,4,0,0,195,39,1,0,0,0,15,43,52,63,78,88,97,111,118,135,153,161,
        163,179,187,189
    ]

class MediRuleParser ( Parser ):

    grammarFileName = "MediRule.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'protocolo'", "'entradas'", "'variables'", 
                     "'reglas'", "'resultado'", "'si'", "'entonces'", "'asignar'", 
                     "'recomendar'", "'retornar'", "'y'", "'o'", "'no'", 
                     "'entero'", "'decimal'", "'texto'", "'logico'", "'verdadero'", 
                     "'falso'", "'>='", "'<='", "'=='", "'!='", "'>'", "'<'", 
                     "'+'", "'-'", "'*'", "'/'", "'='", "':'", "';'", "'{'", 
                     "'}'", "'('", "')'" ]

    symbolicNames = [ "<INVALID>", "PROTOCOLO", "ENTRADAS", "VARIABLES", 
                      "REGLAS", "RESULTADO", "SI", "ENTONCES", "ASIGNAR", 
                      "RECOMENDAR", "RETORNAR", "Y", "O", "NO", "ENTERO_TYPE", 
                      "DECIMAL_TYPE", "TEXTO_TYPE", "LOGICO_TYPE", "VERDADERO", 
                      "FALSO", "GTE", "LTE", "EQ", "NEQ", "GT", "LT", "PLUS", 
                      "MINUS", "MUL", "DIV", "ASSIGN", "COLON", "SEMI", 
                      "LBRACE", "RBRACE", "LPAREN", "RPAREN", "FLOAT", "INT", 
                      "STRING", "ID", "WS", "COMMENT" ]

    RULE_program = 0
    RULE_protocolDecl = 1
    RULE_entradasSection = 2
    RULE_entradaDecl = 3
    RULE_variablesSection = 4
    RULE_variableDecl = 5
    RULE_reglasSection = 6
    RULE_ruleDecl = 7
    RULE_block = 8
    RULE_statement = 9
    RULE_asignarStmt = 10
    RULE_recomendarStmt = 11
    RULE_resultadoSection = 12
    RULE_retornarStmt = 13
    RULE_condition = 14
    RULE_comparison = 15
    RULE_comparisonOperator = 16
    RULE_expression = 17
    RULE_type = 18
    RULE_literal = 19

    ruleNames =  [ "program", "protocolDecl", "entradasSection", "entradaDecl", 
                   "variablesSection", "variableDecl", "reglasSection", 
                   "ruleDecl", "block", "statement", "asignarStmt", "recomendarStmt", 
                   "resultadoSection", "retornarStmt", "condition", "comparison", 
                   "comparisonOperator", "expression", "type", "literal" ]

    EOF = Token.EOF
    PROTOCOLO=1
    ENTRADAS=2
    VARIABLES=3
    REGLAS=4
    RESULTADO=5
    SI=6
    ENTONCES=7
    ASIGNAR=8
    RECOMENDAR=9
    RETORNAR=10
    Y=11
    O=12
    NO=13
    ENTERO_TYPE=14
    DECIMAL_TYPE=15
    TEXTO_TYPE=16
    LOGICO_TYPE=17
    VERDADERO=18
    FALSO=19
    GTE=20
    LTE=21
    EQ=22
    NEQ=23
    GT=24
    LT=25
    PLUS=26
    MINUS=27
    MUL=28
    DIV=29
    ASSIGN=30
    COLON=31
    SEMI=32
    LBRACE=33
    RBRACE=34
    LPAREN=35
    RPAREN=36
    FLOAT=37
    INT=38
    STRING=39
    ID=40
    WS=41
    COMMENT=42

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(MediRuleParser.EOF, 0)

        def protocolDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MediRuleParser.ProtocolDeclContext)
            else:
                return self.getTypedRuleContext(MediRuleParser.ProtocolDeclContext,i)


        def getRuleIndex(self):
            return MediRuleParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = MediRuleParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 41 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 40
                self.protocolDecl()
                self.state = 43 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==1):
                    break

            self.state = 45
            self.match(MediRuleParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ProtocolDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PROTOCOLO(self):
            return self.getToken(MediRuleParser.PROTOCOLO, 0)

        def ID(self):
            return self.getToken(MediRuleParser.ID, 0)

        def LBRACE(self):
            return self.getToken(MediRuleParser.LBRACE, 0)

        def entradasSection(self):
            return self.getTypedRuleContext(MediRuleParser.EntradasSectionContext,0)


        def reglasSection(self):
            return self.getTypedRuleContext(MediRuleParser.ReglasSectionContext,0)


        def resultadoSection(self):
            return self.getTypedRuleContext(MediRuleParser.ResultadoSectionContext,0)


        def RBRACE(self):
            return self.getToken(MediRuleParser.RBRACE, 0)

        def variablesSection(self):
            return self.getTypedRuleContext(MediRuleParser.VariablesSectionContext,0)


        def getRuleIndex(self):
            return MediRuleParser.RULE_protocolDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProtocolDecl" ):
                listener.enterProtocolDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProtocolDecl" ):
                listener.exitProtocolDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProtocolDecl" ):
                return visitor.visitProtocolDecl(self)
            else:
                return visitor.visitChildren(self)




    def protocolDecl(self):

        localctx = MediRuleParser.ProtocolDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_protocolDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 47
            self.match(MediRuleParser.PROTOCOLO)
            self.state = 48
            self.match(MediRuleParser.ID)
            self.state = 49
            self.match(MediRuleParser.LBRACE)
            self.state = 50
            self.entradasSection()
            self.state = 52
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==3:
                self.state = 51
                self.variablesSection()


            self.state = 54
            self.reglasSection()
            self.state = 55
            self.resultadoSection()
            self.state = 56
            self.match(MediRuleParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EntradasSectionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ENTRADAS(self):
            return self.getToken(MediRuleParser.ENTRADAS, 0)

        def LBRACE(self):
            return self.getToken(MediRuleParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MediRuleParser.RBRACE, 0)

        def entradaDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MediRuleParser.EntradaDeclContext)
            else:
                return self.getTypedRuleContext(MediRuleParser.EntradaDeclContext,i)


        def getRuleIndex(self):
            return MediRuleParser.RULE_entradasSection

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEntradasSection" ):
                listener.enterEntradasSection(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEntradasSection" ):
                listener.exitEntradasSection(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEntradasSection" ):
                return visitor.visitEntradasSection(self)
            else:
                return visitor.visitChildren(self)




    def entradasSection(self):

        localctx = MediRuleParser.EntradasSectionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_entradasSection)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 58
            self.match(MediRuleParser.ENTRADAS)
            self.state = 59
            self.match(MediRuleParser.LBRACE)
            self.state = 63
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==40:
                self.state = 60
                self.entradaDecl()
                self.state = 65
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 66
            self.match(MediRuleParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EntradaDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MediRuleParser.ID, 0)

        def COLON(self):
            return self.getToken(MediRuleParser.COLON, 0)

        def type_(self):
            return self.getTypedRuleContext(MediRuleParser.TypeContext,0)


        def SEMI(self):
            return self.getToken(MediRuleParser.SEMI, 0)

        def getRuleIndex(self):
            return MediRuleParser.RULE_entradaDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEntradaDecl" ):
                listener.enterEntradaDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEntradaDecl" ):
                listener.exitEntradaDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEntradaDecl" ):
                return visitor.visitEntradaDecl(self)
            else:
                return visitor.visitChildren(self)




    def entradaDecl(self):

        localctx = MediRuleParser.EntradaDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_entradaDecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 68
            self.match(MediRuleParser.ID)
            self.state = 69
            self.match(MediRuleParser.COLON)
            self.state = 70
            self.type_()
            self.state = 71
            self.match(MediRuleParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VariablesSectionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def VARIABLES(self):
            return self.getToken(MediRuleParser.VARIABLES, 0)

        def LBRACE(self):
            return self.getToken(MediRuleParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MediRuleParser.RBRACE, 0)

        def variableDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MediRuleParser.VariableDeclContext)
            else:
                return self.getTypedRuleContext(MediRuleParser.VariableDeclContext,i)


        def getRuleIndex(self):
            return MediRuleParser.RULE_variablesSection

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVariablesSection" ):
                listener.enterVariablesSection(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVariablesSection" ):
                listener.exitVariablesSection(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVariablesSection" ):
                return visitor.visitVariablesSection(self)
            else:
                return visitor.visitChildren(self)




    def variablesSection(self):

        localctx = MediRuleParser.VariablesSectionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_variablesSection)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 73
            self.match(MediRuleParser.VARIABLES)
            self.state = 74
            self.match(MediRuleParser.LBRACE)
            self.state = 78
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==40:
                self.state = 75
                self.variableDecl()
                self.state = 80
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 81
            self.match(MediRuleParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VariableDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(MediRuleParser.ID, 0)

        def COLON(self):
            return self.getToken(MediRuleParser.COLON, 0)

        def type_(self):
            return self.getTypedRuleContext(MediRuleParser.TypeContext,0)


        def SEMI(self):
            return self.getToken(MediRuleParser.SEMI, 0)

        def ASSIGN(self):
            return self.getToken(MediRuleParser.ASSIGN, 0)

        def literal(self):
            return self.getTypedRuleContext(MediRuleParser.LiteralContext,0)


        def getRuleIndex(self):
            return MediRuleParser.RULE_variableDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVariableDecl" ):
                listener.enterVariableDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVariableDecl" ):
                listener.exitVariableDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVariableDecl" ):
                return visitor.visitVariableDecl(self)
            else:
                return visitor.visitChildren(self)




    def variableDecl(self):

        localctx = MediRuleParser.VariableDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_variableDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 83
            self.match(MediRuleParser.ID)
            self.state = 84
            self.match(MediRuleParser.COLON)
            self.state = 85
            self.type_()
            self.state = 88
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==30:
                self.state = 86
                self.match(MediRuleParser.ASSIGN)
                self.state = 87
                self.literal()


            self.state = 90
            self.match(MediRuleParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReglasSectionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def REGLAS(self):
            return self.getToken(MediRuleParser.REGLAS, 0)

        def LBRACE(self):
            return self.getToken(MediRuleParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MediRuleParser.RBRACE, 0)

        def ruleDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MediRuleParser.RuleDeclContext)
            else:
                return self.getTypedRuleContext(MediRuleParser.RuleDeclContext,i)


        def getRuleIndex(self):
            return MediRuleParser.RULE_reglasSection

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterReglasSection" ):
                listener.enterReglasSection(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitReglasSection" ):
                listener.exitReglasSection(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReglasSection" ):
                return visitor.visitReglasSection(self)
            else:
                return visitor.visitChildren(self)




    def reglasSection(self):

        localctx = MediRuleParser.ReglasSectionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_reglasSection)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 92
            self.match(MediRuleParser.REGLAS)
            self.state = 93
            self.match(MediRuleParser.LBRACE)
            self.state = 97
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==6:
                self.state = 94
                self.ruleDecl()
                self.state = 99
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 100
            self.match(MediRuleParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RuleDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SI(self):
            return self.getToken(MediRuleParser.SI, 0)

        def condition(self):
            return self.getTypedRuleContext(MediRuleParser.ConditionContext,0)


        def ENTONCES(self):
            return self.getToken(MediRuleParser.ENTONCES, 0)

        def block(self):
            return self.getTypedRuleContext(MediRuleParser.BlockContext,0)


        def getRuleIndex(self):
            return MediRuleParser.RULE_ruleDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRuleDecl" ):
                listener.enterRuleDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRuleDecl" ):
                listener.exitRuleDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRuleDecl" ):
                return visitor.visitRuleDecl(self)
            else:
                return visitor.visitChildren(self)




    def ruleDecl(self):

        localctx = MediRuleParser.RuleDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_ruleDecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 102
            self.match(MediRuleParser.SI)
            self.state = 103
            self.condition(0)
            self.state = 104
            self.match(MediRuleParser.ENTONCES)
            self.state = 105
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACE(self):
            return self.getToken(MediRuleParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(MediRuleParser.RBRACE, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MediRuleParser.StatementContext)
            else:
                return self.getTypedRuleContext(MediRuleParser.StatementContext,i)


        def getRuleIndex(self):
            return MediRuleParser.RULE_block

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBlock" ):
                listener.enterBlock(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBlock" ):
                listener.exitBlock(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlock" ):
                return visitor.visitBlock(self)
            else:
                return visitor.visitChildren(self)




    def block(self):

        localctx = MediRuleParser.BlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 107
            self.match(MediRuleParser.LBRACE)
            self.state = 111
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==8 or _la==9:
                self.state = 108
                self.statement()
                self.state = 113
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 114
            self.match(MediRuleParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def asignarStmt(self):
            return self.getTypedRuleContext(MediRuleParser.AsignarStmtContext,0)


        def recomendarStmt(self):
            return self.getTypedRuleContext(MediRuleParser.RecomendarStmtContext,0)


        def getRuleIndex(self):
            return MediRuleParser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = MediRuleParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_statement)
        try:
            self.state = 118
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [8]:
                self.enterOuterAlt(localctx, 1)
                self.state = 116
                self.asignarStmt()
                pass
            elif token in [9]:
                self.enterOuterAlt(localctx, 2)
                self.state = 117
                self.recomendarStmt()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AsignarStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ASIGNAR(self):
            return self.getToken(MediRuleParser.ASIGNAR, 0)

        def ID(self):
            return self.getToken(MediRuleParser.ID, 0)

        def ASSIGN(self):
            return self.getToken(MediRuleParser.ASSIGN, 0)

        def expression(self):
            return self.getTypedRuleContext(MediRuleParser.ExpressionContext,0)


        def SEMI(self):
            return self.getToken(MediRuleParser.SEMI, 0)

        def getRuleIndex(self):
            return MediRuleParser.RULE_asignarStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAsignarStmt" ):
                listener.enterAsignarStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAsignarStmt" ):
                listener.exitAsignarStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAsignarStmt" ):
                return visitor.visitAsignarStmt(self)
            else:
                return visitor.visitChildren(self)




    def asignarStmt(self):

        localctx = MediRuleParser.AsignarStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_asignarStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 120
            self.match(MediRuleParser.ASIGNAR)
            self.state = 121
            self.match(MediRuleParser.ID)
            self.state = 122
            self.match(MediRuleParser.ASSIGN)
            self.state = 123
            self.expression(0)
            self.state = 124
            self.match(MediRuleParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RecomendarStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RECOMENDAR(self):
            return self.getToken(MediRuleParser.RECOMENDAR, 0)

        def STRING(self):
            return self.getToken(MediRuleParser.STRING, 0)

        def SEMI(self):
            return self.getToken(MediRuleParser.SEMI, 0)

        def getRuleIndex(self):
            return MediRuleParser.RULE_recomendarStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRecomendarStmt" ):
                listener.enterRecomendarStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRecomendarStmt" ):
                listener.exitRecomendarStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRecomendarStmt" ):
                return visitor.visitRecomendarStmt(self)
            else:
                return visitor.visitChildren(self)




    def recomendarStmt(self):

        localctx = MediRuleParser.RecomendarStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_recomendarStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 126
            self.match(MediRuleParser.RECOMENDAR)
            self.state = 127
            self.match(MediRuleParser.STRING)
            self.state = 128
            self.match(MediRuleParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ResultadoSectionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RESULTADO(self):
            return self.getToken(MediRuleParser.RESULTADO, 0)

        def LBRACE(self):
            return self.getToken(MediRuleParser.LBRACE, 0)

        def retornarStmt(self):
            return self.getTypedRuleContext(MediRuleParser.RetornarStmtContext,0)


        def RBRACE(self):
            return self.getToken(MediRuleParser.RBRACE, 0)

        def ruleDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MediRuleParser.RuleDeclContext)
            else:
                return self.getTypedRuleContext(MediRuleParser.RuleDeclContext,i)


        def getRuleIndex(self):
            return MediRuleParser.RULE_resultadoSection

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterResultadoSection" ):
                listener.enterResultadoSection(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitResultadoSection" ):
                listener.exitResultadoSection(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitResultadoSection" ):
                return visitor.visitResultadoSection(self)
            else:
                return visitor.visitChildren(self)




    def resultadoSection(self):

        localctx = MediRuleParser.ResultadoSectionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_resultadoSection)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 130
            self.match(MediRuleParser.RESULTADO)
            self.state = 131
            self.match(MediRuleParser.LBRACE)
            self.state = 135
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==6:
                self.state = 132
                self.ruleDecl()
                self.state = 137
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 138
            self.retornarStmt()
            self.state = 139
            self.match(MediRuleParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RetornarStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RETORNAR(self):
            return self.getToken(MediRuleParser.RETORNAR, 0)

        def expression(self):
            return self.getTypedRuleContext(MediRuleParser.ExpressionContext,0)


        def SEMI(self):
            return self.getToken(MediRuleParser.SEMI, 0)

        def getRuleIndex(self):
            return MediRuleParser.RULE_retornarStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRetornarStmt" ):
                listener.enterRetornarStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRetornarStmt" ):
                listener.exitRetornarStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRetornarStmt" ):
                return visitor.visitRetornarStmt(self)
            else:
                return visitor.visitChildren(self)




    def retornarStmt(self):

        localctx = MediRuleParser.RetornarStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_retornarStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 141
            self.match(MediRuleParser.RETORNAR)
            self.state = 142
            self.expression(0)
            self.state = 143
            self.match(MediRuleParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MediRuleParser.RULE_condition

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class ComparisonConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MediRuleParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def comparison(self):
            return self.getTypedRuleContext(MediRuleParser.ComparisonContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComparisonCondition" ):
                listener.enterComparisonCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComparisonCondition" ):
                listener.exitComparisonCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComparisonCondition" ):
                return visitor.visitComparisonCondition(self)
            else:
                return visitor.visitChildren(self)


    class NotConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MediRuleParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NO(self):
            return self.getToken(MediRuleParser.NO, 0)
        def condition(self):
            return self.getTypedRuleContext(MediRuleParser.ConditionContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNotCondition" ):
                listener.enterNotCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNotCondition" ):
                listener.exitNotCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNotCondition" ):
                return visitor.visitNotCondition(self)
            else:
                return visitor.visitChildren(self)


    class ParenConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MediRuleParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(MediRuleParser.LPAREN, 0)
        def condition(self):
            return self.getTypedRuleContext(MediRuleParser.ConditionContext,0)

        def RPAREN(self):
            return self.getToken(MediRuleParser.RPAREN, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParenCondition" ):
                listener.enterParenCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParenCondition" ):
                listener.exitParenCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParenCondition" ):
                return visitor.visitParenCondition(self)
            else:
                return visitor.visitChildren(self)


    class OrConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MediRuleParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def condition(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MediRuleParser.ConditionContext)
            else:
                return self.getTypedRuleContext(MediRuleParser.ConditionContext,i)

        def O(self):
            return self.getToken(MediRuleParser.O, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOrCondition" ):
                listener.enterOrCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOrCondition" ):
                listener.exitOrCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrCondition" ):
                return visitor.visitOrCondition(self)
            else:
                return visitor.visitChildren(self)


    class AndConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MediRuleParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def condition(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MediRuleParser.ConditionContext)
            else:
                return self.getTypedRuleContext(MediRuleParser.ConditionContext,i)

        def Y(self):
            return self.getToken(MediRuleParser.Y, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAndCondition" ):
                listener.enterAndCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAndCondition" ):
                listener.exitAndCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAndCondition" ):
                return visitor.visitAndCondition(self)
            else:
                return visitor.visitChildren(self)



    def condition(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MediRuleParser.ConditionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 28
        self.enterRecursionRule(localctx, 28, self.RULE_condition, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 153
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,9,self._ctx)
            if la_ == 1:
                localctx = MediRuleParser.NotConditionContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 146
                self.match(MediRuleParser.NO)
                self.state = 147
                self.condition(5)
                pass

            elif la_ == 2:
                localctx = MediRuleParser.ParenConditionContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 148
                self.match(MediRuleParser.LPAREN)
                self.state = 149
                self.condition(0)
                self.state = 150
                self.match(MediRuleParser.RPAREN)
                pass

            elif la_ == 3:
                localctx = MediRuleParser.ComparisonConditionContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 152
                self.comparison()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 163
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,11,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 161
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
                    if la_ == 1:
                        localctx = MediRuleParser.AndConditionContext(self, MediRuleParser.ConditionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_condition)
                        self.state = 155
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 156
                        self.match(MediRuleParser.Y)
                        self.state = 157
                        self.condition(5)
                        pass

                    elif la_ == 2:
                        localctx = MediRuleParser.OrConditionContext(self, MediRuleParser.ConditionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_condition)
                        self.state = 158
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 159
                        self.match(MediRuleParser.O)
                        self.state = 160
                        self.condition(4)
                        pass

             
                self.state = 165
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,11,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ComparisonContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MediRuleParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MediRuleParser.ExpressionContext,i)


        def comparisonOperator(self):
            return self.getTypedRuleContext(MediRuleParser.ComparisonOperatorContext,0)


        def getRuleIndex(self):
            return MediRuleParser.RULE_comparison

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComparison" ):
                listener.enterComparison(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComparison" ):
                listener.exitComparison(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComparison" ):
                return visitor.visitComparison(self)
            else:
                return visitor.visitChildren(self)




    def comparison(self):

        localctx = MediRuleParser.ComparisonContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_comparison)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 166
            self.expression(0)
            self.state = 167
            self.comparisonOperator()
            self.state = 168
            self.expression(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComparisonOperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def GT(self):
            return self.getToken(MediRuleParser.GT, 0)

        def LT(self):
            return self.getToken(MediRuleParser.LT, 0)

        def EQ(self):
            return self.getToken(MediRuleParser.EQ, 0)

        def NEQ(self):
            return self.getToken(MediRuleParser.NEQ, 0)

        def GTE(self):
            return self.getToken(MediRuleParser.GTE, 0)

        def LTE(self):
            return self.getToken(MediRuleParser.LTE, 0)

        def getRuleIndex(self):
            return MediRuleParser.RULE_comparisonOperator

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComparisonOperator" ):
                listener.enterComparisonOperator(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComparisonOperator" ):
                listener.exitComparisonOperator(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComparisonOperator" ):
                return visitor.visitComparisonOperator(self)
            else:
                return visitor.visitChildren(self)




    def comparisonOperator(self):

        localctx = MediRuleParser.ComparisonOperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_comparisonOperator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 170
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 66060288) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MediRuleParser.RULE_expression

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class MulDivExprContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MediRuleParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MediRuleParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MediRuleParser.ExpressionContext,i)

        def MUL(self):
            return self.getToken(MediRuleParser.MUL, 0)
        def DIV(self):
            return self.getToken(MediRuleParser.DIV, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMulDivExpr" ):
                listener.enterMulDivExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMulDivExpr" ):
                listener.exitMulDivExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulDivExpr" ):
                return visitor.visitMulDivExpr(self)
            else:
                return visitor.visitChildren(self)


    class IdExprContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MediRuleParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(MediRuleParser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdExpr" ):
                listener.enterIdExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdExpr" ):
                listener.exitIdExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdExpr" ):
                return visitor.visitIdExpr(self)
            else:
                return visitor.visitChildren(self)


    class LiteralExprContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MediRuleParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def literal(self):
            return self.getTypedRuleContext(MediRuleParser.LiteralContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLiteralExpr" ):
                listener.enterLiteralExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLiteralExpr" ):
                listener.exitLiteralExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLiteralExpr" ):
                return visitor.visitLiteralExpr(self)
            else:
                return visitor.visitChildren(self)


    class ParenExprContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MediRuleParser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(MediRuleParser.LPAREN, 0)
        def expression(self):
            return self.getTypedRuleContext(MediRuleParser.ExpressionContext,0)

        def RPAREN(self):
            return self.getToken(MediRuleParser.RPAREN, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParenExpr" ):
                listener.enterParenExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParenExpr" ):
                listener.exitParenExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParenExpr" ):
                return visitor.visitParenExpr(self)
            else:
                return visitor.visitChildren(self)


    class AddSubExprContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MediRuleParser.ExpressionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MediRuleParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MediRuleParser.ExpressionContext,i)

        def PLUS(self):
            return self.getToken(MediRuleParser.PLUS, 0)
        def MINUS(self):
            return self.getToken(MediRuleParser.MINUS, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAddSubExpr" ):
                listener.enterAddSubExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAddSubExpr" ):
                listener.exitAddSubExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddSubExpr" ):
                return visitor.visitAddSubExpr(self)
            else:
                return visitor.visitChildren(self)



    def expression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MediRuleParser.ExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 34
        self.enterRecursionRule(localctx, 34, self.RULE_expression, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 179
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [35]:
                localctx = MediRuleParser.ParenExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 173
                self.match(MediRuleParser.LPAREN)
                self.state = 174
                self.expression(0)
                self.state = 175
                self.match(MediRuleParser.RPAREN)
                pass
            elif token in [40]:
                localctx = MediRuleParser.IdExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 177
                self.match(MediRuleParser.ID)
                pass
            elif token in [18, 19, 37, 38, 39]:
                localctx = MediRuleParser.LiteralExprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 178
                self.literal()
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 189
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,14,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 187
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,13,self._ctx)
                    if la_ == 1:
                        localctx = MediRuleParser.MulDivExprContext(self, MediRuleParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 181
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 182
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==28 or _la==29):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 183
                        self.expression(6)
                        pass

                    elif la_ == 2:
                        localctx = MediRuleParser.AddSubExprContext(self, MediRuleParser.ExpressionContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 184
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 185
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==26 or _la==27):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 186
                        self.expression(5)
                        pass

             
                self.state = 191
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,14,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class TypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ENTERO_TYPE(self):
            return self.getToken(MediRuleParser.ENTERO_TYPE, 0)

        def DECIMAL_TYPE(self):
            return self.getToken(MediRuleParser.DECIMAL_TYPE, 0)

        def TEXTO_TYPE(self):
            return self.getToken(MediRuleParser.TEXTO_TYPE, 0)

        def LOGICO_TYPE(self):
            return self.getToken(MediRuleParser.LOGICO_TYPE, 0)

        def getRuleIndex(self):
            return MediRuleParser.RULE_type

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterType" ):
                listener.enterType(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitType" ):
                listener.exitType(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitType" ):
                return visitor.visitType(self)
            else:
                return visitor.visitChildren(self)




    def type_(self):

        localctx = MediRuleParser.TypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_type)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 192
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 245760) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT(self):
            return self.getToken(MediRuleParser.INT, 0)

        def FLOAT(self):
            return self.getToken(MediRuleParser.FLOAT, 0)

        def STRING(self):
            return self.getToken(MediRuleParser.STRING, 0)

        def VERDADERO(self):
            return self.getToken(MediRuleParser.VERDADERO, 0)

        def FALSO(self):
            return self.getToken(MediRuleParser.FALSO, 0)

        def getRuleIndex(self):
            return MediRuleParser.RULE_literal

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLiteral" ):
                listener.enterLiteral(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLiteral" ):
                listener.exitLiteral(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLiteral" ):
                return visitor.visitLiteral(self)
            else:
                return visitor.visitChildren(self)




    def literal(self):

        localctx = MediRuleParser.LiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_literal)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 194
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 962073460736) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[14] = self.condition_sempred
        self._predicates[17] = self.expression_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def condition_sempred(self, localctx:ConditionContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 3)
         

    def expression_sempred(self, localctx:ExpressionContext, predIndex:int):
            if predIndex == 2:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 4)
         




