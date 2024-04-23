import ply.yacc as yacc
from AnaliLex import tokens

def appendToArray(thing):
    parser.suport.append(thing)
    return len(parser.suport)-1

def popFromArray():
    return parser.suport.pop()

def changeFromArray(pos, newThing):
    parser.suport[pos] = newThing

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

# num
def p_Comp1(p):
    """Comp : NUM"""
    appendToArray(f"pushi {p[1]}")
    parser.stackSize += 1

# sinal
def p_Comp2(p):
    """Comp : SINAL"""

    if parser.stackSize < 2:
        print(f"Erro(Signal {p[1]}) - numero de argumentos na stack insuficiente!")
        parser.success = False
    else:
        parser.stackSize-=1

        if(p[1] == '+'):
            appendToArray("add")

        elif(p[1] == '-'):
            appendToArray("sub")

        elif(p[1] == '*'):
            appendToArray("mul")

        elif(p[1] == '/'):
            appendToArray("div")
            appendToArray("ftoi")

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

        elif(p[1] == '='):  
            appendToArray("equal")
        
        elif(p[1] == 'AND'):  
            appendToArray("and")

        elif(p[1] == 'OR'):  
            appendToArray("or")

# '(' exp ')'
def p_Comp3(p):
    """Comp : '(' Exp ')'"""

# '.'
def p_Comp4(p):
    """Comp : '.'"""
    if parser.stackSize < 1:
        print(f"Erro(.) - numero de argumentos na stack insuficiente!")
        parser.success = False
    else:
        parser.stackSize-=1

        appendToArray("writei")

# '.' TEXTO
def p_Comp5(p):
    """Comp : '.' TEXTO """
    appendToArray(f"pushs {p[2]}")
    appendToArray("writes")

# CHAR CHR
def p_Comp6(p):
    """Comp : CHAR CHR"""
    appendToArray(f"pushs \"{p[2]}\"")
    appendToArray("chrcode")

    parser.stackSize+=1


# EMIT
def p_Comp7(p):
    """Comp : EMIT"""
    if parser.stackSize < 1:
        print(f"Erro(Emit) - numero de argumentos na stack insuficiente!")
        parser.success = False
    else:
        parser.stackSize-=1
        appendToArray("writechr")

# DUP
def p_Comp8(p):
    """Comp : DUP"""
    if parser.stackSize < p[1]:
        print(f"Erro(dup) - numero de argumentos na stack insuficiente!")
        parser.success = False
    else:
        appendToArray(f"dup {p[1]}")
        parser.stackSize+=p[1]
        

# CR
def p_Comp9(p):
    """Comp : CR"""
    appendToArray("WRITELN")

# KEY
def p_Comp10(p):
    """Comp : KEY"""
    appendToArray("read")
    parser.stackSize+=1

# SPACE
def p_Comp11(p):
    """Comp : SPACE"""
    appendToArray("pushs \" \"")
    appendToArray("writes")

# SPACES
def p_Comp12(p):
    """Comp : SPACES"""
    if parser.stackSize < 1:
        print(f"Erro(spaces) - numero de argumentos na stack insuficiente!")
        parser.success = False
    else:
        parser.stackSize-=1
        times=int(popFromArray()[6:])
        appendToArray(f"pushs \"{' ' * times}\"")
        appendToArray("writes")

# ATOI
def p_Comp13(p):
    """Comp : ATOI"""
    if parser.stackSize < 1:
        print(f"Erro(atoi) - numero de argumentos na stack insuficiente!")
        parser.success = False
    else:
        appendToArray("atoi")

def p_Comp14(p):
    """Comp : SWAP"""
    if parser.stackSize < 2:
        print(f"Erro(SWAP) - numero de argumentos na stack insuficiente!")
        parser.success = False
    else:
        appendToArray("swap")

def p_Comp15(p):
    """Comp : DROP"""
    if parser.stackSize < 1:
        print(f"Erro(DROP) - numero de argumentos na stack insuficiente!")
        parser.success = False
    else:
        appendToArray("pop 1")

# If Exp EnfOfIf
def p_Comp16(p):
    """Comp : If Exp EnfOfIf"""

# If Exp StartOfELse Exp EnfOfIf
def p_Comp17(p):
    """Comp : If Exp StartOfELse Exp EnfOfIf"""

# Loop
def p_Comp18(p):
    """Comp : Loop"""
# VARIABLE ID
def p_Comp19(p):
    """Comp : VARIABLE ID"""
    if p[2] in parser.funtionANDVarNames:
        parser.success = False
        print(f"Nome '{p[2]}' já atribuido!")
    else:
        parser.funtionANDVarNames[p[2]] = 0
# id '!'
def p_Comp20(p):
    """Comp : ID '!'"""
    if p[1] not in parser.funtionANDVarNames:
        parser.success = False
        print(f"Nome '{p[1]}' não atribuido!")
    else:
        if parser.stackSize < 1:
            print(f"Erro(Id !) - numero de argumentos na stack insuficiente!")
            parser.success = False
        else:
            parser.stackSize-=1
            appendToArray(f"storeg {list(parser.funtionANDVarNames.keys()).index(p[1])}")
# id '@'
def p_Comp21(p):
    """Comp : ID '@'"""
    if p[1] not in parser.funtionANDVarNames:
        parser.success = False
        print(f"Variável '{p[1]}' não existe!")
    else:
        appendToArray(f"pushg {list(parser.funtionANDVarNames.keys()).index(p[1])}")
        parser.stackSize+=1
