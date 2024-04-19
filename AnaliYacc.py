import sys
import ply.yacc as yacc
from AnaliLex import tokens



def p_Frase1(p):
    """Frase : Frase Exp"""

def p_Frase2(p):
    """Frase : """

def p_Exp1(p):
    """Exp : Comp"""

def p_Exp2(p):
    """Exp : Exp Comp"""

def p_Comp1(p):
    """Comp : NUM"""
    parser.commands.append(f"pushi {p[1]}")

def p_Comp2(p):
    """Comp : SINAL"""
    if(p[1] == '+'):
        parser.commands.append("add")

    elif(p[1] == '-'):
        parser.commands.append("sub")

    elif(p[1] == '*'):
        parser.commands.append("mul")

    elif(p[1] == '/'):
        parser.commands.append("div")

    elif(p[1] == '%'):
        parser.commands.append("mod")

    elif(p[1] == '<='):
        parser.commands.append("infeq")

    elif(p[1] == '>='):
        parser.commands.append("supeq")

    elif(p[1] == '<'):
        parser.commands.append("INF")

    elif(p[1] == '>'):  
        parser.commands.append("sup")

def p_Comp3(p):
    """Comp : '(' Exp ')'"""

def p_Comp4(p):
    """Comp : '.'"""
    parser.commands.append("writei")
    
def p_Comp5(p):
    """Comp : ID"""
    parser.commands.append(f"pusha {p[1]}")
    parser.commands.append("call")
    
def p_error(p):
    print("Erro sintático no input!")
    parser.success = False

# Instância do parser
parser = yacc.yacc()
parser.success = True
parser.stack = []
parser.commands = []

data = ""

with open(sys.argv[1], "r") as inputFile:
    data = inputFile.read()
# Parse da entrada
parser.parse(data)

# Verifica se o parse foi bem-sucedido e imprime o resultado formatado
#print("stack at the end:")
#for elem in parser.stack:
#    print(elem)
#print("Commands at the end:")
#for elem in parser.commands:
#    print(elem)
if parser.success:
    with open(sys.argv[2], "w") as outputFile:
        for elem in parser.commands:
            outputFile.write(f"{elem}\n")
    print(f"Parsing terminou com sucesso, resultado escrito em {sys.argv[2]}")
    