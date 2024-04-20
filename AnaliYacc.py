import sys
import ply.yacc as yacc
from AnaliLex import tokens

def appendToArray(thing):
    parser.suport.append(thing)

def p_Frase1(p):
    """Frase : Frase Exp"""
    for elem in parser.suport:
        parser.commands[0].append(elem)
    parser.suport=[]

def p_Frase2(p):
    """Frase : Frase Func"""
    parser.commands.append([])
    for elem in parser.suport:
        parser.commands[len(parser.commands)-1].append(elem)
    parser.suport=[]


def p_Frase3(p):
    """Frase : """

def p_Exp1(p):
    """Exp : Comp"""

def p_Exp2(p):
    """Exp : Exp Comp"""

def p_Comp1(p):
    """Comp : NUM"""
    appendToArray(f"pushi {p[1]}")

def p_Comp2(p):
    """Comp : SINAL"""
    if(p[1] == '+'):
        appendToArray("add")

    elif(p[1] == '-'):
        appendToArray("sub")

    elif(p[1] == '*'):
        appendToArray("mul")

    elif(p[1] == '/'):
        appendToArray("div")

    elif(p[1] == '%'):
        appendToArray("mod")

    elif(p[1] == '<='):
        appendToArray("infeq")

    elif(p[1] == '>='):
        appendToArray("supeq")

    elif(p[1] == '<'):
        appendToArray("INF")

    elif(p[1] == '>'):  
        appendToArray("sup")

def p_Comp3(p):
    """Comp : '(' Exp ')'"""

def p_Comp4(p):
    """Comp : '.'"""
    appendToArray("writei")

def p_Comp5(p):
    """Comp : ID"""
    appendToArray(f"pusha {p[1]}")
    appendToArray("call")

def p_Func1(p):
    """Func : ':' ID Definition"""
    parser.funtionNames.append(p[2])

def p_Definition(p):
    """Definition : Exp ';'"""

def p_error(p):
    print("Erro sintático no input!")
    parser.success = False

# Instância do parser
parser = yacc.yacc()
parser.success = True
parser.suport = [] #suporte para a construção de codigo
parser.commands = [[]] #comandos de execução pos 0 outros são funcoes
parser.funtionNames = [] #nomes das funções por ordem


data = ""

with open(sys.argv[1], "r") as inputFile:
    data = inputFile.read()
# Parse da entrada
parser.parse(data)

# Verifica se o parse foi bem-sucedido e imprime o resultado formatado
print("stack at the end:")
#for elem in parser.stack:
#    print(elem)
#print("Commands at the end:")
#for elem in parser.commands:
#    print(elem)
if parser.success:
    i = 1
    with open(sys.argv[2], "w") as outputFile:
        for _ in parser.funtionNames:
            outputFile.write("pushi 0\n")
        outputFile.write("start\n")
        for elem in parser.commands[0]:
            outputFile.write(f"\t{elem}\n")
        outputFile.write("stop\n")

        while i < len(parser.commands):
            outputFile.write(f"{parser.funtionNames[i-1]}:\n")
            for elem in parser.commands[i]:
                outputFile.write(f"\t{elem}\n")
            outputFile.write("\treturn\n")
            i+=1
    print(f"Parsing terminou com sucesso, resultado escrito em {sys.argv[2]}")
    