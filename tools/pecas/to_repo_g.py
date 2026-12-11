# Semana 14 a 20/12/2026 (festas, saudade e família): grava mídias, posts e o index da semana.
# Uso: STATUS=aprovado KN_WORK=... REPO=... python3 to_repo_g.py   (rodar só depois do "pode publicar")
import json, os, shutil, sys, re
S = os.environ.get("KN_WORK", "/tmp/kn_work")
R = os.environ.get("REPO", "/home/claude/kncasadeintegracao.github.io")
STATUS = os.environ.get("STATUS", "aguardando_aprovacao")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import assemble_g as A

MD = "midia/2026-12-festas"
os.makedirs(f"{R}/{MD}", exist_ok=True)
for f in os.listdir(S + "/site_g/midia"):
    shutil.copy(f"{S}/site_g/midia/{f}", f"{R}/{MD}/{f}")
m = lambda f: f"{MD}/{f}"
MP4 = {("seg", 2), ("ter", 6), ("qui", 4), ("inv", 4), ("sex", 4), ("dom", 4)}
car = lambda pre, n: [m(f"{pre}_c{i:02d}.{'mp4' if (pre, i) in MP4 else 'jpg'}") for i in range(1, n + 1)]

posts = []
def P(folder, **kw):
    kw["status"] = STATUS; posts.append((folder, kw))

P("2026-12-14-1230-carrossel-festas", tipo="carrossel", agendar_para="2026-12-14T12:30:00-03:00", imagens=car("seg", 6), legenda=A.CAP_SEG, site_marcador="fg-seg")
P("2026-12-14-1235-story", tipo="story", agendar_para="2026-12-14T12:30:00-03:00", midia=m("seg_story.jpg"))
P("2026-12-14-1930-reels-abertura", tipo="reels", agendar_para="2026-12-14T19:30:00-03:00", video=m("seg_reels.mp4"), capa=m("seg_reels_capa.jpg"), legenda=A.CAP_SEG_R, site_marcador="fg-segr")
P("2026-12-14-1935-story", tipo="story", agendar_para="2026-12-14T19:30:00-03:00", midia=m("seg_story2.jpg"))
P("2026-12-15-1230-carrossel-situacoes", tipo="carrossel", agendar_para="2026-12-15T12:30:00-03:00", imagens=car("ter", 7), legenda=A.CAP_TER, site_marcador="fg-ter")
P("2026-12-16-1929-site-semana", tipo="site", agendar_para="2026-12-16T19:29:00-03:00", acao="trocar_index", arquivo="index_novo.html")
P("2026-12-16-1930-reels-voltar-para-casa", tipo="reels", agendar_para="2026-12-16T19:30:00-03:00", video=m("qua_reels.mp4"), capa=m("qua_reels_capa.jpg"), legenda=A.CAP_QUA, site_marcador="fg-qua")
P("2026-12-16-1935-story", tipo="story", agendar_para="2026-12-16T19:30:00-03:00", midia=m("qua_story.jpg"))
P("2026-12-17-1230-carrossel-respostas", tipo="carrossel", agendar_para="2026-12-17T12:30:00-03:00", imagens=car("qui", 7), legenda=A.CAP_QUI, site_marcador="fg-qui")
P("2026-12-17-1930-carrossel-recesso", tipo="carrossel", agendar_para="2026-12-17T19:30:00-03:00", imagens=car("inv", 6), legenda=A.CAP_INV, site_marcador="fg-inv")
P("2026-12-17-1935-story", tipo="story", agendar_para="2026-12-17T19:30:00-03:00", midia=m("inv_story.jpg"))
P("2026-12-18-1230-carrossel-saudade", tipo="carrossel", agendar_para="2026-12-18T12:30:00-03:00", imagens=car("sex", 6), legenda=A.CAP_SEX, site_marcador="fg-sex")
P("2026-12-18-1235-story", tipo="story", agendar_para="2026-12-18T12:30:00-03:00", midia=m("sex_story.jpg"))
P("2026-12-19-1030-story-pergunta", tipo="story", agendar_para="2026-12-19T10:30:00-03:00", midia=m("sab_story1.jpg"))
P("2026-12-19-1700-story-agendar", tipo="story", agendar_para="2026-12-19T17:00:00-03:00", midia=m("sab_story2.jpg"))
P("2026-12-20-1930-carrossel-guardar", tipo="carrossel", agendar_para="2026-12-20T19:30:00-03:00", imagens=car("dom", 5), legenda=A.CAP_DOM, site_marcador="fg-dom")
P("2026-12-20-1935-story", tipo="story", agendar_para="2026-12-20T19:30:00-03:00", midia=m("dom_story.jpg"))

