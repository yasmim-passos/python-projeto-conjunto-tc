import tkinter as tk
from tkinter import filedialog, messagebox
import os
import sys
sys.path.append(os.path.dirname(__file__))
from automatos import carregar_afd_jff, salvar_afd_jff, reverso, intersecao

def selecionar_arquivo_jff(multiplo=False):
    if multiplo:
        return filedialog.askopenfilenames(
            title="Selecione os arquivos .jff",
            filetypes=[("Arquivos JFLAP", "*.jff")],
            initialdir="arquivos"
        )
    else:
        return filedialog.askopenfilename(
            title="Selecione o arquivo .jff",
            filetypes=[("Arquivos JFLAP", "*.jff")],
            initialdir="arquivos"
        )

def executar_intersecao_gui():
    messagebox.showinfo("Modo de uso", "Selecione dois arquivos .jff")
    arquivos = selecionar_arquivo_jff(multiplo=True)
    if not arquivos or len(arquivos) < 2:
        messagebox.showinfo("Aviso", "Selecione dois arquivos .jff para a interseção.")
        return

    try:
        afd1 = carregar_afd_jff(arquivos[0])
        afd2 = carregar_afd_jff(arquivos[1])
        resultado = intersecao(afd1, afd2)

        os.makedirs("saida", exist_ok=True)
        caminho_saida = "saida/intersecao.jff"
        salvar_afd_jff(resultado, caminho_saida)

        messagebox.showinfo("Sucesso", f"Interseção salva em:\n{caminho_saida}")
    except Exception as e:
        messagebox.showerror("Erro", f"Erro na interseção:\n{str(e)}")

def executar_reverso_gui():
    messagebox.showinfo("Modo de uso", "Selecione um arquivo .jff")
    arquivo = selecionar_arquivo_jff()
    if not arquivo:
        messagebox.showinfo("Aviso", "Nenhum arquivo selecionado.")
        return

    try:
        os.makedirs("saida", exist_ok=True)
        nome_base = os.path.basename(arquivo)
        nome_sem_ext = os.path.splitext(nome_base)[0]
        caminho_saida = f"saida/{nome_sem_ext}_reverso.jff"

        reverso(arquivo, caminho_saida)
        messagebox.showinfo("Sucesso", f"Reverso salvo em:\n{caminho_saida}")
    except Exception as e:
        messagebox.showerror("Erro", f"Erro no reverso:\n{str(e)}")

def main():
    janela = tk.Toplevel()
    janela.title("Grupo 1 - Operações com AFD")
    janela.geometry("300x200")
    janela.resizable(False, False)

    tk.Label(janela, text="Escolha uma operação:", font=("Arial", 12)).pack(pady=15)

    tk.Button(janela, text="Interseção", width=25, command=executar_intersecao_gui).pack(pady=5)
    tk.Button(janela, text="Reverso", width=25, command=executar_reverso_gui).pack(pady=5)

    tk.Button(janela, text="Fechar", width=25, command=janela.destroy).pack(pady=15)

if __name__ == "__main__":
    import tkinter as tk
    root = tk.Tk()
    root.withdraw()
    main()
    root.mainloop()
