"""Menu do laboratório de convexidade P₃ em grafos produto."""

import json
from argparse import ArgumentParser
from functools import partial
from math import isfinite
from pathlib import Path
from uuid import uuid4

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


RAIZ = Path(__file__).resolve().parent
FAMILIAS = {
    "ciclo": ("C", 3, nx.cycle_graph),
    "caminho": ("P", 1, nx.path_graph),
    "completo": ("K", 1, nx.complete_graph),
}
PRODUTOS = {
    "Cartesiano": produto_cartesiano,
    "Direto": produto_direto,
    "Forte": produto_forte,
    "Lexicográfico": produto_lexicografico,
    "Corona": produto_corona,
    "Prisma complementar de G": prisma_complementar,
}
TIPOS_GRADE = {"Cartesiano": "cartesiano", "Direto": "direto", "Forte": "forte",
               "Lexicográfico": "lexicografico"}
OPERACOES = ("Testar partição", "Testar conjunto", "Procurar p-partição", "Só explorar o grafo")


def _escolher(titulo, opcoes):
    print(f"\n{titulo}")
    for numero, opcao in enumerate(opcoes, 1):
        print(f"  {numero}. {opcao}")
    while True:
        escolha = input("Opção (0 encerra): ").strip()
        if escolha == "0":
            raise EOFError
        if escolha.isascii() and escolha.isdecimal() and len(escolha) <= len(str(len(opcoes))):
            numero = int(escolha)
            if 1 <= numero <= len(opcoes):
                return numero - 1
        print("Escolha um número do menu.")


def _ler_catalogo(arquivo):
    dados = json.loads(arquivo.read_text(encoding="utf-8-sig"))
    if not isinstance(dados, dict):
        raise ValueError("O catálogo deve ser um objeto JSON com grafos personalizados nomeados.")
    catalogo = {}
    for nome, definicao in dados.items():
        try:
            catalogo[nome] = _criar_fator(definicao)
        except ValueError as erro:
            raise ValueError(f"Grafo {nome!r}: {erro}") from erro
    return catalogo


def _criar_fator(dados):
    if not isinstance(dados, dict):
        raise ValueError("A definição deve ser um objeto JSON.")
    familia = dados.get("familia")
    if familia != "personalizado":
        raise ValueError("Use a família personalizado no catálogo. As outras famílias são escolhidas no menu.")
    return _grafo_personalizado(dados.get("vertices"), dados.get("arestas"))


def _escolher_fator(titulo, letra, catalogo):
    familias = (*FAMILIAS, "personalizado")
    opcoes = tuple(familia.capitalize() for familia in familias)
    while True:
        familia = familias[_escolher(titulo, opcoes)]
        if familia != "personalizado":
            break
        if catalogo:
            nomes = tuple(catalogo)
            nome = nomes[_escolher(f"Grafo personalizado para {letra}", nomes)]
            return nome, catalogo[nome]
        print("Nenhum grafo personalizado em catalogo_grafos.json. Adicione uma entrada e reinicie o laboratório.")

    prefixo, minimo, construir = FAMILIAS[familia]
    while True:
        try:
            ordem = int(input(f"Ordem de {letra} (número de vértices, mínimo {minimo}): "))
        except ValueError:
            ordem = None
        if ordem == 0:
            raise EOFError
        if ordem is not None and ordem >= minimo:
            return f"{prefixo}{ordem}", construir(ordem)
        print(f"Digite um inteiro maior ou igual a {minimo}, ou 0 para encerrar.")


def _grafo_personalizado(vertices, arestas):
    if not isinstance(vertices, list) or not vertices or any(type(v) not in (str, int) for v in vertices):
        raise ValueError("Informe uma lista não vazia de vértices com rótulos de texto ou inteiros.")
    grafo = nx.Graph()
    grafo.add_nodes_from(vertices)
    if len(grafo) != len(vertices):
        raise ValueError("Os rótulos dos vértices devem ser únicos.")
    if not isinstance(arestas, list):
        raise ValueError("Informe uma lista de pares em arestas.")
    for aresta in arestas:
        if not isinstance(aresta, list) or len(aresta) != 2:
            raise ValueError(f"Aresta inválida: {aresta!r}. Use um par de vértices.")
        u, v = aresta
        if any(type(extremo) not in (str, int) or extremo not in grafo for extremo in aresta):
            raise ValueError(f"Aresta {aresta!r} contém um vértice fora da lista.")
        if u == v or grafo.has_edge(u, v):
            raise ValueError(f"Aresta {aresta!r} é um laço ou já foi declarada.")
        grafo.add_edge(u, v)
    return grafo


def _ler_vertices(texto, vertices):
    ids = [int(campo) for campo in texto.replace(",", " ").split()]
    if any(not 1 <= i <= len(vertices) for i in ids):
        raise ValueError(f"Use somente IDs de 1 a {len(vertices)}.")
    return {vertices[i - 1] for i in ids}


def _ler_particao_ou_conjunto(vertices, particao):
    for i, v in enumerate(vertices, 1):
        print(f"  {i}: {v}")
    prompt = ("IDs separados por espaço, partes separadas por |: " if particao
              else "IDs separados por espaço (Enter para o conjunto vazio): ")
    while True:
        texto = input(prompt)
        try:
            if particao:
                return [_ler_vertices(bloco, vertices) for bloco in texto.split("|")]
            return _ler_vertices(texto, vertices)
        except ValueError:
            print(f"Digite IDs entre 1 e {len(vertices)}, seguindo o formato indicado.")


