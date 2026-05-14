# Trabalho de SO - Grupo 3
# Pedro Valencio, Joao Pedro, Pedro Guidini, Andressa, Gabriel, Mateus Alves

from fifo import main as fifo_main
from lifo import main as lifo_main
from rr import main as rr_main


MENU = """
+----------------------------------------------+
|     ESCALONAMENTO DE PROCESSOS - SO          |
|     Grupo 3 - ESAMC                          |
+----------------------------------------------+
|  1. FIFO  (First-In, First-Out)              |
|  2. LIFO  (Last-In, First-Out)               |
|  3. Round Robin                              |
|  4. Rodar os tres                            |
|  5. Sair                                     |
+----------------------------------------------+
Escolha: """


def main():
    while True:
        opcao = input(MENU).strip()

        if opcao == "1":
            fifo_main()
        elif opcao == "2":
            lifo_main()
        elif opcao == "3":
            rr_main()
        elif opcao == "4":
            fifo_main()
            lifo_main()
            rr_main()
        elif opcao == "5":
            break
        else:
            print("opcao invalida\n")


if __name__ == "__main__":
    main()
