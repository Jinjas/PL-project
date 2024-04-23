import ply.lex as lex

states = (
    ('getchar','exclusive'),
)

tokens = (
    'SINAL',
    'NUM',
    'ID',
    'PALAVRA',
    'MINUSMINUS',
    'TEXTO',
    'CHAR',
    'CHR',
    'EMIT',
    'DUP',
    'DROP',
    'CR',
    'KEY',
    'SPACES',
    'SPACE',
    'ATOI',
    'IF',
    'THEN',
    'ELSE',
    'BEGIN',
    'UNTIL',
    'WHILE',
    'REPEAT',
    'DO',
    'SWAP',
    'LOOP',
    'VARIABLE'
)

literals= ['(',')','.',';',':','"','!','@']

def t_INITIAL_MINUSMINUS(t):
    r'--'
    return t

def t_INITIAL_SINAL(t):
    r'(<=)|(>=)|<|>|=|\+|-|\*|\/|\%|AND|OR'
    return t
def t_INITIAL_CHAR(t):
    r'CHAR'
    t.lexer.begin('getchar')
    return t

def t_INITIAL_VARIABLE(t):
    r'VARIABLE'
    return t

def t_INITIAL_EMIT(t):
    r'EMIT'
    return t
def t_INITIAL_DROP(t):
    r'DROP'
    return t

def t_INITIAL_SWAP(t):
    r'SWAP'
    return t

def t_INITIAL_DUP(t):
    r'[\d+]?DUP'
    if t.value != "DUP":
        t.value = int(t.value[:-3])
    else :t.value = 1
    return t

def t_INITIAL_CR(t):
    r'CR|cr'
    return t

def t_INITIAL_KEY(t):
    r'KEY'
    return t

def t_INITIAL_SPACES(t):
    r'SPACES'
    return t

def t_INITIAL_SPACE(t):
    r'SPACE'
    return t

def t_INITIAL_IF(t):
    r'IF|if'
    return t

def t_INITIAL_THEN(t):
    r'THEN|then'
    return t

def t_INITIAL_ELSE(t):
    r'ELSE|else'
    return t

def t_INITIAL_ATOI(t):
    r'ATOI'
    return t

def t_INITIAL_BEGIN(t):
    r'BEGIN'
    return t

def t_INITIAL_REPEAT(t):
    r'REPEAT'
    return t

def t_INITIAL_UNTIL(t):
    r'UNTIL'
    return t

def t_INITIAL_DO(t):
    r'DO'
    return t

def t_INITIAL_LOOP(t):
    r'LOOP'
    return t

def t_INITIAL_WHILE(t):
    r'WHILE'
    return t

def t_getchar_CHR(t):
    r'.'
    t.value = t.value[0]
    t.lexer.begin('INITIAL')
    return t



def t_INITIAL_NUM(t):
    r'-?\d+'
    return t

def t_INITIAL_ID(t):
    r'[A-Z]\w*'
    return t

def t_INITIAL_PALAVRA(t):
    r'[a-z]+'
    return t

def t_INITIAL_TEXTO(t):
    r'\"[^"]*\"'
    return t

t_ANY_ignore = ' \t\n' #ignora espaços, tabs e paragrafos

def t_ANY_error(t):
    print(f"Carácter ilegal {t.value[0]}")
    t.lexer.skip(1)

lexer = lex.lex()