def _ler_p(n):
    while True:
        try:
            p = int(input(f"Número de partes p (1 a {n}): "))
            if 1 <= p <= n:
                return p
        except ValueError:
            pass
        print(f"Digite um inteiro entre 1 e {n}.")


def _desenhar(tipo, g, h, titulo, partes, salvar):
    from matplotlib import pyplot as plt

    from plotar_produtos import (
        plotar_prisma_complementar, plotar_produto_corona, plotar_produto_em_grade, salvar_desenho,
    )

    if tipo == "Prisma complementar de G":
        desenho = partial(plotar_prisma_complementar, g)
    elif tipo == "Corona":
        desenho = partial(plotar_produto_corona, g, h)
    else:
        desenho = partial(plotar_produto_em_grade, g, h, TIPOS_GRADE[tipo])

    eixo = desenho(titulo=titulo, partes=partes)
    try:
        if salvar:
            destino = RAIZ / "sandbox" / f"experimento-{uuid4().hex}" / "grafo.png"
            print(f"Imagem salva em {salvar_desenho(eixo, destino)}")
        if eixo.figure.canvas.required_interactive_framework is None:
            print("Janelas indisponíveis. Use um backend gráfico do Matplotlib para exibir o plot.")
        else:
            plt.show()
    finally:
        plt.close(eixo.figure)


def _executar(fator_g, fator_h, tipo, operacao, limite_busca):
    nome_g, g = fator_g
    nome_h, h = fator_h
    construir = PRODUTOS[tipo]
    prisma = construir is prisma_complementar
    grafo = construir(g) if prisma else construir(g, h)
    titulo = f"Prisma complementar de {nome_g}" if prisma else f"{tipo} · G = {nome_g}, H = {nome_h}"
    print(f"\n{titulo} — {len(grafo)} vértices, {grafo.number_of_edges()} arestas")
    partes = None
    dados = None
    if operacao in (0, 1):
        dados = _ler_particao_ou_conjunto(list(grafo), particao=operacao == 0)
    if operacao == 2:
        p = _ler_p(len(grafo))
    modo = _escolher("Formato da saída", ("Somente resposta", "Resposta e plot", "Resposta, plot e PNG"))

    if operacao == 0:
        valida = eh_particao_p3_convexa(grafo, dados)
        print("A partição é P₃-convexa." if valida else "A entrada não é uma partição P₃-convexa.")
        if valida:
            partes = dados
    elif operacao == 1:
        valido = eh_p3_convexo(grafo, dados)
        print("O conjunto é P₃-convexo." if valido else "O conjunto não é P₃-convexo.")
    elif operacao == 2:
        prazo = f" (limite de {limite_busca:g} s)" if limite_busca else ""
        print(f"Procurando uma {p}-partição P₃-convexa{prazo}…", flush=True)
        try:
            partes = encontrar_particao_p3_convexa(grafo, p, limite_segundos=limite_busca or None)
        except TimeoutError:
            print("Busca inconclusiva. O limite de tempo foi atingido.")
        else:
            if partes is None:
                print(f"Não existe uma {p}-partição P₃-convexa.")
            else:
                print(f"Encontrada uma {p}-partição P₃-convexa.")
                ordem = {v: i for i, v in enumerate(grafo)}
                for i, parte in enumerate(partes, 1):
                    print(f"  Parte {i}: " + ", ".join(map(str, sorted(parte, key=ordem.__getitem__))))
    else:
        print("Vértices:", list(grafo))
        print("Arestas:", list(grafo.edges))
    if modo:
        try:
            _desenhar(tipo, g, h, titulo, partes, salvar=modo == 2)
        except (ImportError, OSError, RuntimeError, ValueError) as erro:
            print(f"Não foi possível concluir o desenho: {erro}")


def main(argv=None):
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limite-busca", type=float, default=10, metavar="SEGUNDOS",
                        help="Prazo de cada busca (padrão: 10 s). Use 0 para buscar sem prazo.")
    limite_busca = parser.parse_args(argv).limite_busca
    if not isfinite(limite_busca) or limite_busca < 0:
        parser.error("--limite-busca deve ser um número finito não negativo")
    try:
        catalogo = _ler_catalogo(RAIZ / "catalogo_grafos.json")
    except (OSError, ValueError) as erro:
        raise SystemExit(f"Erro em catalogo_grafos.json: {erro}") from erro
    produtos = tuple(PRODUTOS)
    print("Laboratório de convexidade P₃")
    try:
        while True:
            g = _escolher_fator("1. Definir G", "G", catalogo)
            h = _escolher_fator("2. Definir H (o prisma usa G e seu complemento)", "H", catalogo)
            tipo = produtos[_escolher("3. Definir o produto", produtos)]
            operacao = _escolher("Operação", OPERACOES)
            _executar(g, h, tipo, operacao, limite_busca)
    except (EOFError, KeyboardInterrupt):
        print("\nLaboratório encerrado.")


if __name__ == "__main__":
    main()
