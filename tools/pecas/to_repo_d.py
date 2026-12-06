# Semana 7 a 13/12/2026 (dezembro cansado): grava mídias, posts e o index da semana.
# Uso: STATUS=aprovado KN_WORK=... python3 to_repo_d.py   (rodar só depois do "pode publicar")
# Stories: "agendar_para" no mesmo minuto da peça principal e pasta com minuto +5 (regra de 2/12/2026).
import json, os, shutil, sys, re
S = os.environ.get("KN_WORK", "/tmp/kn_work")
R = os.environ.get("REPO", "/home/claude/kncasadeintegracao.github.io")
STATUS = os.environ.get("STATUS", "aguardando_aprovacao")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import assemble_d as A

MD = "midia/2026-12-cansado"
os.makedirs(f"{R}/{MD}", exist_ok=True)
for f in os.listdir(S + "/site_d/midia"):            # arquivos já sem metadados
    shutil.copy(f"{S}/site_d/midia/{f}", f"{R}/{MD}/{f}")
m = lambda f: f"{MD}/{f}"
MP4 = {("seg", 2), ("ter", 6), ("qui", 5), ("inv", 4), ("sex", 4), ("dom", 4)}
car = lambda pre, n: [m(f"{pre}_c{i:02d}.{'mp4' if (pre, i) in MP4 else 'jpg'}") for i in range(1, n + 1)]

posts = []
def P(folder, **kw):
    kw["status"] = STATUS; posts.append((folder, kw))

P("2026-12-07-1230-carrossel-dezembro-cansado", tipo="carrossel", agendar_para="2026-12-07T12:30:00-03:00", imagens=car("seg", 6), legenda=A.CAP_SEG, site_marcador="dc-seg")
P("2026-12-07-1235-story", tipo="story", agendar_para="2026-12-07T12:30:00-03:00", midia=m("seg_story.jpg"))
P("2026-12-07-1930-reels-abertura", tipo="reels", agendar_para="2026-12-07T19:30:00-03:00", video=m("seg_reels.mp4"), capa=m("seg_reels_capa.jpg"), legenda=A.CAP_SEG_R, site_marcador="dc-segr")
P("2026-12-07-1935-story", tipo="story", agendar_para="2026-12-07T19:30:00-03:00", midia=m("seg_story2.jpg"))
P("2026-12-08-1230-carrossel-agenda", tipo="carrossel", agendar_para="2026-12-08T12:30:00-03:00", imagens=car("ter", 7), legenda=A.CAP_TER, site_marcador="dc-ter")
P("2026-12-09-1929-site-semana", tipo="site", agendar_para="2026-12-09T19:29:00-03:00", acao="trocar_index", arquivo="index_novo.html")
P("2026-12-09-1930-reels-sim-para-tudo", tipo="reels", agendar_para="2026-12-09T19:30:00-03:00", video=m("qua_reels.mp4"), capa=m("qua_reels_capa.jpg"), legenda=A.CAP_QUA, site_marcador="dc-qua")
P("2026-12-09-1935-story", tipo="story", agendar_para="2026-12-09T19:30:00-03:00", midia=m("qua_story.jpg"))
P("2026-12-10-1230-carrossel-sinais", tipo="carrossel", agendar_para="2026-12-10T12:30:00-03:00", imagens=car("qui", 7), legenda=A.CAP_QUI, site_marcador="dc-qui")
P("2026-12-10-1930-carrossel-dizer-nao", tipo="carrossel", agendar_para="2026-12-10T19:30:00-03:00", imagens=car("inv", 7), legenda=A.CAP_INV, site_marcador="dc-inv")
P("2026-12-10-1935-story", tipo="story", agendar_para="2026-12-10T19:30:00-03:00", midia=m("inv_story.jpg"))
P("2026-12-11-1229-site-texto", tipo="site", agendar_para="2026-12-11T12:29:00-03:00", acao="revelar", marcador="texto-cansaco")
P("2026-12-11-1230-carrossel-pausas", tipo="carrossel", agendar_para="2026-12-11T12:30:00-03:00", imagens=car("sex", 6), legenda=A.CAP_SEX, site_marcador="dc-sex")
P("2026-12-11-1235-story", tipo="story", agendar_para="2026-12-11T12:30:00-03:00", midia=m("sex_story.jpg"))
P("2026-12-12-1030-story-pergunta", tipo="story", agendar_para="2026-12-12T10:30:00-03:00", midia=m("sab_story1.jpg"))
P("2026-12-12-1700-story-agendar", tipo="story", agendar_para="2026-12-12T17:00:00-03:00", midia=m("sab_story2.jpg"))
P("2026-12-13-1930-carrossel-guardar", tipo="carrossel", agendar_para="2026-12-13T19:30:00-03:00", imagens=car("dom", 5), legenda=A.CAP_DOM, site_marcador="dc-dom")
P("2026-12-13-1935-story", tipo="story", agendar_para="2026-12-13T19:30:00-03:00", midia=m("dom_story.jpg"))

