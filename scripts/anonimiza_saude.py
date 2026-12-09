"""Anonimiza dados de saúde de ofendido em peças publicadas em textos/.

Uso: python3 -I scripts/anonimiza_saude.py CASO [--aplicar]

Decisão do usuário (9/12/2026): as peças do IA22 entram no repositório desde
que os dados de saúde do ofendido sejam anonimizados. O mascaramento comum
(mascara_identificadores.py) não basta, porque o nome do ofendido ligado ao
quadro clínico já é dado sensível (Lei 13.709/2018, art. 5º, II, e art. 11).

Duas camadas, nesta ordem:
1. desvincular: nome do ofendido e de parentes que o identificam viram
   marcadores, para que o quadro descrito não se ligue a pessoa identificável;
2. suprimir o detalhe clínico: diagnóstico, uso de drogas, internação e
   medicação viram [DADO DE SAÚDE SUPRIMIDO].

Ficam de propósito as expressões jurídicas que contêm palavras parecidas
("perturbação de ânimo", art. 45 do CPM; "confusão mental" dos policiais;
"perturbação do sossego") e as lesões do próprio crime (corpo de delito,
escoriações), sem as quais a decisão não se entende. A cidade e a data do
fato também ficam, porque definem competência; o risco residual de
reidentificação por elas está dito no textos/README.md.
"""
import re
import sys
from pathlib import Path

S = "[DADO DE SAÚDE SUPRIMIDO]"

CASOS = {
    "IA22": {
        "pastas": ["2000801-86.2022.9.13.0001"],
        "pessoas": [
            # nome completo antes do prenome, para não sobrar sobrenome solto
            (r"\bDiego\s+Andrade\s+(de\s+)?Oliveira\b", "[OFENDIDO]"),
            (r"\bDIEGO\s+ANDRADE\s+(DE\s+)?OLIVEIRA\b", "[OFENDIDO]"),
            (r"\bDiego\s+A\.?\s+Oliveira\b", "[OFENDIDO]"),
            (r"\b(Diego|DIEGO)\b", "[OFENDIDO]"),
            (r"\bGeraldo\s+Gomes\s+de\s+Oliveira\b", "[PAI DO OFENDIDO]"),
            (r"\bGERALDO\s+GOMES\s+DE\s+OLIVEIRA\b", "[PAI DO OFENDIDO]"),
            (r"\b(Geraldo|GERALDO)\b", "[PAI DO OFENDIDO]"),
            (r"\"?\b(Sidney|Sidnay)\b\"?", "[TIO DO OFENDIDO]"),
            # a funerária do pai, na cidade pequena, reidentifica o ofendido
            (r"\bcarro\s+funer[áa]rio\b", "veículo do estabelecimento"),
            (r"\b(funer[áa]ria|FUNER[ÁA]RIA)\b", "[ESTABELECIMENTO DA FAMÍLIA]"),
        ],
        "saude": [
            # frases inteiras primeiro, depois termos soltos
            r"internad[oa]\s+em\s+uma\s+cl[íi]nica[^.;]{0,80}?(drogas|entorpecentes)",
            r"cl[íi]nica\s+(de\s+recupera[çc][ãa]o\s+)?(de|para)\s+usu[áa]rios\s+de\s+(drogas|entorpecentes)",
            r"procurou\s+ajuda\s+para\s+internar",
            r"(com\s+)?hist[óo]rico\s+de\s+reiteradas\s+crises\s+psic[óo]ticas",
            r"crises?\s+psic[óo]ticas?",
            r"surtos?\s+psic[óo]tic[oa]s?",
            r"\bsurtos?\b",
            r"\bsurtad[oa]s?\b",
            r"\bpsic[óo]tic[oa]s?\b",
            r"(um\s+)?usu[áa]rio\s+de\s+drogas",
            r"dependente\s+qu[íi]mico",
            r"(sob\s+efeito\s+de\s+(uso\s+de\s+)?)?subst[âa]ncias?\s+psicotr[óo]picas?",
            r"(uso\s+(descontrolado\s+)?de\s+)?(subst[âa]ncias\s+)?entorpecentes",
            r"(uso|efeito)\s+de\s+drogas(\s+proscritas)?(\s+e\s+bebida\s+alco[óo]lica)?",
            r"fazia\s+uso\s+de\s+maconha",
            r"\bmaconha\b",
            r"necessitando\s+de\s+tratamento\s+de\s+sa[úu]de",
            r"perturbad[oa]\s+mentalmente",
            r"(estado\s+de\s+)?perturba[çc][ãa]o\s+(mental|ps[íi]quica)",
            r"(situa[çc][ãa]o\s+de\s+|estado\s+de\s+)?transtornos?\s+ps[íi]quicos?",
            r"transtornos?\s+mentais?",
            r"dist[úu]rbio\s+psicol[óo]gico",
            r"problemas?\s+ps[íi]quicos?",
            r"psíquicos",
            r"aplicado\s+o\s+medicamento[.…]*",
            r"\bmedicad[oa]\b(\s+devido\s+ao\s+\[DADO DE SA[ÚU]DE SUPRIMIDO\])?",
            r"precisava\s+ser\s+internado",
            r"(um\s+)?hist[óo]rico\s+de\s+repetidas\s+interna[çc][õo]es[^.;]{0,120}?(qu[íi]micos|entorpecentes)",
            r"interna[çc][õo]es\s+em\s+cl[íi]nicas\s+de\s+recupera[çc][ãa]o\s+para\s+dependentes\s+qu[íi]micos",
            r"(est[áa]\s+)?internad[oa]\s+em\s+(uma\s+)?cl[íi]nica\s+de\s+recupera[çc][ãa]o",
            r"em\s+uma\s+cl[íi]nica\s+de\s+recupera[çc][ãa]o",
            r"aparentava\s+estar\s+com\s+problemas\s+psicol[óo]gicos[^;]{0,200}",
            r"problemas\s+psicol[óo]gicos",
            r"\bsurtava\b",
            r"estado\s+ps[íi]quico\s+alterado",
            r"quadro\s+ps[íi]quico\s+de\s+altera[çc][ãa]o",
            r"internad[oa]\s+por\s+\[DADO DE SA[ÚU]DE SUPRIMIDO\]",
        ],
    },
}


def processa(texto, cfg):
    n = 0
    for padrao, marca in cfg["pessoas"]:
        texto, k = re.subn(padrao, marca, texto)
        n += k
    for padrao in cfg["saude"]:
        texto, k = re.subn(r"(?i)" + padrao, S, texto)
        n += k
    texto = re.sub(r"\[DADO DE SAÚDE SUPRIMIDO\]\s+ps[íi]quicos?", S, texto)
    # marcadores encostados viram um só
    texto = re.sub(r"(\[DADO DE SAÚDE SUPRIMIDO\][\s,]*(e\s+)?){2,}", S + " ", texto)
    return texto, n


def main():
    caso = sys.argv[1]
    aplicar = "--aplicar" in sys.argv
    cfg = CASOS[caso]
    raiz = Path(__file__).resolve().parent.parent / "textos"
    total = 0
    for pasta in cfg["pastas"]:
        for arq in sorted((raiz / pasta).glob("*.txt")):
            antes = arq.read_text(encoding="utf-8")
            depois, n = processa(antes, cfg)
            total += n
            print(f"{arq.relative_to(raiz)}: {n}")
            if aplicar and depois != antes:
                arq.write_text(depois, encoding="utf-8")
    print("total", total, "(aplicado)" if aplicar else "(simulação)")


if __name__ == "__main__":
    main()
