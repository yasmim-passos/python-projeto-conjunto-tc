'''
ni -> um AFN
incr -> valor incrementado para a equivalência

A função irá mapear em um dicionário o ID dos estados do AFN n
para um novo ID, que será utilizado no AFN resultante da operação.
O objetivo é garantir que AFN resultante tenha seus estados numerados
em ordem (0, 1, 2, 3, ...).

A função retorna dois valores: um dicionário e um inteiro
'''
def obterEstadoEquivalente(ni, incr):
    estadoEquiv = {}
    incremento = 0
    for c in ni:
        estadoEquiv[c] = incr + incremento
        incremento += 1
    return estadoEquiv, incremento

'''
n -> o AFN resultante
ni -> um AFN
incr -> valor incrementado para a equivalência

Une o AFN ni ao AFN n. O processo é feito garantindo que o estado
inicial de n tenha uma transição vazia (lambda) para o estado
inicial de ni, unindo n a ni.

O mapeamento dos estados de ni para seu equivalente em n faz com que
n preserve todas as transições originais do autômato ni.
'''
def bifurcarUniaoAFN(n, ni, incr):
    estadoEquiv, incremento = obterEstadoEquivalente(ni, incr)
    for c in ni:
        estado = ni[c]
        if estado["i"]:
            n[0]["d"][""].append(estadoEquiv[c])
        q = estadoEquiv[c]
        n[q] = {"i": False, "f": estado["f"], "d": {}}
        transicaoNi = estado["d"]
        transicaoN = n[q]["d"]
        for c in transicaoNi:
            transicaoN[c] = []
            for estadoQ in transicaoNi[c]:
                transicaoN[c].append(estadoEquiv[estadoQ])
    return incremento

'''
Recebe dois AFNs, n1 e n2, para realizar a operação de união e armazenar
no AFN resultante n.

Sobre n:
    - 0 é o estado inicial (q0) e possuirá uma transição vazia (lambda, representado
    por "") para os estados iniciais de n1 e n2.
'''
def uniaoAFN(n1, n2):
    n = {
        0: {
            "i": True,
            "f": False,
            "d": {"": []}
        }
    }
    incr = bifurcarUniaoAFN(n, n1, 1)
    bifurcarUniaoAFN(n, n2, incr+1)

    return n

'''
***************************
* Explicação da estrutura *
***************************

"i" - Estado inicial (verdadeiro ou falso)
"f" - Estado final (verdadeiro ou falso)
"t" - Função programa (ou de transição)

Os estados (ESTADO_0, ESTADO_1, ..., ESTADO_N) serão números inteiros de 0 a N.
Os símbolos do alfabeto (SIMBOLO_DO_ALFABETO_0, SIMBOLO_DO_ALFABETO_1,
SIMBOLO_DO_ALFABETO_N) serão uma string.
{
    estado_0: {
        "i": True
        "f": False
        "d": {
            simbolo_0: [estado_i, estado_j, ..., estado_k],
            simbolo_1: [estado_i', estado_j', ..., estado_k'],
            ...,
            simbolo_n: [estado_i", estado_j", ..., estado_k"]
        }
    },
    estado_1: {
        ...
    },
    ...
    ,
    estado_n: {
    
    }
}
'''