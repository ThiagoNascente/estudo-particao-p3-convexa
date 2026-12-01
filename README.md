# Partições P₃-convexas em grafos produto

Este projeto estuda o problema da **p-partição P₃-convexa em grafos produto**. Dado um grafo e um inteiro positivo `p`, o problema consiste em determinar se seus vértices podem ser divididos em `p` partes não vazias, cada uma P₃-convexa. Um conjunto é P₃-convexo quando todo vértice fora dele tem no máximo um vizinho no conjunto.

## Maturidade do projeto

O projeto implementa a construção e o desenho dos produtos **cartesiano, direto, forte, corona e lexicográfico**, além do **prisma complementar**. Os desenhos em Matplotlib usam uma grade para os produtos cartesiano, direto, forte e lexicográfico, cópias em torno do grafo-base para o corona e duas colunas com emparelhamento para o prisma complementar. Os validadores de convexidade P₃ verificam conjuntos e partições fornecidas, com exemplos testados para os seis produtos.

O laboratório executa a [busca exata de uma p-partição P₃-convexa](acervo/busca_particao_p3.md). Nos desenhos de uma partição dada ou encontrada, vértices da mesma parte recebem o mesmo número.

O [acervo de funções](acervo/funcoes.md) descreve as operações disponíveis e como chamá-las.

## Laboratório interativo

Abra o terminal na pasta do projeto e use o comando do seu sistema. O lançador cria ou reutiliza a `.venv`, instala os requisitos e prepara `sandbox/` para as imagens exportadas. Você precisa de Python 3.11 ou superior com `venv` e `pip`. Para abrir janelas de plot, use uma sessão gráfica com um backend do Matplotlib, como TkAgg com Tk instalado.

**Windows (PowerShell)**

```powershell
.\laboratorio.cmd
```

**Linux**

```bash
sh ./laboratorio.sh
```

O laboratório começa pela classe de `G`. Escolha **Ciclo**, **Caminho**, **Completo** ou **Personalizado**. Para as três primeiras classes, informe a ordem, ou seja, o número de vértices. Ciclos precisam de pelo menos três vértices. Caminhos e completos aceitam ordens a partir de um. Em seguida, escolha a classe e a ordem de `H` da mesma forma. Para **Personalizado**, selecione um grafo cadastrado pelo nome.

Depois de definir os fatores, escolha a construção e a operação. O prisma usa `G` e seu complemento. No teste de conjunto, digite os IDs mostrados no terminal separados por espaços. No teste de partição, use `|` para separar as partes, como `1 2 | 3 4`. Ao final, escolha resposta, resposta com plot ou resposta com plot e PNG. Cada PNG é salvo em sua própria subpasta de `sandbox/`. Em partições válidas, os números no interior dos vértices indicam as partes.

### Catálogo de grafos

O [catalogo_grafos.json](catalogo_grafos.json) é reservado para grafos personalizados e começa vazio (`{}`). Adicione uma entrada e reinicie o laboratório para que ela apareça ao escolher **Personalizado** em `G` ou `H`. Para obter `P6`, por exemplo, escolha **Caminho** e informe `6`.

### Como testar um grafo personalizado

1. Prepare a **matriz de adjacência** e anote a ordem dos vértices nas linhas e colunas. O laboratório trabalha com grafos simples e não direcionados, então a matriz deve ser quadrada, simétrica, com valores `0` ou `1` e diagonal zerada. Se pedir a alguém para cadastrar o grafo, envie a matriz e a ordem dos vértices.
2. Copie os rótulos, na mesma ordem, para `vertices`. Para cada `1` acima da diagonal, acrescente em `arestas` o par formado pelos rótulos da linha e da coluna. Inclua em `vertices` também os rótulos dos vértices isolados.
3. Adicione a entrada ao [catálogo](catalogo_grafos.json), dentro das chaves externas. Escolha um nome único. Se já houver uma entrada, separe a nova com uma vírgula.

Por exemplo, esta matriz na ordem `a`, `b`, `c`, `d` descreve um triângulo e o vértice isolado `d`.

```text
0 1 1 0
1 0 1 0
1 1 0 0
0 0 0 0
```

