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
        if os.path.isdir(os.path.join(caminho, pasta)) and pasta not in (".vscode", ".git"):
            i+=1
            opcoes.append(pasta)
            #print(f"{i}) {pasta}")

main()

janela = tk.Tk()
janela.title("Biblioteca")
janela.geometry("600x500")

titulo = tk.Label(janela, text="Biblioteca de projetos", font=("Arial", 16))
titulo.pack(pady=5)



i = 0
colunas = 5
for projeto in opcoes:

    icone = os.path.join(caminho, projeto, "icon.png")

    if os.path.exists(icone):
        img = tk.PhotoImage(file=icone)
    else:
        img = tk.PhotoImage(file=os.path.join(caminho, "i_am_error.png")).zoom(3)

    print(projeto)

    botao = tk.Button(janela, image=img,
              command=lambda p=projeto: abrirprojeto(p))
    botao.image = img

    botao.place(x=30+(i%colunas)*110, y=80 + (i // colunas)*110, width=100, height=100)
    
    botao_nome = tk.Label(janela, text=projeto,wraplength=90)
    botao_nome.place(x=40+(i%colunas)*110, y=190 + (i // colunas)*110)
    i += 1
 
janela.mainloop()