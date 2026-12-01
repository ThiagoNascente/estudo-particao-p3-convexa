# Partições P₃-convexas em grafos produto

Este projeto estuda o problema da **p-partição P₃-convexa em grafos produto**. Dado um grafo e um inteiro positivo `p`, o problema consiste em determinar se seus vértices podem ser divididos em `p` partes não vazias, cada uma P₃-convexa. Um conjunto é P₃-convexo quando todo vértice fora dele tem no máximo um vizinho no conjunto.

## Maturidade do projeto

O projeto está na fase de consolidação dos scripts que constroem e desenham os grafos. A implementação em NetworkX contempla os produtos **cartesiano, direto, forte, corona e lexicográfico**, além do **prisma complementar**. Os desenhos em Matplotlib usam uma grade para os produtos cartesiano, direto, forte e lexicográfico, cópias em torno do grafo-base para o corona e duas colunas com emparelhamento para o prisma complementar. A implementação de algoritmos para decidir a p-partição P₃-convexa é uma etapa futura.

O [acervo de funções](acervo/funcoes.md) descreve as operações disponíveis e como chamá-las.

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
python -m teste.gerar_desenhos
```

`gerar_produtos.py` imprime os vértices e as arestas dos seis exemplos. Em um ambiente gráfico, o teste em `teste/gerar_desenhos.py` usa fatores cíclicos e abre uma janela interativa do Matplotlib para cada produto, sem gravar arquivos. Feche as seis janelas para voltar ao terminal.

Para exibir os desenhos e gravar os seis PNGs em `desenhos/`, use `--salvar`. Para gravar em outra pasta sem abrir janelas, indique o caminho e acrescente `--sem-exibir`. Os PNGs de mesmo nome na pasta escolhida são atualizados.

```text
python -m teste.gerar_desenhos --salvar
python -m teste.gerar_desenhos --salvar desenhos_teste --sem-exibir
```

Quando terminar, execute `deactivate` para sair do ambiente virtual.
