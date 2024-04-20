# PL-project -> Forth Compiler

-- University of Minho

## made by:

Jinjas

Mariana

João Paulo

---

### In Progress

#### Implemented

- Suporte a todas as expressões aritméticas: soma, adição, subtração, divisão, resto da divisão inteira;
- Suporte à criação de funções;
- Suporte ao printde carateres e strings (., ." string", emit, char);
- Suporte a condicionais;

#### Future work

- Suporte a ciclos;
- Suporte a variáveis;

---

### usage:

to execute:

```sh
python3 .\AnaliYacc.py input.txt output.txt
```

Available inputs:

```
( 6 13 * ) ( 4 2 * 7 *) - .
( 6 2 + )  2 * 7 * 1- .
: AVERAGE ( a a -- avg) + 2/ ;
: POTATO ( a -- pau ) + 2/ ;
2 4 AVERAGE .

: TOFU ( -- str) ." Yummy bean curd!" 1 ;
TOFU

2 DUP . CR .

CHAR W .
CHAR W EMIT

2 .
. " ola!"

1 1 = IF ." Sao iguais!" THEN
1 1 = IF ." Sao iguais!" ELSE ." Sao diferentes" THEN

: EQUALS (a b -- c) = IF ." Sao iguais!" ELSE ." Sao diferentes" THEN 0 ;
1 2 EQUALS

```
