import sys

def ler_estados(automato_diretorio):
    id = "" #salvará o id encontrado
    i = False #variavel booleana que delimita se o estado é o inicial
    f = False #variavel booleana que delimita se é estado é o final
    automato = {}
    try:
        with open(automato_diretorio, 'r') as arquivo: #Abre o arquivo para leitura
            for linha in arquivo: #Percore as linhas do arquivo
                if "state id" in linha: #looop que procura a existencia da palavra "state id" na linha
                    id = extrair_numero(linha)
                elif "<initial/>" in linha:
                    i = True
                elif "<final/>" in linha:
                    f = True
                elif "</state>" in linha: #Se o leitor chegar em um </state> ele zera os estados das demais variaveis e aplica ao devido estado do automato se ele é inicial, final e o seu id
                    automato[int(id)] = {
                        "i": i,
                        "f": f,
                        "d": {}
                    }
                    id = ""
                    i = False
                    f = False             
    except FileNotFoundError:
        print("Arquivo não encontrado!")
        input()
        sys.exit(1)
    except IOError:
        print("Erro ao ler o arquivo.")
        input()
        sys.exit(1)
    return automato

def ler_transicoes_automato (automato_diretorio,automato):
    number_from = ""
    number_to = ""
    number_read = ""
    try:
        with open(automato_diretorio, 'r') as arquivo: #Abre o arquivo para leitura
            for linha in arquivo: #Percore as linhas do arquivo
                if "<from>" in linha:
                    number_from = extrair_numero(linha)
                elif "<to>" in linha:
                    number_to = extrair_numero(linha)
                elif "<read>" in linha: 
                    number_read = extrair_simbolo_transicao(linha)
                elif "</transition>" in linha:
                    transicao = automato[int(number_from)]["d"]
                    if (number_read not in transicao):
                        transicao[number_read] = []
                    transicao[number_read].append(int (number_to))
                    number_from = ""
                    number_to = ""
                    number_read = ""
                
    except FileNotFoundError:
        print("Arquivo não encontrado!")
    except IOError:
        print("Erro ao ler o arquivo.")

def extrair_numero(linha):
    achou_digito = False
    number_read = ""
    for letra in linha: 
        if letra.isdigit():
            number_read += letra
            achou_digito = True
        elif achou_digito == True:
            break
    return number_read

def extrair_simbolo_transicao(linha):
    recorte = linha.split(">")[1]
    if recorte != "":
        recorte = recorte.split("</")[0]
    return recorte

def carregar_automato(nome_arquivo):
    automato = ler_estados(nome_arquivo)
    ler_transicoes_automato(nome_arquivo, automato)
    
    return automato