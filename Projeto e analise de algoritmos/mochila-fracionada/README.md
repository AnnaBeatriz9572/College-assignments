# Mochila Fracionada — MidWest Logistics | Grupo 1

Aplicação em Python para selecionar remessas divisíveis e maximizar a importância transportada por um caminhão com limite de peso. Trabalho Integrador de Projeto e Análise de Algoritmos.

O algoritmo principal está em [`mochila/algoritmo.py`](mochila/algoritmo.py). Não utilizamos bibliotecas de otimização. Os dados são lidos de CSV externo, e o programa produz tabela no terminal, resultados verificáveis e relatório HTML com gráfico de barras.

## Executar em poucos passos

Requisito: **Python 3.10 ou superior**. Não é necessário instalar pacotes com `pip`. Código verificado com Python 3.12.16; o atalho `.bat` deve ser executado no Windows.

No Windows, extraia a pasta do ZIP, abra-a no VS Code e escolha **Terminal → New Terminal**. No terminal, já dentro da pasta `mochila-fracionada`, execute:

```powershell
py -3 main.py --capacidade 2200 --abrir
```

Se o comando `py` não existir, use `python` no lugar de `py -3`. No Linux/macOS, use `python3`. Também é possível dar dois cliques em `executar.bat` no Windows, depois de instalar o Python.

O programa exibe a tabela e abre um relatório no navegador. O relatório também pode ser aberto manualmente em `resultados/minha_execucao/relatorio.html`. Ele funciona sem internet e é uma saída da execução em Python; para alterar os dados ou a capacidade, execute o programa novamente.

### Escolher CSV, capacidade e pasta de saída

```powershell
py -3 main.py --csv dados/remessas.csv --capacidade 1500 --saida resultados/capacidade_1500 --abrir
py -3 main.py --csv dados/exemplo_manual.csv --capacidade 50 --saida resultados/manual --abrir
py -3 main.py --csv dados/remessas_medio.csv --capacidade 6500 --saida resultados/medio --abrir
py -3 main.py --help
```

Use `2200`, sem ponto de milhar, para representar dois mil e duzentos quilos. Uma capacidade decimal pode ser escrita como `1500.5` ou `1500,5`.

## Entradas e modelagem formal

Para cada remessa `i`, temos:

- `w_i > 0`: peso disponível, em kg;
- `v_i >= 0`: importância da remessa completa, em pontos;
- `x_i`: fração escolhida, entre `0` e `1`;
- `C >= 0`: capacidade do caminhão, em kg.

O objetivo é maximizar **Σ(v_i × x_i)**, sujeito a **Σ(w_i × x_i) ≤ C** e **0 ≤ x_i ≤ 1** para todas as remessas. As saídas são as frações escolhidas, os pesos transportados e a importância total.

A importância é proporcional à quantidade transportada: levar metade da remessa gera metade de sua importância. O valor não representa necessariamente dinheiro, e uma prioridade não é uma obrigação de atendimento.

### Formato do CSV

```csv
id,descricao,peso_kg,valor_importancia
R1,Produtos hospitalares Brasilia,800,1200
R2,Refrigerados Goiania,600,950
R3,Fertilizantes Rondonopolis,1200,1300
R4,Carga seca Dourados,500,500
R5,Bebidas Cuiaba,1000,900
```

Use UTF-8 com ou sem BOM, identificadores únicos, pesos positivos e importâncias não negativas. O leitor exige as quatro colunas indicadas; sua ordem pode variar. Descrições com vírgulas devem estar entre aspas. Valores `NaN`, infinitos, campos obrigatórios vazios e linhas incompletas são rejeitados com uma mensagem de erro.

Para CSV separado por ponto e vírgula, inclusive com vírgula decimal:

```powershell
py -3 main.py --csv dados/meu_arquivo.csv --separador ";" --capacidade 2200
```

