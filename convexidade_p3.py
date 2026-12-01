"""Validação e busca de partições P₃-convexas em grafos simples."""

from collections.abc import Hashable, Iterable
from math import isfinite
from numbers import Integral
from time import monotonic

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


def _particao_por_distancia_dois(g, vertices, p, conferir_prazo):
    """Tenta construir p partes com vértices a distância pelo menos três."""
    cores = {}
    classes = []
    for u in vertices:
        conferir_prazo()
        vedadas = {cores.get(v) for v in g[u]}
        vedadas.update(cores.get(w) for v in g[u] for w in g[v])
        cor = next((i for i in range(min(len(classes) + 1, p)) if i not in vedadas), None)
        if cor is None:
            return None
        if cor == len(classes):
            classes.append([])
        classes[cor].append(u)
        cores[u] = cor

    for classe in classes[:]:
        while len(classes) < p and len(classe) > 1:
            classes.append([classe.pop()])
    return [set(classe) for classe in classes]


def encontrar_particao_p3_convexa(
    g: nx.Graph, p: int, *, limite_segundos: float | None = None
) -> list[set[Hashable]] | None:
    """Retorna uma p-partição ou None. Se o prazo vencer, lança TimeoutError."""
    if limite_segundos is not None and (not isfinite(limite_segundos) or limite_segundos < 0):
        raise ValueError("O limite de busca deve ser finito e não negativo.")
    prazo = None if limite_segundos is None else monotonic() + limite_segundos
    _validar(g)
    n = len(g)
    if isinstance(p, bool) or not isinstance(p, Integral) or not 1 <= p <= n:
        return None
    if p == 1:
        return [set(g)]
    if p == n:
        return [{v} for v in g]

    def conferir_prazo():
        if prazo is not None and monotonic() >= prazo:
            raise TimeoutError("Prazo esgotado antes de concluir a busca da p-partição.")

    conferir_prazo()
    vertices = sorted(g, key=g.degree, reverse=True)
    if g.degree[vertices[0]] < p:
        construcao = _particao_por_distancia_dois(g, vertices, p, conferir_prazo)
        if construcao is not None:
            return construcao

    partes = [set() for _ in range(p)]
    atribuicao = {}
    exigidas = {}
    contagens = {v: {} for v in g}

    def opcoes_para(u, abertas):
        exigida = exigidas.get(u)
        return iter(range(min(abertas + 1, p)) if exigida is None else (exigida,))

    def desfazer(u, i, atualizados, novas_exigencias):
        for v in novas_exigencias:
            del exigidas[v]
        for v in atualizados:
            if contagens[v][i] == 1:
                del contagens[v][i]
            else:
                contagens[v][i] -= 1
        partes[i].remove(u)
        del atribuicao[u]

    def atribuir(u, i):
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
                    desfazer(u, i, atualizados, novas_exigencias)
                    return None
                if parte_v is None:
                    exigidas[v] = i
                    novas_exigencias.append(v)
        return u, i, atualizados, novas_exigencias

    # Cada quadro guarda as opções do vértice e a atribuição que levou até ele.
    pilha = [(0, opcoes_para(vertices[0], 0), None)]
    while pilha:
        conferir_prazo()
        indice = len(pilha) - 1
        abertas, opcoes, chegada = pilha[-1]
        i = next(opcoes, None)
        if i is None:
            pilha.pop()
            if chegada is not None:
                desfazer(*chegada)
            continue
        novas_abertas = max(abertas, i + 1)
        proximo = indice + 1
        if n - proximo < p - novas_abertas:
            continue
        alteracoes = atribuir(vertices[indice], i)
        if alteracoes is None:
            continue
        if proximo == n:
            return partes
        pilha.append((novas_abertas, opcoes_para(vertices[proximo], novas_abertas), alteracoes))
    return None
