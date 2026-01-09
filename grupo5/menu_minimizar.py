import tkinter as tk
from tkinter import filedialog, messagebox
from minimizacao import Minimizador
from arquivo import Arquivo

class MenuMinimizador:
    def __init__(self):
        self.root = tk.Toplevel()
        self.root.title("Grupo 5 - Menu de Minimização de Autômato")
        self.root.geometry("350x150")
        self.root.resizable(False, False)

        self.label = tk.Label(self.root, text="Escolha uma opção:", font=("Arial", 14))
        self.label.pack(pady=10)

        self.btn_minimizar = tk.Button(self.root, text="Minimizar Autômato", width=25, command=self.minimizar_automato)
        self.btn_minimizar.pack(pady=5)

        self.btn_sair = tk.Button(self.root, text="Sair", width=25, command=self.root.destroy)
        self.btn_sair.pack(pady=5)

    def escolher_arquivo_entrada(self):
        return filedialog.askopenfilename(
            title="Selecione o arquivo .jff de entrada",
            filetypes=[("Arquivos JFLAP", "*.jff")]
        )

    def escolher_arquivo_saida(self):
        return filedialog.asksaveasfilename(
            title="Salvar arquivo minimizado como",
            defaultextension=".jff",
            filetypes=[("Arquivos JFLAP", "*.jff")]
        )

    def minimizar_automato(self):
        messagebox.showinfo("Modo de uso", "Selecione um arquivo .jff")
        caminhoEntrada = self.escolher_arquivo_entrada()
        if not caminhoEntrada:
            messagebox.showinfo("Aviso", "Nenhum arquivo de entrada selecionado.")
            return

        caminhoSaida = self.escolher_arquivo_saida()
        if not caminhoSaida:
            messagebox.showinfo("Aviso", "Nenhum local de saída selecionado.")
            return

        io = Arquivo()
        minimizador = Minimizador()

        try:
            automatoOriginal = io.lerAutomatoJflap(caminhoEntrada)
            automatoMin = minimizador.minimizar(automatoOriginal)
            io.salvarAutomatoJflap(automatoMin, caminhoSaida)
            messagebox.showinfo("Sucesso", f"Minimização concluída.\nArquivo salvo como:\n{caminhoSaida}")
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro:\n{e}")

    def run(self):
        self.root.mainloop()