for folder, post in posts:
    assert not os.path.exists(f"{R}/posts/{folder}"), folder
    os.makedirs(f"{R}/posts/{folder}")
    json.dump(post, open(f"{R}/posts/{folder}/post.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# ---------- marcadores escondidos no index atual (segunda e terça saem antes da troca) ----------
html = open(f"{R}/index.html", encoding="utf-8").read()
if "fg-seg-->" not in html:
    k = html.index('<div class="rf-anteriores">')
    html = html[:k] + '<span hidden><!--IG:fg-seg--><!--IG:fg-segr--><!--IG:fg-ter--></span>\n\n    ' + html[k:]
    open(f"{R}/index.html", "w", encoding="utf-8").write(html)

# ---------- novo index (troca às 19h29 de quarta) ----------
def bloco(h, start, end="</article>"):
    i = h.index(start); j = h.index(end, i) + len(end); return i, j
novo = html
# o que já terá ido ao ar até quarta: revelar no novo index
for mk in ("texto-cansaco", "texto-saudade", "serie-dc-sex", "serie-dc-dom"):
    novo = novo.replace(f' hidden data-agendado="{mk}"', f' data-agendado="{mk}"')
i8, j8 = bloco(novo, '<article class="card reflexao destaque" id="rf-8">')
rf8_old = (novo[i8:j8].replace('<article class="card reflexao destaque" id="rf-8">', '<article class="card reflexao" id="rf-8">')
           .replace('      <p class="rf-selo">Reflexão da semana</p>\n', '', 1)
           .replace('        <p class="rf-teaser" id="rf-teaser"></p>\n', ''))
ic, jc = bloco(novo, '<article class="card reflexao" id="rf-cansaco"')
rfc_old = novo[ic:jc].replace('      <p class="rf-selo">Texto da semana</p>\n', '', 1)
# tira o cansaço do lugar atual
novo = novo[:ic] + novo[jc:].lstrip()
i8, j8 = bloco(novo, '<article class="card reflexao" id="rf-8">' if False else '<article class="card reflexao destaque" id="rf-8">')

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "to_repo_p.py")).read().split("arts = A.ARTS")[1].split("SERIE = [")[0].join(["arts = A.ARTS", ""]))
SERIE = [("fg-seg", "14/12 · Festas, saudade e família", "A mesa de fim de ano junta afeto, lembranças e, às vezes, velhas tensões.", False),
         ("fg-segr", "14/12 · Todo ano eu prometo que não vou discutir na ceia", "Por que a mesa esquenta nas festas e algumas escolhas para estar com a família sem se perder de si.", False),
         ("fg-ter", "15/12 · 5 situações que esquentam a mesa de fim de ano", "Perguntas sobre a vida dos outros, comentários sobre o corpo, política, comparações e mágoas antigas.", False),
         ("fg-qua", "16/12 · Na casa dos meus pais, eu volto a ter 15 anos", "A família lembra quem a gente foi e nem sempre enxerga quem a gente é hoje.", True),
         ("fg-qui", "17/12 · O que responder quando a pergunta incomoda", "Frases curtas e gentis para a mesa de fim de ano.", True),
         ("fg-inv", "17/12 · A KN entra em recesso, o cuidado continua", "Os últimos atendimentos de 2026 e como reservar o seu horário para janeiro.", True),
         ("fg-sex", "18/12 · Quando falta alguém à mesa", "Quatro gestos para dar lugar à saudade nas festas. Leia também “A saudade do que foi bom”.", True),
         ("fg-dom", "20/12 · Para guardar desta semana", "Três frases para levar às festas.", True)]
serie_html = ('      <div class="rf-serie">\n        <p class="eyebrow">Série Festas, saudade e família</p>\n'
              '        <p class="rf-cred">A cada dia desta semana, um novo conteúdo no Instagram e aqui, com o contexto completo.</p>\n        <ul>'
              + "".join(f'<li{" hidden" if h else ""} data-agendado="serie-{k}"><b>{t}</b><br>{d} <!--IG:{k}--></li>' for k, t, d, h in SERIE)
              + '</ul>\n        <p class="rf-teaser" id="rf-teaser"></p>\n      </div>\n')
nova = site_article(arts[0], "rf-9", "Reflexão da semana", "", "fg-qua", "16 de dezembro de 2026", serie_html)
novo = novo[:i8] + nova + novo[j8:]
# texto da semana: o da saudade ganha o selo
novo = novo.replace('<article class="card reflexao" id="rf-saudade" data-agendado="texto-saudade">\n      <h3>',
                    '<article class="card reflexao" id="rf-saudade" data-agendado="texto-saudade">\n      <p class="rf-selo">Texto da semana</p>\n      <h3>', 1)
oculto = re.search(r'<span hidden><!--IG:fg-seg-->.*?</span>\n\n    ', novo, re.S)
if oculto: novo = novo.replace(oculto.group(0), "")
ant = f'''      <details>
        <summary>Dezembro cansado <span class="small">(dez/26)</span></summary>
        {rf8_old}
      </details>
      <details>
        <summary>O cansaço de quem pode tudo <span class="small">(dez/26)</span></summary>
        {rfc_old}
      </details>
'''
k = novo.index('<p class="small">As reflexões ficam guardadas aqui, da mais recente para a mais antiga.</p>\n')
k = novo.index("\n", k) + 1
novo = novo[:k] + ant + novo[k:]
oldcard = re.search(r'(<button class="card rf-home" data-go="reflexoes">\s*<p class="rf-selo">Reflexão da semana</p>\s*)<b>.*?</b>\s*<span>.*?</span>', novo, re.S)
novo = novo.replace(oldcard.group(0), oldcard.group(1) + '<b>Voltar para casa no fim do ano</b>\n        <span>Sobre as festas em família e os conflitos que voltam à mesa, com Donald Winnicott e Cecília Meireles.</span>')
assert novo.count('id="rf-teaser"') == 1 and novo.count('id="rf-9"') == 1 and novo.count('id="rf-8"') == 1 and novo.count('id="rf-cansaco"') == 1
assert novo.count('id="rf-saudade"') == 1 and 'id="rf-esperanca"' in novo and "CONTADOR DE VISITAS" in novo
assert ' hidden data-agendado="texto-' not in novo
open(f"{R}/posts/2026-12-16-1929-site-semana/index_novo.html", "w", encoding="utf-8").write(novo)
print("posts:", len(posts), "status:", STATUS, "index_novo:", len(novo), "antes:", len(html))
