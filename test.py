from antlr4 import FileStream, CommonTokenStream
from antlr4.error.ErrorListener import ErrorListener

from generated.WhileLangLexer import WhileLangLexer
from generated.WhileLangParser import WhileLangParser


class MyErrorListener(ErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        raise Exception(f"Error de sintaxis en la línea {line}:{column} - {msg}")


def main():
    try:
        input_stream = FileStream("input.txt", encoding="utf-8")
        lexer = WhileLangLexer(input_stream)
        lexer.removeErrorListeners()
        lexer.addErrorListener(MyErrorListener())

        stream = CommonTokenStream(lexer)
        parser = WhileLangParser(stream)
        parser.removeErrorListeners()
        parser.addErrorListener(MyErrorListener())

        parser.program()
        print("Análisis sintáctico completado sin errores.")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
