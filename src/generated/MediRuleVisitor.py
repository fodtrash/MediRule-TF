# Generated from grammar/MediRule.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MediRuleParser import MediRuleParser
else:
    from MediRuleParser import MediRuleParser

# This class defines a complete generic visitor for a parse tree produced by MediRuleParser.

class MediRuleVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MediRuleParser#program.
    def visitProgram(self, ctx:MediRuleParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#protocolDecl.
    def visitProtocolDecl(self, ctx:MediRuleParser.ProtocolDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#entradasSection.
    def visitEntradasSection(self, ctx:MediRuleParser.EntradasSectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#entradaDecl.
    def visitEntradaDecl(self, ctx:MediRuleParser.EntradaDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#variablesSection.
    def visitVariablesSection(self, ctx:MediRuleParser.VariablesSectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#variableDecl.
    def visitVariableDecl(self, ctx:MediRuleParser.VariableDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#reglasSection.
    def visitReglasSection(self, ctx:MediRuleParser.ReglasSectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#ruleDecl.
    def visitRuleDecl(self, ctx:MediRuleParser.RuleDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#block.
    def visitBlock(self, ctx:MediRuleParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#statement.
    def visitStatement(self, ctx:MediRuleParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#asignarStmt.
    def visitAsignarStmt(self, ctx:MediRuleParser.AsignarStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#recomendarStmt.
    def visitRecomendarStmt(self, ctx:MediRuleParser.RecomendarStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#resultadoSection.
    def visitResultadoSection(self, ctx:MediRuleParser.ResultadoSectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#retornarStmt.
    def visitRetornarStmt(self, ctx:MediRuleParser.RetornarStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#ComparisonCondition.
    def visitComparisonCondition(self, ctx:MediRuleParser.ComparisonConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#NotCondition.
    def visitNotCondition(self, ctx:MediRuleParser.NotConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#ParenCondition.
    def visitParenCondition(self, ctx:MediRuleParser.ParenConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#OrCondition.
    def visitOrCondition(self, ctx:MediRuleParser.OrConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#AndCondition.
    def visitAndCondition(self, ctx:MediRuleParser.AndConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#comparison.
    def visitComparison(self, ctx:MediRuleParser.ComparisonContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#comparisonOperator.
    def visitComparisonOperator(self, ctx:MediRuleParser.ComparisonOperatorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#MulDivExpr.
    def visitMulDivExpr(self, ctx:MediRuleParser.MulDivExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#IdExpr.
    def visitIdExpr(self, ctx:MediRuleParser.IdExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#LiteralExpr.
    def visitLiteralExpr(self, ctx:MediRuleParser.LiteralExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#ParenExpr.
    def visitParenExpr(self, ctx:MediRuleParser.ParenExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#AddSubExpr.
    def visitAddSubExpr(self, ctx:MediRuleParser.AddSubExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#type.
    def visitType(self, ctx:MediRuleParser.TypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MediRuleParser#literal.
    def visitLiteral(self, ctx:MediRuleParser.LiteralContext):
        return self.visitChildren(ctx)



del MediRuleParser