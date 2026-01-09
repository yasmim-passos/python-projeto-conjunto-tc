from utils import produtoCartesiano

'''
dm   -> função programa do estado q do AFD resultante M
d1   -> função programa do estado q do AFD M1
d2   -> função programa do estado q do AFD M2
mapM -> mapeamento dos pares de estado em M

Por definição, a função programa de um AFD é total, ou seja, todo estado
do AFD possui uma transição para cada símbolo do alfabeto.

"definirDelta" assume que nunca haverá um símbolo qualquer do alfabeto na
função programa t1 que não esteja na função programa t2.
'''
def definirDelta(dm, d1, d2, mapM):
    for simb in d1:
        dm[simb] = []
        dm[simb].append(mapM[d1[simb][0]][d2[simb][0]])

'''
O estado inicial em M é definido quando ambos estados iniciais de M1 e M2
são verdadeiros.

O estado final em M é definido quando pelo menos um dos estados em M1 ou
em M2 é verdadeiro.

A função programa é definida por definirDelta.
'''
def uniaoAFD(m1, m2):
    mapM = produtoCartesiano(m1, m2)
    m = {}

    for c0 in m1:
        estado1 = m1[c0]
        for c1 in m2:
            estado2 = m2[c1]
            valMap = mapM[c0][c1]
            m[valMap] = {
                "i": estado1["i"] and estado2["i"],
                "f": estado1["f"] or estado2["f"],
                "d": {}
                }
            definirDelta(m[valMap]["d"], estado1["d"], estado2["d"], mapM)

    return m