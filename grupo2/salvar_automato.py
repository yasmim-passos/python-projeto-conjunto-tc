def transition(xml,origem, destinos, simbolo):
    destinos = str(destinos) 
    simbolo = str(simbolo)
    origem = str(origem)
    xml += f'\t\t<transition>\n'
    xml += f'\t\t\t<from>{"".join(origem)}</from>\n'
    xml += f'\t\t\t<to>{"".join(destinos)}</to>\n'
    if simbolo == "":
        xml+= f'\t\t\t<read/>\n'
    else: 
        xml += f'\t\t\t<read>{"".join(simbolo)}</read>\n'
    xml += '\t\t</transition>\n'
    return xml

def salvarEmjff(afd_dict, nome_arquivo):
    estados = list(afd_dict);
    xml ='<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n'
    xml += "<structure>\n"
    xml += "\t<type>fa</type>\n"
    xml += "\t<automaton>"
    xml += f"\t\t<!--The list of states.-->"
    for estado in estados:
        info = afd_dict[estado]
        xml += f'\t\t<state id="{estado}" name = "q{estado}">\n'
        xml += f'\t\t\t<x>{100 + estado * 100}</x>\n'
        xml += '\t\t\t<y>100</y>\n'
        if info['i']:
            xml += '\t\t\t<initial/>\n'
        if info['f']:
            xml += '\t\t\t<final/>\n'
        xml += '\t\t</state>\n'
        xml += '\t\t<!--The list of transitions.-->\n'
    for origem in estados: 
        transicoes = afd_dict[origem]['d']
        for simbolo, destino in transicoes.items():
            destinos = destino if isinstance(destino,list) else[destino]
            for destino in destinos:
                xml = transition(xml,origem, destino, simbolo)
    xml += "\t</automaton>"
    xml += "</structure>"
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        f.write(xml)
        print("Salvo com suscesso!")