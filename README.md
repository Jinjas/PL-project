# PL-project -> Forth Compiler

-- University of Minho

## made by:

Jinjas

Mariana

João Paulo

---

### FINISHED AND READY TO AVALUATION

#### Implemented

- Suporte a todas as expressões aritméticas: soma, adição, subtração, divisão, resto da divisão inteira;
- Suporte à criação de funções;
- Suporte à adição de comentários de linha
- Suporte ao printde carateres e strings (., ." string", emit, char);
- Suporte a condicionais(=, <,>,AND,OR, <=, >=);
- Suporte a condicionais(IF ELSE THEN, IF THEN);
- Suporte a ciclos(DO i LOOP, DO LOOP, BEGIN UNTIL, BEGIN WHILE REPEAT);
- Suporte a variáveis;
- Suporte a funções préDefinidas;
- Mensagens de erro(Lexico, sintaxe, semântico, função indefinida, argumentos insuficientes...)

---

## IMPLEMENTED

### Grammar

    Frase : Frase Comp
          | Frase Func
          |

    Exp : Comp
        | Exp Comp

    Comp : NUM
         | Sinal
         | PALAVRA
         | '.'
         | '.' TEXTO
         | CHAR CHR
         | EMIT
         | DUP
         | CR
         | KEY
         | SPACE
         | SPACES
         | ATOI
         | SWAP
         | DROP
         | If Exp EnfOfIf
         | If Exp StartOfELse Exp EnfOfIf
         | Loop
         | VARIABLE ID
         | ID '!'
         | ID '@'
         | ID
         | INDICE
    Sinal : PLUS
          | MINUS
          | TIMES
          | DIVIDE
          | MOD
          | BIGGEREQUAL
          | SMALLEREQUAL
          | SMALLER
          | BIGGER
          | EQUAL
          | AND
          | OR
    Loop : Begin Exp EndOfLoopBegin
         | Do Exp EndOfLoopDo
    Begin : BEGIN
    EndOfLoopBegin : While Exp Repeat
                   | UNTIL
    While : WHILE
    Repeat : REPEAT
    Do : NUM DO
    EndOfLoopDo : LOOP
    If : IF
    StartOfELse : ELSE
    EnfOfIf : THEN
    Func : FuncStart Definition
    FuncStart : ':' ID
    Definition : Exp ';'

### Inputs

- NUM (integers)
- ID (funtion invocations)
- VARS (Variables invocations)

### Variables

- VARIABLE Var_Name (definition of a variable)
- Var_Name ! (define the value of Var_Name to the value of the integer before the funtion call)
- Var_Name @ (puts on the stack the value saved in Var_Name)

### Integer Operations

- \+
- \-
- \*
- / (integer division)
- %

### Logic Operations

- \=
- \>
- <
- <=
- \>=
- AND
- OR

### Funtions

- : FUNTION_NAME (arg1 arg2 ...argn -- ret) Definition ;
- : FUNTION_NAME Definition ;

### INPUT/OUTPUTS

- . (print an integer)
- ." Texto" (print the Texto)
- KEY (read from input)
- CHAR C (get the ASCII value of C)
- EMIT (print the corresponding character of the integer behind)

### Conditions

- Exp IF Expression (if true) ELSE Expression (if false) THEN
- Exp IF Expression (if true) THEN

### Cicles

- BEGIN Exp Condition UNTIL
- BEGIN Exp Condition WHILE Exp REPEAT
- Final_value Initial_value DO Exp LOOP(includes the usage of i as index)

### Extra funtions

- SPACE (\s)
- SPACES (\s \* the integer before the funtion call)
- CR (\n)
- ATOI (string to integer)
- DUP (duplecate something 1 time)
- '(' comment ')'

## USAGE:

to execute:

```sh
python3 .\AnaliYacc.py input.txt output.txt
```

Available inputs:

```
6 13 * 4 2 * 7 * - .
6 2  + 2 * 7 * 1- .
: AVERAGE ( a a -- avg) + 2/ ;
: POTATO ( a -- pau ) 1 + 2/ ;
2 4 AVERAGE .

VARIABLE OLA
VARIABLE SIM
: AVERAGESIM ( a -- avg) SIM @ + 2/ ;

1 OLA !
3 SIM !

OLA @ AVERAGESIM .


: TOFU ( -- str) ." Yummy bean curd!" 1 ;
TOFU

2 DUP . CR .

CHAR W .
CHAR W EMIT

2 .
. " ola!"

1 1 = 1 2 = AND 1 1 = 1 2 = AND OR .

1 1 = IF ." Sao iguais!" THEN
1 1 = IF ." Sao iguais!" ELSE ." Sao diferentes" THEN

: EQUALS (a b -- c) = IF ." Sao iguais!" ELSE ." Sao diferentes" THEN 0 ;
1 2 EQUALS

1 BEGIN DUP . 1 + DUP 10 = WHILE 1 . REPEAT
1 BEGIN DUP . 1 + DUP 10 = UNTIL

: COUNTTOTEN (a -- b) BEGIN DUP . 1 + DUP 10 = WHILE 1 . REPEAT;
1 COUNTTOTEN ." pront"  .
CR
: COUNTTOTENA (a -- b) BEGIN DUP . 1 + DUP 10 = UNTIL;
1 COUNTTOTENA ." pront2" .


10 0 DO
    ." Loop iteration: " DUP .
LOOP
CR
10 0 DO
    ." Loop iteration: " i .
LOOP
CR
10 3 DO
    ." Loop iteration: " i .
    CR
    1 BEGIN
        1+ DUP i + . SPACE DUP 10 =
    UNTIL
    .
LOOP

```

O relatório a elaborar, deve ser claro e, além:

    do respectivo enunciado,check
    da descrição do problema,check
    das decisões que lideraram o desenho da solução e sua implementação,
    deverá conter exemplos de utilização (textos fontesdiversos e respectivo resultado produzido).
    Como é de tradição, o relatório será escrito em LaTeX.
