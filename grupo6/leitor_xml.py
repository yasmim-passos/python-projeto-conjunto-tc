import xml.etree.ElementTree as ET
from tkinter import filedialog, Tk
from estado import Estado
from transicao import Transicao

class LeitorXML:
    def __init__(self):
        self.estados = []
        self.transicoes = []

    def escolher_arquivo(self):
        root = Tk()
        root.withdraw()
        caminho = filedialog.askopenfilename(title="Selecione um arquivo .jff", filetypes=[("JFLAP files", "*.jff")])
        return caminho

    def ler_arquivo(self, caminho):
        tree = ET.parse(caminho)
        root = tree.getroot()
        automato = root.find("automaton")

        for estado_elem in automato.findall("state"):
            nome = estado_elem.attrib["name"]
            id_ = int(estado_elem.attrib["id"])
            x = int(float(estado_elem.findtext("x", default="0")))
            y = int(float(estado_elem.findtext("y", default="0")))
            inicial = estado_elem.find("initial") is not None
            final = estado_elem.find("final") is not None

            estado = Estado(nome, id_, x, y, inicial, final)
            self.estados.append(estado)

        for trans_elem in automato.findall("transition"):
            de_id = int(trans_elem.find("from").text)
            para_id = int(trans_elem.find("to").text)
            simbolo = trans_elem.find("read").text
            if simbolo is None:
                simbolo = ""

            origem = self.encontrar_estado_por_id(de_id)
            destino = self.encontrar_estado_por_id(para_id)
            if origem and destino:
                trans = Transicao(origem, destino, simbolo)
                self.transicoes.append(trans)
                origem.adicionar_transicao(trans)

    def encontrar_estado_por_id(self, id_):
        for estado in self.estados:
            if estado.id == id_:
                return estado
        return None