Um CSV que contenha apenas o cabeçalho representa uma entrada vazia e gera totais zero. Capacidade zero também é aceita. O CSV de resultados sempre usa vírgula como separador e ponto decimal, independentemente do separador da entrada.

## Estratégia gulosa

1. Calcular a razão `v_i / w_i`, isto é, a importância por kg.
2. Ordenar as remessas por essa razão, em ordem decrescente.
3. Transportar cada remessa inteira enquanto houver espaço.
4. Se a remessa seguinte não couber inteira, transportar a fração que preenche a capacidade restante.
5. Registrar as remessas restantes com fração zero.

Empates preservam a ordem do CSV. Outras escolhas entre razões iguais podem gerar o mesmo valor ótimo. O resultado contém também as remessas não selecionadas para facilitar a conferência.

### Pseudocódigo

```text
MOCHILA_FRACIONADA(remessas, C):
    validar entrada
    ordenar remessas por (importância / peso), em ordem decrescente
    restante ← C
    resultado ← lista vazia
    para cada remessa na ordem calculada:
        peso_transportado ← mínimo(peso_da_remessa, restante)
        fração ← peso_transportado / peso_da_remessa
        importância_obtida ← fração × importância_da_remessa
        adicionar decisão ao resultado
        restante ← máximo(0, restante - peso_transportado)
    retornar decisões, soma dos pesos e soma das importâncias
```

### Por que a solução é válida e ótima?

**Validade:** cada passo retira no máximo o peso disponível da remessa e a capacidade restante. Portanto, as frações ficam entre zero e um e o caminhão respeita sua capacidade, salvo a tolerância numérica inerente à representação em ponto flutuante.

**Argumento de troca:** suponha que uma solução use algum peso de uma remessa com razão menor e deixe disponível peso de outra com razão maior. É possível trocar uma quantidade `δ` de kg da primeira pela mesma quantidade da segunda. O peso total fica igual e a importância varia em `δ × (razão_maior − razão_menor)`, que é não negativa. A troca é possível porque as remessas são divisíveis.

Repetindo a troca, obtemos uma solução na mesma ordem de prioridade do algoritmo, sem diminuir a importância. Como as importâncias são não negativas, carregar a quantidade disponível de maior razão também não piora o resultado quando há capacidade livre. Assim, o guloso alcança o valor ótimo do modelo fracionado. Em caso de importância zero, ocupar ou deixar livre o espaço correspondente pode produzir o mesmo valor ótimo.

## Demonstração com os dados do enunciado

Capacidade: **2.200 kg**.

| Ordem | Remessa | Importância/kg | Peso transportado | Fração | Importância obtida |
|---|---|---:|---:|---:|---:|
| 1 | R2 — Refrigerados | 1,5833 | 600 kg | 1 | 950,00 |
| 2 | R1 — Hospitalares | 1,5000 | 800 kg | 1 | 1.200,00 |
| 3 | R3 — Fertilizantes | 1,0833 | 800 kg | 2/3 | 866,67 |
| 4 | R4 — Carga seca | 1,0000 | 0 kg | 0 | 0,00 |
| 5 | R5 — Bebidas | 0,9000 | 0 kg | 0 | 0,00 |
| **Total** | | | **2.200 kg** | | **3.016,67** |

Após R2 e R1, restam `2200 − 600 − 800 = 800 kg`. R3 tem `1200 kg`; sua fração é `800/1200 = 2/3`. Sua contribuição é `1300 × 2/3`. A importância total exata desse exemplo é `9050/3`, aproximadamente `3016,666667` pontos.

O exemplo manual, com capacidade de 50 kg e razões 6, 5 e 4, transporta 10 kg de A, 20 kg de B e 20 kg de C: importância `60 + 100 + 80 = 240`.

## Testes e resultados reproduzíveis

Há três conjuntos de dados externos, incluindo o sugerido pelo professor e uma instância média sintética de **40 remessas**. Os relatórios prontos estão em `resultados/`.

