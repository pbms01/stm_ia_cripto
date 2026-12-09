# Planilha da casoteca

Exportação em CSV das fichas, gerada por `scripts/gera_casoteca.py` a partir dos arquivos JSONL da pasta acima, que são a versão de referência.

| Arquivo | Conteúdo |
| --- | --- |
| `casos.csv` | 27 linhas (IA01 a IA18 e CR01 a CR09) e 24 colunas: tipo de problema, fato, papel da tecnologia, tese, capitulação, solução, fundamento, pena, prova técnica, ponto para análise, normas, tópicos do curso, identificação do processo, fonte, verificação e pendências |
| `reserva_e_contrastes.csv` | 4 casos vizinhos (R01 a R04): fraudes de investimento sem cripto ou fora da Justiça Militar, usados para traçar a competência |
| `metodo.csv` | Objetivo, tribunais, fontes, leitura, aprofundamento dirigido, critério de exclusão, cobertura e limites |

Datas em dd/mm/aaaa, ou mês/ano quando o levantamento só registrou o mês. Células que começariam por `=`, `+`, `-` ou `@` levam apóstrofo à frente, para não serem lidas como fórmula.
