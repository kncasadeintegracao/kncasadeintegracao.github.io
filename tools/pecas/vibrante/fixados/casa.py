import sys;sys.argv=['x']
exec(open('/home/claude/fix/fix.py').read().split("if __name__=='__main__':")[0])
import subprocess
H=1920;C=R+'conheca/'
prep(C+'k14.jpg','k14c.jpg',(.2,.08,1,.96))
SC=[ # ini, foto, corfundo, textura, cor2, cor painel texto, titulo, texto, fonte
(3.2,'k10','#FFD36E','listra','#FFCB52',MA,CO,'A recepção','Acolhimento humano, café, balinhas e bolachas.',''),
(7.2,'k13','#F7A88B','vichy','#F58A66',MA,TQ,'Um consultório','Tem sofá, tem manta e tem tempo para escutar.',''),
(11.0,'k14c','#FFEDBF','arquinho','#FFDF96',MA,FR,'Outro consultório','Poltrona, mesa e porta fechada: o que se conta aqui fica aqui.',''),
(14.8,'k15','#A9DEDC','escama','#8FD2D0',PT,CO,'A sala das crianças','Brincar é o jeito natural de a criança se expressar, ensinou a psicóloga Virginia Axline.','Play Therapy, 1947'),
(19.4,'k17','#F5CEDA','bolinha','#EFBACB',FR,SOL,'A sala de grupos','Cabem até dez pessoas e muitas histórias.',''),
(23.0,'k16','#CDEBE8','cruzinha','#B0DEDA',PT,SOL,'A saúde física','O corpo também tem o que contar.',''),
(26.6,'k18','#FBC4BA','quadradinho','#F8B3A6',MA,FR,'O canto dos livros','Para o filósofo Gaston Bachelard, a casa abriga o devaneio.','A poética do espaço, 1957'),
(31.0,None,'#A9DEDC','xadrez','#98D5D3',MA,TQ,'E, alguns dias, a Kitty!','Cão de Atividade Assistida por Animais (AAA). Medo ou alergia? É só avisar.',''),
(35.4,'SITE','#FFD36E','ziguezague','#FFC64A',MA,CO,'E a casa tem site!','Textos novos toda semana, os serviços, a equipe e a Kika, que recebe o seu pedido a qualquer hora.','')]
FIMT=40.4;D=45.0
def P(i,k,bg,c2):
    w,h,f=T[k];return f'<svg class="a" width="1080" height="{H}"><defs><pattern id="p{i}" width="{w}" height="{h}" patternUnits="userSpaceOnUse">{f(c2)}</pattern></defs><rect width="1080" height="{H}" fill="{bg}"/><rect width="1080" height="{H}" fill="url(#p{i})"/></svg>'
b=f'<div class="cena" data-i="0" id="c0">{P(0,"arquinho",TQ,"#2BA6A7")}<svg class="a" width="1080" height="{H}"><defs><clipPath id="kh"><path d="M540 396A300 300 0 0 1 700 950L770 1310H310L380 950A300 300 0 0 1 540 396Z"/></clipPath></defs><path d="M540 396A300 300 0 0 1 700 950L770 1310H310L380 950A300 300 0 0 1 540 396Z" fill="{SOL}" stroke="{SOL}" stroke-width="44" stroke-linejoin="round"/><g clip-path="url(#kh)"><g id="kimg"><image href="file://{C}k10.jpg" x="-120" y="380" width="1280" height="960" preserveAspectRatio="xMidYMid slice"/></g></g></svg><div class="tx" style="top:1370px;text-align:center;color:{CR}"><span class="tag" style="background:{CO};font-size:36px">Conheça a KN</span><h1 style="font-size:138px;margin-top:18px">Pode {u("entrar!",CO)}</h1></div>{seal(CR,276)}{foot(CR,"",222)}</div>'
for i,(t,f,bg,k,c2,ct,cu,h,s,ft) in enumerate(SC,1):
    if f=='SITE':ph=f'<svg class="a" width="1080" height="{H}"><circle cx="540" cy="770" r="392" fill="{CR}"/></svg><div class="q" style="position:absolute;left:330px;top:362px;width:420px;height:800px;border-radius:58px;border:16px solid {MA};background:{MA};overflow:hidden;box-shadow:0 24px 44px rgba(60,20,0,.25)"><img src="site.png" style="width:100%;border-radius:42px;display:block"></div>'
    elif f:ph=f'<div class="q" style="position:absolute;left:60px;top:392px;width:960px;height:760px;border-radius:54px;border:14px solid {CR};overflow:hidden;box-shadow:0 22px 40px rgba(60,20,0,.18)"><img class="pan" src="file://{W if f=="k14c" else C}{f}.jpg" style="position:absolute;left:-60px;top:-50px;width:1060px;height:850px;object-fit:cover"></div>'
    else:ph=f'<svg class="a" width="1080" height="{H}"><circle cx="540" cy="770" r="374" fill="{SOL}"/></svg><div class="q" style="position:absolute;left:166px;top:350px;width:748px;height:794px;border-radius:0 0 374px 374px;overflow:hidden"><img class="pan" src="file://{K}risada3.webp" style="position:absolute;left:60px;top:90px;width:660px"></div>'
    b+=f'<div class="cena" id="c{i}">{P(i,k,bg,c2)}{ph}<div class="tx t" style="top:1206px;color:{ct};text-align:center"><h1 style="font-size:92px"><span class="u" style="--u:{cu}">{h}</span></h1><div class="s" style="font-size:43px;line-height:1.34">{s}</div>'+(f'<div class="ft" style="font-size:32px">{ft}</div>' if ft else '')+f'</div>{seal(ct,276)}{foot(ct,"",222)}</div>'
