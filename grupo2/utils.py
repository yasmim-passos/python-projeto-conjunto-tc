'''
Mapeia o produto cartesiano Q1 x Q2, dos AFDs M1 e M2, respectivamente,
para o autômato resultante M da operação de União. O mapeamento faz cada par
em Q1 x Q2 assumir um estado em M, que começa de 0 vai até n(Q1 x Q2) - 1.
'''
def produtoCartesiano(m1, m2):
    mapM = {}
    cont = 0

    for c0 in m1:
        mapM[c0] = {}
        for c1 in m2:
            mapM[c0][c1] = cont
            cont += 1
    return mapM

def conjuntoEstadosFinais(m):
    finais = []

    for c in m:
        if m[c]["f"]:
            finais.append(c)
    
    return finais

def complemento(m):
    for c in m:
        if m[c]["f"]:
            m[c]["f"] = False
        else:
            m[c]["f"] = True

def simbolosDeEstados(m):
    transicaoEstados = {}
    for c in m:
        transicao = m[c]['d']
        for s in transicao:
            if s not in transicaoEstados:
                transicaoEstados[s] = []
            transicaoEstados[s].append(c)
    return transicaoEstados

def criarEstadoConsumidor(m, id, tE):
    m[id] = {'i': False, 'f': False, 'd': {}}
    for s in tE:
        m[id]['d'][s] = [id]

def completarAfd(m):
    idConsumidor = max(m) + 1
    transicaoEstados = simbolosDeEstados(m)
    alterarAutomatoOriginal = False
    
    for c in m:
        for s in transicaoEstados:
            if c not in transicaoEstados[s]:
                alterarAutomatoOriginal = True
                m[c]['d'][s] = [idConsumidor]
    if alterarAutomatoOriginal:
        criarEstadoConsumidor(m, idConsumidor, transicaoEstados)
    return idConsumidor

def inserirTransicao(m, tO, tD, idConsumidor):
    alterou = False
    for s in tO:
        if s not in tD:
            alterou = True
            tD[s] = []
            for c in m:
                m[c]['d'][s] = [idConsumidor]
    return alterou

def completarAfds(m1, m2):
    idConsumidor1 = completarAfd(m1)
    idConsumidor2 = completarAfd(m2)
    tE1 = simbolosDeEstados(m1)
    tE2 = simbolosDeEstados(m2)

    alterou1 = inserirTransicao(m1, tE2, tE1, idConsumidor1)
    alterou2 = inserirTransicao(m2, tE1, tE2, idConsumidor2)
    if idConsumidor1 not in m1 and alterou1:
        criarEstadoConsumidor(m1, idConsumidor1, tE1)
    if idConsumidor2 not in m2 and alterou2:
        criarEstadoConsumidor(m2, idConsumidor2, tE2)
