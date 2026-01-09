import tkinter as tk
from tkinter import filedialog, messagebox

import sys
import os
sys.path.append(os.path.dirname(__file__))
from uniao_afn import uniaoAFN
from uniao_afd import uniaoAFD
from salvar_automato import salvarEmjff
from ler_automato import carregar_automato
from utils import completarAfds
from diferenca import diferenca
from verificar_automato import *

def importar_arquivo():
    arquivo = filedialog.askopenfilename(
        title="Selecione um arquivo",
        filetypes=[("Arquivos JFLAP", "*.jff")],
        initialdir="arquivos"
    )

    if not arquivo:
        messagebox.showinfo("Aviso", "Você deve selecionar um arquivo.")
        return None

    return arquivo

def realizarUniao_GUI():
    messagebox.showinfo("Modo de uso", "Selecione dois arquivos .jff")
    arquivos = filedialog.askopenfilenames(
        title="Selecione dois arquivos para união",
        filetypes=[("Arquivos JFLAP", "*.jff")],
        initialdir="arquivos"
    )

    if not arquivos or len(arquivos) < 2:
        messagebox.showinfo("Aviso", "Você deve selecionar dois arquivos.")
        return

    arq1, arq2 = arquivos[0], arquivos[1]

    try:
        usarAfn = False

        a1 = carregar_automato(arq1)
        retorno1 = verificar_automato(a1)
        if retorno1 == AUTOMATO_AFN:
            usarAfn = True
        elif retorno1 == ERRO_SEM_ESTADO_INICIAL:
            raise Exception(f"{arq1} não possui estado inicial.")

        a2 = carregar_automato(arq2)
        retorno2 = verificar_automato(a2)
        if retorno2 == AUTOMATO_AFN:
            usarAfn = True
        elif retorno2 == ERRO_SEM_ESTADO_INICIAL:
            raise Exception(f"{arq2} não possui estado inicial.")

        os.makedirs("saida", exist_ok=True)

        if usarAfn:
            m = uniaoAFN(a1, a2)
            salvarEmjff(m, "saida/uniao_afn.jff")
            messagebox.showinfo("Sucesso", "União (AFN) salva em 'saida/uniao_afn.jff'")
        else:
            completarAfds(a1, a2)
            m = uniaoAFD(a1, a2)
            salvarEmjff(m, "saida/uniao_afd.jff")
            messagebox.showinfo("Sucesso", "União (AFD) salva em 'saida/uniao_afd.jff'")

    except Exception as e:
        messagebox.showerror("Erro", str(e))

def realizarDiferenca_GUI():
    messagebox.showinfo("Modo de uso", "Selecione um AFN")
    arquivo = importar_arquivo()

    if not arquivo:
        messagebox.showinfo("Aviso", "Você deve selecionar um arquivo.")
        return
    arq1 = arquivo

    messagebox.showinfo("Modo de uso", "Selecione um AFD")
    arquivo = importar_arquivo()

    if not arquivo:
        messagebox.showinfo("Aviso", "Você deve selecionar um arquivo.")
        return
    arq2 = arquivo

    try:
        a1 = carregar_automato(arq1)
        r1 = verificar_automato(a1)
        if r1 == ERRO_SEM_ESTADO_INICIAL:
            raise Exception(f"{arq1} não possui estado inicial.")

        a2 = carregar_automato(arq2)
        r2 = verificar_automato(a2)
        if r2 != AUTOMATO_AFD:
            raise Exception(f"{arq2} não é um AFD válido ou não possui estado inicial.")

        n = diferenca(a1, a2)
        os.makedirs("saida", exist_ok=True)
        salvarEmjff(n, "saida/diferenca.jff")

        messagebox.showinfo("Sucesso", "Diferença salva em 'saida/diferenca.jff'")

    except Exception as e:
        messagebox.showerror("Erro", str(e))

def menuG2():
    janela = tk.Toplevel()
    janela.title("Grupo 2 - União e Diferença")
    janela.geometry("300x200")
    janela.resizable(False, False)

    tk.Label(janela, text="Escolha uma operação:", font=("Arial", 12)).pack(pady=15)

    tk.Button(janela, text="União", width=25, command=realizarUniao_GUI).pack(pady=5)
    tk.Button(janela, text="Diferença", width=25, command=realizarDiferenca_GUI).pack(pady=5)
    tk.Button(janela, text="Fechar", width=25, command=janela.destroy).pack(pady=15)
