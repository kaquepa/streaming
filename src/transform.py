import csv
from collections import defaultdict


def calcular_faturacao_por_cidade(caminho_entrada: str) -> dict[str, float]:
    totais: dict[str, float] = defaultdict(float)

    with open(caminho_entrada, "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            qtd = int(row["quantidade"])
            preco = float(row["preco_unitario"])
            if qtd <= 0 or preco < 0:
                raise ValueError(f"Registo inválido detetado: {row}")
            totais[row["cidade"]] += qtd * preco

    return dict(sorted(totais.items(), key=lambda x: x[1], reverse=True))


def gerar_relatorio(
    caminho_entrada: str = "data/vendas_brutas.csv",
    caminho_saida: str = "data/relatorio_final.csv",
) -> None:
    totais = calcular_faturacao_por_cidade(caminho_entrada)
    total_geral = sum(totais.values())

    print(f"💰 Faturação Total: {total_geral:.2f} €\n")
    with open(caminho_saida, "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(["cidade", "faturacao_eur"])
        for cidade, valor in totais.items():
            writer.writerow([cidade, round(valor, 2)])
            print(f"📍 {cidade}: {valor:.2f} €")


if __name__ == "__main__":
    gerar_relatorio()




