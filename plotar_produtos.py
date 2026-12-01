"""Desenhos dos produtos de grafos, com eixos reutilizáveis do Matplotlib."""

from itertools import product
from math import cos, pi, sin
from pathlib import Path as CaminhoArquivo

import networkx as nx
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.axes import Axes
from matplotlib.colors import to_rgb
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, PathPatch
from matplotlib.path import Path

from convexidade_p3 import eh_particao_p3_convexa
from produtos_grafos import (
    prisma_complementar,
    produto_cartesiano,
    produto_corona,
    produto_direto,
    produto_forte,
    produto_lexicografico,
)


_PRODUTOS_EM_GRADE = {
    "cartesiano": ("Cartesiano", produto_cartesiano),
    "direto": ("Direto", produto_direto),
    "forte": ("Forte", produto_forte),
    "lexicografico": ("Lexicográfico", produto_lexicografico),
}
_FUNDO = "#f7f9fc"
_TEXTO = "#162a48"
_AZUL = "#2563a6"
_VERDE = "#167d70"
_ROXO = "#884ca0"
_CINZA = "#7788a0"
_RAIO = 0.13


def salvar_desenho(ax: Axes, arquivo: str | CaminhoArquivo, *, dpi: int = 180) -> CaminhoArquivo:
    """Salva a figura completa do eixo e retorna o caminho do arquivo gerado."""
    destino = CaminhoArquivo(arquivo)
    if not destino.suffix:
        destino = destino.with_suffix(".png")
    destino.parent.mkdir(parents=True, exist_ok=True)
    ax.figure.savefig(destino, dpi=dpi)
    return destino


def plotar_produto_em_grade(g, h, tipo, *, ax=None, titulo=None, rotulos=True, partes=None):
    """Desenha um produto de dois fatores e retorna o eixo do Matplotlib.

    As linhas seguem a ordem dos vértices de G e as colunas, a de H.
    Tipos aceitos: cartesiano, direto, forte, lexicografico.
    """
    if tipo not in _PRODUTOS_EM_GRADE:
        raise ValueError(f"Escolha um tipo entre {', '.join(_PRODUTOS_EM_GRADE)}.")
    nome, construir = _PRODUTOS_EM_GRADE[tipo]
    grafo = construir(g, h)
    cores, legenda_partes = _cores_particao(grafo, partes)
    linhas = {u: i for i, u in enumerate(g)}
    colunas = {v: j for j, v in enumerate(h)}
    posicoes = {(u, v): (colunas[v], -linhas[u]) for u, v in product(g, h)}
    ax = _preparar_eixo(ax, titulo, f"Produto {nome.lower()}", grafo)

    classes = set()
    for u, v in grafo.edges:
        x, y = posicoes[u]
        x2, y2 = posicoes[v]
        dx, dy = abs(x2 - x), abs(y2 - y)
        if dy == 0:
            cor, curva = _VERDE, 0.4 * dx if dx > 1 else 0
        elif dx == 0:
            cor, curva = _AZUL, 0.4 * dy if dy > 1 else 0
        else:
            cor, curva = _ROXO, None
        classes.add(cor)
        _aresta(ax, posicoes, u, v, cor, curva)

    _vertices(ax, posicoes, {no: f"{no[0]},{no[1]}" for no in grafo} if rotulos else {}, cores)
    legenda = [(cor, nome) for cor, nome in [
        (_VERDE, "Mesma linha"), (_AZUL, "Mesma coluna"), (_ROXO, "Duas coordenadas")
    ] if cor in classes]
    return _finalizar(ax, legenda, legenda_partes)


