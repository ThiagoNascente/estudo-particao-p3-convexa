"""Exibe ou salva os desenhos dos produtos com fatores cíclicos."""

from argparse import ArgumentParser
from pathlib import Path

import networkx as nx
from matplotlib import pyplot as plt

from plotar_produtos import (
    plotar_prisma_complementar,
    plotar_produto_corona,
    plotar_produto_em_grade,
    salvar_desenho,
)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--salvar", nargs="?", const=Path("desenhos"), type=Path, metavar="PASTA",
        help="Salva os seis PNGs na pasta indicada ou em desenhos/.",
    )
    parser.add_argument("--sem-exibir", action="store_true", help="Salva sem abrir as janelas.")
    args = parser.parse_args()
    if args.sem_exibir:
        if args.salvar is None:
            parser.error("--sem-exibir requer --salvar")
        plt.switch_backend("Agg")

    g = nx.relabel_nodes(nx.cycle_graph(4), dict(enumerate("ABCD")))
    h = nx.cycle_graph(3)
    c5 = nx.cycle_graph(5)

    desenhos = {
        "cartesiano": plotar_produto_em_grade(g, h, "cartesiano", titulo="Cartesiano · C₄ □ C₃"),
        "direto": plotar_produto_em_grade(g, h, "direto", titulo="Direto · C₄ × C₃"),
        "forte": plotar_produto_em_grade(g, h, "forte", titulo="Forte · C₄ ⊠ C₃"),
        "lexicografico": plotar_produto_em_grade(h, g, "lexicografico", titulo="Lexicográfico · C₃[C₄]"),
        "corona": plotar_produto_corona(g, h, titulo="Corona · C₄ ∘ C₃"),
        "prisma_complementar": plotar_prisma_complementar(c5, titulo="Prisma complementar · C₅"),
    }
    if args.salvar is not None:
        for nome, eixo in desenhos.items():
            print(salvar_desenho(eixo, args.salvar / f"{nome}.png"))
    if args.sem_exibir:
        for eixo in desenhos.values():
            plt.close(eixo.figure)
    else:
        plt.show()


if __name__ == "__main__":
    main()
