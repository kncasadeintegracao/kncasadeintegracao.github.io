# Semana 21 a 27/12/2026 (Natal e presença), aprovada pela Dra. Katheryne em 19/12: grava mídias, posts e o index da semana.
# Uso: STATUS=aprovado KN_WORK=... REPO=... python3 to_repo_i.py
import json, os, shutil, sys, re
S = os.environ["KN_WORK"]; R = os.environ["REPO"]; STATUS = os.environ.get("STATUS", "aguardando_aprovacao")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import assemble_i as A
MD = "midia/2026-12-natal"; os.makedirs(f"{R}/{MD}", exist_ok=True); SRC = S + "/site_i/midia"
for f in os.listdir(SRC): shutil.copy(f"{SRC}/{f}", f"{R}/{MD}/{f}")
m = lambda f: f"{MD}/{f}"
car = lambda pre: [m(f) for f in sorted(os.listdir(SRC)) if re.match(pre + r"_c\d\d\.", f)]
def P(dia, hm, nome, quando=None, **kw):
    q = quando or hm[:2] + ":" + hm[2:]; d = f"{R}/posts/2026-12-{dia}-{hm}-{nome}"; assert not os.path.exists(d), d
    for k in ("midia", "video", "capa"):
        if k in kw: assert os.path.exists(f"{R}/{kw[k]}"), kw[k]
    os.makedirs(d); json.dump(dict(agendar_para=f"2026-12-{dia}T{q}:00-03:00", **kw, status=STATUS), open(d + "/post.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2); return d
def carr(dia, hm, nome, pre, mk): P(dia, hm, "carrossel-" + nome, tipo="carrossel", imagens=car(pre), legenda=A.CAP[pre], site_marcador=mk, primeiro_comentario=A.COM[pre])
def reel(dia, hm, nome, pre, chave, mk, **k): P(dia, hm, "reels-" + nome, tipo="reels", video=m(pre + "_reels.mp4"), capa=m(pre + "_reels_capa.jpg"), legenda=A.CAP[chave], site_marcador=mk, primeiro_comentario=A.COM[chave], **k)
def story(dia, hm, q, f, nome="story"): P(dia, hm, nome, quando=q, tipo="story", midia=m(f))
carr("21", "1230", "natal-encontro", "seg", "nt-seg"); story("21", "1235", "12:30", "seg_story.mp4")
reel("21", "1930", "melhor-presente", "seg", "segr", "nt-segr"); story("21", "1935", "19:30", "seg_story2.mp4")
carr("22", "1230", "convites", "ter", "nt-ter")
SITE = P("23", "1929", "site-semana", tipo="site", acao="trocar_index", arquivo="index_novo.html")
reel("23", "1930", "mesa-de-verdade", "qua", "qua", "nt-qua"); story("23", "1935", "19:30", "qua_story.mp4")
carr("24", "1230", "gestos-ceia", "qui", "nt-qui")
carr("24", "1930", "criancas-natal", "inv", "nt-inv"); story("24", "1935", "19:30", "inv_story.mp4")
# especial da noite de Natal: fica pronto às 00h08 para estar no ar por volta de 00h10
reel("25", "0010", "especial-natal", "noi", "noi", "nt-noi", quando="00:08"); story("25", "0015", "00:08", "noi_reels.mp4", "story-especial-natal")
P("25", "1229", "site-texto", tipo="site", acao="revelar", marcador="texto-ceia")
carr("25", "1230", "feliz-natal", "sex", "nt-sex"); story("25", "1235", "12:30", "sex_story.mp4")
story("26", "1030", "10:30", "sab_story1.mp4", "story-pergunta"); story("26", "1700", "17:00", "sab_story2.mp4", "story-agendar")
carr("27", "1930", "guardar", "dom", "nt-dom"); story("27", "1935", "19:30", "dom_story.mp4")

# ---------- index ----------
h = open(f"{R}/index.html", encoding="utf-8").read()
k = h.index('<div class="rf-anteriores">'); oculto = '<span hidden><!--IG:nt-seg--><!--IG:nt-segr--><!--IG:nt-ter--></span>\n\n    '
assert "nt-seg" not in h; novo = h; h = h[:k] + oculto + h[k:]; open(f"{R}/index.html", "w", encoding="utf-8").write(h)
arts = re.findall(r"<article>(.*?)</article>", A.ARTS, re.S); it = lambda s: s.replace("<em>", "<i>").replace("</em>", "</i>")
def artigo(a, aid, selo, attr, mk, data, serie=""):
    refs = re.search(r'<div class="refs">(.*?)</div>\s*<p>(.*)</div>', a.split('<div class="sign">')[0], re.S); corpo = a.split('<div class="refs">')[0].split('<div class="sign">')[0]
    ps = "".join(f"        <p>{it(p)}</p>\n" for p in re.findall(r"<p>(.*?)</p>", corpo, re.S))
    rf = " · ".join(it(x) for x in re.findall(r"<p>(.*?)</p>", a.split('<div class="refs">')[1].split('<div class="sign">')[0], re.S)) if '<div class="refs">' in a else ""
    return f'''<article class="card reflexao{' destaque' if serie else ''}" id="{aid}"{attr}>
      <p class="rf-selo">{selo}</p>
      <h3>{re.search("<h2>(.*?)</h2>", a).group(1)}</h3>
      <p class="rf-data">(Katheryne Nazer – dez/26)</p>
      <div class="rf-texto">
{ps}      </div>
      <div class="rf-acoes">
        <a class="btn" href="https://wa.me/5511949772000?text=Ol%C3%A1%21%20Li%20o%20texto%20do%20site%20e%20gostaria%20de%20agendar%20um%20atendimento." target="_blank" rel="noopener">Marcar um atendimento</a>
        <button class="btn ghost" type="button" onclick="window.kikaOpen&&window.kikaOpen()">Conversar com a Kika</button>
        <!--IG:{mk}-->
      </div>
{serie}      <div class="rf-assina">
        <p class="rf-autora">Katheryne Solange Muniz Nazer</p>
        <p class="rf-cred">Responsável Técnica · KN Casa de Integração®<br>Psicóloga · Neuropsicóloga · CRP 06/117.713</p>
        <p class="rf-cred">São Paulo, {data}</p>
        <p class="rf-lema">Cuidar de pessoas. Formar profissionais. Transformar realidades.</p>
      </div>
{f'      <p class="rf-ref">Referências: {rf}</p>' + chr(10) if rf else ''}      <p class="rf-ref">© 2026 KN Casa de Integração®. Todos os direitos reservados.</p>
    </article>'''
SERIE = [("nt-seg", "21/12 · Natal é encontro", "Ideias simples para chegar perto de quem a gente ama.", 0), ("nt-segr", "21/12 · Qual foi o melhor presente que você já ganhou?", "Talvez ele nem tenha vindo em uma caixa. Quem estava com você faz parte do presente.", 0),
 ("nt-ter", "22/12 · 5 convites para chegar mais perto", "Um telefonema, um café, mais um prato à mesa, um bilhete à mão e um abraço demorado.", 0), ("nt-qua", "23/12 · Neste Natal, eu quero estar à mesa de verdade", "Celular no cestinho, história ouvida até o fim e um brinde a quem veio.", 1),
 ("nt-qui", "24/12 · Cinco gestos que aquecem a ceia", "Ideias simples para fazer na mesma noite, com a família toda.", 1), ("nt-inv", "24/12 · O que as crianças guardam do Natal", "Brincar junto, ajudar, descansar e ter a certeza de que são queridas.", 1),
 ("nt-noi", "25/12 · Agora é oficial: é Natal!", "Um vídeo sobre abraços, afeto e as luzes que se acendem fora e dentro da gente. Um beijo da Kathy.", 1), ("nt-sex", "25/12 · Feliz Natal!", "Com carinho, de toda a KN Casa de Integração®. Leia também “O dia seguinte à ceia”.", 1),
 ("nt-dom", "27/12 · Para guardar desta semana", "Três frases sobre encontro e presença para levar com você.", 1)]
serie = ('      <div class="rf-serie">\n        <p class="eyebrow">Série Natal e presença</p>\n        <p class="rf-cred">A cada dia desta semana, um novo conteúdo no Instagram e aqui, com o contexto completo.</p>\n        <ul>'
  + "".join(f'<li{" hidden" if o else ""} data-agendado="serie-{a}"><b>{t}</b><br>{d} <!--IG:{a}--></li>' for a, t, d, o in SERIE) + '</ul>\n        <p class="rf-teaser" id="rf-teaser"></p>\n      </div>\n')
novo = novo.replace('<li hidden data-agendado="serie-fg-dom">', '<li data-agendado="serie-fg-dom">')
def corta(ini):
    global novo
    i = novo.index(ini); j = novo.index("</article>", i) + 10; b = novo[i:j]; return i, j, b
i, j, b9 = corta('<article class="card reflexao destaque" id="rf-9">')
novo = novo[:i] + artigo(arts[0], "rf-10", "Reflexão da semana", "", "nt-qua", "23 de dezembro de 2026", serie) + novo[j:]
b9 = b9.replace(" destaque", "", 1).replace('      <p class="rf-selo">Reflexão da semana</p>\n', "", 1).replace('        <p class="rf-teaser" id="rf-teaser"></p>\n', "")
i, j, bs = corta('<article class="card reflexao" id="rf-saudade"')
novo = novo[:i] + artigo(arts[1], "rf-ceia", "Texto da semana", ' hidden data-agendado="texto-ceia"', "nt-sex", "25 de dezembro de 2026") + novo[j:]
bs = bs.replace('      <p class="rf-selo">Texto da semana</p>\n', "", 1)
ant = "".join(f'      <details>\n        <summary>{t} <span class="small">(dez/26)</span></summary>\n        {b}\n      </details>\n' for t, b in (("Voltar para casa no fim do ano", b9), ("A saudade do que foi bom", bs)))
z = '<p class="small">As reflexões ficam guardadas aqui, da mais recente para a mais antiga.</p>\n'; q = novo.index(z) + len(z); novo = novo[:q] + ant + novo[q:]
c = re.search(r'(<button class="card rf-home" data-go="reflexoes">\s*<p class="rf-selo">Reflexão da semana</p>\s*)<b>.*?</b>\s*<span>.*?</span>', novo, re.S)
novo = novo.replace(c.group(0), c.group(1) + "<b>A mesa que a gente inventa</b>\n        <span>Sobre escutar a própria casa e inventar a festa que cabe nela, com Mário de Andrade, Christian Dunker e Cláudio Thebas.</span>")
for x in ('id="rf-teaser"', 'id="rf-10"', 'id="rf-9"', 'id="rf-ceia"', 'id="rf-saudade"', 'id="rf-esperanca"'): assert novo.count(x) == 1, x
assert "CONTADOR DE VISITAS" in novo and novo.count("<article") == novo.count("</article>") == h.count("<article") + 2
open(SITE + "/index_novo.html", "w", encoding="utf-8").write(novo); print("ok", STATUS, len(h), len(novo))