def plotar_prisma_complementar(g, *, ax=None, titulo=None, rotulos=True, partes=None):
    """Desenha G e seu complemento em colunas, com o emparelhamento horizontal."""
    prisma = prisma_complementar(g)
    cores, legenda_partes = _cores_particao(prisma, partes)
    posicoes = {(camada, v): (2.25 * camada, -i) for i, v in enumerate(g) for camada in (0, 1)}
    ax = _preparar_eixo(ax, titulo, "Prisma complementar", prisma)
    for u, v in prisma.edges:
        if u[0] != v[0]:
            _aresta(ax, posicoes, u, v, _CINZA, tracejada=True)
            continue
        distancia = abs(posicoes[u][1] - posicoes[v][1])
        cor = _AZUL if u[0] == 0 else _VERDE
        curva = (-1 if u[0] == 0 else 1) * 0.34 * distancia**1.5 if distancia > 1 else 0
        _aresta(ax, posicoes, u, v, cor, curva)
    if g:
        for x, texto, cor in [(0, "$G$", _AZUL), (2.25, r"$\overline{G}$", _VERDE)]:
            ax.text(x, 0.38, texto, ha="center", color=cor, fontsize=13, fontweight="bold")
    _vertices(ax, posicoes, {no: str(no[1]) for no in prisma} if rotulos else {},
              cores or {no: (_AZUL, _VERDE)[no[0]] for no in prisma})
    legenda = [(_AZUL, "$G$"), (_VERDE, r"$\overline{G}$"), (_CINZA, "Emparelhamento")]
    return _finalizar(ax, legenda, legenda_partes)


def plotar_produto_corona(g, h, *, ax=None, titulo=None, rotulos=True, partes=None):
    """Desenha duas entradas, com as cópias de H ao redor do grafo-base G."""
    corona = produto_corona(g, h)
    cores, legenda_partes = _cores_particao(corona, partes)
    raio_no = 0.19
    raio_base = max(1.25, len(g) * max(2, len(h)) * 0.14)
    posicoes = {}
    for i, u in enumerate(g):
        angulo = pi / 2 + 2 * pi * i / len(g)
        posicoes[0, u] = _polar(raio_base, angulo)
        centro = np.asarray(_polar(raio_base + 1.6, angulo))
        raio_copia = max(0.42, len(h) * 0.085)
        for j, v in enumerate(h):
            deslocamento = _polar(raio_copia, angulo + 2 * pi * j / len(h))
            posicoes[1, u, v] = tuple(centro + deslocamento)
    ax = _preparar_eixo(ax, titulo, "Produto corona", corona)
    for u, v in corona.edges:
        cor = (_AZUL, _VERDE)[u[0]] if u[0] == v[0] else _CINZA
        _aresta(ax, posicoes, u, v, cor, tracejada=cor == _CINZA, raio_no=raio_no)
    _vertices(ax, posicoes, {no: str(no[-1]) for no in corona} if rotulos else {},
              cores or {no: (_AZUL, _VERDE)[no[0]] for no in corona}, raio=raio_no)
    legenda = [(_AZUL, "Base G"), (_VERDE, "Cópias de H"), (_CINZA, "Ligações à base")]
    return _finalizar(ax, legenda, legenda_partes)


def _cores_particao(grafo, partes):
    if partes is None:
        return {}, []
    partes = [set(parte) for parte in partes]
    if not eh_particao_p3_convexa(grafo, partes):
        raise ValueError("Informe uma partição P₃-convexa dos vértices do grafo produto.")
    quantidade = len(partes)
    if quantidade <= 10:
        paleta = plt.get_cmap("tab10").colors
    elif quantidade <= 20:
        paleta = plt.get_cmap("tab20").colors
    else:
        paleta = plt.get_cmap("hsv").resampled(quantidade + 1)(np.arange(quantidade))
    cores = {no: paleta[i] for i, parte in enumerate(partes) for no in parte}
    legenda = [Line2D([], [], marker="o", linestyle="none", color=paleta[i],
                      label=f"Parte {i + 1}") for i in range(quantidade)]
    return cores, legenda


def _polar(raio, angulo):
    return raio * cos(angulo), raio * sin(angulo)


