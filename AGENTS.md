# Boas práticas do projeto

- Consulte o [acervo de funções](acervo/funcoes.md) antes de implementar funções ou scripts. Reutilize as operações existentes quando elas já atendem à necessidade e atualize o acervo quando a interface pública mudar.
- Use as referências em `referencias-importantes/` para conferir definições matemáticas. Ao introduzir uma convenção de representação, registre-a junto à função correspondente.
- Mantenha a construção de grafos, a visualização e os exemplos executáveis em seus respectivos módulos. Use NetworkX para as operações de grafos e Matplotlib para os desenhos.
- Preserve os rótulos e os vértices isolados quando a definição do produto os exigir. Ao alterar um construtor, confira o conjunto de vértices e a regra de adjacência em um exemplo pequeno.
- Mantenha os exemplos executáveis a partir da raiz com a `.venv` ativa. Atualize o README ao alterar comandos e mantenha a gravação de figuras como opção explícita.
