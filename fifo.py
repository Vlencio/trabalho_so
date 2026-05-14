from tabulate import tabulate


def escalonar_fifo(processos):
    fila = sorted(processos, key=lambda p: p["chegada"])
    t = 0
    res = []

    for p in fila:
        if t < p["chegada"]:
            t = p["chegada"]

        inicio = t
        fim = t + p["duracao"]
        espera = inicio - p["chegada"]
        retorno = fim - p["chegada"]

        res.append({
            "Processo": p["nome"],
            "Chegada": p["chegada"],
            "Duracao": p["duracao"],
            "Inicio": inicio,
            "Fim": fim,
            "Espera": espera,
            "Retorno": retorno,
        })

        t = fim

    return res


def gantt_fifo(res):
    print("\nGantt (FIFO):")
    cima = ""
    meio = ""
    tempos = ""

    for r in res:
        sz = r["Duracao"] * 3
        meio += f"| {r['Processo']:^{sz - 1}}"
        cima += "-" * (sz + 1)
        tempos += f"{r['Inicio']:<{sz + 1}}"

    print(cima + "-")
    print(meio + "|")
    print(cima + "-")
    print(tempos + str(res[-1]["Fim"]))


def main():
    print("=" * 50)
    print("  FIFO - First In First Out")
    print("=" * 50)

    processos = [
        {"nome": "P1", "chegada": 0, "duracao": 6},
        {"nome": "P2", "chegada": 2, "duracao": 4},
        {"nome": "P3", "chegada": 4, "duracao": 2},
        {"nome": "P4", "chegada": 6, "duracao": 5},
    ]

    res = escalonar_fifo(processos)

    print("\nTabela:")
    print(tabulate(res, headers="keys", tablefmt="grid"))

    gantt_fifo(res)

    me = sum(r["Espera"] for r in res) / len(res)
    mr = sum(r["Retorno"] for r in res) / len(res)
    print(f"\nMedia espera: {me:.2f}")
    print(f"Media retorno: {mr:.2f}\n")


if __name__ == "__main__":
    main()
