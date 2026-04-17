# WhileLang - Práctica de análisis semántico

Este proyecto está organizado con una estructura muy parecida al ejemplo de **IfElseLang**, pero adaptado a **WhileLang** y dejando el proyecto en su estado final, es decir, con la gramática ya modificada, el parser ya generado y el visitor semántico listo.

## Estructura

```text
/workspace
├── WhileLang.g4
├── input.txt
├── test.py
├── main.py
├── run_all_tests.py
├── requirements.txt
├── generated/
│   ├── WhileLangLexer.py
│   ├── WhileLangParser.py
│   ├── WhileLangListener.py
│   ├── WhileLangVisitor.py
│   └── ...otros archivos generados por ANTLR4
├── semantic_analyzer/
│   ├── SymbolTable.py
│   └── SemanticVisitor.py
└── tests/
    ├── cases/
    ├── outputs/
    └── salidas_reales.txt
```

## Comando para regenerar lexer, parser y visitor

```bash
antlr4 -Dlanguage=Python3 WhileLang.g4 -visitor -o generated
```

## Instalación

```bash
pip install -r requirements.txt
```

## Probar solo sintaxis con el archivo actual `input.txt`

```bash
python test.py
```

## Ejecutar análisis sintáctico + semántico con `input.txt`

```bash
python main.py
```

## Ejecutar todos los casos de prueba

```bash
python run_all_tests.py
```

## Nota importante

El archivo `input.txt` quedó configurado con el **caso 10** (`string u = s * t;`), como si la última prueba ejecutada hubiera sido esa.
