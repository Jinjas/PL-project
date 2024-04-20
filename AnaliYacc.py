import sys
import ply.yacc as yacc
from AnaliLex import tokens

def appendToArray(thing,id):
    if id == 0:
        parser.suport.append(thing)
    elif parser.activeIfs[id-1][2]:
        parser.activeIfs[id-1][0].append(thing)
    else:
        parser.activeIfs[id-1][1].append(thing)


def popFromArray():
    return parser.suport.pop()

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
    appendToArray(f"pushi {p[1]}",len(parser.activeIfs))

def p_Comp2(p):
    """Comp : SINAL"""
    if(p[1] == '+'):
        appendToArray("add",len(parser.activeIfs))

    elif(p[1] == '-'):
        appendToArray("sub",len(parser.activeIfs))

    elif(p[1] == '*'):
        appendToArray("mul",len(parser.activeIfs))

    elif(p[1] == '/'):
        appendToArray("div",len(parser.activeIfs))

    elif(p[1] == '%'):
        appendToArray("mod",len(parser.activeIfs))

    elif(p[1] == '<='):
        appendToArray("infeq",len(parser.activeIfs))

    elif(p[1] == '>='):
        appendToArray("supeq",len(parser.activeIfs))

    elif(p[1] == '<'):
        appendToArray("INF",len(parser.activeIfs))

    elif(p[1] == '>'):  
        appendToArray("sup",len(parser.activeIfs))

    elif(p[1] == '='):  
        appendToArray("equal",len(parser.activeIfs))

def p_Comp3(p):
    """Comp : '(' Exp ')'"""

def p_Comp4(p):
    """Comp : '.'"""
    appendToArray("writei",len(parser.activeIfs))

def p_Comp5(p):
    """Comp : '.' TEXTO """
    appendToArray(f"pushs {p[2]}",len(parser.activeIfs))
    appendToArray("writes",len(parser.activeIfs))

def p_Comp6(p):
    """Comp : CHAR CHR"""
    appendToArray(f"pushi {ord(p[2])}",len(parser.activeIfs))

def p_Comp7(p):
    """Comp : EMIT"""
    poped = popFromArray()
    print (poped)
    appendToArray(f"pushs \"{chr(int(poped[6:]))}\"",len(parser.activeIfs))
    appendToArray("writes",len(parser.activeIfs))

def p_Comp8(p):
    """Comp : DUP"""
    appendToArray("dup 1",len(parser.activeIfs))

def p_Comp9(p):
    """Comp : CR"""
    appendToArray("WRITELN",len(parser.activeIfs))

def p_Comp10(p):
    """Comp : KEY"""
    appendToArray("read",len(parser.activeIfs))

def p_Comp11(p):
    """Comp : SPACE"""
    appendToArray("pushs \" \"",len(parser.activeIfs))
    appendToArray("writes",len(parser.activeIfs))

def p_Comp12(p):
    """Comp : SPACES"""
    times=int(popFromArray()[6:])
    appendToArray(f"pushs \"{' ' * times}\"",len(parser.activeIfs))
    appendToArray("writes",len(parser.activeIfs))

def p_Comp13(p):
    """Comp : ATOI"""
    appendToArray("atoi",len(parser.activeIfs))

def p_Comp14(p):
    """Comp : If Exp EnfOfIf"""
    pos = len(parser.activeIfs)-1
    id = parser.numberOfIfs-len(parser.activeIfs)+1
    appendToArray(f"jz endif{id}",pos)
    for elem in parser.activeIfs[pos][0][:-1]:
        appendToArray(elem,pos)
    appendToArray(f"{parser.activeIfs[pos][0][-1]}\nendif{id}:",pos)
    parser.activeIfs.pop()

def p_Comp15(p):
    """Comp : If Exp StartOfELse Exp EnfOfIf"""
    pos = len(parser.activeIfs)-1
    id = parser.numberOfIfs-len(parser.activeIfs)+1
    appendToArray(f"jz else{id}",pos)
    for elem in parser.activeIfs[pos][0]:
        appendToArray(elem,pos)
    appendToArray(f"jump endif{id}\nelse{id}:",pos)
    for elem in parser.activeIfs[pos][1][:-1]:
        appendToArray(elem,pos)
    appendToArray(f"{parser.activeIfs[pos][1][-1]}\nendif{id}:",pos)
    parser.activeIfs.pop()

def p_Comp16(p):
    """Comp : ID"""
    appendToArray(f"pusha {p[1]}",len(parser.activeIfs))
    appendToArray("call",len(parser.activeIfs))
    if parser.funtionNames[p[1]] != 0:
        appendToArray(f"pop {parser.funtionNames[p[1]]}",len(parser.activeIfs))
    appendToArray(f"pushg {list(parser.funtionNames.keys()).index(p[1])}",len(parser.activeIfs))

def p_If(p):
    """If : IF"""
    parser.numberOfIfs +=1
    parser.activeIfs.append([[],[],1])

def p_StartOfELse(p):
    """StartOfELse : ELSE"""
    parser.activeIfs[-1][2] = 0

def p_EnfOfIf(p):
    """EnfOfIf : THEN"""

def p_Func(p):
    """Func : ':' ID '(' Args MINUSMINUS PALAVRA ')' Definition"""
    parser.funtionNames[p[2]] = p[4]

def p_Args1(p):
    """Args : """
    p[0] = 0

def p_Args2(p):
    """Args : Args PALAVRA"""
    p[0] = p[1] + 1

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
parser.funtionNames = {} #nomes das funções por ordem e o numero de argumentos que têm
parser.activeIfs =[] # exec para o normal, exec para o else
parser.numberOfIfs = 0 


data = ""

with open(sys.argv[1], "r") as inputFile:
    data = inputFile.read()
# Parse da entrada
parser.parse(data)

# Verifica se o parse foi bem-sucedido e imprime o resultado formatado
print("stack at the end:")
if parser.success:
    i = 1
    numeroArgumentos = 0
    with open(sys.argv[2], "w") as outputFile:
        #declarar variaveis iniciais
        for _ in parser.funtionNames.keys():
            outputFile.write("pushi 0\n")
        #pôr o codigo a executar
        outputFile.write("start\n")
        for elem in parser.commands[0]:
            outputFile.write(f"\t{elem}\n")
        outputFile.write("stop\n")
        #pôr a definição das funções
        while i < len(parser.commands):
            #pôr a parte inicial e os loads de argumentos
            name = list(parser.funtionNames.keys())[i-1]
            outputFile.write(f"{name}:\n")
            numeroArgumentos = parser.funtionNames[name]
            while numeroArgumentos > 0:
                outputFile.write(f"\tpushfp\n\tload -{numeroArgumentos}\n")
                numeroArgumentos -= 1
            #pôr as instruções
            for elem in parser.commands[i]:
                outputFile.write(f"\t{elem}\n")
            #guardar na memoria e return
            outputFile.write(f"\tstoreg{i-1}\n")
            outputFile.write("\treturn\n")
            i+=1
    print(f"Parsing terminou com sucesso, resultado escrito em {sys.argv[2]}")
    