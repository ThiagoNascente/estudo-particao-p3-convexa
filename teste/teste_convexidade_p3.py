"""Casos positivos por produto e casos de fronteira dos validadores."""

import unittest

import networkx as nx

from convexidade_p3 import eh_p3_convexo, eh_particao_p3_convexa, encontrar_particao_p3_convexa
from produtos_grafos import (
    prisma_complementar,
    produto_cartesiano,
    produto_corona,
    produto_direto,
    produto_forte,
    produto_lexicografico,
)


class TesteConvexidadeP3(unittest.TestCase):
    def test_conjuntos(self):
        caminho = nx.path_graph(3)
        self.assertTrue(eh_p3_convexo(caminho, []))
        self.assertTrue(eh_p3_convexo(caminho, [0, 1]))
        self.assertTrue(eh_p3_convexo(caminho, caminho))
        self.assertFalse(eh_p3_convexo(caminho, [0, 2]))
        self.assertFalse(eh_p3_convexo(caminho, [3]))
        self.assertFalse(eh_p3_convexo(nx.complete_graph(3), [0, 1]))

    def test_particoes_invalidas(self):
        caminho = nx.path_graph(3)
        casos = [([{0, 2}, {1}], 2), ([{0, 1}, {1, 2}], 2), ([{0}, {2}], 2),
                 ([{0, 1, 2}, set()], 2), ([{0, 1}, {2, 3}], 2),
                 ([{0, 1}, {2}], 3), ([{0, 1, 2}], 0), ([{0, 1, 2}], True)]
        for partes, p in casos:
            with self.subTest(partes=partes, p=p):
                self.assertFalse(eh_particao_p3_convexa(caminho, partes, p=p))
        self.assertFalse(eh_particao_p3_convexa(nx.Graph(), []))
        self.assertTrue(eh_particao_p3_convexa(caminho, iter([{0, 1}, {2}])))

    def test_cartesiano(self):
        grafo = produto_cartesiano(nx.cycle_graph(4), nx.cycle_graph(3))
        parte = {v for v in grafo if v[0] in {0, 1}}
        self.assertTrue(eh_particao_p3_convexa(grafo, [parte, set(grafo) - parte], p=2))

    def test_direto(self):
        grafo = produto_direto(nx.cycle_graph(3), nx.path_graph(2))
        parte = {(0, 0), (1, 1), (2, 0)}
        self.assertTrue(eh_particao_p3_convexa(grafo, [parte, set(grafo) - parte], p=2))

    def test_forte_e_lexicografico(self):
        g, h = nx.cycle_graph(6), nx.cycle_graph(3)
        for produto in (produto_forte, produto_lexicografico):
            with self.subTest(produto=produto.__name__):
                grafo = produto(g, h)
                par = {(0, 0), (3, 0)}
                partes = [par, *({v} for v in set(grafo) - par)]
                self.assertTrue(eh_particao_p3_convexa(grafo, partes, p=17))

    def test_corona(self):
        grafo = produto_corona(nx.cycle_graph(4), nx.cycle_graph(3))
        parte = {v for v in grafo if v[1] in {0, 1}}
        self.assertTrue(eh_particao_p3_convexa(grafo, [parte, set(grafo) - parte], p=2))

    def test_prisma_complementar(self):
        grafo = prisma_complementar(nx.cycle_graph(5))
        parte = {v for v in grafo if v[0] == 0}
        self.assertTrue(eh_particao_p3_convexa(grafo, [parte, set(grafo) - parte], p=2))


class TesteBuscaP3(unittest.TestCase):
    def test_forte_p10_com_16_partes(self):
        grafo = produto_forte(nx.path_graph(10), nx.path_graph(10))
        partes = encontrar_particao_p3_convexa(grafo, 16, limite_segundos=5)
        self.assertIsNotNone(partes)
        self.assertTrue(eh_particao_p3_convexa(grafo, partes, p=16))

    def test_busca_acima_do_limite_de_recursao(self):
        grafo = produto_cartesiano(nx.path_graph(33), nx.path_graph(33))
        partes = encontrar_particao_p3_convexa(grafo, 2)
        self.assertIsNotNone(partes)
        self.assertTrue(eh_particao_p3_convexa(grafo, partes, p=2))

    def test_limite_de_tempo(self):
        with self.assertRaises(TimeoutError):
            encontrar_particao_p3_convexa(nx.path_graph(4), 2, limite_segundos=0)

    def test_contra_enumeracao_direta(self):
        from itertools import product

        for grafo in nx.graph_atlas_g():
            if len(grafo) > 5:
                break
            for p in range(1, len(grafo) + 1):
                existe = any(
                    len(set(cores)) == p and all(
                        sum(cores[v] == cor for v in grafo[u]) <= 1
                        for u in grafo for cor in range(p) if cores[u] != cor
                    )
                    for cores in product(range(p), repeat=len(grafo))
                )
                with self.subTest(grafo=grafo.name, p=p):
                    partes = encontrar_particao_p3_convexa(grafo, p)
                    self.assertEqual(partes is not None, existe)
                    if partes is not None:
                        self.assertTrue(eh_particao_p3_convexa(grafo, partes, p=p))


if __name__ == "__main__":
    unittest.main()
