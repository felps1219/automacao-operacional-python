#!/usr/bin/env python3
"""Resumo de métricas a partir de um CSV de dados fictícios.

Calcula receita, custo, margem, curva ABC e alertas de estoque.
Usa apenas a biblioteca padrão.

Uso:
    python resumo_metricas_exemplo.py [caminho_do_csv]
"""
import csv
import sys
from pathlib import Path

CSV_PADRAO = Path(__file__).resolve().parent.parent / "exemplos" / "dados_ficticios.csv"


def carregar(caminho):
    """Lê o CSV e converte os campos numéricos."""
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        linhas = list(csv.DictReader(arquivo))
    for linha in linhas:
        linha["quantidade"] = int(linha["quantidade"])
        linha["preco_unitario"] = float(linha["preco_unitario"])
        linha["custo_unitario"] = float(linha["custo_unitario"])
        linha["estoque_atual"] = int(linha["estoque_atual"])
        linha["estoque_minimo"] = int(linha["estoque_minimo"])
    return linhas


def consolidar(linhas):
    """Agrupa receita, custo e o estoque mais recente por produto."""
    produtos = {}
    for linha in sorted(linhas, key=lambda item: item["data"]):
        item = produtos.setdefault(linha["produto"], {"receita": 0.0, "custo": 0.0})
        item["receita"] += linha["quantidade"] * linha["preco_unitario"]
        item["custo"] += linha["quantidade"] * linha["custo_unitario"]
        item["estoque"] = linha["estoque_atual"]
        item["minimo"] = linha["estoque_minimo"]
    return produtos


def curva_abc(produtos):
    """Classe A: até 80% da receita acumulada; B: até 95%; C: o restante."""
    total = sum(p["receita"] for p in produtos.values())
    acumulado = 0.0
    classes = {}
    for nome, dados in sorted(produtos.items(), key=lambda kv: -kv[1]["receita"]):
        anterior = acumulado / total if total else 0
        acumulado += dados["receita"]
        classes[nome] = "A" if anterior < 0.80 else "B" if anterior < 0.95 else "C"
    return classes


def main():
    caminho = sys.argv[1] if len(sys.argv) > 1 else CSV_PADRAO
    produtos = consolidar(carregar(caminho))
    if not produtos:
        print("Nenhum dado encontrado.")
        return

    receita = sum(p["receita"] for p in produtos.values())
    custo = sum(p["custo"] for p in produtos.values())
    lucro = receita - custo

    print(f"Receita total: R$ {receita:.2f}")
    print(f"Custo total:   R$ {custo:.2f}")
    print(f"Lucro bruto:   R$ {lucro:.2f} ({lucro / receita:.1%})")

    print("\nProduto         Receita     Margem  Classe")
    classes = curva_abc(produtos)
    for nome, classe in classes.items():
        dados = produtos[nome]
        margem = (dados["receita"] - dados["custo"]) / dados["receita"]
        print(f"{nome:<14} {dados['receita']:>9.2f} {margem:>9.1%}  {classe}")

    print("\nAlertas de estoque:")
    alertas = [(n, d) for n, d in produtos.items() if d["estoque"] < d["minimo"]]
    for nome, dados in alertas:
        print(f"  [ALERTA] {nome}: {dados['estoque']} un. (mínimo {dados['minimo']})")
    if not alertas:
        print("  Nenhum item abaixo do mínimo.")


if __name__ == "__main__":
    main()