| Cenário | Entrada | Remessas | Capacidade | Peso obtido | Importância obtida |
|---|---|---:|---:|---:|---:|
| Manual | `dados/exemplo_manual.csv` | 3 | 50 kg | 50 kg | 240,000000 |
| Enunciado | `dados/remessas.csv` | 5 | 2.200 kg | 2.200 kg | 3.016,666667 |
| Alteração de capacidade | `dados/remessas.csv` | 5 | 1.500 kg | 1.500 kg | 2.258,333333 |
| Médio | `dados/remessas_medio.csv` | 40 | 6.500 kg | 6.500 kg | 25.051,923077 |

Para reproduzir todos os cenários:

```powershell
py -3 reproduzir.py
```

Para executar os testes automatizados:

```powershell
py -3 -m unittest discover -s tests -v
```

São **23 testes**, incluindo casos de capacidade zero, excesso de capacidade disponível, pesos decimais, empates, CSV inválido, exportação e execução pela linha de comando. Um dos testes compara a solução gulosa com um oráculo independente que enumera vértices viáveis em **80 instâncias pequenas**, com semente fixa. Essa busca exponencial é usada somente na verificação; o programa principal executa o algoritmo guloso.

O registro da execução dos testes acompanha a entrega em `resultados/testes.txt`. Isso complementa a justificativa matemática; testar instâncias não substitui a prova de correção.

O conjunto médio foi gerado com semente 42. Para regenerá-lo:

```powershell
py -3 scripts/gerar_dados.py --quantidade 40 --semente 42 --saida dados/remessas_medio.csv
```

### Arquivos gerados por execução

| Arquivo | Conteúdo |
|---|---|
| `resultado.csv` | Todas as remessas, razão, fração, porcentagem, peso, importância e situação |
| `resultado.json` | Totais, decisões e identificação SHA-256 do CSV de entrada |
| `resumo.txt` | Tabela do terminal, totais e descrições |
| `grafico.svg` | Gráfico vetorial de porcentagem transportada por remessa |
| `relatorio.html` | Relatório visual para abrir no navegador, sem acesso à internet |

**A porcentagem do gráfico é relativa a cada remessa original**, e não ao peso total do caminhão. Os arquivos de uma mesma pasta são substituídos ao executar novamente; use `--saida` diferente para preservar outro cenário. O programa rejeita uma saída que sobrescreveria o próprio CSV de entrada.

## Complexidade

Considere `n` remessas e o modelo usual em que operações numéricas têm custo constante.

| Etapa | Tempo | Espaço adicional |
|---|---|---|
| Leitura e validação | O(n), se os campos têm tamanho limitado | O(n) |
| Ordenação por razão com `sorted` | O(n log n) no pior caso | O(n) |
| Seleção das frações | O(n) | O(n) para decisões |
| Soma e exportação de resultados | O(n), se os campos têm tamanho limitado | O(n) |
| **Total** | **O(n log n) no pior caso** | **O(n)** |

A leitura e a escrita também dependem do tamanho dos textos e dos arquivos, além do número de remessas. Esta implementação mantém as entradas, a lista ordenada e as decisões em memória; portanto, o espaço **não é O(1)**. A capacidade `C` não multiplica a complexidade como em uma tabela de programação dinâmica para mochila 0/1.

## Limitações e diferença para mochila 0/1

- A solução pressupõe cargas divisíveis em qualquer proporção. Na prática, isso pode representar lotes de unidades ou produtos a granel; não significa dividir fisicamente um equipamento ou medicamento.
- A importância deve crescer linearmente com a quantidade transportada.
- O modelo usa um caminhão e uma restrição de peso. Não otimiza trajetos, volume, incompatibilidade de produtos ou múltiplos caminhões.
- Prazos aparecem apenas no valor de importância. Entregas obrigatórias ou janelas de horário exigem novas restrições.
- A implementação usa `float`; arredondamentos mínimos são possíveis. Dados extremos que excedam a faixa numérica são rejeitados. Para exigência de precisão decimal exata, a representação numérica precisa ser adaptada.
- Se as cargas forem indivisíveis, ordenar por razão pode falhar. Exemplo: capacidade 50, itens `(peso, valor)` de `(10, 60)`, `(20, 100)` e `(30, 120)`. O guloso 0/1 escolhe os dois primeiros e obtém 160; escolher os dois últimos obtém 220. No problema fracionado, a solução vale 240.

