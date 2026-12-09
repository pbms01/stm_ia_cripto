# stm_ia_cripto

Repositório de pesquisa do curso de 12 horas sobre inteligência artificial e blockchain para ministros do STM, juízes da Justiça Militar e servidores. Reúne a casoteca de processos da Justiça Militar levantada nos autos e as referências normativas e jurisprudenciais que a acompanham.

| Pasta | Conteúdo |
| --- | --- |
| `casoteca/` | 27 fichas de caso (18 de IA e 9 de criptoativos e blockchain) e 4 de reserva e contraste, em JSONL, CSV e Markdown, com índice, método e lacunas |
| `referencias/` | Precedentes sobre competência e tipo nas fraudes com criptoativos (STF, STJ, TJDFT, TJMG, JF) e normas sobre IA no Judiciário e ativos virtuais, cada um com a situação da verificação |
| `textos/` | Íntegra em texto das peças de 32 casos (208 peças: denúncia, defesa, alegações finais, sentença, recursos, pareceres e acórdãos), com manifesto e identificadores pessoais mascarados |
| `scripts/` | `gera_casoteca.py`, que refaz índice, planilha e fichas em Markdown a partir do JSONL, e `mascara_identificadores.py`, que mascara CPF, RG, endereço e outros identificadores nas peças, e `anonimiza_saude.py`, que desvincula e suprime dados de saúde de ofendido (usado no IA22) |

As fichas omitem nomes de partes, advogados e vítimas. As peças em `textos/` trazem os nomes como estão nos autos públicos, sem os identificadores pessoais; veja `textos/README.md`. O que não foi conferido em fonte primária está marcado como "NÃO VERIFICADO" na própria ficha ou na coluna `verificacao`, e não deve ir para o material do curso sem conferência.
