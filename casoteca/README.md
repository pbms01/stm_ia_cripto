# Casoteca: IA, criptoativos e blockchain nos processos da Justiça Militar

Fichas dos processos do STM, do TJMSP, do TJMMG e das Justiças Militares estaduais em que a inteligência artificial, um sistema automatizado, criptoativos ou blockchain se tornaram questão jurídica. São os 24 processos-âncora da proposta do curso (18 de IA e 6 de cripto), os 3 casos estaduais de cripto acrescentados no aprofundamento de 8/12/2026, os 6 casos localizados no Banco de Sentenças das Justiças Militares em 9/12/2026 (4 de IA e 2 de cripto) e 5 casos de reserva e contraste.

## Conteúdo

- `fichas.jsonl`: as 33 fichas da casoteca, uma por linha, versão de referência.
- `reserva_e_contrastes.jsonl`: 5 casos vizinhos (pirâmides sem cripto, fraude entre militares sem cripto e fraude cripto julgada na Justiça comum).
- `indice.csv`: uma linha por caso, com grupo, eixo, tipo de problema, processo, órgão, data, tópicos do curso, situação da verificação, ficha e link da fonte.
- `fichas/`: uma ficha em Markdown por caso, nomeada `<ID>_<número CNJ>.md` (`sem_numero` quando o processo não foi localizado).
- `planilha/`: exportação em CSV das fichas, da reserva e do método.

Para alterar uma ficha, edite o JSONL e rode `python3 scripts/gera_casoteca.py` na raiz; o script refaz o índice, a planilha e as fichas em Markdown.

## Composição

| Grupo | IDs | Tipos de problema |
| --- | --- | --- |
| IA | IA01 a IA18 | A IA contra a prova digital (IA01 a IA05); a IA usada pelo próprio juízo (IA06, IA07); a IA usada pelos advogados (IA08, IA09); a IA como infração na formação militar (IA10, IA11); sistemas automatizados de vigilância como fonte de prova (IA12, IA13); a automação como instrumento do crime (IA14 a IA18) |
| Cripto | CR01 a CR06 | Fraude entre militares, lavagem, disciplina, deserção e prova digital |
| Cripto, aprofundamento | CR07 a CR09 | Casos estaduais do RS (coronel da BM e Indeal), de GO (cabo da ROTAM) e do DF (sargento da PMDF e Liberty Up) |
| IA, Banco de Sentenças | IA19 a IA22 | A IA contra a prova digital (IA19, áudio no TJMRS; IA21 e IA22, vídeos no TJMMG); a IA usada pelo próprio juízo (IA20, cláusula da Res. CNJ 615/2025 no TJPA) |
| Cripto, Banco de Sentenças | CR10, CR11 | Extorsão com resgate em bitcoin (TJMRS) e captação entre policiais para a Braiscompany (TJPB) |
| Reserva e contrastes | R01 a R05 | Pirâmides com consignados no STM, fraude IQ Option no STM, fraude cripto entre PMs na Justiça comum do Ceará e pirâmide JJ Invest na 5ª CJM |

Os campos seguem a lógica do fichamento da base de 130 casos do projeto FGV TJPA: conduta e contexto, solução e fundamento, divergência ou ponto para análise e identificação da fonte, adaptados ao objeto (papel da tecnologia, tese ligada a ela, prova técnica e tópicos do curso).

## Verificação e lacunas

As fichas IA01 a IA18, CR01 a CR06, R01 e R02 foram conferidas nos autos pelo Codex (PDPJ/CNJ) e no DJEN ou na base do tribunal, em 7 e 8/12/2026, conforme os levantamentos. Os links das peças lidas ficam nos levantamentos, porque são links assinados do conector, de uso pessoal, e este repositório é público.

Não verificado, e marcado como tal nas fichas:

- CR07 foi conferido nos autos (0070086-18.2021.9.21.0001, absolvição em 17/11/2022). CR08 tem dados de consulta processual ainda não conferidos nas peças, com a ação principal em segredo de justiça; CR09 e R04 seguem só com fonte jornalística.
- R03 foi conferido nos autos (extrato de ata e acórdão do STM).
- IA19 a IA22, CR10, CR11 e R05 foram localizados no Banco de Sentenças das Justiças Militares (https://bancosentencas.pdpj.jus.br/pesquisa) e conferidos nos autos pelo Codex em 9/12/2026. Ficam pendentes o trânsito do IA19 e do CR11, o pagamento ou não do resgate no CR10 e o acórdão de 2026 do R05, sem texto indexado.
- O teor dos arts. 296 e 502 do CPPM (IA01, IA02 e IA06) foi tomado das decisões que os aplicaram; o texto compilado do Planalto não abriu até esses artigos em 8 e 9/12/2026.
- A ferramenta de detecção de comandos ocultos que a OAB teria disponibilizado em julho de 2026, alegada pela defesa em IA09.
- Algumas fichas não têm data exata ou pena porque o levantamento não as registrou; a coluna `pendencias` diz quais.

## Fontes

- Levantamento de IA, 7/12/2026: https://claude.ai/artifact/Q19Z9W48WUF6mvyGZ8LZ5u
- Levantamento de criptoativos e blockchain, 8/12/2026, com o aprofundamento dirigido: https://claude.ai/artifact/QAeDvvM8He5xrrZbkgUmPB
- Proposta de estratégia e tópicos do curso, 8/12/2026: https://claude.ai/artifact/8HSKLNPPdJHQC9RH8nH83C (a coluna `topicos_curso` segue a numeração de onze tópicos desse documento)

Os links acima são documentos de trabalho privados; quem não tiver acesso encontra nas fichas o essencial de cada caso e o link público da base em que ele foi localizado.
