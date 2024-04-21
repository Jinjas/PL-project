import sys
import ply.yacc as yacc
from AnaliYacc import parser


data = ""

with open(sys.argv[1], "r") as inputFile:
    data = inputFile.read()
# Parse da entrada
parser.parse(data)

# Verifica se o parse foi bem-sucedido e imprime o resultado formatado

if parser.success:
    i = 1
    numeroArgumentos = 0
    with open(sys.argv[2], "w") as outputFile:
        #declarar variaveis iniciais
        for _ in parser.funtionANDVarNames.keys():
            outputFile.write("pushi 0\n")
        #pôr o codigo a executar
        outputFile.write("start\n")
        for elem in parser.commands[0]:
            outputFile.write(f"\t{elem}\n")
        outputFile.write("stop\n")
        #pôr a definição das funções
        while i < len(parser.commands):
            #pôr a parte inicial e os loads de argumentos
            name = parser.funtionNames[i-1]
            outputFile.write(f"{name}:\n")
            numeroArgumentos = parser.funtionANDVarNames[name]
            while numeroArgumentos > 0:
                outputFile.write(f"\tpushfp\n\tload -{numeroArgumentos}\n")
                numeroArgumentos -= 1
            #pôr as instruções
            for elem in parser.commands[i]:
                outputFile.write(f"\t{elem}\n")
            #guardar na memoria e return
            outputFile.write(f"\tstoreg{list(parser.funtionANDVarNames.keys()).index(name)}\n")
            outputFile.write("\treturn\n")
            i+=1
    print(f"Parsing terminou com sucesso, resultado escrito em {sys.argv[2]}")
    