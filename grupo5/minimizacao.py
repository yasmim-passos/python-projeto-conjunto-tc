from estado import Estado
from automato import Automato
from transicao import Transicao

class EstadoCombinado:
    def __init__(self, estado1, estado2):
        self.estado1 = estado1
        self.estado2 = estado2
        self.equivalente = True

class Minimizador:
    def minimizar(self, automato):
        self.completarAutomato(automato)

        if self.estaMinimizado(automato):
            print("O autômato já está minimizado.")
            return automato

        if len(automato.estados) <= 2:
            print("Autômato com dois ou menos estados não necessita minimização.")
            return automato

        self.removerEstadosInuteis(automato)
        pares = self.gerarTabelaEstados(automato.estados)
        self.marcarParesNaoEquivalentesIniciais(pares)
        self.marcarParesNaoEquivalentes(pares, automato)
        estadosUnificados = self.unificarEstadosEquivalentes(pares, automato.estados)
        self.ajustarNomesEstados(estadosUnificados)
        transicoesUnificadas = self.gerarTransicoesUnificadas(estadosUnificados, automato.transicoes)

        automatoMin = Automato("automatoMinimizado")
        automatoMin.estados = estadosUnificados
        automatoMin.transicoes = transicoesUnificadas
        automatoMin.alfabeto = automato.alfabeto

        # Garantir que tenha um estado inicial
        if not any(e.inicial for e in automatoMin.estados):
            automatoMin.estados[0].inicial = True
            automatoMin.estados[0].nome = "q0_inicial"

        return automatoMin

    def estaMinimizado(self, automato):
        if len(automato.estados) <= 1:
            return True
        pares = self.gerarTabelaEstados(automato.estados)
        self.marcarParesNaoEquivalentesIniciais(pares)
        self.marcarParesNaoEquivalentes(pares, automato)
        for par in pares.values():
            if par.equivalente:
                return False
        return True

    def completarAutomato(self, automato):
        novo_id = max(e.id for e in automato.estados) + 1
        estado_erro = Estado(novo_id, "q_erro")  
        foi_adicionado = False
        novas_transicoes = []

        for estado in automato.estados:
            trans_simbolos = [t.simbolo for t in automato.transicoes if t.origem.id == estado.id]
            for simbolo in automato.alfabeto:
                if simbolo not in trans_simbolos:
                    novas_transicoes.append(Transicao(estado, estado_erro, simbolo))
                    foi_adicionado = True

        if foi_adicionado:
            # Adiciona loops no estado de erro
            for simbolo in automato.alfabeto:
                novas_transicoes.append(Transicao(estado_erro, estado_erro, simbolo))
            automato.estados.append(estado_erro)

        automato.transicoes.extend(novas_transicoes)

    def gerarTabelaEstados(self, listaEstados):
        tabela = {}
        for i in range(len(listaEstados)):
            for j in range(i + 1, len(listaEstados)):
                chave = f"{listaEstados[i].id},{listaEstados[j].id}"
                tabela[chave] = EstadoCombinado(listaEstados[i], listaEstados[j])
        return tabela

    def marcarParesNaoEquivalentesIniciais(self, tabela):
        for par in tabela.values():
            if par.estado1.final != par.estado2.final:
                par.equivalente = False

    def marcarParesNaoEquivalentes(self, tabela, automato):
        mudou = True
        while mudou:
            mudou = False
            for par in tabela.values():
                if not par.equivalente:
                    continue
                for simbolo in automato.alfabeto:
                    d1 = self.buscarDestino(par.estado1, simbolo, automato)
                    d2 = self.buscarDestino(par.estado2, simbolo, automato)
                    if d1 is None or d2 is None:
                        continue
                    chave = f"{min(d1.id, d2.id)},{max(d1.id, d2.id)}"
                    outroPar = tabela.get(chave)
                    if outroPar and not outroPar.equivalente:
                        par.equivalente = False
                        mudou = True
                        break

    def buscarDestino(self, estado, simbolo, automato):
        for t in automato.transicoes:
            if t.origem.id == estado.id and t.simbolo == simbolo:
                return t.destino
        return None

    def unificarEstadosEquivalentes(self, tabela, estados):
        mapa = {e.id: e for e in estados}
        for par in tabela.values():
            if par.equivalente:
                e1 = mapa.get(par.estado1.id)
                e2 = mapa.get(par.estado2.id)
                if e1 and e2:
                    e1.nome += "_" + e2.nome
                    e1.final |= e2.final
                    e1.inicial |= e2.inicial
                    mapa.pop(e2.id, None)
        return list(mapa.values())

    def ajustarNomesEstados(self, estados):
        for estado in estados:
            if estado.inicial:
                estado.nome = "q0_inicial"
            elif estado.final:
                if "final" not in estado.nome:
                    estado.nome += "_final"

    def gerarTransicoesUnificadas(self, novosEstados, transicoesOriginais):
        novas = []
        id_para_estado = {}
        for estado in novosEstados:
            partes = estado.nome.replace("q", "").replace("_final", "").replace("_inicial", "").split("_")
            for parte in partes:
                try:
                    id_para_estado[int(parte)] = estado
                except:
                    continue

        for t in transicoesOriginais:
            origem = id_para_estado.get(t.origem.id)
            destino = id_para_estado.get(t.destino.id)
            if origem and destino:
                nova = Transicao(origem, destino, t.simbolo)
                if nova not in novas:
                    novas.append(nova)

        return novas

    def removerEstadosInuteis(self, automato):
        ini = next((e for e in automato.estados if e.inicial), None)
        fins = [e for e in automato.estados if e.final]
        if not ini or not fins:
            return
        acessiveis = []
        self.buscarAcessiveis(ini, acessiveis, automato)
        alcancaveis = []
        for f in fins:
            self.buscarAlcancaveis(f, alcancaveis, automato)
        remover = [e for e in automato.estados if e.id not in acessiveis or e.id not in alcancaveis]
        automato.estados = [e for e in automato.estados if e not in remover]
        automato.transicoes = [
            t for t in automato.transicoes
            if t.origem not in remover and t.destino not in remover
        ]

    def buscarAcessiveis(self, estado, lista, automato):
        if estado.id in lista:
            return
        lista.append(estado.id)
        for t in automato.transicoes:
            if t.origem.id == estado.id:
                self.buscarAcessiveis(t.destino, lista, automato)

    def buscarAlcancaveis(self, estado, lista, automato):
        if estado.id in lista:
            return
        lista.append(estado.id)
        for t in automato.transicoes:
            if t.origem.id == estado.id:
                self.buscarAlcancaveis(t.destino, lista, automato)
