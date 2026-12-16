# Semana 14 a 20/12/2026, refeita de quarta a domingo com mais esperança: troca mídias, posts e a reflexão do index_novo.
# Uso: STATUS=pausado|aprovado KN_WORK=... REPO=... python3 to_repo_h.py
import json, os, re, shutil, sys, html as H
S = os.environ.get("KN_WORK", "/tmp/kn_work")
R = os.environ.get("REPO", "/home/claude/kncasadeintegracao.github.io")
STATUS = os.environ.get("STATUS", "pausado")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import assemble_h as A

MD = "midia/2026-12-festas"
for f in os.listdir(S + "/site_h/midia"):
    shutil.copy(f"{S}/site_h/midia/{f}", f"{R}/{MD}/{f}")

def upd(folder, new_folder=None, **kw):
    p = f"{R}/posts/{folder}/post.json"
    d = json.load(open(p, encoding="utf-8"))
    assert d.get("status") in ("pausado", "aprovado"), (folder, d.get("status"))
    d.update(kw); d["status"] = STATUS
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    if new_folder and new_folder != folder:
        os.rename(f"{R}/posts/{folder}", f"{R}/posts/{new_folder}")

upd("2026-12-16-1929-site-semana")
upd("2026-12-16-1930-reels-voltar-para-casa", "2026-12-16-1930-reels-reencontro", legenda=A.CAP_QUA, primeiro_comentario=A.COM["qua"])
upd("2026-12-16-1935-story")
upd("2026-12-17-1230-carrossel-respostas", "2026-12-17-1230-carrossel-perguntas", legenda=A.CAP_QUI, primeiro_comentario=A.COM["qui"])
upd("2026-12-17-1930-carrossel-recesso", legenda=A.CAP_INV, primeiro_comentario=A.COM["inv"])
upd("2026-12-17-1935-story")
upd("2026-12-18-1230-carrossel-saudade", "2026-12-18-1230-carrossel-celebrar", legenda=A.CAP_SEX, primeiro_comentario=A.COM["sex"])
upd("2026-12-18-1235-story")
upd("2026-12-19-1030-story-pergunta")
upd("2026-12-19-1700-story-agendar")
upd("2026-12-20-1930-carrossel-guardar", legenda=A.CAP_DOM, primeiro_comentario=A.COM["dom"])
upd("2026-12-20-1935-story")

# ---------- reflexão nova no index que entra às 19h29 de quarta ----------
ip = f"{R}/posts/2026-12-16-1929-site-semana/index_novo.html"
h = open(ip, encoding="utf-8").read()
paras = re.findall(r"<p>(.*?)</p>", A.REFLEXAO.split('<div class="refs">')[0], re.S)
paras = [p.replace("<em>", "<i>").replace("</em>", "</i>") for p in paras]
novo_txt = '<div class="rf-texto">\n' + "".join(f"        <p>{p}</p>\n" for p in paras) + "      </div>"
i = h.index('<article class="card reflexao destaque" id="rf-9">')
a = h.index('<div class="rf-texto">', i); b = h.index("</div>", a) + len("</div>")
h = h[:a] + novo_txt + h[b:]
old_ref = re.search(r'<p class="rf-ref">Referências: Meireles, C\. \(2001\).*?</p>', h).group(0)
h = h.replace(old_ref, '<p class="rf-ref">Referências: Meireles, C. A arte de ser feliz. In <i>Escolha o seu sonho</i>. (Obra original de 1964) · Winnicott, D. W. (2019). <i>O brincar e a realidade</i>. São Paulo: Ubu. (Obra original de 1971)</p>')
h = h.replace("<span>Sobre as festas em família e os conflitos que voltam à mesa, com Donald Winnicott e Cecília Meireles.</span>",
              "<span>Sobre o reencontro com a família nas festas e a alegria que mora nos detalhes, com Donald Winnicott e Cecília Meireles.</span>")
SERIE = {
 "fg-qua": ("16/12 · Na casa dos meus pais, eu reencontro um pedaço de mim", "O que a casa da família guarda de bom e por que ela não precisa ser perfeita para ser lugar de alegria."),
 "fg-qui": ("17/12 · Perguntas que aproximam na ceia", "Cinco perguntas para trocar a cobrança por conversas que fazem bem."),
 "fg-inv": ("17/12 · Um recesso para descansar, janeiro para recomeçar", "Os últimos atendimentos de 2026 e como reservar o seu horário para 2027."),
 "fg-sex": ("18/12 · A saudade também pode ser celebração", "Quatro gestos para lembrar com carinho de quem a gente ama. Leia também “A saudade do que foi bom”."),
 "fg-dom": ("20/12 · Para guardar desta semana", "Três frases para levar às festas, com alegria e esperança."),
}
for k, (t, d) in SERIE.items():
    pat = re.compile(r'(<li hidden data-agendado="serie-' + k + r'">)<b>.*?</b><br>.*? (<!--IG:' + k + r'-->)', re.S)
    assert pat.search(h), k
    h = pat.sub(lambda m: f"{m.group(1)}<b>{t}</b><br>{d} {m.group(2)}", h, count=1)
for bad in ("Retrato", "volto a ter 15", "O que responder quando", "Quando falta alguém", "sobreviver aos nossos ataques"):
    assert bad not in h.split('id="rf-9"')[1].split("</article>")[0], bad
open(ip, "w", encoding="utf-8").write(h)
print("ok status:", STATUS)
