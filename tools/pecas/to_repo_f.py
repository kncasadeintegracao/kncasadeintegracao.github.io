# Semana 30/11 a 6/12/2026 (fechar o ano sem se fechar): grava mídias, posts e o index da semana.
# Uso: STATUS=aprovado KN_WORK=... python3 to_repo_f.py   (rodar só depois do "pode publicar")
import json, os, shutil, sys, re
S = os.environ.get("KN_WORK", "/tmp/kn_work")
R = os.environ.get("REPO", "/home/claude/kncasadeintegracao.github.io")
STATUS = os.environ.get("STATUS", "aguardando_aprovacao")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import assemble_f as A

MD = "midia/2026-12-fechar"
os.makedirs(f"{R}/{MD}", exist_ok=True)
for f in os.listdir(S + "/site_f/midia"):            # arquivos já sem metadados
    shutil.copy(f"{S}/site_f/midia/{f}", f"{R}/{MD}/{f}")
m = lambda f: f"{MD}/{f}"
MP4 = {("seg", 2), ("ter", 6), ("qui", 4), ("inv", 4), ("sex", 4), ("dom", 4)}
car = lambda pre, n: [m(f"{pre}_c{i:02d}.{'mp4' if (pre, i) in MP4 else 'jpg'}") for i in range(1, n + 1)]

posts = []
def P(folder, **kw):
    kw["status"] = STATUS; posts.append((folder, kw))

P("2026-11-30-1230-carrossel-fechar", tipo="carrossel", agendar_para="2026-11-30T12:30:00-03:00", imagens=car("seg", 6), legenda=A.CAP_SEG, site_marcador="fa-seg")
P("2026-11-30-1235-story", tipo="story", agendar_para="2026-11-30T12:35:00-03:00", midia=m("seg_story.jpg"))
P("2026-11-30-1930-reels-abertura", tipo="reels", agendar_para="2026-11-30T19:30:00-03:00", video=m("seg_reels.mp4"), capa=m("seg_reels_capa.jpg"), legenda=A.CAP_SEG_R, site_marcador="fa-segr")
P("2026-11-30-1935-story", tipo="story", agendar_para="2026-11-30T19:35:00-03:00", midia=m("seg_story2.jpg"))
P("2026-12-01-1230-carrossel-sinais", tipo="carrossel", agendar_para="2026-12-01T12:30:00-03:00", imagens=car("ter", 7), legenda=A.CAP_TER, site_marcador="fa-ter")
P("2026-12-02-1929-site-semana", tipo="site", agendar_para="2026-12-02T19:29:00-03:00", acao="trocar_index", arquivo="index_novo.html")
P("2026-12-02-1930-reels-balanco", tipo="reels", agendar_para="2026-12-02T19:30:00-03:00", video=m("qua_reels.mp4"), capa=m("qua_reels_capa.jpg"), legenda=A.CAP_QUA, site_marcador="fa-qua")
P("2026-12-02-1935-story", tipo="story", agendar_para="2026-12-02T19:35:00-03:00", midia=m("qua_story.jpg"))
P("2026-12-03-1230-carrossel-quem-ama", tipo="carrossel", agendar_para="2026-12-03T12:30:00-03:00", imagens=car("qui", 7), legenda=A.CAP_QUI, site_marcador="fa-qui")
P("2026-12-03-1930-carrossel-primeiro-passo", tipo="carrossel", agendar_para="2026-12-03T19:30:00-03:00", imagens=car("inv", 6), legenda=A.CAP_INV, site_marcador="fa-inv")
P("2026-12-03-1935-story", tipo="story", agendar_para="2026-12-03T19:35:00-03:00", midia=m("inv_story.jpg"))
P("2026-12-04-1229-site-texto", tipo="site", agendar_para="2026-12-04T12:29:00-03:00", acao="revelar", marcador="texto-oquefica")
P("2026-12-04-1230-carrossel-balanco-afetivo", tipo="carrossel", agendar_para="2026-12-04T12:30:00-03:00", imagens=car("sex", 6), legenda=A.CAP_SEX, site_marcador="fa-sex")
P("2026-12-04-1235-story", tipo="story", agendar_para="2026-12-04T12:35:00-03:00", midia=m("sex_story.jpg"))
P("2026-12-05-1030-story-pergunta", tipo="story", agendar_para="2026-12-05T10:30:00-03:00", midia=m("sab_story1.jpg"))
P("2026-12-05-1700-story-agendar", tipo="story", agendar_para="2026-12-05T17:00:00-03:00", midia=m("sab_story2.jpg"))
P("2026-12-06-1930-carrossel-guardar", tipo="carrossel", agendar_para="2026-12-06T19:30:00-03:00", imagens=car("dom", 5), legenda=A.CAP_DOM, site_marcador="fa-dom")
P("2026-12-06-1935-story", tipo="story", agendar_para="2026-12-06T19:35:00-03:00", midia=m("dom_story.jpg"))

