"""Exibe uma partição P₃-convexa conhecida de cada produto."""

from itertools import product

import networkx as nx
from matplotlib import pyplot as plt

from plotar_produtos import plotar_prisma_complementar, plotar_produto_corona, plotar_produto_em_grade


def desenhar_exemplos():
    """Retorna os seis eixos com suas partições validadas e coloridas."""
    c3, c4, c5, c6 = (nx.cycle_graph(n) for n in (3, 4, 5, 6))
    k2 = nx.path_graph(2)
    faixas_c4 = ((0, 1), (2, 3))
    partes_cartesiano = [set(product(faixa, c3)) for faixa in faixas_c4]

    caminho_direto = {(0, 0), (1, 1), (2, 0)}
    partes_direto = [caminho_direto, set(product(c3, k2)) - caminho_direto]

    # As primeiras coordenadas de cada par estão à distância três em C₆.
    partes_forte = [{(i, j), (i + 3, j)} for i, j in product(range(3), k2)]
    partes_lexicografico = [{(i, j), (i + 3, j)} for i, j in product(range(3), c3)]

    partes_corona = [
        {(0, u) for u in faixa} | {(1, u, v) for u, v in product(faixa, c3)}
        for faixa in faixas_c4
    ]
    partes_prisma = [set(product([camada], c5)) for camada in (0, 1)]

    return {
        "cartesiano": plotar_produto_em_grade(
            c4, c3, "cartesiano", partes=partes_cartesiano, titulo="Cartesiano · C₄ □ C₃ · p = 2",
        ),
        "direto": plotar_produto_em_grade(
            c3, k2, "direto", partes=partes_direto, titulo="Direto · C₃ × K₂ · p = 2",
        ),
        "forte": plotar_produto_em_grade(
            c6, k2, "forte", partes=partes_forte, titulo="Forte · C₆ ⊠ K₂ · p = 6",
        ),
        "lexicografico": plotar_produto_em_grade(
            c6, c3, "lexicografico", partes=partes_lexicografico, titulo="Lexicográfico · C₆[C₃] · p = 9",
        ),
        "corona": plotar_produto_corona(
            c4, c3, partes=partes_corona, titulo="Corona · C₄ ∘ C₃ · p = 2",
        ),
        "prisma_complementar": plotar_prisma_complementar(
            c5, partes=partes_prisma, titulo="Prisma complementar · C₅ · p = 2",
        ),
    }


if __name__ == "__main__":
    desenhar_exemplos()
    plt.show()
