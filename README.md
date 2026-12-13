# Faltas a consultas médicas

Igor Marques e Artur Dantas · Bases 5, Ciência de Dados, UnDF · apresentação em 16/12/2026.

O projeto estuda se dados disponíveis ao marcar uma consulta permitem ordenar agendamentos históricos de Vitória (ES) pelo risco de falta. No teste, a árvore obteve AP de **0,3261**, ante **0,2038** da referência constante. Com score acima de 0,5, identificou 87,65% das faltas e gerou 9.637 falsos positivos.

## Executar o notebook

1. Baixe o arquivo original conforme o [guia de dados](data/README.md).
2. Use [Abrir no Colab pelo GitHub](https://colab.research.google.com/github/igormrqs/faltas-consultas-medicas-seminario/blob/main/faltas_consultas.ipynb). O repositório é privado. Para carregar o arquivo do GitHub, a conta precisa ter acesso ao repositório e autorizar o Colab. Se preferir fazer upload manual, baixe [faltas_consultas.ipynb](faltas_consultas.ipynb) e abra pelo menu **Arquivo → Fazer upload de notebook**.
3. Guarde `archive.zip` em **Meu Drive → faltas-consultas** ou adicione o ZIP no painel **Arquivos** da sessão. Clique em **Ambiente de execução → Executar tudo** e autorize o Drive se solicitado. Se o notebook não encontrar o arquivo, a primeira célula oferece o upload manual. Para usar Jupyter local, instale `pip install -r requirements.txt` e coloque o ZIP na pasta `data/`.

A avaliação final já está habilitada com a configuração aprovada. A execução integral foi verificada em Jupyter local e no Google Colab. O verificador `python scripts/validar_treino.py` executa apenas as células de treino e ignora a célula de teste.

## Evidências

- [Resultados de validação e teste](docs/resultados-treino.md)

Para enviar pelo AVA, confirme que o professor consegue abrir o notebook com acesso de leitura. O repositório é privado e o notebook pode ser compartilhado separadamente no Colab. O ZIP fica fora dos arquivos compartilhados.
