"""Gera, a partir de casoteca/fichas.jsonl e casoteca/reserva_e_contrastes.jsonl,
o indice.csv, a planilha em CSV e uma ficha em Markdown por caso.

O JSONL é a fonte de verdade: edite-o e rode `python3 scripts/gera_casoteca.py`
na raiz do repositório. Só biblioteca padrão.
"""
import csv
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent / "casoteca"

# Ordem e rótulo das colunas da planilha (mesma lógica da aba Casos da base do TJPA:
# primeiro o que se analisa, depois a identificação e a fonte).
COLUNAS = [
    ("id", "ID"), ("eixo", "Eixo"), ("tipo_problema", "Tipo de problema"),
    ("fato", "Fato (conduta e contexto)"), ("papel_tecnologia", "Papel da tecnologia"),
    ("tese", "Tese ligada à tecnologia"), ("capitulacao", "Capitulação ou base da sanção"),
    ("solucao", "Solução"), ("fundamento", "Fundamento da solução"), ("pena", "Pena ou sanção"),
    ("prova_tecnica", "Prova técnica"), ("ponto_analise", "Ponto para análise"),
    ("normas_citadas", "Normas citadas"), ("topicos_curso", "Tópicos do curso"),
    ("processo", "Processo"), ("processos_relacionados", "Processos relacionados"),
    ("orgao", "Órgão"), ("classe", "Classe"), ("data_decisao", "Data da decisão"),
    ("fonte", "Fonte"), ("link_fonte", "Link da fonte"), ("levantamento", "Levantamento"),
    ("verificacao", "Verificação"), ("pendencias", "Pendências"),
    ("pecas", "Peças (íntegras em textos/)"),
]


def ler(nome):
    with open(RAIZ / nome, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def celula(v):
    # Evita que planilhas leiam o conteúdo como fórmula, como na base do TJPA.
    return "'" + v if v[:1] in "=+-@" else v


def grava_csv(caminho, linhas):
    with open(caminho, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow([r for _, r in COLUNAS])
        for c in linhas:
            w.writerow([celula(c.get(k, "")) for k, _ in COLUNAS])


def nome_ficha(c):
    proc = c["processo"] if re.match(r"^\d", c["processo"]) else "sem_numero"
    return f"{c['id']}_{proc}.md"


def ficha_md(c):
    linhas = [f"# {c['id']} · {c['tipo_problema']}", ""]
    linhas.append(f"Processo {c['processo']} ({c['orgao']}, {c['classe']}), decisão de referência em {c['data_decisao'] or 'data não registrada'}.")
    linhas.append("")
    for k, rotulo in COLUNAS:
        if k in ("id", "processo", "orgao", "classe", "data_decisao", "tipo_problema"):
            continue
        v = c.get(k, "")
        if v:
            linhas.append(f"**{rotulo}.** {v}")
            linhas.append("")
    return "\n".join(linhas).rstrip() + "\n"


def main():
    casos = ler("fichas.jsonl")
    reserva = ler("reserva_e_contrastes.jsonl")
    grava_csv(RAIZ / "planilha" / "casos.csv", casos)
    grava_csv(RAIZ / "planilha" / "reserva_e_contrastes.csv", reserva)

    pasta = RAIZ / "fichas"
    pasta.mkdir(exist_ok=True)
    for velho in pasta.glob("*.md"):
        velho.unlink()
    with open(RAIZ / "indice.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "grupo", "eixo", "tipo_problema", "processo", "orgao", "data_decisao",
                    "topicos_curso", "verificacao", "ficha", "link_fonte", "pecas"])
        for grupo, lista in (("casoteca", casos), ("reserva", reserva)):
            for c in lista:
                arq = nome_ficha(c)
                (pasta / arq).write_text(ficha_md(c), encoding="utf-8")
                w.writerow([c["id"], grupo, c["eixo"], c["tipo_problema"], c["processo"], c["orgao"],
                            c["data_decisao"], c["topicos_curso"],
                            "não verificado" if c["verificacao"].startswith("NÃO") else "conferido",
                            f"fichas/{arq}", c["link_fonte"], c.get("pecas", "")])
    print(f"{len(casos)} fichas, {len(reserva)} de reserva")


if __name__ == "__main__":
    main()
