import xml.etree.ElementTree as ET

def exportar_afd(estados, transicoes, caminho):
    estrutura = ET.Element("structure")
    tipo = ET.SubElement(estrutura, "type")
    tipo.text = "fa"
    automato = ET.SubElement(estrutura, "automaton")

    for estado in estados:
        estado_elem = ET.SubElement(automato, "state", id=str(estado.id), name=estado.nome)
        ET.SubElement(estado_elem, "x").text = str(estado.x)
        ET.SubElement(estado_elem, "y").text = str(estado.y)
        if estado.inicial:
            ET.SubElement(estado_elem, "initial")
        if estado.final:
            ET.SubElement(estado_elem, "final")

    for trans in transicoes:
        trans_elem = ET.SubElement(automato, "transition")
        ET.SubElement(trans_elem, "from").text = str(trans.origem.id)
        ET.SubElement(trans_elem, "to").text = str(trans.destino.id)
        ET.SubElement(trans_elem, "read").text = trans.simbolo if trans.simbolo is not None else ""

    tree = ET.ElementTree(estrutura)

    with open(caminho, "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n')
        tree.write(f, encoding="unicode", xml_declaration=False)
