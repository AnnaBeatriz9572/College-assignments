# Como abrir no seu computador

1. Baixe o ZIP e escolha **Extrair tudo** no Windows. Extraia a pasta `mochila-fracionada` para o local desejado, por exemplo, `C:\Anna\Projetos\mochila-fracionada`. Execute a partir da pasta extraída, não de dentro do ZIP.
2. Abra o VS Code, escolha **File → Open Folder** e selecione essa pasta.
3. Abra **Terminal → New Terminal**.
4. Confira se há Python instalado: `py -3 --version`. É necessário Python 3.10 ou superior. Se `py` não existir, tente `python --version` e use `python` nos comandos seguintes.
5. Execute o programa:

```powershell
py -3 main.py --capacidade 2200 --abrir
```

O relatório será aberto no navegador e a tabela aparecerá no terminal. Não é necessário instalar bibliotecas. Com o Python disponível, você também pode abrir `executar.bat` com dois cliques.

Para testar outra capacidade:

```powershell
py -3 main.py --capacidade 1500 --saida resultados/capacidade_1500 --abrir
```

Para verificar o código:

```powershell
py -3 -m unittest discover -s tests -v
```

Para reexecutar todos os exemplos:

```powershell
py -3 reproduzir.py
```

O resultado padrão deve ter **2.200 kg transportados e 3.016,67 pontos de importância**. Em `resultados/enunciado_2200kg/relatorio.html` já existe um relatório dessa execução. Abra esse arquivo para ver o visual mesmo antes de executar o Python.

O README contém a explicação do algoritmo, a prova de correção, os exemplos, a complexidade e os passos para publicar no GitHub. No GitHub, este projeto é uma subpasta de `AnnaBeatriz9572/College-assignments`; use o Git do repositório principal. A equipe ainda deve preencher os nomes e as contribuições reais dos integrantes e inserir o link do vídeo após a publicação no YouTube.
