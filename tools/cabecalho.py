"""Título, descrição e ficha da clínica para os buscadores (Google, Bing, ChatGPT).

Nada disso aparece na página. O robô chama aplicar() sempre que troca o
index.html, para que a atualização semanal do site não apague estes dados.
Para mudar a ficha, edite tools/cabecalho.html e rode: python3 tools/cabecalho.py
"""
import os, re

TITULO = "Psicologia e Neuropsicologia na Mooca/SP | KN Casa de Integração®"
DESCRICAO = "Clínica multidisciplinar em saúde mental e educação na Mooca/SP. Psicoterapia para crianças, adolescentes, adultos e idosos, avaliação psicológica e neuropsicológica, grupos, cursos, supervisão profissional e Clínica-Escola."
PASTA = os.path.dirname(os.path.abspath(__file__))


def aplicar(html):
    """Devolve o html com o cabeçalho de busca. Repetir não duplica nada."""
    bloco = open(os.path.join(PASTA, "cabecalho.html"), encoding="utf-8").read().strip()
    fim = html.find("</head>")
    if fim < 0:
        return html
    cab, resto = html[:fim], html[fim:]
    cab = re.sub(r"<!--KN:busca-->.*?<!--/KN:busca-->", "", cab, flags=re.S)
    cab = re.sub(r"<title>.*?</title>", lambda m: f"<title>{TITULO}</title>", cab, count=1, flags=re.S)
    cab = re.sub(r'<meta name="description" content="[^"]*">',
                 lambda m: f'<meta name="description" content="{DESCRICAO}">', cab, count=1)
    return cab + bloco + resto


if __name__ == "__main__":
    raiz = os.path.join(PASTA, "..", "index.html")
    html = open(raiz, encoding="utf-8").read()
    open(raiz, "w", encoding="utf-8").write(aplicar(html))
