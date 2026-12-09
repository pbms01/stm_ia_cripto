# Peças dos processos da casoteca

Esta pasta guarda o texto integral das peças que permitem entender cada caso da casoteca: denúncia ou petição inicial, resposta à acusação, alegações finais das partes, sentença, razões e contrarrazões de recurso, parecer do Ministério Público em segundo grau, acórdão e decisões sobre recursos aos tribunais superiores. A seleção segue o padrão da base de sentenças do projeto FGV_TJPA, adaptado ao rito da Justiça Militar.

## Organização

Cada processo tem uma pasta com o número CNJ. Dentro dela, os arquivos `NN_tipo.txt` seguem a ordem de leitura, que em regra acompanha a marcha do processo; a data de cada peça está no manifesto. Um caso pode ter mais de uma pasta quando a peça decisiva está em processo conexo (IA02 lê as peças nos autos de IA01; R01 inclui o agravo interno 7000476-18.2026.7.00.0000).

O arquivo `manifesto.csv` lista cada peça com o caso da casoteca, o processo, o caminho do arquivo, o tipo, a data do documento, o identificador do documento no PDPJ, o nome original do arquivo nos autos, a procedência do texto (texto nativo do PJe, OCR ou parser de HTML), o número de caracteres e a data da leitura. A ficha de cada caso, em `casoteca/fichas/`, aponta a pasta correspondente no campo "Peças".

## Origem e tratamento

Os textos foram lidos nos autos eletrônicos pelo Codex (PDPJ/CNJ) entre 7 e 9 de dezembro de 2026. As linhas de cabeçalho com links assinados do serviço foram removidas, porque dão acesso ao arquivo original a quem tiver o link. O texto não foi corrigido: erros de OCR, hifenização e quebras de linha estão como vieram.

Os nomes das partes, advogados, magistrados e membros do Ministério Público aparecem como nos autos, que são públicos. Os identificadores pessoais foram substituídos por marcadores entre colchetes pelo script `scripts/mascara_identificadores.py`: CPF, RG, telefone, CEP, e-mail não institucional, endereço residencial, logradouro com número, filiação e data de nascimento. O marcador indica o tipo do dado suprimido, por exemplo `[CPF SUPRIMIDO]`. O script trabalha por padrões e pode deixar passar identificador em texto de OCR muito degradado; quem encontrar um resíduo deve corrigi-lo e acrescentar a regra ao script.

## O que ficou de fora

Ficaram fora o IA04 (2000060-38.2025.9.13.0002, TJMMG) e o CR02 (2000796-50.2025.9.13.0004, TJMMG), que tramitam em segredo de justiça e não são acessíveis pelo Codex. Também ficaram fora os documentos marcados como sigilosos nos autos, os anexos de inquérito, laudos e mídias, e as peças sem texto indexado no PDPJ, entre elas a denúncia, a resposta e a decisão sobre o sistema SENTRY no IA12 e a sentença do CR01, cujo resultado está na ata da sessão de julgamento. CR08, CR09 e R04 não têm processo identificado ou acessível. As peças do CR04 (2000597-88.2026.9.13.0005, TJMMG) foram lidas mas não publicadas: a ação gira em torno de laudos e do estado de saúde mental do autor, dado pessoal sensível (Lei 13.709/2018, art. 5º, II, e art. 11) que o mascaramento de identificadores não protege. A ficha do caso continua na casoteca. As peças do IA22 (2000801-86.2022.9.13.0001, TJMMG) também tratam do estado de saúde mental do ofendido, mas foram publicadas por decisão do usuário, depois de anonimizadas pelo `scripts/anonimiza_saude.py`. O nome do ofendido, os nomes dos parentes e o estabelecimento da família foram trocados por marcadores ([OFENDIDO], [PAI DO OFENDIDO], [TIO DO OFENDIDO], [ESTABELECIMENTO DA FAMÍLIA]), e o diagnóstico, o uso de drogas, as internações e a medicação viraram [DADO DE SAÚDE SUPRIMIDO]. Ficaram as lesões do próprio crime e as expressões jurídicas como "perturbação de ânimo" (art. 45 do CPM). Ficaram também a cidade e a data do fato, que definem a competência e mantêm um risco residual de reidentificação. No IA20 (0800701-06.2024.8.14.0200, TJPA) só a sentença foi armazenada; as demais petições estão marcadas como sigilosas nos autos.

## Uso

O material serve ao estudo dos casos no curso e à conferência das fichas. Não deve ser redistribuído fora desse propósito, nem usado para expor as pessoas envolvidas. Para citar uma peça em material do curso, confira-a no original pelo identificador do manifesto.
