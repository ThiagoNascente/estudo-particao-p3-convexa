"""Validação e busca de partições P₃-convexas em grafos simples."""

from collections.abc import Hashable, Iterable
from numbers import Integral

import networkx as nx

from produtos_grafos import _validar


def _p3_convexo(g: nx.Graph, conjunto: set[Hashable]) -> bool:
    vizinhos_externos = set()
    for u in conjunto:
        for v in g[u]:
            if v not in conjunto:
                if v in vizinhos_externos:
                    return False
                vizinhos_externos.add(v)
    return True


def eh_p3_convexo(g: nx.Graph, vertices: Iterable[Hashable]) -> bool:
    """Verifica se o conjunto está contido em V(G) e é P₃-convexo."""
    _validar(g)
    conjunto = set(vertices)
    return conjunto.issubset(g) and _p3_convexo(g, conjunto)


def eh_particao_p3_convexa(
    g: nx.Graph, partes: Iterable[Iterable[Hashable]], *, p: int | None = None
) -> bool:
    """Verifica cobertura, disjunção, partes não vazias e convexidade P₃."""
    _validar(g)
    if p is not None and (isinstance(p, bool) or not isinstance(p, Integral) or p < 1):
        return False

    cobertos = set()
    quantidade = 0
    for vertices in partes:
        parte = set(vertices)
        quantidade += 1
        if p is not None and quantidade > p:
            return False
        if not parte or not parte.issubset(g) or not cobertos.isdisjoint(parte):
            return False
        if not _p3_convexo(g, parte):
            return False
        cobertos.update(parte)

    return quantidade > 0 and len(cobertos) == len(g) and (p is None or quantidade == p)


def encontrar_particao_p3_convexa(g: nx.Graph, p: int) -> list[set[Hashable]] | None:
    """Retorna uma partição em exatamente p partes ou None se ela não existir."""
    _validar(g)
    n = len(g)
    if isinstance(p, bool) or not isinstance(p, Integral) or not 1 <= p <= n:
        return None
    if p == 1:
        return [set(g)]
    if p == n:
        return [{v} for v in g]

    vertices = sorted(g, key=g.degree, reverse=True)
    partes = [set() for _ in range(p)]
    atribuicao = {}
    exigidas = {}
    contagens = {v: {} for v in g}

    def buscar(indice: int, abertas: int) -> bool:
        if n - indice < p - abertas:
            return False
        if indice == n:
            return True

        u = vertices[indice]
        limite = min(abertas + 1, p)
        exigida = exigidas.get(u)
        opcoes = range(limite) if exigida is None else (exigida,)
        for i in opcoes:
            atribuicao[u] = i
            partes[i].add(u)
            atualizados = []
            novas_exigencias = []
            for v in g[u]:
                contagem = contagens[v].get(i, 0) + 1
                contagens[v][i] = contagem
                atualizados.append(v)
                if contagem == 2:
                    parte_v = atribuicao.get(v, exigidas.get(v))
                    if parte_v is not None and parte_v != i:
                        break
                    if parte_v is None:
                        exigidas[v] = i
                        novas_exigencias.append(v)
            else:
                if buscar(indice + 1, max(abertas, i + 1)):
                    return True

            for v in novas_exigencias:
                del exigidas[v]
            for v in atualizados:
                if contagens[v][i] == 1:
                    del contagens[v][i]
                else:
                    contagens[v][i] -= 1
            partes[i].remove(u)
            del atribuicao[u]
        return False

    return partes if buscar(0, 0) else None
