class Estado:
    def __init__(self, nome, id_, x=0, y=0, inicial=False, final=False):
        self.nome = nome
        self.id = id_
        self.x = x
        self.y = y
        self.inicial = inicial
        self.final = final
        self.transicoes = []

    def adicionar_transicao(self, transicao):
        self.transicoes.append(transicao)
