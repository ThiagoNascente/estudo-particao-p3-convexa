# Acervo de funções

## Construção de grafos

As funções de `produtos_grafos.py` recebem grafos simples, não direcionados e sem laços, e devolvem um `networkx.Graph`.

| Função | Para que serve |
| --- | --- |
| `produto_cartesiano(g, h)` | Liga pares com uma coordenada fixa e uma aresta na outra. |
| `produto_direto(g, h)` | Liga pares que percorrem uma aresta em cada fator. |
| `produto_forte(g, h)` | Reúne as arestas dos produtos cartesiano e direto. |
| `produto_corona(g, h)` | Liga cada vértice `u` de `g` a todos os vértices de sua cópia de `h`. A base usa `(0, u)` e as cópias usam `(1, u, v)`. |
| `produto_lexicografico(g, h)` | Substitui cada vértice de `g` por uma cópia de `h` e une completamente as cópias ligadas por uma aresta de `g`. |
| `prisma_complementar(g)` | Emparelha a camada `(0, u)` de `g` com a camada `(1, u)` de seu complemento. |

Os produtos cartesiano, direto, forte e lexicográfico usam vértices `(u, v)` com `u` em `g` e `v` em `h`.

## Convexidade P₃

| Função em `convexidade_p3.py` | Para que serve |
| --- | --- |
| `eh_p3_convexo(g, vertices)` | Verifica se os vértices pertencem ao grafo e se todo vértice externo tem no máximo um vizinho no conjunto. O conjunto vazio é convexo. |
| `eh_particao_p3_convexa(g, partes, p=None)` | Verifica se as partes são P₃-convexas, não vazias, disjuntas e cobrem todo o grafo. Com `p` informado, exige exatamente esse número de partes. |
| `encontrar_particao_p3_convexa(g, p)` | Procura uma partição em exatamente `p` blocos e devolve a lista de conjuntos encontrada ou `None`. |

O [plano da busca exata](busca_particao_p3.md) descreve a enumeração e as podas para encontrar uma partição.

## Visualização e exportação

As funções de desenho em `plotar_produtos.py` retornam um eixo do Matplotlib. Aceitam um eixo existente em `ax`, um `titulo` e `rotulos=False` para ocultar os rótulos dos vértices. Para exibir as figuras em janelas, chame `matplotlib.pyplot.show()` após os desenhos.

Passe `partes=` com os blocos da partição para colorir os vértices por parte. O plotador valida a P₃-convexidade no grafo produto, rejeita partições inválidas com `ValueError` e numera as partes na legenda na ordem fornecida.

| Função | Para que serve |
| --- | --- |
| `plotar_produto_em_grade(g, h, tipo, ...)` | Desenha uma linha por vértice de `g` e uma coluna por vértice de `h`. As arestas que mudam as duas coordenadas são retas. Os tipos são `cartesiano`, `direto`, `forte` e `lexicografico`. |
| `plotar_produto_corona(g, h, ...)` | Exibe as cópias de `h` ao redor do grafo-base. |
| `plotar_prisma_complementar(g, ...)` | Alinha `g` e seu complemento em duas colunas e destaca o emparelhamento. |
| `salvar_desenho(ax, arquivo, dpi=180)` | Grava a figura inteira que contém o eixo, cria as pastas necessárias e retorna o caminho usado. Um caminho sem extensão recebe `.png`. |

```python
import networkx as nx

from plotar_produtos import plotar_produto_em_grade, salvar_desenho

eixo = plotar_produto_em_grade(nx.cycle_graph(4), nx.cycle_graph(3), "forte")
salvar_desenho(eixo, "desenhos/forte.png")
```

## Scripts de exemplo

- `gerar_produtos.py` imprime os vértices e as arestas dos seis grafos. A função `mostrar(nome, grafo)` imprime os dados de um grafo.
- `teste/gerar_desenhos.py` monta os exemplos com ciclos e oferece exibição interativa e gravação opcional. Os comandos estão no [README](../README.md#comandos-com-a-venv-ativa).
- `teste/visualizar_particoes_p3.py` exibe os seis exemplos coloridos. A função `desenhar_exemplos()` devolve os eixos por nome de produto para inspeção ou exportação.
- `laboratorio.py` começa na escolha de `G`. Lê as opções de `G` e `H` no `catalogo_grafos.json`, que aceita famílias parametrizadas ou grafos personalizados descritos por vértices e arestas. Os lançadores `laboratorio.cmd` e `laboratorio.sh` preparam a `.venv` e a pasta local `sandbox/`.
