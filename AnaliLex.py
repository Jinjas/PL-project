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
    'CR'

)

literals= ['(',')','.',';',':','"']

t_INITIAL_SINAL = r'(<=)|(>=)|<|>|\+|-|\*|\/|\%'

def t_INITIAL_CHAR(t):
    r'CHAR'
    t.lexer.begin('getchar')
    return t
def t_INITIAL_EMIT(t):
    r'EMIT'
    return t

def t_INITIAL_DUP(t):
    r'DUP'
    return t

def t_INITIAL_CR(t):
    r'CR'
    return t

def t_getchar_CHR(t):
    r'.'
    t.value = t.value[0]
    t.lexer.begin('INITIAL')
    return t


def t_INITIAL_MINUSMINUS(t):
    r'(--)'
    return t

def t_INITIAL_NUM(t):
    r'-?\d+'
    return t

def t_INITIAL_ID(t):
    r'[A-Z]+'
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

