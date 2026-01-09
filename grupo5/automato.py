from estado import Estado
from transicao import Transicao

class Automato:
    def __init__(self, nomeAutomato):
        self.nome = nomeAutomato
        self.estados = []
        self.transicoes = []
        self.alfabeto = []

    def adicionarEstado(self, estado):
        self.estados.append(estado)

    def adicionarTransicao(self, transicao):
        self.transicoes.append(transicao)
        if transicao.simbolo not in self.alfabeto:
            self.alfabeto.append(transicao.simbolo)

