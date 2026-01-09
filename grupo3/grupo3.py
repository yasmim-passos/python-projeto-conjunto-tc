import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
import os
import sys
import xml.etree.ElementTree as ET

sys.path.append(os.path.dirname(__file__))

# --- Suas funções originais (importar_afd_jff, exportar_afd_jff, etc) aqui ---

def importar_afd_jff(caminho_arquivo):
    tree = ET.parse(caminho_arquivo)
    root = tree.getroot()
    afd = {
        "estados": set(),
        "alfabeto": set(),
        "transicoes": [],
        "inicial": None,
        "finais": set()
    }
    state_id_to_name = {}
    for state in root.find('automaton').findall('state'):
        id_ = state.attrib['id']
        name = state.attrib['name']
        afd["estados"].add(name)
        if state.find('initial') is not None:
            afd["inicial"] = name
        if state.find('final') is not None:
            afd["finais"].add(name)
        state_id_to_name[id_] = name
    for trans in root.find('automaton').findall('transition'):
        origem = state_id_to_name[trans.find('from').text]
        destino = state_id_to_name[trans.find('to').text]
        simbolo = trans.find('read').text
        if simbolo is None:
            simbolo = ''
        afd["transicoes"].append((origem, simbolo, destino))
        afd["alfabeto"].add(simbolo)
    afd["alfabeto"].discard('')
    return afd

def exportar_afd_jff(afd, caminho_arquivo):
    root = ET.Element('structure')
    type_ = ET.SubElement(root, 'type')
    type_.text = 'fa'
    automaton = ET.SubElement(root, 'automaton')
    estado_id = {e: str(i) for i, e in enumerate(afd["estados"])}
    for e in afd["estados"]:
        state_el = ET.SubElement(automaton, 'state', id=estado_id[e], name=e)
        if e == afd["inicial"]:
            ET.SubElement(state_el, 'initial')
        if e in afd["finais"]:
            ET.SubElement(state_el, 'final')
    for origem, simbolo, destino in afd["transicoes"]:
        trans_el = ET.SubElement(automaton, 'transition')
        ET.SubElement(trans_el, 'from').text = estado_id[origem]
        ET.SubElement(trans_el, 'to').text = estado_id[destino]
        ET.SubElement(trans_el, 'read').text = simbolo if simbolo != '' else None
    tree = ET.ElementTree(root)
    tree.write(caminho_arquivo, encoding='utf-8', xml_declaration=True)

def renomear_estados(afd, prefixo):
    mapeamento = {e: f"{prefixo}_{e}" for e in afd["estados"]}
    novos_estados = set(mapeamento.values())
    novas_transicoes = []
    for origem, simbolo, destino in afd["transicoes"]:
        novas_transicoes.append((mapeamento[origem], simbolo, mapeamento[destino]))
    novo_inicial = mapeamento[afd["inicial"]]
    novos_finais = {mapeamento[e] for e in afd["finais"]}
    return {
        "estados": novos_estados,
        "alfabeto": set(afd["alfabeto"]),
        "transicoes": novas_transicoes,
        "inicial": novo_inicial,
        "finais": novos_finais
    }

def concatenar_afd(afd1, afd2):
    afd1r = renomear_estados(afd1, "A1")
    afd2r = renomear_estados(afd2, "A2")
    estados = afd1r["estados"] | afd2r["estados"]
    alfabeto = afd1r["alfabeto"] | afd2r["alfabeto"]
    transicoes = afd1r["transicoes"] + afd2r["transicoes"]
    for f in afd1r["finais"]:
        transicoes.append((f, '', afd2r["inicial"]))
    inicial = afd1r["inicial"]
    finais = afd2r["finais"]
    return {
        "estados": estados,
        "alfabeto": alfabeto,
        "transicoes": transicoes,
        "inicial": inicial,
        "finais": finais
    }

