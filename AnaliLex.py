import ply.lex as lex

states = (
    ('getchar','exclusive'),
    ('startofloop','inclusive'),
)

tokens = (
    'NUM',
    'ID',
    'PALAVRA',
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
    'VARIABLE',
    'PLUS',
    'MINUS',
    'TIMES',
    'DIVIDE',
    'MOD',
    'AND',
    'OR',
    'BIGGER',
    'SMALLER',
    'EQUAL',
    'BIGGEREQUAL',
    'SMALLEREQUAL',
    'INDICE'
)

literals= ['(',')','.',';',':','"','!','@']

def t_INITIAL_SMALLEREQUAL(t):
    r'(<=)'
    return t
def t_INITIAL_BIGGEREQUAL(t):
    r'(>=)'
    return t
def t_INITIAL_SMALLER(t):
    r'<'
    return t
def t_INITIAL_BIGGER(t):
    r'>'
    return t
def t_INITIAL_EQUAL(t):
    r'='
    return t
def t_INITIAL_PLUS(t):
    r'\+'
    return t
def t_INITIAL_MINUS(t):
    r'-'
    return t
def t_INITIAL_TIMES(t):
    r'\*'
    return t
def t_INITIAL_DIVIDE(t):
    r'\/'
    return t
def t_INITIAL_MOD(t):
    r'\%'
    return t
def t_INITIAL_AND(t):
    r'\bAND\b'
    return t
def t_INITIAL_OR(t):
    r'\bOR\b'
    return t

def t_startofloop_INDICE(t):
    r'\bi\b'
    return t

def t_INITIAL_CHAR(t):
    r'\bCHAR\b'
    t.lexer.begin('getchar')
    return t

def t_INITIAL_VARIABLE(t):
    r'\bVARIABLE\b'
    return t

def t_INITIAL_EMIT(t):
    r'\bEMIT\b'
    return t
def t_INITIAL_DROP(t):
    r'\bDROP\b'
    return t


def t_INITIAL_SWAP(t):
    r'\bSWAP\b'
    return t

def t_INITIAL_DUP(t):
    r'\b[\d+]?DUP\b'
    if t.value != "DUP":
        t.value = int(t.value[:-3])
    else :t.value = 1
    return t

def t_INITIAL_CR(t):
    r'\bCR\b'
    return t

def t_INITIAL_KEY(t):
    r'\bKEY\b'
    return t

def t_INITIAL_SPACES(t):
    r'\bSPACES\b'
    return t

def t_INITIAL_SPACE(t):
    r'\bSPACE\b'
    return t

def t_INITIAL_IF(t):
    r'\bIF\b'
    return t

def t_INITIAL_THEN(t):
    r'\bTHEN\b'
    return t

def t_INITIAL_ELSE(t):
    r'\bELSE\b'
    return t

def t_INITIAL_ATOI(t):
    r'\bATOI\b'
    return t

def t_INITIAL_BEGIN(t):
    r'\bBEGIN\b'
    return t

def t_INITIAL_REPEAT(t):
    r'\bREPEAT\b'
    return t

def t_INITIAL_UNTIL(t):
    r'\bUNTIL\b'
    return t

def t_INITIAL_DO(t):
    r'\bDO\b'
    t.lexer.begin('startofloop')
    return t

def t_INITIAL_LOOP(t):
    r'\bLOOP\b'
    t.lexer.begin('INITIAL')
    return t

def t_INITIAL_WHILE(t):
    r'\bWHILE\b'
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
    r'\(.+\)'
    return t

def t_INITIAL_TEXTO(t):
    r'\"[^"]*\"'
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)


t_ANY_ignore = ' \t' #ignora espaços, tabs e paragrafos

def t_ANY_error(t):
    t.lexer.skip(1)
    return t

lexer = lex.lex()
