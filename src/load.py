import asyncio
import csv
import os
from datetime import datetime
import asyncpg


async def carregar_para_postgres(caminho_csv: str = "data/vendas_brutas.csv") -> None:
    conn = await asyncpg.connect(
        user=os.environ.get("POSTGRES_USER"),
        password=os.environ.get("POSTGRES_PASSWORD"),
        database=os.environ.get("POSTGRES_DB"),
        host=os.environ.get("HOST"),
        port=5432,
    )

    try:
        # 1. Garante que o schema e a tabela existem (Idempotência)
        await conn.execute("CREATE SCHEMA IF NOT EXISTS vendas;")
        await conn.execute(
            """
            CREATE TABLE IF NOT EXISTS vendas.fact_vendas (
                id_venda VARCHAR(20) PRIMARY KEY,
                data_venda TIMESTAMP NOT NULL,
                cidade VARCHAR(50) NOT NULL,
                produto VARCHAR(100) NOT NULL,
                quantidade INT NOT NULL,
                preco_unitario NUMERIC(10, 2) NOT NULL,
                atualizado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )

        # 2. Lê o CSV e prepara os registos
        registos = []
        with open(caminho_csv, "r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                registos.append(
                    (
                        row["id_venda"],
                        datetime.strptime(row["data_venda"], "%Y-%m-%d %H:%M:%S"),
                        row["cidade"],
                        row["produto"],
                        int(row["quantidade"]),
                        float(row["preco_unitario"]),
                    )
                )

        # 3. UPSERT: Se o id_venda já existir, atualiza os valores em vez de duplicar
        query_upsert = """
            INSERT INTO vendas.fact_vendas (id_venda, data_venda, cidade, produto, quantidade, preco_unitario)
            VALUES ($1, $2, $3, $4, $5, $6)
            ON CONFLICT (id_venda) DO UPDATE SET
                data_venda = EXCLUDED.data_venda,
                cidade = EXCLUDED.cidade,
                produto = EXCLUDED.produto,
                quantidade = EXCLUDED.quantidade,
                preco_unitario = EXCLUDED.preco_unitario,
                atualizado_em = CURRENT_TIMESTAMP;
        """
        await conn.executemany(query_upsert, registos)

        total_db = await conn.fetchval("SELECT COUNT(*) FROM vendas.fact_vendas;")
        print(f"🚀 {len(registos)} registos processados! Total na tabela vendas.fact_vendas: {total_db}")

    finally:
        await conn.close()


if __name__ == "__main__":
    asyncio.run(carregar_para_postgres())
