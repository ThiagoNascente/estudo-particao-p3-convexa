# Busca exata de uma p-partição P₃-convexa

Centeno et al. definem um conjunto P₃-convexo pela condição de que, para todo caminho `u–v–w` com as duas pontas no conjunto, o vértice do meio também pertence ao conjunto. O caminho pode ter uma aresta entre as pontas. Portanto, o teste equivalente é verificar se cada vértice externo tem no máximo um vizinho no conjunto. Uma p-partição exige exatamente `p` partes P₃-convexas, não vazias, disjuntas e com união igual a `V(G)`. [Centeno et al., p. 2 do PDF e Teorema 2.1](<../referencias-importantes/Centeno - Convex Partitions of Graphs induced by Paths of Order Three.pdf>)

A decisão é NP-completa mesmo para grafos split, segundo o Teorema 2.1. O manuscrito do SBPO 2026 fornecido no projeto demonstra NP-completude para produtos cartesiano e forte de fatores split não triviais. A busca abaixo é exata e tem pior caso exponencial.

## Retrocesso com eliminação de simetrias

1. Rejeite `p < 1` ou `p > n`, com `n = |V(G)|`. Para `1 ≤ p ≤ n`, os extremos `p = 1` e `p = n` têm resposta imediata. Para `p = 2`, o critério equivale a encontrar um corte entre duas partes não vazias cujas arestas formam um emparelhamento.
2. Fixe uma ordem de vértices, começando pelos de maior grau como heurística. Numere as partes pela ordem em que são abertas. Ao escolher uma parte para o próximo vértice, tente as partes já abertas e, se ainda couber, somente a próxima parte nova. Isso evita explorar permutações dos nomes das partes.
3. Mantenha, para cada vértice `v` e cada parte `i`, a quantidade de vizinhos de `v` já atribuídos a `i`. Ao colocar `u` na parte `i`, atualize apenas os contadores dos vizinhos de `u` e registre as alterações para desfazê-las ao retroceder.
4. Se um contador de `v` para a parte `i` chegar a dois, a solução exige que `v` também pertença a `i`. Se `v` já estiver em outra parte, descarte o ramo. Se `v` estiver sem parte, fixe `i` como sua única opção e descarte o ramo caso outra parte também passe a exigir `v`. Ao chegar à vez de um vértice com parte exigida, tente somente essa parte.
5. Descarte ramos com menos vértices restantes do que partes por abrir. Ao atribuir todos os vértices, aceite se exatamente `p` partes tiverem sido abertas. A atribuição encontrada fornece um certificado que pode ser conferido com `eh_particao_p3_convexa`.

A regra do passo 4 vale para qualquer conclusão da atribuição parcial. Assim, nenhuma poda elimina uma solução possível. Qualquer partição válida pode ser renumerada pela ordem de abertura, então a restrição do passo 2 preserva pelo menos um caminho para ela. Numa folha que passa pelos testes, nenhum vértice tem dois vizinhos em uma parte diferente da sua, o que garante a convexidade de todas as partes.

Sem as podas, há `S(n, p)` partições completas em `p` blocos, onde `S` é o número de Stirling de segunda espécie. A árvore pode ter até `Σₖ₌₀ⁿ Σᵢ₌₀ᵖ S(k, i)` estados parciais. Cada tentativa atualiza `O(grau(u) + 1)` entradas, contando o controle da atribuição e o desfazimento. Os contadores esparsos guardam somente valores positivos, com no máximo `O(min(np, m))` entradas simultâneas. Para candidatos já construídos, `eh_particao_p3_convexa` verifica uma partição válida em `O(n + m)` esperado com conjuntos hash, pois os blocos disjuntos fazem cada vértice ser percorrido uma vez e cada aresta ser examinada no máximo duas vezes.

## Implementação

`encontrar_particao_p3_convexa` tenta primeiro uma coloração gulosa em que vértices da mesma cor estão a distância pelo menos três. Cada classe é P₃-convexa, pois dois vizinhos do mesmo vértice estão a distância no máximo dois. É possível dividir essas classes até chegar a `p` partes, já que seus subconjuntos preservam a distância. Se a coloração gulosa não produzir uma solução, o retrocesso exato usa uma pilha explícita. O parâmetro opcional `limite_segundos` distingue uma busca interrompida (`TimeoutError`) de uma busca que provou a inexistência (`None`). No laboratório, a partição encontrada é passada ao plotador, que rotula cada vértice com o número de sua parte.
