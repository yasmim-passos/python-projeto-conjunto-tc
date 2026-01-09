import tkinter as tk
from tkinter import messagebox
import os

from grupo2 import program
from grupo1 import grupo1
from grupo4 import grupo4
from grupo3 import grupo3
from grupo5 import main
from grupo6 import grupo6

class MenuGrupos:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Calculadora de Autômatos")
        self.root.geometry("450x350")
        self.root.resizable(False, False)

        self.label = tk.Label(self.root, text="Escolha uma operação:", font=("Arial", 14))
        self.label.pack(pady=10)

        # botões para cada grupo
        self.btn_grupo1 = tk.Button(self.root, text="Intersecção e Reverso", width=40, command=self.executar_grupo1)
        self.btn_grupo1.pack(pady=5)

        self.btn_grupo2 = tk.Button(self.root, text="União e Diferença", width=40, command=self.executar_grupo2)
        self.btn_grupo2.pack(pady=5)

        self.btn_grupo3 = tk.Button(self.root, text="Concatenação e Homomorfismo", width=40, command=self.executar_grupo3)
        self.btn_grupo3.pack(pady=5)

        self.btn_grupo4 = tk.Button(self.root, text="Complemento, estrela ou diferença simétrica", width=40, command=self.executar_grupo4)
        self.btn_grupo4.pack(pady=5)

        self.btn_grupo5 = tk.Button(self.root, text="AFD Minimizado", width=40, command=self.executar_grupo5)
        self.btn_grupo5.pack(pady=5)

        self.btn_grupo6 = tk.Button(self.root, text="AFN para AFD Equivalente", width=40, command=self.executar_grupo6)
        self.btn_grupo6.pack(pady=5)

        self.btn_sair = tk.Button(self.root, text="Sair", width=40, command=self.root.quit)
        self.btn_sair.pack(pady=10)

    # execução de cada grupo
    def executar_grupo1(self):
        self.executar_grupo(lambda: grupo1.main(), "Intersecção e Reverso")

    def executar_grupo2(self):
        self.executar_grupo(program.menuG2, "União e Diferença")

    def executar_grupo3(self):
        self.executar_grupo(grupo3.main, "Concatenação e Homomorfismo")

    def executar_grupo4(self):
        self.executar_grupo(grupo4.main, "Complemento, estrela ou diferença simétrica")

    def executar_grupo5(self):
        self.executar_grupo(main.main, "AFD Minimizado")

    def executar_grupo6(self):
        self.executar_grupo(grupo6.main, "AFN para AFD Equivalente")

    def executar_grupo(self, funcao, nome_grupo):
        try:
            funcao()
            # messagebox.showinfo("Concluído", f"{nome_grupo} finalizado com sucesso.")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao executar {nome_grupo}:\n{e}")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    menu = MenuGrupos()
    menu.run()
