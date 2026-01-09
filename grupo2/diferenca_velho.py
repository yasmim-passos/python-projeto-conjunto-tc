from utils import *

def mapearTransicoesSemEpsilon(transicao, estadosN, estadosM, prodCart):
    for qN in estadosN:
        for qM in estadosM:
            transicao.append(prodCart[qN][qM])

def deltaSemEpsilon(dR, dN, dM, prodCart):
    for simb in dN:
        if simb in dM and simb != "":
            dR[simb] = []
            mapearTransicoesSemEpsilon(dR[simb], dN[simb], dM[simb], prodCart)

def mapearTransicoesEpsilonEsq(transicao, estados, qAtual, prodCart):
    for q in estados:
        if prodCart[q][qAtual] not in transicao[""]:
            transicao[""].append(prodCart[q][qAtual])

def mapearTransicoesEpsilonDir(transicao, estados, qAtual, prodCart):
    for q in estados:
        if prodCart[qAtual][q] not in transicao[""]:
            transicao[""].append(prodCart[qAtual][q])

def deltaEpsilon(dR, d, qAtual, prodCart, funcaoMapear):
    if "" in d:
        if "" not in dR:
            dR[""] = []
        funcaoMapear(dR, d[""], qAtual, prodCart)

def intersecaoSemEpsilon(n, m):
    prodCart = produtoCartesiano(n, m)
    nR = {}

    for c1 in n:
        estado1 = n[c1]
        for c2 in m:
            estado2 = m[c2]
            valMap = prodCart[c1][c2]
            nR[valMap] = {
                "i": estado1["i"] and estado2["i"],
                "f": estado1["f"] and estado2["f"],
                "d": {}
                }
            deltaSemEpsilon(nR[valMap]["d"], estado1["d"], estado2["d"], prodCart)
            deltaEpsilon(nR[valMap]["d"], estado1["d"], c2, prodCart, mapearTransicoesEpsilonEsq)
            deltaEpsilon(nR[valMap]["d"], estado2["d"], c1, prodCart, mapearTransicoesEpsilonDir)
    return nR

def completarAlfabeto(n, m):
    idConsumidor = completarAfd(m)
    tEN = simbolosDeEstados(n)
    tEM = simbolosDeEstados(m)

    if "" in tEN:
        del tEN[""]
    alterou = inserirTransicao(m, tEN, tEM, idConsumidor)

    if idConsumidor not in m and alterou:
        criarEstadoConsumidor(m, idConsumidor, tEM)

def diferenca(n, m):
    completarAlfabeto(n, m)
    complemento(m)
    nR = intersecaoSemEpsilon(n, m)
    return nR


