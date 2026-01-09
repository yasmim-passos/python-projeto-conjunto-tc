import xml.etree.ElementTree as ET
from automato import Automato
from estado import Estado
from transicao import Transicao

class Arquivo:
    def lerAutomatoJflap(self, caminhoArquivo):
        arvoreXml = ET.parse(caminhoArquivo)
        raiz = arvoreXml.getroot()
        estrutura = raiz.find("automaton")
        automato = Automato("automatoImportado")

        mapaIdParaEstado = {}

        for estadoXml in estrutura.findall("state"):
            idEstado = int(estadoXml.attrib["id"])
            nomeEstado = estadoXml.attrib["name"]
            inicial = estadoXml.find("initial") is not None
            final = estadoXml.find("final") is not None

            estado = Estado(idEstado, nomeEstado, inicial, final)
            automato.adicionarEstado(estado)
            mapaIdParaEstado[idEstado] = estado

        for transicaoXml in estrutura.findall("transition"):
            idOrigem = int(transicaoXml.find("from").text)
            idDestino = int(transicaoXml.find("to").text)
            simbolo = transicaoXml.find("read").text or ""

            origem = mapaIdParaEstado[idOrigem]
            destino = mapaIdParaEstado[idDestino]
            transicao = Transicao(origem, destino, simbolo)
            automato.adicionarTransicao(transicao)

        return automato

    def salvarAutomatoJflap(self, automato, caminhoSaida):
        estrutura = ET.Element("structure")
        tipo = ET.SubElement(estrutura, "type")
        tipo.text = "fa"
        automatoXml = ET.SubElement(estrutura, "automaton")

        for estado in automato.estados:
            estadoXml = ET.SubElement(automatoXml, "state", id=str(estado.id), name=estado.nome)
            if estado.inicial:
                ET.SubElement(estadoXml, "initial")
            if estado.final:
                ET.SubElement(estadoXml, "final")

        for transicao in automato.transicoes:
            transicaoXml = ET.SubElement(automatoXml, "transition")
            ET.SubElement(transicaoXml, "from").text = str(transicao.origem.id)
            ET.SubElement(transicaoXml, "to").text = str(transicao.destino.id)
            ET.SubElement(transicaoXml, "read").text = transicao.simbolo

        arvore = ET.ElementTree(estrutura)
        arvore.write(caminhoSaida, encoding="utf-8", xml_declaration=True)
