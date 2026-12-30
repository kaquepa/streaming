import csv
import pytest
from src.transform import calcular_faturacao_por_cidade


def test_calculo_faturacao_correto(tmp_path):
    # Cria um CSV temporário de teste
    ficheiro_teste = tmp_path / "teste.csv"
    with open(ficheiro_teste, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id_venda", "data_venda", "cidade", "produto", "quantidade", "preco_unitario"])
        writer.writerow(["VND-1", "2026-12-30 10:00:00", "Aveiro", "Monitor", 2, 100.00])
        writer.writerow(["VND-2", "2026-12-30 11:00:00", "Porto", "Rato", 1, 50.00])
        writer.writerow(["VND-3", "2026-12-30 12:00:00", "Aveiro", "Teclado", 1, 50.00])

    resultado = calcular_faturacao_por_cidade(str(ficheiro_teste))

    assert resultado["Aveiro"] == 250.00
    assert resultado["Porto"] == 50.00


def test_rejeita_quantidade_negativa(tmp_path):
    ficheiro_invalido = tmp_path / "invalido.csv"
    with open(ficheiro_invalido, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id_venda", "data_venda", "cidade", "produto", "quantidade", "preco_unitario"])
        writer.writerow(["VND-9", "2026-12-30 10:00:00", "Lisboa", "Monitor", -3, 100.00])

    with pytest.raises(ValueError):
        calcular_faturacao_por_cidade(str(ficheiro_invalido))
