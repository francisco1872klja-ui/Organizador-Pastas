from tkinter.filedialog import askdirectory
from organizador_pastas import organizar_pasta
import tkinter as tk
from rich import print
from rich.panel import Panel

def menu_organizador():

    conteudo = "[1]Selecionar pasta/Organizar\n[2]Sair"
    menu = Panel(conteudo,title="Organizador",border_style="black",style="red",expand=False)
    print(menu)

def main():
    janela = tk.Tk()

    janela.withdraw()

    while True:
        menu_organizador()
        try:
            escolha = int(input("Qual sua escolha?: "))
            if escolha == 1:
                caminho = askdirectory(
                    title="Selecione uma pasta!"
                    )
                organizar_pasta(caminho)
                janela.destroy()

            elif escolha == 2:
                break
        except ValueError:
            print("[bold red] coloque um valor valido!")
            input("Enter para continuar...")

        except KeyboardInterrupt:
            break
    print("[purple]Fechando...")

if __name__ == "__main__":
    main()
