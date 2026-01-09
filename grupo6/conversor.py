from collections import deque
from estado import Estado
from transicao import Transicao

class ConversorAFNtoAFD:
    def __init__(self, estados_afn, transicoes_afn):
        self.estados_afn = estados_afn
        self.transicoes_afn = transicoes_afn
        self.alfabeto = self._extrair_alfabeto()
        self.estados_afd = []
        self.transicoes_afd = []
        self.mapeamento = {}

    def _extrair_alfabeto(self):
        alfabeto = set()
        for t in self.transicoes_afn:
            if t.simbolo != "":
                alfabeto.add(t.simbolo)
        return sorted(alfabeto)

    def determinizar(self):
        inicial_afn = None
        for e in self.estados_afn:
            if e.inicial:
                inicial_afn = e
                break
        if inicial_afn is None:
            raise Exception("AFN não possui estado inicial!")

        estado_inicial_conjunto = frozenset([inicial_afn])
        queue = deque()
        queue.append(estado_inicial_conjunto)

        id_counter = 0
        estado_inicial_afd = Estado(f"S{id_counter}", id_counter, x=100, y=100, inicial=True)
        self.estados_afd.append(estado_inicial_afd)
        self.mapeamento[estado_inicial_conjunto] = estado_inicial_afd
        id_counter += 1

        while queue:
            conjunto_atual = queue.popleft()
            estado_afd_atual = self.mapeamento[conjunto_atual]

            for simbolo in self.alfabeto:
                proximo_conjunto = set()
                for estado_afn in conjunto_atual:
                    for trans in estado_afn.transicoes:
                        if trans.simbolo == simbolo:
                            proximo_conjunto.add(trans.destino)

                if not proximo_conjunto:
                    continue

                proximo_conjunto_frozen = frozenset(proximo_conjunto)

                if proximo_conjunto_frozen not in self.mapeamento:
                    x_coord = 100 + (id_counter * 100)
                    y_coord = 100 + ((id_counter % 5) * 100)
                    novo_estado_afd = Estado(f"S{id_counter}", id_counter, x_coord, y_coord)
                    if any(e.final for e in proximo_conjunto):
                        novo_estado_afd.final = True
                    self.estados_afd.append(novo_estado_afd)
                    self.mapeamento[proximo_conjunto_frozen] = novo_estado_afd
                    queue.append(proximo_conjunto_frozen)
                    id_counter += 1

                trans_afd = Transicao(
                    origem=estado_afd_atual,
                    destino=self.mapeamento[proximo_conjunto_frozen],
                    simbolo=simbolo
                )
                estado_afd_atual.adicionar_transicao(trans_afd)
                self.transicoes_afd.append(trans_afd)
