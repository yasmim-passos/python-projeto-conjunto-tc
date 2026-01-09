import sys
import os
import tkinter as tk
from tkinter import filedialog, messagebox
sys.path.append(os.path.dirname(__file__))
from leitor_xml import LeitorXML
from conversor import ConversorAFNtoAFD
from exportador import exportar_afd

class MenuConversor:
    def __init__(self):
        self.root = tk.Toplevel()
        self.root.title("Grupo 6 - Conversor AFN para AFD")
        self.root.geometry("350x150")
        self.root.resizable(False, False)

        self.label = tk.Label(self.root, text="Escolha uma opção:", font=("Arial", 14))
        self.label.pack(pady=10)

        self.btn_converter = tk.Button(
            self.root, text="Converter AFN para AFD", width=25, command=self.converter_automato
        )
        self.btn_converter.pack(pady=5)

        self.btn_sair = tk.Button(self.root, text="Sair", width=25, command=self.root.destroy)
        self.btn_sair.pack(pady=5)

    def escolher_arquivo_entrada(self):
        return filedialog.askopenfilename(
            title="Selecione o arquivo .jff de entrada",
            filetypes=[("Arquivos JFLAP", "*.jff")]
        )

    def escolher_arquivo_saida(self):
        return filedialog.asksaveasfilename(
            title="Salvar arquivo AFD como",
            defaultextension=".jff",
            filetypes=[("Arquivos JFLAP", "*.jff")]
        )

    def converter_automato(self):
        messagebox.showinfo("Modo de uso", "Selecione um arquivo .jff")
        caminho_entrada = self.escolher_arquivo_entrada()
        if not caminho_entrada:
            messagebox.showinfo("Aviso", "Nenhum arquivo de entrada selecionado.")
            return

        caminho_saida = self.escolher_arquivo_saida()
        if not caminho_saida:
            messagebox.showinfo("Aviso", "Nenhum local de saída selecionado.")
            return

        leitor = LeitorXML()
        try:
            leitor.ler_arquivo(caminho_entrada)
            conversor = ConversorAFNtoAFD(leitor.estados, leitor.transicoes)
            conversor.determinizar()
            exportar_afd(conversor.estados_afd, conversor.transicoes_afd, caminho_saida)
            messagebox.showinfo("Sucesso", f"Conversão concluída.\nArquivo salvo em:\n{caminho_saida}")
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro:\n{e}")

    def run(self):
        self.root.mainloop()

def main():
    menu = MenuConversor()

if __name__ == "__main__":
    app = MenuConversor()
    app.run()
