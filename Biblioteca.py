import subprocess
import os
import tkinter as tk

caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)))
arquivos = os.listdir(caminho)

def abrirprojeto(escolha):
     if 'main.py' in os.listdir(os.path.join(caminho, escolha)):
            subprocess.run(["python", os.path.join(caminho, escolha, "main.py")])

def main():
    global opcoes, escolha

    opcoes = []
    i = 0
    for pasta in arquivos:
        if pasta not in (".vscode", "Biblioteca.py"):
            i+=1
            opcoes.append(pasta)
            print(f"{i}) {pasta}")

main()

janela = tk.Tk()
janela.title("Biblioteca")
janela.geometry("600x500")

titulo = tk.Label(janela, text="Biblioteca de projetos", font=("Arial", 16))
titulo.pack(pady=10)



for projeto in opcoes:
    print(projeto)
    botao = tk.Button(janela, text=projeto, command=lambda p=projeto: abrirprojeto(p))
    botao.pack(pady=10)


janela.mainloop()