for folder, post in posts:
    os.makedirs(f"{R}/posts/{folder}", exist_ok=True)
    json.dump(post, open(f"{R}/posts/{folder}/post.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# ---------- marcadores escondidos no index atual (segunda e terça saem antes da troca) ----------
html = open(f"{R}/index.html", encoding="utf-8").read()
if "<!--IG:dc-seg-->" not in html and "<!--IGL:dc-seg-->" not in html:
    k = html.index('<div class="rf-anteriores">')
    html = html[:k] + '<span hidden><!--IG:dc-seg--><!--IG:dc-segr--><!--IG:dc-ter--></span>\n\n    ' + html[k:]
    open(f"{R}/index.html", "w", encoding="utf-8").write(html)

# ---------- novo index (troca às 19h29 de quarta) ----------
def bloco(h, start, end="</article>"):
    i = h.index(start); j = h.index(end, i) + len(end); return i, j
i7, j7 = bloco(html, '<article class="card reflexao destaque" id="rf-7">')
rf7_old = html[i7:j7].replace('<article class="card reflexao destaque" id="rf-7">', '<article class="card reflexao" id="rf-7">').replace('      <p class="rf-selo">Reflexão da semana</p>\n', '', 1)
rf7_old = rf7_old.replace('        <p class="rf-teaser" id="rf-teaser"></p>\n', '').replace(' hidden data-agendado="serie-fa-', ' data-agendado="serie-fa-')
io, jo = bloco(html, '<article class="card reflexao" id="rf-oquefica"')
rfo_old = html[io:jo].replace('      <p class="rf-selo">Texto da semana</p>\n', '', 1)
oculto = re.search(r'<span hidden><!--IG[L]?:dc-seg-->.*?</span>\n\n    ', html, re.S)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "to_repo_p.py")).read().split("arts = A.ARTS")[1].split("SERIE = [")[0].join(["arts = A.ARTS", ""]))
SERIE = [("dc-seg", "7/12 · Dezembro cansado", "Mal começou o mês e a agenda já parece maior do que a gente.", False),
         ("dc-segr", "7/12 · Dezembro mal começou e eu já estou contando os dias", "O cansaço acumulado do ano encontra a agenda mais cheia do ano. E o que ele costuma pedir: escolha.", False),
         ("dc-ter", "8/12 · 5 perguntas para fazer à sua agenda de dezembro", "Eu quero ir ou acho que devo ir? O que deixo de fazer se disser sim? Como quero chegar ao dia 25?", False),
         ("dc-qua", "9/12 · Eu disse sim para todos os convites e não aproveitei nenhum", "Quando o cansaço já não passa com descanso, e por que ele merece ser escutado.", True),
         ("dc-qui", "10/12 · Quando o cansaço de fim de ano pede cuidado", "Quatro sinais de esgotamento e quando procurar ajuda.", True),
         ("dc-inv", "10/12 · Como dizer não a um convite sem culpa", "Frases prontas para dezembro e um espaço para entender de onde vem a culpa de recusar.", True),
         ("dc-sex", "11/12 · Descansos que cabem em dezembro", "Quatro pausas curtas para os dias mais cheios. Leia também “O cansaço de quem pode tudo”.", True),
         ("dc-dom", "13/12 · Para guardar desta semana", "Três frases para os dias mais cheios do mês.", True)]
serie_html = ('      <div class="rf-serie">\n        <p class="eyebrow">Série Dezembro cansado</p>\n'
              '        <p class="rf-cred">A cada dia desta semana, um novo conteúdo no Instagram e aqui, com o contexto completo.</p>\n        <ul>'
              + "".join(f'<li{" hidden" if h else ""} data-agendado="serie-{k}"><b>{t}</b><br>{d} <!--IG:{k}--></li>' for k, t, d, h in SERIE)
              + '</ul>\n        <p class="rf-teaser" id="rf-teaser"></p>\n      </div>\n')
nova = site_article(arts[0], "rf-8", "Reflexão da semana", "", "dc-qua", "9 de dezembro de 2026", serie_html)
texto2 = site_article(arts[1], "rf-cansaco", "Texto da semana", ' hidden data-agendado="texto-cansaco"', "dc-sex", "11 de dezembro de 2026")

ant = f'''      <details>
        <summary>Fechar o ano sem se fechar <span class="small">(dez/26)</span></summary>
        {rf7_old}
      </details>
      <details>
        <summary>O que fica do ano <span class="small">(dez/26)</span></summary>
        {rfo_old}
      </details>
'''
# rf-7 sai do destaque; "Pausa para a esperança" (rf-esperanca) fica onde está; rf-oquefica vai para as anteriores
novo = html[:i7] + nova + "\n\n    " + html[j7:io] + texto2 + html[jo:]
if oculto: novo = novo.replace(oculto.group(0), "")
k = novo.index('<p class="small">As reflexões ficam guardadas aqui, da mais recente para a mais antiga.</p>\n')
k = novo.index("\n", k) + 1
novo = novo[:k] + ant + novo[k:]
oldcard = re.search(r'(<button class="card rf-home" data-go="reflexoes">\s*<p class="rf-selo">Reflexão da semana</p>\s*)<b>.*?</b>\s*<span>.*?</span>', novo, re.S)
novo = novo.replace(oldcard.group(0), oldcard.group(1) + '<b>Dezembro cansado</b>\n        <span>Sobre o excesso de compromissos de fim de ano e o cansaço que já não passa com descanso, com Herbert Freudenberger e Mario Quintana.</span>')
assert novo.count('id="rf-teaser"') == 1 and all(f'id="{x}"' in novo for x in ("rf-8", "rf-7", "rf-esperanca", "rf-oquefica", "rf-cansaco", "rf-6"))
assert 'data-anchor="rf-esperanca"' in novo and "CONTADOR DE VISITAS" in novo and novo.count("CONTADOR DE VISITAS") == html.count("CONTADOR DE VISITAS")
open(f"{R}/posts/2026-12-09-1929-site-semana/index_novo.html", "w", encoding="utf-8").write(novo)
print("posts:", len(posts), "status:", STATUS, "index_novo:", len(novo), "antes:", len(html))
