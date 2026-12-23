# Monta o index_novo.html da semana de 4/1/2027 (troca em 6/1, 19h29) a partir do index da semana anterior.
import re,sys;sys.path.insert(0,'/tmp/kn_work/w04t');from textos import REFLEXAO as RF,TEXTO as TX,SERIE
R='/home/claude/kncasadeintegracao.github.io/posts/'
h=open(R+'2026-12-30-1929-site-semana/index_novo.html',encoding='utf-8').read()
# 1) o que já saiu até 6/1 fica visível
for m in ['kitty-sonhos','texto-primeiro']+['serie-an-'+d for d in 'seg segr ter qua qui sex dom'.split()]:h=h.replace(f' hidden data-agendado="{m}"',f' data-agendado="{m}"')
WA='https://wa.me/5511949772000?text=Ol%C3%A1%21%20Li%20o%20texto%20do%20site%20e%20gostaria%20de%20agendar%20um%20atendimento.'
# 2) Início: botões da reflexão e do texto
a=h.index('<button class="card rf-home" data-go="reflexoes">');b=h.index('</div>',h.index('class="card rf-home rf-velho"'))
h=h[:a]+f'''<button class="card rf-home" data-go="reflexoes">
        <p class="rf-selo">Reflexão da semana</p>
        <b>{RF["titulo"]}</b>
        <span>{RF["resumo"]}</span>
        <em>Ler a reflexão →</em>
      </button>
      <style>.rf-home[data-agendado]:not([hidden])~.rf-velho{{display:none!important}}</style><button class="card rf-home" data-go="reflexoes" data-anchor="rf-mensagem" hidden data-agendado="texto-mensagem" style="margin-top:12px">
        <p class="rf-selo">Texto autoral da semana</p>
        <b>{TX["titulo"]}</b>
        <span>{TX["resumo"]}</span>
        <em>Ler o texto →</em>
      </button>
      <button class="card rf-home rf-velho" data-go="reflexoes" data-anchor="rf-primeiro" style="margin-top:12px">
        <p class="rf-selo">Texto autoral da semana</p>
        <b>O primeiro dia</b>
        <span>Sobre começar o ano devagar, com uma palavra escolhida para 2027.</span>
        <em>Ler o texto →</em>
      </button>
    '''+h[b:]
# 3) Kitty: a fala nova entra escondida; a de 31/12 vira a "velha"; a de Natal some (fica só a miniatura)
a=h.index('<div class="kh-nova"');v=h.index('<div class="kh-velha">');z=h.index('<div class="wrap" style="display:flex;flex-direction:column;gap:14px">\n      <p class="eyebrow">Quem cuida de você</p>')
son=h[a:v];liga=re.search(r'<div class="ki-liga".*?</div>',son,re.S).group(0)
son=son.replace('<div class="kh-nova" data-agendado="kitty-sonhos">','<div class="kh-velha">',1)
assert son.startswith('<div class="kh-velha">'),son[:80]
rest=h[v:z];fim=rest[rest.rindex('</div>\n      </div>'):]  # fecha kh-velha antiga + container
nova=f'''<div class="kh-nova" hidden data-agendado="kitty-cuidado">
      <div class="card kh">
        <video id="kh-video-cuidado" src="midia/kitty-habla/2027-01-07-cuidado-site.mp4" poster="midia/kitty-habla/2027-01-07-cuidado-site.jpg" preload="none" controls playsinline aria-label="Vídeo: a Kitty fala de autocuidado, com legendas na tela"></video>
        <div class="kh-txt">
          <h3>A Kitty fala de Autocuidado em 2027</h3>
          <p>Ela se cuida TODO dia: banho toda semana… QUASE! Durmo cedinho… QUASE! Mas uma coisa ela nunca esquece: pedir colo.</p>
          <button class="btn" type="button" onclick="var v=document.getElementById('kh-video-cuidado');v.scrollIntoView({{behavior:'smooth',block:'center'}});v.play()">Ouça o que eu estou pensando</button>
          <!--IG:kh-cuidado-->
          <p class="small">*Kitty faz parte da KN Casa de Integração® e é cão de Atividade Assistida por Animais (AAA).</p>
        </div>
      </div>
      {liga}
      <div class="ki">
        <div class="ki-topo"><img src="fotos/katheryne-2.jpg" alt="Dra. Katheryne, a Kathy" width="84" height="84" loading="lazy"><div><p class="eyebrow">Kathy interpreta</p><h3>O que a Kitty quis dizer</h3></div></div>
        <p class="ki-fala">“Mas uma coisa eu NUNCA esqueço: pedir COLO!”</p>
        <p>A gente lembra do remédio do filho, do aniversário da amiga, do prazo do trabalho. E o nosso cuidado fica para depois, aquele depois que nunca chega.</p>
        <p>A Kitty foge do banho, mas nunca foge do colo. Autocuidado não é uma lista perfeita: é reparar no que a gente precisa.</p>
        <p>O psicanalista John Bowlby falava da <i>base segura</i>: alguém a quem a gente volta para se sentir protegido e, daí, seguir pelo mundo. Pedir colo não é fraqueza. É saber voltar. E pedir ajuda também é se cuidar.</p>
        <p>Em 2027, entre na sua própria lista.</p>
        <p class="ki-ass">Com carinho, Kathy</p>
        <!--IG:kh-cuidado-->
        <p class="small" style="margin-top:10px">Katheryne Solange Muniz Nazer · Psicóloga · CRP 06/117.713<br>Bowlby, J. (1989). <i>Uma base segura: aplicações clínicas da teoria do apego</i>. Porto Alegre: Artes Médicas. (Obra original de 1988)</p>
      </div>
      <div class="kh-antes"><p class="eyebrow">Falas anteriores da Kitty</p><div class="kh-mini"><img src="midia/kitty-habla/2026-12-31-sonhos-site.jpg" alt="A Kitty fala de Sonhos para 2027" loading="lazy"><div><b>Sonhos para 2027</b><!--IG:kh-sonhos--></div></div><div class="kh-mini"><img src="midia/kitty-habla/2026-12-natal-ano-novo-site.jpg" alt="A Kitty fala de Natal e Ano Novo" loading="lazy"><div><b>Natal e Ano Novo</b><!--IG:kh-natal--></div></div></div>
      </div>
      '''