```json
"triangulo_com_isolado": {
  "familia": "personalizado",
  "vertices": ["a", "b", "c", "d"],
  "arestas": [["a", "b"], ["a", "c"], ["b", "c"]]
}
```

Use rótulos de texto ou inteiros, todos únicos. O [construtor do laboratório](laboratorio.py) lê essa entrada e monta o grafo automaticamente. Depois de salvar o catálogo, reinicie com `laboratorio.cmd` no Windows ou `sh ./laboratorio.sh` no Linux. Escolha **Personalizado** para `G` ou `H` e selecione `triangulo_com_isolado`. Para conferir a construção antes de testar convexidade, selecione **Só explorar o grafo** e **Somente resposta** para ver os vértices e as arestas no terminal.

### Experimentos sugeridos

| Experimento sugerido | `p` | Resultado esperado |
| --- | ---: | --- |
| Cartesiano de `C4` e `C3` | 2 | Existe partição |
| Direto de `C3` e `K2` | 2 | Existe partição |
| Forte de `C6` e `K2` | 6 | Existe partição |
| Lexicográfico de `C6` e `C3` | 9 | Existe partição |
| Corona de `C4` e `C3` | 2 | Existe partição |
| Prisma complementar de `C5` | 2 | Existe partição |
| Forte de `K2` e `K2` | 2 | Não existe partição |

Para experimentar a validação manual, escolha `P3` e `K2` com o produto cartesiano. Nesse caso, `1 3 5 | 2 4 6` é uma partição P₃-convexa e `1 5` é um conjunto que não é P₃-convexo. `Ctrl+C` encerra o laboratório.

### Tempo de busca

O laboratório tenta primeiro construir uma solução por distâncias. Quando precisa fazer a busca exata, usa um limite de 10 segundos por padrão. Ao atingir esse limite, informa que a busca foi inconclusiva e retorna ao menu ao terminar a operação atual. Para configurar o prazo, passe `--limite-busca` ao lançador. O valor `0` permite buscar sem prazo.

```powershell
.\laboratorio.cmd --limite-busca 30
```

```bash
sh ./laboratorio.sh --limite-busca 30
```

## Ambiente virtual

Use Python 3.11 ou superior e abra o terminal na pasta raiz do projeto, onde está o `requirements.txt`. Os comandos a seguir criam o ambiente virtual `.venv` e o ativam no terminal atual.

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Windows (Prompt de Comando)

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
```

### Linux (Bash ou Zsh)

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Crie a `.venv` uma vez. Ao abrir outro terminal, execute novamente o comando de ativação correspondente.

## Comandos com a venv ativa

Execute os comandos abaixo na raiz do projeto. Eles são os mesmos no Windows e no Linux.

```text
python -m pip install -r requirements.txt
python gerar_produtos.py
python -m unittest teste.teste_convexidade_p3
python -m teste.gerar_desenhos
```

`gerar_produtos.py` imprime os vértices e as arestas dos seis exemplos. Em um ambiente gráfico, o teste em `teste/gerar_desenhos.py` usa fatores cíclicos e abre uma janela interativa do Matplotlib para cada produto, sem gravar arquivos. Feche as seis janelas para voltar ao terminal.

Para exibir os desenhos e gravar os seis PNGs em `desenhos/`, use `--salvar`. Para gravar em outra pasta sem abrir janelas, indique o caminho e acrescente `--sem-exibir`. Os PNGs de mesmo nome na pasta escolhida são atualizados.

```text
python -m teste.gerar_desenhos --salvar
python -m teste.gerar_desenhos --salvar desenhos_teste --sem-exibir
```

### Teste visual de partições P₃-convexas

```text
python -m teste.visualizar_particoes_p3
```

O comando valida seis partições conhecidas e abre uma figura por produto. O título mostra `p`, e o número dentro de cada vértice identifica sua parte. Os exemplos do cartesiano, direto, corona e prisma complementar usam `p = 2`. O forte usa `p = 6` e o lexicográfico usa `p = 9`.

Quando terminar, execute `deactivate` para sair do ambiente virtual.
