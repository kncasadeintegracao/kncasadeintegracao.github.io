# Index da semana (troca na quarta, 19h29) a partir do index da semana anterior. Genérico desde as semanas de janeiro/2027.
# Uso: python3 site.py <semana: 11|18|25> <pasta do index anterior> <pasta nova>
#   prev = dict(rf=id da reflexão anterior, rf_tit, rf_mes, tx=id do texto anterior, tx_marca, tx_tit, tx_resumo, tx_mes, kitty=marca da fala anterior, serie=prefixo, mini=(arquivo, título))
import re,sys;sys.path.insert(0,'/tmp/kn_work/wjan');from textos import W
R='/home/claude/kncasadeintegracao.github.io/posts/'
w,ant,nova=sys.argv[1:4];D=W[w];RF,TX,K,SER=D['REF'],D['TX'],D['KITTY'],D['SERIE']
PREV={'11':dict(rf='rf-12',rf_tit='Recomeçar, sempre',rf_mes='jan/27',tx='rf-mensagem',tx_marca='texto-mensagem',tx_tit='A primeira mensagem',tx_resumo='Sobre a mensagem que fica nos rascunhos e o primeiro passo que cabe num “oi”.',tx_mes='jan/27',kitty='kitty-cuidado',serie='ja',mini=('2027-01-07-cuidado','Autocuidado em 2027','kh-cuidado'))}
for a,b in [('11','18'),('18','25')]:
    P=W[a];PREV[b]=dict(rf=P['REF']['id'],rf_tit=P['REF']['titulo'],rf_mes='jan/27',tx=P['TX']['id'],tx_marca=P['TX']['marca'],tx_tit=P['TX']['titulo'],tx_resumo=P['TX']['resumo'],tx_mes='jan/27',kitty=P['KITTY']['marca'],serie=P['SERIE'][0][0].split('-')[0],mini=(P['KITTY']['arq'],P['KITTY']['curto'],P['KITTY']['ig']))
p=PREV[w];h=open(R+ant+'/index_novo.html',encoding='utf-8').read()
# 1) o que já saiu até a quarta fica visível
h=h.replace(f' hidden data-agendado="{p["kitty"]}"',f' data-agendado="{p["kitty"]}"').replace(f' hidden data-agendado="{p["tx_marca"]}"',f' data-agendado="{p["tx_marca"]}"')
h=re.sub(r' hidden data-agendado="(serie-(?:'+p['serie']+'|'+p['mini'][2].split('-')[0]+')-[a-z]+)"',r' data-agendado="\1"',h)
WA='https://wa.me/5511949772000?text=Ol%C3%A1%21%20Li%20o%20texto%20do%20site%20e%20gostaria%20de%20agendar%20um%20atendimento.'
# 2) Início: botões
a=h.index('<button class="card rf-home" data-go="reflexoes">');b=h.index('</div>',h.index('class="card rf-home rf-velho"'))
h=h[:a]+f'''<button class="card rf-home" data-go="reflexoes">
        <p class="rf-selo">Reflexão da semana</p>
        <b>{RF["titulo"]}</b>
        <span>{RF["resumo"]}</span>
        <em>Ler a reflexão →</em>
      </button>
      <style>.rf-home[data-agendado]:not([hidden])~.rf-velho{{display:none!important}}</style><button class="card rf-home" data-go="reflexoes" data-anchor="{TX["id"]}" hidden data-agendado="{TX["marca"]}" style="margin-top:12px">
        <p class="rf-selo">Texto autoral da semana</p>
        <b>{TX["titulo"]}</b>
        <span>{TX["resumo"]}</span>
        <em>Ler o texto →</em>
      </button>
      <button class="card rf-home rf-velho" data-go="reflexoes" data-anchor="{p["tx"]}" style="margin-top:12px">
        <p class="rf-selo">Texto autoral da semana</p>
        <b>{p["tx_tit"]}</b>
        <span>{p["tx_resumo"]}</span>
        <em>Ler o texto →</em>
      </button>
    '''+h[b:]