h=h[:a]+nova+son.rstrip()+'\n    </div>\n    '+h[z:]
# 4) Reflexões: rf-11 e rf-primeiro vão para "anteriores"; entram rf-12 (destaque) e rf-mensagem (escondido)
def corta(ini):
    global h
    i=h.index(ini);j=h.index('</article>',i)+len('</article>');s=h[i:j];h=h[:i]+h[j:];return s
r11=corta('<article class="card reflexao destaque" id="rf-11">');rpr=corta('<article class="card reflexao" id="rf-primeiro"')
r11=r11.replace('class="card reflexao destaque" id="rf-11"','class="card reflexao" id="rf-11"').replace('<p class="rf-selo">Reflexão da semana</p>\n','').replace(' id="rf-teaser"','')
rpr=rpr.replace('<p class="rf-selo">Texto autoral da semana</p>\n','')
li=''.join(f'<li hidden data-agendado="serie-{m}"><b>{t}</b><br>{d} <!--IG:{m}--></li>' for m,t,d in SERIE)
P=lambda l:''.join(f'        <p>{x}</p>\n' for x in l)
acoes=lambda mk:f'''      <div class="rf-acoes">
        <a class="btn" href="{WA}" target="_blank" rel="noopener">Marcar um atendimento</a>
        <button class="btn ghost" type="button" onclick="window.kikaOpen&&window.kikaOpen()">Conversar com a Kika</button>
        <!--IG:{mk}-->
      </div>
'''
ass=lambda d:f'''      <div class="rf-assina">
        <p class="rf-autora">Katheryne Solange Muniz Nazer</p>
        <p class="rf-cred">Responsável Técnica · KN Casa de Integração®<br>Psicóloga · Neuropsicóloga · CRP 06/117.713</p>
        <p class="rf-cred">{d}</p>
        <p class="rf-lema">Cuidar de pessoas. Formar profissionais. Transformar realidades.</p>
      </div>
'''
novo=f'''<article class="card reflexao destaque" id="rf-12">
      <p class="rf-selo">Reflexão da semana</p>
      <h3>{RF["titulo"]}</h3>
      <p class="rf-data">(Katheryne Nazer – jan/27)</p>
      <div class="rf-texto">
{P(RF["par"])}      </div>
{acoes("ja-qua")}      <div class="rf-serie">
        <p class="eyebrow">Série Começar o ano cuidando de si</p>
        <p class="rf-cred">A cada dia desta semana, um novo conteúdo no Instagram e aqui, com o contexto completo.</p>
        <ul>{li}</ul>
        <p class="rf-teaser" id="rf-teaser"></p>
      </div>
{ass(RF["data"])}      <p class="rf-ref">{RF["refs"]}</p>
      <p class="rf-ref">© 2027 KN Casa de Integração®. Todos os direitos reservados.</p>
    </article>
    <article class="card reflexao" id="rf-mensagem" hidden data-agendado="texto-mensagem">
      <p class="rf-selo">Texto autoral da semana</p>
      <h3>{TX["titulo"]}</h3>
      <p class="rf-data">(Katheryne Nazer – jan/27)</p>
      <div class="rf-texto">
{P(TX["par"])}      </div>
{acoes("ja-sex")}{ass(TX["data"])}      <p class="rf-ref">© 2027 KN Casa de Integração®. Todos os direitos reservados.</p>
    </article>
'''
k=h.index('<div class="rf-anteriores">');h=h[:k]+novo+'\n    '+h[k:]
k=h.index('<details>',h.index('<div class="rf-anteriores">'))
h=h[:k]+f'''<details>
        <summary>O primeiro dia <span class="small">(jan/27)</span></summary>
        {rpr}
      </details>
      <details>
        <summary>Um sonho do tamanho do dia <span class="small">(dez/26)</span></summary>
        {r11}
      </details>
      '''+h[k:]
for need in ['id="rf-12"','data-agendado="texto-mensagem"','data-agendado="kitty-cuidado"','<!--IG:kh-cuidado-->','serie-kh-cuidado','id="rf-11"','id="rf-primeiro"']:assert need in h,need
assert h.count('id="rf-teaser"')==sum(1 for _ in re.finditer('id="rf-teaser"',h))
open(R+'2027-01-06-1929-site-semana/index_novo.html','w',encoding='utf-8').write(h);print(len(h))
