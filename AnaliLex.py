import ply.lex as lex

tokens = (
    'SINAL',
    'NUM',
    'ID',
    'PALAVRA',
    'MINUSMINUS',
    'TEXTO'
)

literals= ['(',')','.',';',':','"']


t_SINAL = r'(<=)|(>=)|<|>|\+|-|\*|\/|\%'

def t_MINUSMINUS(t):
    r'(--)'
    return t

def t_NUM(t):
    r'-?\d+'
    return t

def t_ID(t):
    r'[A-Z]+'
    return t

def t_PALAVRA(t):
    r'[a-z]+'
    return t

def t_TEXTO(t):
    r'\"[^"]*\"'
    t.value = t.value[1:-1]
    return t

t_ignore = ' \t\n' #ignora espaços, tabs e paragrafos

def t_error(t):
    print(f"Carácter ilegal {t.value[0]}")
    t.lexer.skip(1)

lexer = lex.lex()

