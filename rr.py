from collections import deque
from tabulate import tabulate


def escalonar_rr(processos, quantum=2):
    pendentes = sorted(processos, key=lambda p: p["chegada"])
    restante = {p["nome"]: p["duracao"] for p in pendentes}
    primeiro_inicio = {}

    fila = deque()
    gantt = []
    t = 0
    i = 0

    while i < len(pendentes) and pendentes[i]["chegada"] <= t:
        fila.append(pendentes[i])
        i += 1

    while fila or i < len(pendentes):
        if not fila:
            t = pendentes[i]["chegada"]
            while i < len(pendentes) and pendentes[i]["chegada"] <= t:
                fila.append(pendentes[i])
                i += 1

        p = fila.popleft()

        if p["nome"] not in primeiro_inicio:
            primeiro_inicio[p["nome"]] = t

        exec_time = min(quantum, restante[p["nome"]])
        gantt.append((p["nome"], t, t + exec_time))
        t += exec_time
        restante[p["nome"]] -= exec_time

        while i < len(pendentes) and pendentes[i]["chegada"] <= t:
            fila.append(pendentes[i])
            i += 1

        if restante[p["nome"]] > 0:
            fila.append(p)

    resultados = []
    for p in pendentes:
        fim = next(f for n, _, f in reversed(gantt) if n == p["nome"])
        resultados.append({
            "Processo": p["nome"],
            "Chegada": p["chegada"],
            "Duracao": p["duracao"],
            "1o Inicio": primeiro_inicio[p["nome"]],
            "Fim": fim,
            "Espera": fim - p["chegada"] - p["duracao"],
            "Retorno": fim - p["chegada"],
        })

    return resultados, gantt


def imprimir_gantt(gantt):
    print("\nGantt (Round Robin):")
    linha = ""
    tempos = "0"

    for nome, inicio, fim in gantt:
        sz = (fim - inicio) * 3
        linha += f"| {nome:^{sz - 1}}"
        tempos += f"{fim:<{sz + 1}}"

    borda = "-" * (len(linha) + 1)
    print(borda)
    print(linha + "|")
    print(borda)
    print(tempos)


def main():
    print("=" * 50)
    print("  Round Robin")
    print("=" * 50)

    processos = [
        {"nome": "P1", "chegada": 0, "duracao": 6},
        {"nome": "P2", "chegada": 2, "duracao": 4},
        {"nome": "P3", "chegada": 4, "duracao": 2},
        {"nome": "P4", "chegada": 6, "duracao": 5},
    ]

    quantum = 2
    print(f"\nQuantum: {quantum}")

    resultados, g = escalonar_rr(processos, quantum)

    print("\nTabela:")
    print(tabulate(resultados, headers="keys", tablefmt="grid"))

    imprimir_gantt(g)

    media_espera = sum(r["Espera"] for r in resultados) / len(resultados)
    media_retorno = sum(r["Retorno"] for r in resultados) / len(resultados)

    print(f"\nMedia espera: {media_espera:.2f}")
    print(f"Media retorno: {media_retorno:.2f}\n")


if __name__ == "__main__":
    main()
