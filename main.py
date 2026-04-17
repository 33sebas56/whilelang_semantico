from antlr4 import FileStream, CommonTokenStream
from antlr4.error.ErrorListener import ErrorListener

from generated.WhileLangLexer import WhileLangLexer
from generated.WhileLangParser import WhileLangParser
from semantic_analyzer.SemanticVisitor import SemanticVisitor


class MyErrorListener(ErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        raise Exception(f"Error de sintaxis en la línea {line}:{column} - {msg}")


def analyze_file(file_path="input.txt"):
    input_stream = FileStream(file_path, encoding="utf-8")

    lexer = WhileLangLexer(input_stream)
    lexer.removeErrorListeners()
    lexer.addErrorListener(MyErrorListener())

    stream = CommonTokenStream(lexer)
    parser = WhileLangParser(stream)
    parser.removeErrorListeners()
    parser.addErrorListener(MyErrorListener())

    tree = parser.program()

    visitor = SemanticVisitor()
    visitor.visit(tree)

    return "Análisis sintáctico completado sin errores.\nAnálisis semántico completado sin errores."


def main():
    try:
        print(analyze_file())
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