# 3) Kitty: a fala da semana passada (kh-nova) vira kh-velha; entra a nova, escondida
a=h.index('<div class="kh-nova"');v=h.index('<div class="kh-velha">');z=h.index('<div class="wrap" style="display:flex;flex-direction:column;gap:14px">\n      <p class="eyebrow">Quem cuida de você</p>')
old=h[a:v];liga=re.search(r'<div class="ki-liga".*?</div>',old,re.S).group(0)
old=re.sub(r'^<div class="kh-nova"[^>]*>','<div class="kh-velha">',old)
mins=re.search(r'<div class="kh-antes"><p class="eyebrow">Falas anteriores da Kitty</p>(.*?</div></div>)\s*</div>',old,re.S).group(1)
arq,tit,ig=p['mini']
mini=f'<div class="kh-mini"><img src="midia/kitty-habla/{arq}-site.jpg" alt="A Kitty fala de {tit}" loading="lazy"><div><b>{tit}</b><!--IG:{ig}--></div></div>'
kp=''.join(f'<p>{x}</p>\n        ' for x in K['kathy'])
nv=f'''<div class="kh-nova" hidden data-agendado="{K["marca"]}">
      <div class="card kh">
        <video id="kh-video-{K["ig"]}" src="midia/kitty-habla/{K["arq"]}-site.mp4" poster="midia/kitty-habla/{K["arq"]}-site.jpg" preload="none" controls playsinline aria-label="Vídeo: {K["titulo"]}, com legendas na tela"></video>
        <div class="kh-txt">
          <h3>{K["titulo"]}</h3>
          <p>{K["resumo"]}</p>
          <button class="btn" type="button" onclick="var v=document.getElementById('kh-video-{K["ig"]}');v.scrollIntoView({{behavior:'smooth',block:'center'}});v.play()">Ouça o que eu estou pensando</button>
          <!--IG:{K["ig"]}-->
          <p class="small">*Kitty faz parte da KN Casa de Integração® e é cão de Atividade Assistida por Animais (AAA).</p>
        </div>
      </div>
      {liga}
      <div class="ki">
        <div class="ki-topo"><img src="fotos/katheryne-2.jpg" alt="Dra. Katheryne, a Kathy" width="84" height="84" loading="lazy"><div><p class="eyebrow">Kathy interpreta</p><h3>O que a Kitty quis dizer</h3></div></div>
        <p class="ki-fala">{K["fala"]}</p>
        {kp}<p class="ki-ass">Com carinho, Kathy</p>
        <!--IG:{K["ig"]}-->
        <p class="small" style="margin-top:10px">Katheryne Solange Muniz Nazer · Psicóloga · CRP 06/117.713<br>{K["ref"]}</p>
      </div>
      <div class="kh-antes"><p class="eyebrow">Falas anteriores da Kitty</p>{mini}{mins}
      </div>
      </div>
      '''
h=h[:a]+nv+old.rstrip()+'\n    </div>\n    '+h[z:]
# 4) Reflexões
def corta(ini):
    global h
    i=h.index(ini);j=h.index('</article>',i)+len('</article>');s=h[i:j];h=h[:i]+h[j:];return s
