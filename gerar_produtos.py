"""Exemplo executável dos seis produtos com dois caminhos pequenos."""

import networkx as nx

from produtos_grafos import (
    prisma_complementar,
    produto_cartesiano,
    produto_corona,
    produto_direto,
    produto_forte,
    produto_lexicografico,
)


def main() -> None:
    g = nx.path_graph(3)
    h = nx.path_graph(2)

    for produto in (
        produto_cartesiano,
        produto_direto,
        produto_forte,
        produto_corona,
        produto_lexicografico,
    ):
        mostrar(produto.__name__, produto(g, h))
    mostrar("prisma_complementar", prisma_complementar(g))


def mostrar(nome: str, grafo: nx.Graph) -> None:
    print(f"{nome} ({grafo.number_of_nodes()} vertices, {grafo.number_of_edges()} arestas)")
    print("Vertices", list(grafo.nodes))
    print("Arestas", list(grafo.edges))


if __name__ == "__main__":
    main()