def aplicar_homomorfismo(afd, homomorfismo):
    estados = set(afd["estados"])
    finais = set(afd["finais"])
    inicial = afd["inicial"]
    transicoes = []
    novo_alfabeto = set()
    for origem, simbolo, destino in afd["transicoes"]:
        if simbolo not in homomorfismo:
            transicoes.append((origem, simbolo, destino))
            novo_alfabeto.add(simbolo)
        else:
            palavra = homomorfismo[simbolo]
            if palavra == '':
                transicoes.append((origem, '', destino))
            elif len(palavra) == 1:
                transicoes.append((origem, palavra, destino))
                novo_alfabeto.add(palavra)
            else:
                transicoes.append((origem, palavra[0], destino))
                novo_alfabeto.add(palavra[0])
    return {
        "estados": estados,
        "alfabeto": novo_alfabeto,
        "transicoes": transicoes,
        "inicial": inicial,
        "finais": finais
    }

def selecionar_arquivo_jff(multiplo=False):
    if multiplo:
        arquivos = filedialog.askopenfilenames(
            title="Selecione os arquivos .jff",
            filetypes=[("Arquivos JFLAP", "*.jff")],
            initialdir="arquivos"
        )
        return list(arquivos)
    else:
        arquivo = filedialog.askopenfilename(
            title="Selecione o arquivo .jff",
            filetypes=[("Arquivos JFLAP", "*.jff")],
            initialdir="arquivos"
        )
        return arquivo

def executar_concatenacao_gui():
    messagebox.showinfo("Modo de uso", "Selecione dois arquivos .jff")
    arquivos = selecionar_arquivo_jff(multiplo=True)
    if not arquivos or len(arquivos) < 2:
        messagebox.showinfo("Aviso", "Selecione dois arquivos .jff para concatenação.")
        return

    try:
        afd1 = importar_afd_jff(arquivos[0])
        afd2 = importar_afd_jff(arquivos[1])
        novo = concatenar_afd(afd1, afd2)

        os.makedirs("saida", exist_ok=True)
        caminho_saida = filedialog.asksaveasfilename(
            defaultextension=".jff",
            filetypes=[("Arquivos JFLAP", "*.jff")],
            initialdir="saida",
            title="Salvar arquivo de saída"
        )
        if not caminho_saida:
            return
        exportar_afd_jff(novo, caminho_saida)
        messagebox.showinfo("Sucesso", f"Arquivo salvo em:\n{caminho_saida}")
    except Exception as e:
        messagebox.showerror("Erro", str(e))

def executar_homomorfismo_gui():
    messagebox.showinfo("Modo de uso", "Selecione um arquivo .jff")
    arquivo = selecionar_arquivo_jff()
    if not arquivo:
        messagebox.showinfo("Aviso", "Nenhum arquivo selecionado.")
        return

    try:
        afd = importar_afd_jff(arquivo)
        alfabeto = afd["alfabeto"]
        if not alfabeto:
            messagebox.showwarning("Aviso", "Alfabeto vazio no autômato.")
            return

        hom = {}
        for simbolo in alfabeto:
            val = simpledialog.askstring("Homomorfismo", f"Digite o valor para '{simbolo}':")
            if val is None:
                messagebox.showinfo("Aviso", "Operação cancelada pelo usuário.")
                return
            hom[simbolo] = val

        novo = aplicar_homomorfismo(afd, hom)

        os.makedirs("saida", exist_ok=True)
        caminho_saida = filedialog.asksaveasfilename(
            defaultextension=".jff",
            filetypes=[("Arquivos JFLAP", "*.jff")],
            initialdir="saida",
            title="Salvar arquivo de saída"
        )
        if not caminho_saida:
            return
        exportar_afd_jff(novo, caminho_saida)
        messagebox.showinfo("Sucesso", f"Arquivo salvo em:\n{caminho_saida}")

    except Exception as e:
        messagebox.showerror("Erro", str(e))

def main():
    janela = tk.Toplevel()
    janela.title("Grupo 3 - Operações com Autômatos")
    janela.geometry("320x220")
    janela.resizable(False, False)

    tk.Label(janela, text="Escolha uma operação:", font=("Arial", 12)).pack(pady=15)

    tk.Button(janela, text="Concatenação", width=25, command=executar_concatenacao_gui).pack(pady=5)
    tk.Button(janela, text="Homomorfismo", width=25, command=executar_homomorfismo_gui).pack(pady=5)
    tk.Button(janela, text="Fechar", width=25, command=janela.destroy).pack(pady=15)

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    main()
    root.mainloop()