rv=corta(f'<article class="card reflexao destaque" id="{p["rf"]}">');tv=corta(f'<article class="card reflexao" id="{p["tx"]}"')
rv=rv.replace(f'class="card reflexao destaque" id="{p["rf"]}"',f'class="card reflexao" id="{p["rf"]}"').replace('<p class="rf-selo">Reflexão da semana</p>\n','').replace(' id="rf-teaser"','')
tv=tv.replace('<p class="rf-selo">Texto autoral da semana</p>\n','')
li=''.join(f'<li {"" if m.split("-")[1] in ("seg","segr","ter","sp") else "hidden "}data-agendado="serie-{m}"><b>{t}</b><br>{d_} <!--IG:{m}--></li>' for m,t,d_ in SER)
P_=lambda l:''.join(f'        <p>{x}</p>\n' for x in l)
acoes=lambda mk:f'''      <div class="rf-acoes">
        <a class="btn" href="{WA}" target="_blank" rel="noopener">Marcar um atendimento</a>
        <button class="btn ghost" type="button" onclick="window.kikaOpen&&window.kikaOpen()">Conversar com a Kika</button>
        <!--IG:{mk}-->
      </div>
'''
ass=lambda d_:f'''      <div class="rf-assina">
        <p class="rf-autora">Katheryne Solange Muniz Nazer</p>
        <p class="rf-cred">Responsável Técnica · KN Casa de Integração®<br>Psicóloga · Neuropsicóloga · CRP 06/117.713</p>
        <p class="rf-cred">{d_}</p>
        <p class="rf-lema">Cuidar de pessoas. Formar profissionais. Transformar realidades.</p>
      </div>
'''
pre=SER[0][0].split('-')[0]
novo=f'''<article class="card reflexao destaque" id="{RF["id"]}">
      <p class="rf-selo">Reflexão da semana</p>
      <h3>{RF["titulo"]}</h3>
      <p class="rf-data">(Katheryne Nazer – {D["mes"]})</p>
      <div class="rf-texto">
{P_(RF["par"])}      </div>
{acoes(pre+"-qua")}      <div class="rf-serie">
        <p class="eyebrow">Série {D["serie_nome"]}</p>
        <p class="rf-cred">A cada dia desta semana, um novo conteúdo no Instagram e aqui, com o contexto completo.</p>
        <ul>{li}</ul>
        <p class="rf-teaser" id="rf-teaser"></p>
      </div>
{ass(RF["data"])}      <p class="rf-ref">{RF["refs"]}</p>
      <p class="rf-ref">© 2027 KN Casa de Integração®. Todos os direitos reservados.</p>
    </article>
    <article class="card reflexao" id="{TX["id"]}" hidden data-agendado="{TX["marca"]}">
      <p class="rf-selo">Texto autoral da semana</p>
      <h3>{TX["titulo"]}</h3>
      <p class="rf-data">(Katheryne Nazer – {D["mes"]})</p>
      <div class="rf-texto">
{P_(TX["par"])}      </div>
{acoes(pre+"-sex")}{ass(TX["data"])}      <p class="rf-ref">© 2027 KN Casa de Integração®. Todos os direitos reservados.</p>
    </article>
'''
k=h.index('<div class="rf-anteriores">');h=h[:k]+novo+'\n    '+h[k:]
k=h.index('<details>',h.index('<div class="rf-anteriores">'))
h=h[:k]+f'''<details>
        <summary>{p["tx_tit"]} <span class="small">({p["tx_mes"]})</span></summary>
        {tv}
      </details>
      <details>
        <summary>{p["rf_tit"]} <span class="small">({p["rf_mes"]})</span></summary>
        {rv}
      </details>
      '''+h[k:]
for need in [f'id="{RF["id"]}"',f'data-agendado="{TX["marca"]}"',f'data-agendado="{K["marca"]}"',f'<!--IG:{K["ig"]}-->',f'id="{p["rf"]}"',f'id="{p["tx"]}"','CONTADOR DE VISITAS']:assert need in h,need
print(h.count('id="rf-teaser"'),h.count('<div class="kh-velha">'),h.count('class="kh-nova"'))
import os;os.makedirs(R+nova,exist_ok=True);open(R+nova+'/index_novo.html','w',encoding='utf-8').write(h)
# o index anterior recebe os marcadores de segunda e terça desta semana, para os links passarem para a página nova
f=R+ant+'/index_novo.html';ha=open(f,encoding='utf-8').read();marks=''.join(f'<!--IG:{m}-->' for m,_,_ in SER if m.split('-')[1] in ('seg','segr','ter','sp'))
if marks not in ha:ha=ha.replace('</body>',f'<span hidden>{marks}</span>\n</body>',1);open(f,'w',encoding='utf-8').write(ha)
print(w,'ok',len(h))
