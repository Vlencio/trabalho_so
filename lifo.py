from tabulate import tabulate


def escalonar_lifo(processos):
    pendentes = sorted(processos, key=lambda p: p["chegada"])
    tempo_atual = 0
    resultados = []
    feitos = set()

    while len(feitos) < len(pendentes):
        disponiveis = [p for p in pendentes if p["chegada"] <= tempo_atual and p["nome"] not in feitos]

        if not disponiveis:
            tempo_atual += 1
            continue

        p = max(disponiveis, key=lambda x: x["chegada"])
        feitos.add(p["nome"])

        inicio = tempo_atual
        fim = tempo_atual + p["duracao"]

        resultados.append({
            "Processo": p["nome"],
            "Chegada": p["chegada"],
            "Duracao": p["duracao"],
            "Inicio": inicio,
            "Fim": fim,
            "Espera": inicio - p["chegada"],
            "Retorno": fim - p["chegada"],
        })

        tempo_atual = fim

    return resultados


def imprimir_gantt(resultados):
    print("\nGantt (LIFO):")
    linha = ""
    tempos = ""

    for r in resultados:
        tamanho = r["Duracao"] * 3
        linha += f"| {r['Processo']:^{tamanho - 1}}"
        tempos += f"{r['Inicio']:<{tamanho + 1}}"

    borda = "-" * (len(linha) + 1)
    print(borda)
    print(linha + "|")
    print(borda)
    print(tempos + str(resultados[-1]["Fim"]))


def main():
    print("=" * 50)
    print("  LIFO - Last In First Out")
    print("=" * 50)

    processos = [
        {"nome": "P1", "chegada": 0, "duracao": 6},
        {"nome": "P2", "chegada": 2, "duracao": 4},
        {"nome": "P3", "chegada": 4, "duracao": 2},
        {"nome": "P4", "chegada": 6, "duracao": 5},
    ]

    resultados = escalonar_lifo(processos)

    print("\nTabela:")
    print(tabulate(resultados, headers="keys", tablefmt="grid"))

    imprimir_gantt(resultados)

    media_espera = sum(r["Espera"] for r in resultados) / len(resultados)
    media_retorno = sum(r["Retorno"] for r in resultados) / len(resultados)

    print(f"\nMedia espera: {media_espera:.2f}")
    print(f"Media retorno: {media_retorno:.2f}\n")


if __name__ == "__main__":
    main()
