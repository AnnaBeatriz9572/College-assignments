"""Reexecuta os cenários incluídos na entrega, a partir dos CSVs externos."""

from pathlib import Path

from mochila.algoritmo import mochila_fracionada
from mochila.arquivos import ler_remessas
from mochila.relatorios import exportar_resultado


RAIZ = Path(__file__).resolve().parent
CENARIOS = (
    ("manual_50kg", "exemplo_manual.csv", 50),
    ("enunciado_2200kg", "remessas.csv", 2200),
    ("enunciado_1500kg", "remessas.csv", 1500),
    ("medio_6500kg", "remessas_medio.csv", 6500),
)


def main() -> None:
    for nome, arquivo, capacidade in CENARIOS:
        origem = RAIZ / "dados" / arquivo
        remessas = ler_remessas(origem)
        resultado = mochila_fracionada(remessas, capacidade)
        exportar_resultado(resultado, RAIZ / "resultados" / nome, origem)
        print(f"{nome}: {len(remessas)} remessas | "
              f"{resultado.peso_total_kg:.2f} kg | "
              f"{resultado.valor_total:.6f} pontos")


if __name__ == "__main__":
    main()
