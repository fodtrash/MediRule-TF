# Generated from grammar/MediRule.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MediRuleParser import MediRuleParser
else:
    from MediRuleParser import MediRuleParser

# This class defines a complete listener for a parse tree produced by MediRuleParser.
class MediRuleListener(ParseTreeListener):

    # Enter a parse tree produced by MediRuleParser#program.
    def enterProgram(self, ctx:MediRuleParser.ProgramContext):
        pass

    # Exit a parse tree produced by MediRuleParser#program.
    def exitProgram(self, ctx:MediRuleParser.ProgramContext):
        pass


    # Enter a parse tree produced by MediRuleParser#protocolDecl.
    def enterProtocolDecl(self, ctx:MediRuleParser.ProtocolDeclContext):
        pass

    # Exit a parse tree produced by MediRuleParser#protocolDecl.
    def exitProtocolDecl(self, ctx:MediRuleParser.ProtocolDeclContext):
        pass


    # Enter a parse tree produced by MediRuleParser#entradasSection.
    def enterEntradasSection(self, ctx:MediRuleParser.EntradasSectionContext):
        pass

    # Exit a parse tree produced by MediRuleParser#entradasSection.
    def exitEntradasSection(self, ctx:MediRuleParser.EntradasSectionContext):
        pass


    # Enter a parse tree produced by MediRuleParser#entradaDecl.
    def enterEntradaDecl(self, ctx:MediRuleParser.EntradaDeclContext):
        pass

    # Exit a parse tree produced by MediRuleParser#entradaDecl.
    def exitEntradaDecl(self, ctx:MediRuleParser.EntradaDeclContext):
        pass


    # Enter a parse tree produced by MediRuleParser#variablesSection.
    def enterVariablesSection(self, ctx:MediRuleParser.VariablesSectionContext):
        pass

    # Exit a parse tree produced by MediRuleParser#variablesSection.
    def exitVariablesSection(self, ctx:MediRuleParser.VariablesSectionContext):
        pass


    # Enter a parse tree produced by MediRuleParser#variableDecl.
    def enterVariableDecl(self, ctx:MediRuleParser.VariableDeclContext):
        pass

    # Exit a parse tree produced by MediRuleParser#variableDecl.
    def exitVariableDecl(self, ctx:MediRuleParser.VariableDeclContext):
        pass


    # Enter a parse tree produced by MediRuleParser#reglasSection.
    def enterReglasSection(self, ctx:MediRuleParser.ReglasSectionContext):
        pass

    # Exit a parse tree produced by MediRuleParser#reglasSection.
    def exitReglasSection(self, ctx:MediRuleParser.ReglasSectionContext):
        pass


    # Enter a parse tree produced by MediRuleParser#ruleDecl.
    def enterRuleDecl(self, ctx:MediRuleParser.RuleDeclContext):
        pass

    # Exit a parse tree produced by MediRuleParser#ruleDecl.
    def exitRuleDecl(self, ctx:MediRuleParser.RuleDeclContext):
        pass


    # Enter a parse tree produced by MediRuleParser#block.
    def enterBlock(self, ctx:MediRuleParser.BlockContext):
        pass

    # Exit a parse tree produced by MediRuleParser#block.
    def exitBlock(self, ctx:MediRuleParser.BlockContext):
        pass


    # Enter a parse tree produced by MediRuleParser#statement.
    def enterStatement(self, ctx:MediRuleParser.StatementContext):
        pass

    # Exit a parse tree produced by MediRuleParser#statement.
    def exitStatement(self, ctx:MediRuleParser.StatementContext):
        pass


    # Enter a parse tree produced by MediRuleParser#asignarStmt.
    def enterAsignarStmt(self, ctx:MediRuleParser.AsignarStmtContext):
        pass

    # Exit a parse tree produced by MediRuleParser#asignarStmt.
    def exitAsignarStmt(self, ctx:MediRuleParser.AsignarStmtContext):
        pass


    # Enter a parse tree produced by MediRuleParser#recomendarStmt.
    def enterRecomendarStmt(self, ctx:MediRuleParser.RecomendarStmtContext):
        pass

    # Exit a parse tree produced by MediRuleParser#recomendarStmt.
    def exitRecomendarStmt(self, ctx:MediRuleParser.RecomendarStmtContext):
        pass


    # Enter a parse tree produced by MediRuleParser#resultadoSection.
    def enterResultadoSection(self, ctx:MediRuleParser.ResultadoSectionContext):
        pass

    # Exit a parse tree produced by MediRuleParser#resultadoSection.
    def exitResultadoSection(self, ctx:MediRuleParser.ResultadoSectionContext):
        pass


    # Enter a parse tree produced by MediRuleParser#retornarStmt.
    def enterRetornarStmt(self, ctx:MediRuleParser.RetornarStmtContext):
        pass

    # Exit a parse tree produced by MediRuleParser#retornarStmt.
    def exitRetornarStmt(self, ctx:MediRuleParser.RetornarStmtContext):
        pass


    # Enter a parse tree produced by MediRuleParser#ComparisonCondition.
    def enterComparisonCondition(self, ctx:MediRuleParser.ComparisonConditionContext):
        pass

    # Exit a parse tree produced by MediRuleParser#ComparisonCondition.
    def exitComparisonCondition(self, ctx:MediRuleParser.ComparisonConditionContext):
        pass


    # Enter a parse tree produced by MediRuleParser#NotCondition.
    def enterNotCondition(self, ctx:MediRuleParser.NotConditionContext):
        pass

    # Exit a parse tree produced by MediRuleParser#NotCondition.
    def exitNotCondition(self, ctx:MediRuleParser.NotConditionContext):
        pass


    # Enter a parse tree produced by MediRuleParser#ParenCondition.
    def enterParenCondition(self, ctx:MediRuleParser.ParenConditionContext):
        pass

    # Exit a parse tree produced by MediRuleParser#ParenCondition.
    def exitParenCondition(self, ctx:MediRuleParser.ParenConditionContext):
        pass


    # Enter a parse tree produced by MediRuleParser#OrCondition.
    def enterOrCondition(self, ctx:MediRuleParser.OrConditionContext):
        pass

    # Exit a parse tree produced by MediRuleParser#OrCondition.
    def exitOrCondition(self, ctx:MediRuleParser.OrConditionContext):
        pass


    # Enter a parse tree produced by MediRuleParser#AndCondition.
    def enterAndCondition(self, ctx:MediRuleParser.AndConditionContext):
        pass

    # Exit a parse tree produced by MediRuleParser#AndCondition.
    def exitAndCondition(self, ctx:MediRuleParser.AndConditionContext):
        pass


    # Enter a parse tree produced by MediRuleParser#comparison.
    def enterComparison(self, ctx:MediRuleParser.ComparisonContext):
        pass

    # Exit a parse tree produced by MediRuleParser#comparison.
    def exitComparison(self, ctx:MediRuleParser.ComparisonContext):
        pass


    # Enter a parse tree produced by MediRuleParser#comparisonOperator.
    def enterComparisonOperator(self, ctx:MediRuleParser.ComparisonOperatorContext):
        pass

    # Exit a parse tree produced by MediRuleParser#comparisonOperator.
    def exitComparisonOperator(self, ctx:MediRuleParser.ComparisonOperatorContext):
        pass


    # Enter a parse tree produced by MediRuleParser#MulDivExpr.
    def enterMulDivExpr(self, ctx:MediRuleParser.MulDivExprContext):
        pass

    # Exit a parse tree produced by MediRuleParser#MulDivExpr.
    def exitMulDivExpr(self, ctx:MediRuleParser.MulDivExprContext):
        pass


    # Enter a parse tree produced by MediRuleParser#IdExpr.
    def enterIdExpr(self, ctx:MediRuleParser.IdExprContext):
        pass

    # Exit a parse tree produced by MediRuleParser#IdExpr.
    def exitIdExpr(self, ctx:MediRuleParser.IdExprContext):
        pass


    # Enter a parse tree produced by MediRuleParser#LiteralExpr.
    def enterLiteralExpr(self, ctx:MediRuleParser.LiteralExprContext):
        pass

    # Exit a parse tree produced by MediRuleParser#LiteralExpr.
    def exitLiteralExpr(self, ctx:MediRuleParser.LiteralExprContext):
        pass


    # Enter a parse tree produced by MediRuleParser#ParenExpr.
    def enterParenExpr(self, ctx:MediRuleParser.ParenExprContext):
        pass

    # Exit a parse tree produced by MediRuleParser#ParenExpr.
    def exitParenExpr(self, ctx:MediRuleParser.ParenExprContext):
        pass


    # Enter a parse tree produced by MediRuleParser#AddSubExpr.
    def enterAddSubExpr(self, ctx:MediRuleParser.AddSubExprContext):
        pass

    # Exit a parse tree produced by MediRuleParser#AddSubExpr.
    def exitAddSubExpr(self, ctx:MediRuleParser.AddSubExprContext):
        pass


    # Enter a parse tree produced by MediRuleParser#type.
    def enterType(self, ctx:MediRuleParser.TypeContext):
        pass

    # Exit a parse tree produced by MediRuleParser#type.
    def exitType(self, ctx:MediRuleParser.TypeContext):
        pass


    # Enter a parse tree produced by MediRuleParser#literal.
    def enterLiteral(self, ctx:MediRuleParser.LiteralContext):
        pass

    # Exit a parse tree produced by MediRuleParser#literal.
    def exitLiteral(self, ctx:MediRuleParser.LiteralContext):
        pass



del MediRuleParser