def _aresta(ax, posicoes, u, v, cor, curva=0, *, tracejada=False, raio_no=_RAIO):
    if curva is None:
        caminho = Path([posicoes[u], posicoes[v]], [Path.MOVETO, Path.LINETO])
    else:
        caminho = _caminho_com_desvio(posicoes, u, v, curva, raio_no)
    ax.add_patch(PathPatch(caminho, fill=False, edgecolor=cor, lw=1.35, alpha=0.73,
                           linestyle=(0, (4, 3)) if tracejada else "solid", zorder=1))


def _caminho_com_desvio(posicoes, u, v, curva, raio_no):
    # Ordenar geometricamente torna o lado das curvas independente da ordem das arestas.
    a, b = np.asarray(sorted((posicoes[u], posicoes[v]), key=lambda p: (p[0], -p[1])))
    delta = b - a
    normal = np.array([-delta[1], delta[0]]) / np.linalg.norm(delta)
    outros = np.asarray([xy for no, xy in posicoes.items() if no != u and no != v]).reshape(-1, 2)
    t = np.linspace(0, 1, 81)[:, None]
    reta = a + t * delta
    meio = (a + b) / 2
    # Cada desvio é testado contra os discos de todos os vértices intermediários.
    desvios = [curva] + [lado * altura for altura in np.arange(0.30, 4.01, 0.16) for lado in (1, -1)]
    for desvio in desvios:
        pontos = reta + 2 * t * (1 - t) * desvio * normal
        inicio, passos = pontos[:-1], np.diff(pontos, axis=0)
        diferencas = outros[:, None, :] - inicio
        fracoes = np.clip(np.sum(diferencas * passos, axis=-1) / np.sum(passos**2, axis=-1), 0, 1)
        distancias = np.linalg.norm(diferencas - fracoes[..., None] * passos, axis=-1)
        erro_curva = abs(desvio) / (2 * (len(t) - 1)**2)
        if np.all(distancias > raio_no + 0.04 + erro_curva):
            return Path([a, meio + desvio * normal, b], [Path.MOVETO, Path.CURVE3, Path.CURVE3])
    raise ValueError(f"Não foi possível desviar a aresta {u!r}–{v!r} dos outros vértices.")


def _vertices(ax, posicoes, rotulos, cores=None, *, raio=_RAIO):
    cores = cores or {}
    for no, (x, y) in posicoes.items():
        cor = cores.get(no, _TEXTO)
        ax.add_patch(Circle((x, y), raio, facecolor=cor,
                            edgecolor="black", lw=1.1, zorder=2))
        if no in rotulos:
            r, g, b = to_rgb(cor)
            cor_rotulo = _TEXTO if 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.57 else "white"
            ax.text(x, y, rotulos[no], color=cor_rotulo, fontsize=7,
                    ha="center", va="center", zorder=3)


def _preparar_eixo(ax, titulo, padrao, grafo):
    if ax is None:
        _, ax = plt.subplots(figsize=(7.4, 6.2), layout="constrained")
    ax.figure.set_facecolor(_FUNDO)
    ax.set_title(titulo if titulo is not None else padrao, loc="left", pad=25,
                 fontsize=18, fontweight="bold", color=_TEXTO)
    ax.text(0, 1.01, f"{len(grafo)} vértices · {grafo.number_of_edges()} arestas",
            transform=ax.transAxes, fontsize=9, color=_CINZA)
    return ax


def _finalizar(ax, legenda, legenda_partes):
    ax.autoscale_view()
    ax.margins(0.22)
    ax.set_aspect("equal", adjustable="box")
    ax.set_axis_off()
    itens = [Line2D([0], [0], color=cor, label=nome, lw=2,
                   linestyle="--" if cor == _CINZA else "-") for cor, nome in legenda]
    itens.extend(legenda_partes)
    if itens:
        ax.legend(handles=itens,
                  loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=min(5, len(itens)),
                  frameon=False, fontsize=8, labelcolor=_TEXTO)
    return ax
