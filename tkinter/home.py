import tkinter as tk

janela = tk.Tk()
janela.geometry("400x200")
janela.title("ESTACIO 2026.1")

label = tk.Label(janela,text="Olá Mundo!")
label.pack()

def clicar():
    label.config(text="Conseguimos, Graças a Deus.") 

botao = tk.Button(janela, text="Clicar", command=clicar)
botao.pack()









janela.mainloop()

