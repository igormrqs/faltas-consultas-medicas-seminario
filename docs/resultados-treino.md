# Registro dos experimentos

Execuções em 12/12/2026 com Python 3.11.18, pandas 2.2.3, scikit-learn 1.8.0, NumPy 2.3.5, SciPy 1.17.1 e Matplotlib 3.10.8. A referência original e o notebook revisado foram executados com o teste bloqueado. Depois da aprovação de Igor e Artur, as sete células do notebook revisado rodaram em kernel Jupyter local, incluindo a avaliação final e quatro gráficos.

A reexecução realizada por Igor no Google Colab reproduziu as sete células, os quatro gráficos e todos os indicadores finais reportados abaixo com o mesmo notebook. O arquivo exportado registrou Python 3.13.18, pandas 2.2.3, scikit-learn 1.8.0, NumPy 2.4.6, SciPy 1.16.3 e Matplotlib 3.10.0.

## Qualidade e partição

- 110.527 agendamentos, 14 colunas, zero nulos explícitos, zero duplicatas completas e zero IDs de consulta repetidos.
- Excluímos 1 idade negativa e 5 antecedências negativas, totalizando 110.521 consultas válidas.
- Treino: 88.226 consultas de 49.838 pacientes. Teste: 22.295 consultas de 12.460 pacientes. Nenhum paciente ou ID de consulta aparece nos dois conjuntos.
- A proporção de faltas no treino é 20,14%.

## Exploração do treino

| Faixa de antecedência | Consultas | Faltas (%) |
|---|---:|---:|
| Mesmo dia | 30.773 | 4,63 |
| 1–7 dias | 25.615 | 23,86 |
| 8–30 dias | 23.542 | 31,79 |
| 31+ dias | 8.296 | 33,15 |

| Faixa de idade | Consultas | Faltas (%) |
|---|---:|---:|
| 0–17 | 21.855 | 21,99 |
| 18–39 | 25.435 | 23,30 |
| 40–59 | 24.068 | 18,53 |
| 60+ | 16.868 | 15,29 |

As faltas se concentram proporcionalmente nas consultas marcadas com mais antecedência. Por idade, a maior taxa foi de 18 a 39 anos. As diferenças são descritivas.

## Validação cruzada dos modelos iniciais

| Modelo | AP média | Desvio AP | Precisão | Recall | F1 | Acurácia |
|---|---:|---:|---:|---:|---:|---:|
| Referência | 0,2014 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,7986 |
| Logística | 0,3033 | 0,0041 | 0,3223 | 0,5355 | 0,4024 | 0,6796 |
| Árvore | 0,3113 | 0,0047 | 0,2853 | 0,9078 | 0,4342 | 0,5235 |

A referência é `DummyClassifier(strategy='prior')`. O resultado do modelo árvore inicial corresponde à profundidade máxima 5 e folha mínima padrão de 1. Todas as médias vêm das mesmas cinco rodadas agrupadas por paciente. A AP mede a qualidade do ranking na classe falta.

## Ajuste de hiperparâmetros no treino

| Modelo | Configuração | AP média |
|---|---|---:|
| Logística | C = 0,1 | 0,303760 |
| Logística | C = 1 | 0,303306 |
| Logística | C = 10 | 0,303241 |
| Árvore | Profundidade 3, folha 50 | 0,305893 |
| Árvore | Profundidade 3, folha 200 | 0,306008 |
| Árvore | Profundidade 5, folha 50 | 0,311586 |
| Árvore | Profundidade 5, folha 200 | 0,310300 |
| Árvore | Profundidade 9, folha 50 | 0,320382 |
| Árvore | Profundidade 9, folha 200 | 0,321311 |
| Árvore | Sem limite fixo de profundidade, folha 50 | 0,330552 |
| Árvore | Sem limite fixo de profundidade, folha 200 | **0,331013** |

A árvore escolhida teve desvio de AP de 0,004510 (dispersão entre as rodadas). A árvore com profundidade 3 e mínimo 50 ficou cerca de 2,51 pontos percentuais abaixo. Os três valores de C produziram desempenhos próximos.

A implementação original, reproduzida antes da revisão, registrou AP inicial de 0,2014, 0,3084 e 0,3352 para referência, logística e árvore. A melhor busca original atingiu 0,345069. O resultado revisado de validação foi cerca de 1,41 ponto percentual menor. As duas versões diferem nos atributos e no pré-processamento da árvore. A comparação quantifica o desempenho de cada implementação e o custo observado de adotar o desenho operacional, sem isolar o efeito de um atributo.

## Avaliação final

| Métrica | Teste |
|---|---:|
| AP da árvore | **0,3261** |
| AP da referência de score constante | 0,2038 |
| Precisão | 29,24% |
| Recall | 87,65% |
| F1 | 43,86% |
| Acurácia | 54,26% |

| Classe real ↓ / prevista → | Compareceu | Faltou |
|---|---:|---:|
| Compareceu | 8.114 | 9.637 |
| Faltou | 561 | 3.983 |

Foram 10.198 erros em 22.295 consultas (45,74%). O modelo marcou 13.620 como faltas, das quais 3.983 de fato faltaram. Uma referência que previsse comparecimento sempre teria 79,62% de acurácia e recall zero para faltas. A AP favoreceu a árvore como ranking, mas o volume de alertas incorretos tornou o corte de 0,5 pouco seletivo. O corte permanece fixo na análise.

### Onde a árvore errou

| Antecedência | FP / comparecimentos | Taxa FP | FN / faltas | Taxa FN | Erro total |
|---|---:|---:|---:|---:|---:|
| Mesmo dia | 0 / 7.422 | 0,00% | 367 / 367 | 100,00% | 4,71% |
| 1–7 dias | 4.407 / 4.909 | 89,77% | 135 / 1.661 | 8,13% | 69,13% |
| 8–30 dias | 3.881 / 4.013 | 96,71% | 41 / 1.841 | 2,23% | 67,00% |
| 31+ dias | 1.349 / 1.407 | 95,88% | 18 / 675 | 2,67% | 65,66% |

| Idade | FP / comparecimentos | Taxa FP | FN / faltas | Taxa FN | Erro total |
|---|---:|---:|---:|---:|---:|
| 0–17 | 2.133 / 4.332 | 49,24% | 195 / 1.191 | 16,37% | 42,15% |
| 18–39 | 2.602 / 4.970 | 52,35% | 176 / 1.494 | 11,78% | 42,98% |
| 40–59 | 2.690 / 4.807 | 55,96% | 116 / 1.197 | 9,69% | 46,74% |
| 60+ | 2.212 / 3.642 | 60,74% | 74 / 662 | 11,18% | 53,11% |

No mesmo dia, a taxa total de erro foi baixa porque poucos faltaram, mas nenhuma das 367 faltas foi detectada. De 1 a 7 dias ocorreu o maior volume de falsos positivos. De 8 a 30 dias ocorreu a maior proporção de falsos positivos entre quem compareceu. Por idade, 60+ apresentou a maior taxa de falsos positivos e 0–17 a maior taxa de falsos negativos. Idade não é preditor da árvore. Esses recortes descrevem desempenho observado e não explicam sua causa.

O resultado se refere à amostra histórica de Vitória e a pacientes separados por ID dentro dela. A avaliação não mediu o efeito de enviar lembretes nem desempenho em outros períodos ou locais.
