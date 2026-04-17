from generated.WhileLangVisitor import WhileLangVisitor
from generated.WhileLangParser import WhileLangParser
from .SymbolTable import SymbolTable, Symbol


class SemanticVisitor(WhileLangVisitor):
    def __init__(self):
        self.table = SymbolTable()
        self.loop_depth = 0

    def _semantic_error(self, message):
        raise Exception(f"Error Semántico: {message}")

    def visitDeclaration(self, ctx: WhileLangParser.DeclarationContext):
        var_name = ctx.ID().getText()
        type_name = ctx.type_().getText()

        if not self.table.insert(var_name, Symbol(var_name, type_name)):
            self._semantic_error(
                f"La variable '{var_name}' ya ha sido declarada en este ámbito."
            )

        if ctx.expr() is not None:
            expr_type = self.visit(ctx.expr())
            if expr_type != type_name:
                self._semantic_error(
                    f"No se puede inicializar la variable '{var_name}' de tipo '{type_name}' con un valor de tipo '{expr_type}'."
                )
        return None

    def visitAssignment(self, ctx: WhileLangParser.AssignmentContext):
        var_name = ctx.ID().getText()
        symbol = self.table.lookup(var_name)

        if symbol is None:
            self._semantic_error(
                f"La variable '{var_name}' a la que se intenta asignar no ha sido declarada."
            )

        expr_type = self.visit(ctx.expr())
        if expr_type != symbol.type:
            self._semantic_error(
                f"No se puede asignar tipo '{expr_type}' a la variable '{var_name}' de tipo '{symbol.type}'."
            )
        return None

    def visitIfStatement(self, ctx: WhileLangParser.IfStatementContext):
        condition_type = self.visit(ctx.condition())
        if condition_type != 'int':
            self._semantic_error("La condición del if debe ser de tipo 'int'.")

        self.visit(ctx.block(0))
        if len(ctx.block()) > 1:
            self.visit(ctx.block(1))
        return None

    def visitWhileStatement(self, ctx: WhileLangParser.WhileStatementContext):
        condition_type = self.visit(ctx.condition())
        if condition_type != 'int':
            self._semantic_error("La condición del while debe ser de tipo 'int'.")

        self.loop_depth += 1
        self.visit(ctx.block())
        self.loop_depth -= 1
        return None

    def visitBreakStatement(self, ctx: WhileLangParser.BreakStatementContext):
        if self.loop_depth <= 0:
            self._semantic_error("La instrucción 'break' solo puede usarse dentro de un while.")
        return None

    def visitContinueStatement(self, ctx: WhileLangParser.ContinueStatementContext):
        if self.loop_depth <= 0:
            self._semantic_error("La instrucción 'continue' solo puede usarse dentro de un while.")
        return None

    def visitBlock(self, ctx: WhileLangParser.BlockContext):
        self.table.enter_scope()
        for stmt in ctx.statement():
            self.visit(stmt)
        self.table.exit_scope()
        return None

    def visitCondition(self, ctx: WhileLangParser.ConditionContext):
        return self.visit(ctx.expr())

    def visitIdExpr(self, ctx: WhileLangParser.IdExprContext):
        var_name = ctx.ID().getText()
        symbol = self.table.lookup(var_name)
        if symbol is None:
            self._semantic_error(f"La variable '{var_name}' no ha sido declarada.")
        return symbol.type

    def visitNumberExpr(self, ctx: WhileLangParser.NumberExprContext):
        return 'int'

    def visitStringExpr(self, ctx: WhileLangParser.StringExprContext):
        return 'string'

    def visitParenExpr(self, ctx: WhileLangParser.ParenExprContext):
        return self.visit(ctx.expr())

    def visitMulDivExpr(self, ctx: WhileLangParser.MulDivExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        operator = ctx.op.text

        if left_type == 'int' and right_type == 'int':
            return 'int'

        self._semantic_error(
            f"El operador '{operator}' solo se puede usar entre enteros."
        )

    def visitAddSubExpr(self, ctx: WhileLangParser.AddSubExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        operator = ctx.op.text

        if operator == '+':
            if left_type == 'int' and right_type == 'int':
                return 'int'
            if left_type == 'string' and right_type == 'string':
                return 'string'
            self._semantic_error(
                "El operador '+' solo admite int + int o string + string."
            )

        if operator == '-':
            if left_type == 'int' and right_type == 'int':
                return 'int'
            self._semantic_error("El operador '-' solo se puede usar entre enteros.")

    def visitRelationalExpr(self, ctx: WhileLangParser.RelationalExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        operator = ctx.op.text

        if left_type == 'int' and right_type == 'int':
            return 'int'

        self._semantic_error(
            f"El operador '{operator}' solo se puede usar entre enteros."
        )

    def visitEqualityExpr(self, ctx: WhileLangParser.EqualityExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))

        if left_type == right_type:
            return 'int'

        self._semantic_error(
            f"Comparación entre tipos incompatibles ({left_type} vs {right_type})."
        )