## Organização do código

| Caminho | Responsabilidade |
|---|---|
| `main.py` | Entrada do programa |
| `mochila/algoritmo.py` | Modelos, validação numérica e algoritmo guloso |
| `mochila/arquivos.py` | Leitura e validação do CSV |
| `mochila/cli.py` | Argumentos e coordenação da execução |
| `mochila/relatorios.py` | Tabela, arquivos de resultado e visualização |
| `dados/` | Dados externos usados nas demonstrações |
| `resultados/` | Resultados reais dos cenários e registro de testes |
| `tests/test_projeto.py` | Testes e oráculo de verificação |
| `scripts/gerar_dados.py` | Geração reproduzível do conjunto médio |
| `reproduzir.py` | Reexecução dos quatro cenários da entrega |
| `docs/guia_demonstracao.md` | Sequência sugerida para a demonstração do programa |

## Versionamento e publicação

A pasta entregue contém um repositório Git inicializado na branch `main`. Não há remoto nem commit inicial. Se o Git estiver instalado, após revisar os arquivos, configure sua identidade **neste repositório** e crie o primeiro commit:

```powershell
git config user.name "SEU NOME"
git config user.email "SEU EMAIL DO GITHUB"
git add .
git commit -m "Implementa mochila fracionada e documenta resultados"
```

Crie um repositório **público e vazio**, sem README automático, em sua conta do GitHub. Substitua `SEU_USUARIO` e `SEU_REPOSITORIO` pelos nomes reais:

```powershell
git remote add origin https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
git push -u origin main
```

Esses comandos de publicação são instruções para a equipe; o projeto não foi publicado automaticamente. Caso uma ferramenta de extração descarte a pasta `.git`, execute `git init -b main` antes dos comandos acima.

## Vídeo e participação

**Vídeo no YouTube: pendente de produção e publicação.** Depois da publicação, substituir este aviso pelo link real.

**Integrantes e contribuições: a equipe deve preencher os nomes e as atividades efetivamente realizadas.** Não foram presumidos autores nem participações. Todos devem compreender a implementação e participar da produção e da explicação, conforme o enunciado.

O enunciado exige vídeo de 8 a 12 minutos, execução real, pelo menos dois conjuntos de dados, análise de complexidade e referências. Narração por inteligência artificial é permitida. O guia em `docs/guia_demonstracao.md` ajuda a organizar a gravação. Não existe vídeo gerado neste repositório.

## Referências

1. **Trabalho Integrador — Projeto e Análise de Algoritmos**, enunciado fornecido pela disciplina, seção Grupo 1 — Mochila Fracionada e requisitos gerais. Fonte dos cinco dados de `remessas.csv`.
2. **Washington State University.** *Fractional Knapsack Problem exhibits Greedy Choice Property*. Material de aula com argumento de troca. <https://eecs.wsu.edu/~cook/aa/lectures/l9/node6.html>. Acesso em 2 dez. 2026.
3. **Python Software Foundation.** *csv — CSV File Reading and Writing*. Documentação do Python 3.12. <https://docs.python.org/3.12/library/csv.html>. Acesso em 2 dez. 2026.
4. **Python Software Foundation.** *Sorting Techniques*. Documentação do Python 3.12. <https://docs.python.org/3.12/howto/sorting.html>. Acesso em 2 dez. 2026.

Os dados médios são sintéticos, com geração documentada no projeto, e não representam operações reais de uma empresa. A implementação foi preparada com apoio de inteligência artificial; a equipe deve revisar, adaptar e compreender o código antes da entrega.
