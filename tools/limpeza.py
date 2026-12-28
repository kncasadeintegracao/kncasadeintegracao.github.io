"""Limpeza das cópias de mídia já publicadas no Instagram.

Apaga de midia/ só o arquivo que cumpre TODAS as condições:
  - pertence a post com status "publicado" e media_id, há mais de DIAS dias;
  - não é citado por nenhum post que ainda não saiu (aprovado, aguardando, erro, reserva...);
  - não é citado pelo index.html, por páginas futuras do site nem por arquivos de tools/.
Qualquer post.json ilegível cancela a limpeza inteira. O Instagram e o site não mudam.

Uso: python3 tools/limpeza.py          (só mostra)
     python3 tools/limpeza.py apagar   (apaga)
"""
import glob, json, os, re, sys
from datetime import datetime, timedelta, timezone

DIAS = 7


def citados(o):
    if isinstance(o, dict):
        return set().union(*map(citados, o.values())) if o else set()
    if isinstance(o, list):
        return set().union(*map(citados, o)) if o else set()
    return set(re.findall(r"midia/[^\"'\s)>\\,?#]+", o)) if isinstance(o, str) else set()


def ler(p):
    return open(p, encoding="utf-8", errors="ignore").read()


def selecionar(agora=None):
    agora = agora or datetime.now(timezone.utc)
    podem, ficam, textos = set(), set(), [ler("index.html")]
    for f in glob.glob("posts/*/post.json"):
        post = json.load(open(f, encoding="utf-8"))  # erro aqui cancela tudo, de propósito
        arqs = citados(post)
        antigo = False
        if post.get("status") == "publicado" and post.get("media_id") and post.get("publicado_em"):
            quando = datetime.strptime(post["publicado_em"][:16], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
            antigo = agora - quando > timedelta(days=DIAS)
        (podem if antigo else ficam).update(arqs)
        if post.get("status") != "publicado":
            textos += [ler(p) for p in glob.glob(os.path.join(os.path.dirname(f), "*")) if p.endswith((".html", ".txt", ".md"))]
    for raiz, _, nomes in os.walk("tools"):
        textos += [ler(os.path.join(raiz, n)) for n in nomes if n.endswith((".py", ".json", ".html", ".txt", ".sh", ".md"))]
    tudo = "\n".join(textos)
    return sorted(p for p in podem - ficam
                  if os.path.normpath(p) == p and p.startswith("midia/") and os.path.isfile(p) and p not in tudo)


if __name__ == "__main__":
    apagar = "apagar" in sys.argv[1:]
    lista = selecionar()
    total = sum(os.path.getsize(p) for p in lista)
    for p in lista:
        print("apagado" if apagar else "sairia", p)
        if apagar:
            os.remove(p)
    print(f"{len(lista)} arquivos, {total / 1e6:.1f} MB")
