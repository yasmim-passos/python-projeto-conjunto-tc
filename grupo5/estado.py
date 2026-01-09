class Estado:
    def __init__(self, idEstado, nomeEstado, inicial=False, final=False):
        self.id = idEstado
        self.nome = nomeEstado
        self.inicial = inicial
        self.final = final

    def __eq__(self, outro):
        return isinstance(outro, Estado) and self.id == outro.id

    def __hash__(self):
        return hash(self.id)
