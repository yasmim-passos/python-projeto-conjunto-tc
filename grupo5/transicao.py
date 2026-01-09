class Transicao:
    def __init__(self, origem, destino, simbolo):
        self.origem = origem
        self.destino = destino
        self.simbolo = simbolo

    def __eq__(self, outra):
        return (self.origem == outra.origem and 
                self.destino == outra.destino and 
                self.simbolo == outra.simbolo)

    def __hash__(self):
        return hash((self.origem, self.destino, self.simbolo))
