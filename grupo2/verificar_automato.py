'''
def verificar_AFD(automato):
    qtdEstadosIniciais = 0
    qtdSimbolos = 0
    for dados_estado in automato.values():
        if dados_estado["i"]:
            qtdEstadosIniciais += 1

    if qtdEstadosIniciais != 1:
        print("Erro: insira um arquivo com estado inicial")
        return False

    qtdSimbolos = len(automato[0]["d"])
    simbolos = []
    for key in automato[0]['d']:
        simbolos.append(key)
    for id_origem, dados_estado in automato.items():
        transicoes = dados_estado["d"]
        if (len(transicoes) != qtdSimbolos):
            if len(estados_iniciais) != 1:
                print("Não é um AFD")
                return False
        if (len(dados_estado) != 1):
            print("Não é um AFD")
            return False
        for simbolo in transicoes:
            if simbolo not in simbolos:
                print("Não é um AFD")
                return False
            

    print("O autômato é um AFD válido e completo!")
    return True
'''

ERRO_SEM_ESTADO_INICIAL = -1
AUTOMATO_AFD = 0
AUTOMATO_AFN = 1

def verificar_automato(automato):
    qtdEstadosIniciais = 0
    for dados_estado in automato.values():
        if dados_estado["i"]:
            qtdEstadosIniciais += 1

    if qtdEstadosIniciais != 1:
        return ERRO_SEM_ESTADO_INICIAL

    for id_origem, dados_estado in automato.items():
        transicoes = dados_estado["d"]
        if "" in transicoes:
            return AUTOMATO_AFN
        for simbolo in transicoes:
            if len(transicoes[simbolo]) > 1:
                return AUTOMATO_AFN
    
    return AUTOMATO_AFD