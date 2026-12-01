"""Produtos de grafos simples, não direcionados, com NetworkX."""

import networkx as nx


def _validar(*grafos: nx.Graph) -> None:
    for grafo in grafos:
        if grafo.is_directed() or grafo.is_multigraph() or nx.number_of_selfloops(grafo):
            raise ValueError("Use grafos simples, não direcionados e sem laços.")


def produto_cartesiano(g: nx.Graph, h: nx.Graph) -> nx.Graph:
    """Uma coordenada é fixa e a outra percorre uma aresta do fator."""
    _validar(g, h)
    return nx.cartesian_product(g, h)


def produto_direto(g: nx.Graph, h: nx.Graph) -> nx.Graph:
    """As duas coordenadas percorrem arestas dos respectivos fatores."""
    _validar(g, h)
    return nx.tensor_product(g, h)


def produto_forte(g: nx.Graph, h: nx.Graph) -> nx.Graph:
    """Reúne as arestas dos produtos cartesiano e direto."""
    _validar(g, h)
    return nx.strong_product(g, h)


def produto_corona(g: nx.Graph, h: nx.Graph) -> nx.Graph:
    """Liga cada vértice de G a todos os vértices de sua própria cópia de H."""
    _validar(g, h)
    # Separe os rótulos da base dos pares que identificam as cópias de H.
    rotulos_base = {v: (0, v) for v in g}
    base = nx.relabel_nodes(g, rotulos_base)
    corona = nx.corona_product(base, h)
    rotulos_copias = {
        (rotulo, w): (1, v, w) for v, rotulo in rotulos_base.items() for w in h
    }
    return nx.relabel_nodes(corona, rotulos_copias)


def produto_lexicografico(g: nx.Graph, h: nx.Graph) -> nx.Graph:
    """Substitui os vértices de G por cópias de H e suas arestas por junções."""
    _validar(g, h)
    return nx.lexicographic_product(g, h)


def prisma_complementar(g: nx.Graph) -> nx.Graph:
    """Liga a cópia de G à de seu complemento por vértices correspondentes."""
    _validar(g)
    camada_original = nx.relabel_nodes(g, {v: (0, v) for v in g})
    camada_complementar = nx.relabel_nodes(nx.complement(g), {v: (1, v) for v in g})
    prisma = nx.union(camada_original, camada_complementar)
    prisma.add_edges_from(((0, v), (1, v)) for v in g)
    return prisma
