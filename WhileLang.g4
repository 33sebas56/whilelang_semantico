grammar WhileLang;

program: statement+ EOF;

statement
    : declaration
    | assignment
    | ifStatement
    | whileStatement
    | breakStatement
    | continueStatement
    | block
    ;

block: LBRACE statement* RBRACE;

declaration: type ID (ASSIGN expr)? SEMI;

type: INT_TYPE | STRING_TYPE;

assignment: ID ASSIGN expr SEMI;

ifStatement
    : IF LPAREN condition RPAREN block (ELSE block)?
    ;

whileStatement
    : WHILE LPAREN condition RPAREN block
    ;

breakStatement: BREAK SEMI;

continueStatement: CONTINUE SEMI;

condition: expr;

expr
    : ID                               # idExpr
    | NUMBER                           # numberExpr
    | STRING                           # stringExpr
    | LPAREN expr RPAREN               # parenExpr
    | expr op=(MUL | DIV) expr         # mulDivExpr
    | expr op=(PLUS | MINUS) expr      # addSubExpr
    | expr op=(LT | GT | GE | LE) expr # relationalExpr
    | expr op=(EQ | NE) expr           # equalityExpr
    ;

// === KEYWORDS ===
IF: 'if';
ELSE: 'else';
WHILE: 'while';
BREAK: 'break';
CONTINUE: 'continue';
INT_TYPE: 'int';
STRING_TYPE: 'string';

// === SYMBOLS ===
LPAREN: '(';
RPAREN: ')';
LBRACE: '{';
RBRACE: '}';
SEMI: ';';
ASSIGN: '=';

GE: '>=';
LE: '<=';
EQ: '==';
NE: '!=';
LT: '<';
GT: '>';

// === OPERADORES ===
PLUS: '+';
MINUS: '-';
MUL: '*';
DIV: '/';

// === LITERALES ===
STRING: '"' (~["\\\r\n])* '"';
ID: [a-zA-Z_][a-zA-Z_0-9]*;
NUMBER: [0-9]+;

// === IGNORADOS ===
COMMENT: '//' ~[\r\n]* -> skip;
WS: [ \t\r\n]+ -> skip;