for folder, post in posts:
    os.makedirs(f"{R}/posts/{folder}", exist_ok=True)
    json.dump(post, open(f"{R}/posts/{folder}/post.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# ---------- marcadores escondidos no index atual (segunda e terça saem antes da troca) ----------
html = open(f"{R}/index.html", encoding="utf-8").read()
if "<!--IG:fa-seg-->" not in html and "<!--IGL:fa-seg-->" not in html:
    k = html.index('<div class="rf-anteriores">')
    html = html[:k] + '<span hidden><!--IG:fa-seg--><!--IG:fa-segr--><!--IG:fa-ter--></span>\n\n    ' + html[k:]
    open(f"{R}/index.html", "w", encoding="utf-8").write(html)

# ---------- novo index (troca às 19h29 de quarta) ----------
def bloco(h, start, end="</article>"):
    i = h.index(start); j = h.index(end, i) + len(end); return i, j
i6, j6 = bloco(html, '<article class="card reflexao destaque" id="rf-6">')
rf6_old = (html[i6:j6].replace('<article class="card reflexao destaque" id="rf-6">', '<article class="card reflexao" id="rf-6">')
           .replace('      <p class="rf-selo">Reflexão da semana</p>\n', '', 1)
           .replace('        <p class="rf-teaser" id="rf-teaser"></p>\n', ''))
ib, jb = bloco(html, '<article class="card reflexao" id="rf-blackfriday"')
rfb_old = html[ib:jb].replace('      <p class="rf-selo">Texto da semana</p>\n', '', 1)
oculto = re.search(r'<span hidden><!--IG[L]?:fa-seg-->.*?</span>\n\n    ', html, re.S)

# site_article() do modelo da semana do preconceito
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "to_repo_p.py")).read().split("arts = A.ARTS")[1].split("SERIE = [")[0].join(["arts = A.ARTS", ""]))
SERIE = [("fa-seg", "30/11 · Fechar o ano sem se fechar", "Dezembro chegou. Dá para encerrar o ciclo sem se trancar dentro dele.", False),
         ("fa-segr", "30/11 · Eu prometi que este ano ia ser diferente", "Quando a gente se recolhe no fim do ano, e o que pode ajudar a fechar o ciclo com companhia.", False),
         ("fa-ter", "1/12 · 5 sinais de que você está se fechando", "Convites que pesam, mensagens sem resposta, um balanço só de falhas, sono que não descansa e o cuidado adiado para janeiro.", False),
         ("fa-qua", "2/12 · Fui fazer o balanço do ano e só listei o que deu errado", "Perguntas mais gentis para o balanço: o que eu sustentei, o que eu atravessei, quem esteve comigo.", True),
         ("fa-qui", "3/12 · Quando alguém que você ama se fecha no fim do ano", "O que costuma ajudar, e o que costuma afastar.", True),
         ("fa-inv", "3/12 · Como é dar o primeiro passo na KN", "Do primeiro contato à primeira conversa, e o grupo de fim de ano para vir em dupla.", True),
         ("fa-sex", "4/12 · O que fica deste ano?", "Quatro perguntas para um balanço afetivo. Leia também “O que fica do ano”.", True),
         ("fa-dom", "6/12 · Para guardar desta semana", "Três frases para voltar a elas ao longo de dezembro.", True)]
serie_html = ('      <div class="rf-serie">\n        <p class="eyebrow">Série Fechar o ano sem se fechar</p>\n'
              '        <p class="rf-cred">A cada dia desta semana, um novo conteúdo no Instagram e aqui, com o contexto completo.</p>\n        <ul>'
              + "".join(f'<li{" hidden" if h else ""} data-agendado="serie-{k}"><b>{t}</b><br>{d} <!--IG:{k}--></li>' for k, t, d, h in SERIE)
              + '</ul>\n        <p class="rf-teaser" id="rf-teaser"></p>\n      </div>\n')
nova = site_article(arts[0], "rf-7", "Reflexão da semana", "", "fa-qua", "2 de dezembro de 2026", serie_html)
texto2 = site_article(arts[1], "rf-oquefica", "Texto da semana", ' hidden data-agendado="texto-oquefica"', "fa-sex", "4 de dezembro de 2026")

ant = f'''      <details>
        <summary>Ou isto ou aquilo: o que a gente compra quando compra demais <span class="small">(nov/26)</span></summary>
        {rf6_old}
      </details>
      <details>
        <summary>Black Friday com calma <span class="small">(nov/26)</span></summary>
        {rfb_old}
      </details>
'''
novo = html[:i6] + nova + "\n\n    " + texto2 + html[jb:]
if oculto: novo = novo.replace(oculto.group(0), "")
k = novo.index('<p class="small">As reflexões ficam guardadas aqui, da mais recente para a mais antiga.</p>\n')
k = novo.index("\n", k) + 1
novo = novo[:k] + ant + novo[k:]
oldcard = re.search(r'(<button class="card rf-home" data-go="reflexoes">\s*<p class="rf-selo">Reflexão da semana</p>\s*)<b>.*?</b>\s*<span>.*?</span>', novo, re.S)
novo = novo.replace(oldcard.group(0), oldcard.group(1) + '<b>Fechar o ano sem se fechar</b>\n        <span>Sobre o balanço de fim de ano e o risco de se recolher demais, com Wilfred Bion e Guimarães Rosa.</span>')
assert novo.count('id="rf-teaser"') == 1 and 'id="rf-7"' in novo and 'id="rf-6"' in novo and 'id="rf-blackfriday"' in novo and 'id="rf-oquefica"' in novo
open(f"{R}/posts/2026-12-02-1929-site-semana/index_novo.html", "w", encoding="utf-8").write(novo)
print("posts:", len(posts), "status:", STATUS, "index_novo:", len(novo), "antes:", len(html))