n=len(SC)+1
b+=f'<div class="cena" id="c{n}">{P(n,"onda",PT,"#12696E")}<div style="position:absolute;left:290px;top:420px;width:500px;height:260px;color:{CR};background:currentColor;-webkit-mask:url(file://{R}tools/pecas/logo_white.png) center/contain no-repeat"></div><div class="tx t" style="top:760px;color:{CR};text-align:center"><h1 style="font-size:134px">Só falta {u("você.",CO)}</h1><div class="s" style="font-size:46px">Agende sua consulta.<br>A Kika, nossa assistente virtual,<br>recebe o seu pedido a qualquer hora.</div><div style="margin-top:46px"><span class="pill" style="background:{SOL};color:{MA};font-size:42px;padding:26px 48px">www.kncasadeintegracao.com</span></div><div class="s" style="font-size:36px;margin-top:46px">O link está na bio.<br>Presencial na Mooca/SP<br>Online para adultos e idosos</div><div class="ft" style="font-size:36px;margin-top:40px">Cuidar de pessoas. Formar profissionais.<br>Transformar realidades.</div><div style="font-size:23px;font-weight:500;margin-top:22px">© 2027 KN Casa de Integração®. Todos os direitos reservados.</div></div>{seal(CR,276)}{foot(CR,"",222)}</div>'
TS=[0]+[x[0] for x in SC]+[FIMT,D]
js='''<script>const TS=%s,E=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);window.F=t=>{for(let i=0;i<TS.length-1;i++){const e=document.getElementById('c'+i),a=TS[i],z=TS[i+1],on=t>=a&&t<z+.55;e.style.display=on?'block':'none';if(!on)continue;e.style.zIndex=i;const u=t-a;if(i){const k=E(u/.55);e.style.clipPath=i%%2?`circle(${k*125}%% at 50%% 40%%)`:`inset(0 0 0 ${(1-k)*100}%%)`}const v=Math.min(1,u/(z-a));const p=e.querySelector('.pan');if(p)p.style.transform=`scale(${1+.07*v}) translateX(${(i%%2?1:-1)*(16-32*v)}px)`;const q=e.querySelector('.q');if(q)q.style.transform=`rotate(${(i%%2?-1:1)*(1.6-1.6*E(u/1.2))}deg)`;const x=e.querySelector('.t');if(x){const k=E((u-.3)/.6);x.style.opacity=k;x.style.transform=`translateY(${(1-k)*46}px)`}if(!i)document.getElementById('kimg').setAttribute('transform',`translate(${540} ${860}) scale(${1+.1*v}) translate(-540 -860)`)}}</script>'''%TS
open(W+'casa.html','w').write(pg(H,'<style>.cena{position:absolute;inset:0;overflow:hidden}</style>'+b+js))
FPS=25
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=br.new_page(viewport={'width':1080,'height':H});g.goto('file://'+W+'casa.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(600)
    for i,t in enumerate([1,5,9,13,17.5,21.8,25,29,34,39]):
        g.evaluate(f'F({t})');g.wait_for_timeout(120);g.screenshot(path=W+f'c_{i}.jpg',type='jpeg',quality=90)
    fs=[Image.open(W+f'c_{i}.jpg').resize((400,711)) for i in range(10)];s=Image.new('RGB',(2000,1422))
    for i,x in enumerate(fs):s.paste(x,(i%5*400,i//5*711))
    s.save(W+'casa.jpg')
    import os
    if os.environ.get('V'):
        ff_=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p',W+'casa_m.mp4'],stdin=subprocess.PIPE)
        for k in range(int(D*FPS)):
            g.evaluate(f'F({k/FPS})');ff_.stdin.write(g.screenshot(type='jpeg',quality=92))
        ff_.stdin.close();ff_.wait()
