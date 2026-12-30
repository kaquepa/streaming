import csv
import os
import random
from datetime import datetime, timedelta


def gerar_vendas(caminho_saida: str = "data/vendas_brutas.csv", total_registos: int = 50) -> None:
    os.makedirs(os.path.dirname(caminho_saida), exist_ok=True)

    produtos = [
        ("Portátil Pro 15", 1250.00),
        ("Monitor 27 4K", 349.90),
        ("Teclado Mecânico", 89.50),
        ("Rato Sem Fios", 45.00),
        ("Headset Noise Cancelling", 199.00),
    ]
    cidades = ["Porto", "Lisboa", "Aveiro", "Braga", "Coimbra", "Faro"]

    with open(caminho_saida, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id_venda", "data_venda", "cidade", "produto", "quantidade", "preco_unitario"])

        base_date = datetime.now()
        for i in range(1, total_registos + 1):
            prod, preco = random.choice(produtos)
            cidade = random.choice(cidades)
            qtd = random.randint(1, 5)
            data_venda = (base_date - timedelta(days=random.randint(0, 7))).strftime("%Y-%m-%d %H:%M:%S")
            writer.writerow([f"VND-{1000 + i}", data_venda, cidade, prod, qtd, preco])

    print(f"✅ {total_registos} registos gerados com sucesso em {caminho_saida}!")


if __name__ == "__main__":
    gerar_vendas()