# ID
def p_Comp22(p):
    """Comp : ID"""
    if p[1] not in parser.funtionANDVarNames:
        parser.success = False
        print(f"Função '{p[1]}' não existe!")
    else:
        if parser.stackSize < parser.funtionANDVarNames[p[1]]:
            print(f"Erro(ID {p[1]}) - numero de argumentos na stack insuficiente!")
            parser.success = False
        else:
            parser.stackSize-=parser.funtionANDVarNames[p[1]]
            appendToArray(f"pusha {p[1]}")
            appendToArray("call")
            if parser.funtionANDVarNames[p[1]] != 0:
                appendToArray(f"pop {parser.funtionANDVarNames[p[1]]}")
            
            appendToArray(f"pushg {list(parser.funtionANDVarNames.keys()).index(p[1])}")
            parser.stackSize+=1


def p_Loop1(p):
    """Loop : Begin Exp EndOfLoopBegin"""
def p_Loop2(p):
    """Loop : Do Exp EndOfLoopDo"""
    
    appendToArray("pop 2")
    if parser.stackSize < 2:
            print(f"Erro(loop) - numero de argumentos na stack insuficiente!")
            parser.success = False
    

    
def p_Begin(p):
    """Begin : BEGIN"""
    parser.numberOfLoops+=1
    parser.activeLoops.append([parser.numberOfLoops])
    appendToArray(f"\nloop{parser.numberOfLoops}:")


def p_EndOfLoopBegin1(p):
    """EndOfLoopBegin : While Exp Repeat"""
    parser.activeLoops.pop()

def p_EndOfLoopBegin2(p):
    """EndOfLoopBegin : UNTIL"""
    if parser.stackSize < 1:
        print(f"Erro(until) - sem condição para validar!")
        parser.success = False
    else:
        appendToArray(f"jz loop{parser.activeLoops[-1][0]}")
        parser.activeLoops.pop()

def p_While(p):
    """While : WHILE"""
    if parser.stackSize < 1:
        print(f"Erro(while) - sem condição para validar!")
        parser.success = False
    else:
        appendToArray(f"pushi 0")
        appendToArray(f"equal")
        appendToArray(f"jz endloop{parser.activeLoops[-1][0]}")
def p_Repeat(p):
    """Repeat : REPEAT"""
    appendToArray(f"jump loop{parser.activeLoops[-1][0]}\nendLoop{parser.activeLoops[-1][0]}:")


def p_Do(p):
    """Do : DO"""
    if parser.stackSize < 2:
        print(f"Erro(do) - numero de argumentos na stack insuficiente!")
        parser.success = False
    else:
        parser.numberOfLoops+=1
        parser.activeLoops.append([parser.numberOfLoops])
        appendToArray(f"\nloop{parser.numberOfLoops}:")
def p_EndOfLoopDo(p):
    """EndOfLoopDo : LOOP"""
    if parser.success:
        appendToArray("pushi 1")
        appendToArray("add")
        appendToArray("pushsp")
        appendToArray("load 0")
        appendToArray("pushsp")
        appendToArray("load -2")
        appendToArray("equal")
        appendToArray(f"jz loop{parser.activeLoops[-1][0]}")


def p_If(p):
    """If : IF"""
    if parser.stackSize < 1:
            print(f"Erro - numero de argumentos na stack insuficiente!")
            parser.success = False
    else:
        parser.stackSize-=1
        parser.numberOfIfs +=1
        parser.activeIfs.append([1,parser.numberOfIfs])

        id = parser.activeIfs[len(parser.activeIfs)-1][1]

        parser.activeIfs[len(parser.activeIfs)-1][0] = appendToArray(f"jz endif{id}")

def p_StartOfELse(p):
    """StartOfELse : ELSE"""
    if parser.success:
        id = parser.activeIfs[len(parser.activeIfs)-1][1]
    
        changeFromArray(parser.activeIfs[len(parser.activeIfs)-1][0], f"jz else{id}")

        appendToArray(f"jump endif{id}\nelse{id}:")

def p_EnfOfIf(p):
    """EnfOfIf : THEN"""
    if parser.success:
        id = parser.activeIfs[len(parser.activeIfs)-1][1]
        poped = popFromArray()
        appendToArray(f"{poped}\nendif{id}:")
        parser.activeIfs.pop()

def p_Func(p):
    """Func : ':' ID '(' Args MINUSMINUS PALAVRA ')' Definition"""
    parser.funtionANDVarNames[p[2]] = p[4]
    parser.funtionNames.append(p[2])

def p_Args1(p):
    """Args : """
    p[0] = 0
    parser.storeValue = parser.stackSize
    parser.stackSize = 0

def p_Args2(p):
    """Args : Args PALAVRA"""
    p[0] = p[1] + 1
    parser.stackSize += 1
def p_Definition(p):
    """Definition : Exp ';'"""
    parser.stackSize = parser.storeValue

def p_error(p):
    print("Erro sintático no input!")
    parser.success = False

# Instância do parser
parser = yacc.yacc()
parser.success = True
parser.suport = [] #suporte para a construção de codigo
parser.stackSize = 0 #tamanho da pilha
parser.commands = [[]] #comandos de execução pos 0 outros são funcoes
parser.funtionANDVarNames = {} #nomes das funções por ordem e o numero de argumentos que têm
parser.funtionNames = [] #nomes das funções por ordem e o numero de argumentos que têm
parser.activeIfs = [] # exec para o normal, exec para o else
parser.numberOfIfs = 0 
parser.numberOfLoops = 0
parser.activeLoops = []
parser.storeValue = 0
