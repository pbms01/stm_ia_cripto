"""Mascara identificadores pessoais nas peças de textos/.

Decisão de projeto: os nomes das partes ficam como publicados (padrão do
FGV_TJPA); só saem os identificadores que permitem localizar ou fraudar a
pessoa. Cada substituição deixa um marcador explícito entre colchetes, para
que o leitor saiba que houve supressão e de que tipo.

Uso: python3 scripts/mascara_identificadores.py [--aplicar]
Sem --aplicar, só conta as ocorrências por tipo (modo de conferência).
"""
import re, sys, pathlib, collections

RAIZ = pathlib.Path(__file__).resolve().parent.parent / "textos"

# Domínios institucionais ficam: são canais públicos de órgãos, não dados pessoais.
INSTITUCIONAL = re.compile(r"(jus\.br|mp\.br|gov\.br|mil\.br|mpm\.mp\.br|dpu\.def\.br|def\.br|oab)", re.I)

REGRAS = [
    # CPF com ou sem pontuação; o lookaround evita pegar trechos de números CNJ.
    ("CPF", re.compile(r"(?<![\d.])\d{3}\.?\s?\d{3}\.?\s?\d{3}\s?-\s?\d{2}(?![\d.])")),
    # RG/identidade: rótulo seguido do número, com prefixo de UF opcional.
    ("RG", re.compile(r"(?i)\b(RG\.?|R\.G\.|C\.?I\.?|identidade|carteira de identidade)(\s*(n[º°o.]*|sob o n[º°o.]*)?\s*:?\s*)([A-Z]{2}[-\s]?)?[\d][\d.\-/X ]{4,}\d(-?[\dX])?(\s*[-/]\s*[A-Z]{2,6}(/[A-Z]{2})?)?")),
    # Telefones brasileiros com DDD entre parênteses.
    ("TELEFONE", re.compile(r"\(\s?\d{2}\s?\)\s*9?\s*\.?\s*\d{4,5}\s*[.\-]?\s*\d{4}")),
    # Celular sem DDD entre parênteses (9XXXX-XXXX); o 9 inicial reduz falso positivo.
    ("TELEFONE", re.compile(r"(?<![\d-])9\d{4}-\d{4}(?![\d-])")),
    # DDD e celular sem parênteses (51-999898709 ou 51 99989-8709).
    ("TELEFONE", re.compile(r"(?<![\d.-])\d{2}\s*-?\s*9\d{4}-?\d{4}(?![\d-])")),
    ("CEP", re.compile(r"(?i)\bCEP\s*:?\s*\d{2}\.?\d{3}\s?-\s?\d{3}")),
    ("EMAIL", re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")),
    # Endereço residencial: do gatilho até a próxima vírgula seguida de palavra-chave
    # de qualificação, ou até 160 caracteres. Endereços de órgãos não usam esses gatilhos.
    ("ENDERECO", re.compile(r"(?i)\b(resid(e|ente|entes|indo)(\s+e\s+domiciliad[oa]s?)?|domiciliad[oa]|com\s+endere[çc]o)\s+(n[ao]s?|à|em)\s+(?:(?-i:[A-ZÀ-Ý0-9])|(?:rua|avenida|av\.|travessa|alameda|estrada|rodovia)\s)[^;]{5,160}?(?=,?\s*(\bCEP\b|\btelefone\b|\bfone\b|\bcelular\b|\be-mail\b|\[CEP|\[TELEFONE|\bonde\b|\bpodendo\b|\bpela\s+pr[aá]tica\b|\bpelos\s+fatos\b|\bvisando\b|\b(foi|foram|vem|vêm|por|que|tendo|sendo|acusad[oa]|denunciad[oa]|brasileir[oa]|qualificad[oa]|atualmente)\b|\.\s))")),
    # Logradouro com número, onde quer que apareça (qualificação, local do fato,
    # escritório). A regra de endereço acima falha quando a qualificação quebra
    # linha ou usa "endereço:"; esta pega o logradouro em si. O tipo de via é
    # sensível a caixa para não casar "rua" em prosa comum. Bairro e cidade ficam,
    # porque sozinhos não localizam ninguém e às vezes importam para a competência.
    ("LOGRADOURO", re.compile(r"(?-i:\b(Rua|RUA|Avenida|AVENIDA|Av\.|AV\.|Alameda|ALAMEDA|Travessa|TRAVESSA|Estrada|ESTRADA|Rodovia|RODOVIA|Quadra|QUADRA|SQS|SQN)\s)[^;$\[\]\d]{2,70}?(,?\s*(n[º°o.]*\s*[:.]?\s*)?\d+[A-Za-z]?(?![\dº°ª\-/:h])(?![.,]\d{3})(?!\s+de\s)(?!\s*\()|,?\s*s/\s?n[º°o]?)")),
    # Filiação: "filho(a) de X e de Y" até a vírgula seguinte ao segundo nome.
    # Filiação: "filho(a) de X e de Y". O texto vem de OCR e PDF, com quebras de
    # linha e hifenização no meio dos nomes, por isso \s e hífen entram na classe.
    ("FILIACAO", re.compile(r"(?i)\bfilh[oa]s?\s+de\s+[A-ZÀ-Ý][^,;()]{2,140}?(?=\s*[,;)]|\s+natural|\s+nascid|\s+(RG|CPF|portador|resid|inscrit))")),
    # Data de nascimento, por extenso ou numérica.
    ("NASCIMENTO", re.compile(r"(?i)\b(nascid[oa]s?\s+(em|aos)|data de nascimento:?|anos\s+de\s+idade\s*\()\s*(\d{1,2}\s*[./]\s*\d{1,2}\s*[./]\s*\d{2,4}|\d{1,2}\s+de\s+[a-zç]+\s+de\s+\d{4})")),
]

def mascarar(texto, cont):
    for rotulo, rx in REGRAS:
        def troca(m, r=rotulo):
            if r == "EMAIL" and INSTITUCIONAL.search(m.group(0)):
                return m.group(0)
            cont[r] += 1
            if r == "LOGRADOURO":
                return "[LOGRADOURO SUPRIMIDO]"
            if r == "ENDERECO":
                return f"{m.group(1)} [ENDEREÇO SUPRIMIDO]"
            if r == "FILIACAO":
                return "filiação [SUPRIMIDA]"
            if r == "NASCIMENTO":
                return f"{m.group(1)} [DATA SUPRIMIDA]"
            return f"[{r} SUPRIMIDO]"
        texto = rx.sub(troca, texto)
    return texto

def main():
    aplicar = "--aplicar" in sys.argv
    total = collections.Counter()
    for arq in sorted(RAIZ.glob("*/*.txt")):
        orig = arq.read_text(encoding="utf-8")
        cont = collections.Counter()
        novo = mascarar(orig, cont)
        total += cont
        if aplicar and novo != orig:
            arq.write_text(novo, encoding="utf-8")
    print(dict(total))

if __name__ == "__main__":
    main()
