# Modelos vibrantes da KN (proposta de 21/12/2026). python3 vivo.py [ids]  | VIDEO=1 grava os animados em mp4
import sys, os, math, subprocess
from playwright.sync_api import sync_playwright
S=os.environ.get("KN_WORK","/tmp/kn_work"); P=f"file://{S}/fotos/"; REPO=os.environ.get("REPO","/home/claude/kncasadeintegracao.github.io"); OUT=f"{S}/v"
TQ,PT,CO,SOL,BE,MA,BG,CR,RO,LA="#1B9A9C","#0D5F64","#E4512F","#FFBD2E","#A3234E","#4E2D0C","#EAD8C4","#FFF8EC","#F9AFA3","#F4872B"
def ff(n,w,st,pk,v): return f"@font-face{{font-family:{n};src:url('file://{S}/fonts/fontsource-{pk}-{v}/files/{pk}-latin-{w}-{st}.woff2');font-weight:{w};font-style:{st}}}"
FONT="".join(ff("FR",w,s,"fraunces","5.2.9") for w in (600,900) for s in ("normal","italic"))+"".join(ff("MS",w,"normal","montserrat","5.3.0") for w in (500,600,700))+ff("CG",600,"normal","cormorant-garamond","5.3.0")+ff("CG",600,"italic","cormorant-garamond","5.3.0")
CSS="""*{box-sizing:border-box;margin:0}body{font-family:MS;overflow:hidden;position:relative}
svg.a{position:absolute;inset:0}.seal{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px}
.lg{width:112px;height:58px;-webkit-mask:url(LOGO) center/contain no-repeat;background:currentColor}.seal i{width:2px;height:48px;background:currentColor;opacity:.5}
.sn{font:600 29px/1.1 CG}.sc{font-size:17px;letter-spacing:.04em;font-weight:500;margin-top:3px}
.foot{position:absolute;bottom:32px;left:0;right:0;text-align:center;font-size:20px;letter-spacing:.05em;font-weight:500}.pg{position:absolute;right:56px}
h1{font:900 104px/.98 FR;letter-spacing:-.022em;text-wrap:balance}h1 i{font-weight:600}
.s{font-size:35px;line-height:1.38;font-weight:600;text-wrap:balance}.tx{position:absolute;left:76px;right:76px}
.st{position:absolute;filter:drop-shadow(5px 0 0 #FFF8EC) drop-shadow(-5px 0 0 #FFF8EC) drop-shadow(0 5px 0 #FFF8EC) drop-shadow(0 -5px 0 #FFF8EC) drop-shadow(0 18px 14px rgba(60,20,0,.22))}
.n{position:absolute;font:900 300px/.8 FR;letter-spacing:-.04em}
.tag{display:inline-block;font-weight:700;font-size:29px;padding:13px 28px;border-radius:99px}
@keyframes giro{to{transform:rotate(360deg)}}@keyframes bal{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}@keyframes pul{0%,100%{transform:scale(1)}50%{transform:scale(1.07)}}
@keyframes sob{0%,100%{transform:translateY(0)}50%{transform:translateY(-16px)}}.bal,.pul,.sob,.giro{transform-box:fill-box;transform-origin:center}.bal{animation:bal 3s ease-in-out infinite}.pul{animation:pul 2s ease-in-out infinite}.sob{animation:sob 3s ease-in-out infinite}
.d1{animation-delay:-1s}.d2{animation-delay:-2s}""".replace("LOGO",f"'file://{S}/logo_white.png'")
def seal(c,y=38): return f'<div class="seal" style="top:{y}px;color:{c}"><div class="lg"></div><i></i><div><div class="sn">Katheryne Solange Muniz Nazer – RT</div><div class="sc">Psicóloga · Neuropsicóloga · CRP 06/117.713</div></div></div>'
def foot(c,pg="",b=32): return f'<div class="foot" style="color:{c};bottom:{b}px">@kncasadeintegracao · www.kncasadeintegracao.com<span class="pg">{pg}</span></div>'
def svg(x,H=1350): return f'<svg class="a" width="1080" height="{H}" viewBox="0 0 1080 {H}">{x}</svg>'
def c(x,y,r,f,e=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def p(d,f,e=""): return f'<path d="{d}" fill="{f}" {e}/>'
def l(d,co,w,e=""): return f'<path d="{d}" fill="none" stroke="{co}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def r(x,y,w,h,rx,f,e=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {e}/>'
def g(x,y,s,rot,b,cl=""): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="{cl}">{b}</g></g>'
def heart(x,y,s,f,rot=0,cl=""): return g(x,y,s,rot,p('M0 9C-14 -1 -11 -13 -4.5 -12C-1.5 -11.6 0 -8 0 -8C0 -8 1.5 -11.6 4.5 -12C11 -13 14 -1 0 9Z',f),cl)
def spark(x,y,s,f,cl="pul"): return g(x,y,s,0,p('M0 -10Q1.5 -1.5 10 0Q1.5 1.5 0 10Q-1.5 1.5 -10 0Q-1.5 -1.5 0 -10Z',f),cl)
def rays(cx,cy,R,n,f,o=1):
    s="".join(p(f"M{cx} {cy}L{cx+R*math.cos(a):.0f} {cy+R*math.sin(a):.0f}L{cx+R*math.cos(a+math.pi/n):.0f} {cy+R*math.sin(a+math.pi/n):.0f}Z",f) for a in [i*2*math.pi/n for i in range(n)])
    return f'<g opacity="{o}"><g style="transform-origin:{cx}px {cy}px;animation:giro 90s linear infinite">{s}</g></g>'
def conf(seed,cols,n,y0,y1,x0=30,x1=1050):
    import random; q=random.Random(seed); o=""
    for i in range(n):
        x,y,f,k=q.uniform(x0,x1),q.uniform(y0,y1),q.choice(cols),i%4
        o+=[c(x,y,q.uniform(7,14),f),g(x,y,1,q.uniform(0,180),r(-16,-6,32,12,6,f),"bal"),spark(x,y,2.2,f),l(f"M{x} {y}q14 -18 28 0t28 0",f,7)][k]
    return o
def cup(x,y,s,f,inn,flip=1,cl=""):
    return g(x,y,s,0,f'<ellipse cx="0" cy="14" rx="172" ry="22" fill="{CR}"/><g transform="scale({flip} 1)">'+l("M104 -118C196 -128 196 -14 92 -30",f,26)+'</g>'+p("M-120 -160H120V-70Q120 0 56 6H-56Q-120 0 -120 -70Z",f)+p("M-120 -160H-60V6H-56Q-120 0 -120 -70Z","#fff",'opacity=".14"')+f'<ellipse cx="0" cy="-160" rx="120" ry="27" fill="{CR}"/><ellipse cx="0" cy="-157" rx="98" ry="18" fill="{MA}"/>'+heart(0,-72,3.6,inn),cl)
def prato(x,y,R,a,b,cc,cl="",rot=0):
    pet="".join(g(0,0,1,i*30,p(f"M0 {-R*.93:.0f}q{R*.12:.0f} {R*.13:.0f} 0 {R*.24:.0f}q{-R*.12:.0f} {-R*.11:.0f} 0 {-R*.24:.0f}Z",b)) for i in range(12))
    return g(x,y,1,rot,c(8,12,R,"#000",'opacity=".12"')+c(0,0,R,a)+pet+c(0,0,R*.64,CR)+c(0,0,R*.55,"none",f'stroke="{cc}" stroke-width="7"'),cl)
def garfo(x,y,s,f,rot=0): return g(x,y,s,rot,l("M0 -20V210",f,20)+l("M-34 -150V-70Q-34 -20 0 -20Q34 -20 34 -70V-150M0 -150V-30",f,14))
def faca(x,y,s,f,rot=0): return g(x,y,s,rot,l("M0 40V210",f,22)+p("M-13 45V-150Q36 -120 26 45Z",f,f'stroke="{f}" stroke-width="6" stroke-linejoin="round"'))
def T(top,h,s,ct,cs,al="left",fs=104,k=""): return f'<div class="tx" style="top:{top}px;text-align:{al}">{k}<h1 style="color:{ct};font-size:{fs}px">{h}</h1><div class="s" style="color:{cs};margin-top:22px">{s}</div></div>'
def num(n,f,ct): return f'<div style="position:absolute;left:76px;top:760px;width:104px;height:104px;border-radius:50%;background:{f};color:{ct};font:900 66px/100px FR;text-align:center">{n}</div>'
X={}
def add(id,bg,body,H=1350,sc=CR,fc=None,pg="",anim=False,raw=False):
    st=H>1500; X[id]=(H,f'<body style="background:{bg};width:1080px;height:{H}px">{body}{"" if raw else seal(sc,276 if st else 38)}{foot(fc or sc,pg,262 if st else 32)}',anim)
bio=f'<span class="tag" style="background:{MA};color:{CR}">Arraste →</span>'
# ---------- TERÇA: carrossel inteiro ----------
add("ter_c01",SOL,f'''<div style="position:absolute;inset:0 0 460px 0;background:url({P}7035103.jpg) 50% -470px/1274px auto"></div><div style="position:absolute;top:0;left:0;right:0;height:132px;background:{CR}"></div>'''
 +svg(p("M0 900C180 800 330 930 560 862S930 770 1080 846V1350H0Z",SOL)+l("M0 900C180 800 330 930 560 862S930 770 1080 846",CO,20))
 +f'<div class="n" style="left:64px;top:930px;font-size:430px;color:{CO}">5</div><div style="position:absolute;left:356px;right:50px;top:930px"><h1 style="font-size:90px;color:{MA}">convites<br>para <i>chegar<br>mais perto</i></h1><div style="margin-top:18px">{bio}</div></div>',sc=PT,fc=MA,pg="1/7")
fone=l("M250 640C150 700 210 780 300 730S420 660 470 720S600 790 660 720S800 650 850 730S960 800 1100 720",SOL,20)
add("ter_c02",PT,svg(c(560,430,330,TQ)+c(560,430,250,"#38B5B2")+fone+g(560,420,1.12,-32,p("M-250 -70Q-250 -150 -170 -150H170Q250 -150 250 -70V40Q250 66 224 66H140Q112 66 112 40V-2Q112 -28 86 -28H-86Q-112 -28 -112 -2V40Q-112 66 -140 66H-224Q-250 66 -250 40Z",CO)+p("M-170 -150H170Q212 -150 232 -124H-232Q-212 -150 -170 -150Z","#FF8A66")+"".join(c(x,28,8,CR) for x in(-206,-181,-156,156,181,206)),"bal")
 +heart(800,240,7,SOL,14,"sob")+heart(902,350,4.4,RO,-10,"sob d1")+heart(300,262,5,RO,-16,"sob d2")+spark(200,440,4,SOL)+spark(930,520,3.6,CR,"pul d1")+spark(420,180,3,CR))
 +num(1,SOL,MA)+T(890,"Ligar para quem <i>mora longe.</i>","De voz mesmo. Ouvir a risada da pessoa muda o dia dos dois.",CR,CR),pg="2/7",anim=True)
vap="".join(l(f"M{x} 330C{x-50} 280 {x+50} 235 {x} 180",f,18,'opacity=".9"') for x,f in((270,RO),(330,CR),(750,CR),(810,RO)))
add("ter_c03",CO,svg(rays(540,430,1100,16,LA,.55)+r(0,690,1080,660,0,BE)+r(0,690,1080,26,0,"#7E173A")+f'<g class="sob">{vap}</g>'+cup(300,672,1.36,TQ,CR,-1)+cup(780,672,1.36,SOL,CO,1)
 +g(540,690,1.05,0,p("M-62 -14L-50 -92H50L62 -14Z",PT)+"".join(l(f"M{x} -88L{x*1.15} -18",TQ,6) for x in(-30,0,30))+p("M-74 -86Q-70 -166 0 -170Q70 -166 74 -86Q50 -62 28 -88Q6 -62 -16 -88Q-46 -62 -74 -86Z",CR)+c(0,-178,20,CO)+c(-6,-184,5,CR))+heart(540,300,10,CR,0,"pul"))
 +num(2,SOL,MA)+T(890,"Chamar a vizinha <i>para um café.</i>","Quinze minutos e um bolinho já fazem um encontro.",CR,CR),pg="3/7",anim=True)
add("ter_c04",SOL,svg("".join(r(x,0,60,790,0,"#FFCF62") for x in range(0,1080,120))+p("M0 730H1080V1350H0Z",CR)+"".join(c(x,728,46,"#FFCF62" if k%2 else SOL) for k,x in enumerate(range(0,1140,92)))
 +prato(20,330,190,TQ,PT,TQ)+prato(1060,330,190,BE,RO,BE)+garfo(262,450,1.1,MA)+faca(818,450,1.1,MA)+f'<g class="pul">{prato(540,425,238,CO,SOL,CO)}{heart(540,432,9,CO)}</g>'+spark(300,205,3.6,CR)+spark(790,210,3.6,CO,"pul d1"))
 +num(3,CO,CR)+T(890,"Colocar mais um <i>prato à mesa.</i>","Sempre tem alguém que adoraria um convite para o Natal.",PT,MA),sc=MA,fc=MA,pg="4/7",anim=True)
lt="".join(f'<text x="0" y="{y}" text-anchor="middle" style="font:italic 600 {s}px FR" fill="{f}">{t}</text>' for y,s,f,t in((-170,54,PT,"Que bom que"),(-104,54,PT,"você existe!")))
add("ter_c05",BE,svg(c(150,250,170,CO)+c(960,640,220,"#C43A63")+g(540,560,1,-5,f'<g class="sob">{r(-250,-330,500,470,18,CR)}{lt}{l("M-150 -50H150M-120 -8H60",RO,10)}{heart(150,-14,4,CO)}</g>'+p("M-330 -40L0 190L330 -40V190Q330 220 300 220H-300Q-330 220 -330 190Z",SOL)+p("M-330 214L-60 40Q0 0 60 40L330 214Q320 222 300 222H-300Q-320 222 -330 214Z","#FFD063")+c(0,76,50,CO)+heart(0,82,3.4,CR))
 +g(890,300,1.1,28,r(-20,-190,40,260,8,TQ)+r(-20,-190,13,260,6,PT)+r(-20,-216,40,34,10,RO)+p("M-20 70H20L0 122Z",BG)+p("M-7 104H7L0 122Z",MA),"bal")+spark(190,560,4,SOL)+heart(160,250,8,CR,-14,"pul")+spark(760,190,3,CR,"pul d1"))
 +num(4,TQ,CR)+T(890,"Escrever um bilhete <i>à mão.</i>","Três linhas bastam: uma lembrança, o que você admira e um obrigado.",CR,CR),pg="5/7",anim=True)
add("ter_c06",LA,svg(rays(540,520,1150,14,SOL,.6)+c(540,500,350,CO))+f'<div style="position:absolute;top:120px;left:0;right:0;height:720px;overflow:hidden"><img class="st" src="{P}7131927_cut.png" style="width:640px;left:220px;top:30px"></div>'
 +svg(p("M0 800C250 730 420 850 660 800S960 750 1080 800V1350H0Z",PT)+heart(170,330,8,CR,-14,"pul")+heart(930,260,6,BE,14,"pul d1")+spark(900,560,4,CR)+spark(150,600,4,BE))
 +f'<div style="position:absolute;left:76px;top:776px;width:104px;height:104px;border-radius:50%;background:{SOL};color:{MA};font:900 66px/100px FR;text-align:center">5</div>'+T(905,"Dar um abraço <i>demorado.</i>","Daqueles em que ninguém olha o relógio.",CR,CR),sc=MA,fc=CR,pg="6/7",anim=True)
its="".join(f'<div style="background:{b};color:{f};border-radius:18px;padding:17px 14px;font-weight:700;font-size:25px;line-height:1.25;display:flex;align-items:center;justify-content:center;text-align:center">{t}</div>' for b,f,t in((PT,CR,"Psicoterapia de crianças, adolescentes e adultos"),(CO,CR,"Atendimento a famílias e orientação a pais"),(SOL,MA,"Avaliação psicológica e neuropsicológica"),(BE,CR,"Escuta sem julgamento")))
add("ter_c07",CR,svg(c(0,0,260,SOL)+c(1080,60,170,CO)+c(1080,1350,190,TQ)+c(0,1300,130,BE))+f'''<div style="position:absolute;left:76px;right:76px;top:150px;text-align:center"><h1 style="font-size:78px;color:{PT}">Chegar perto faz bem <i>para os dois lados</i></h1>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:34px">{its}</div><div style="height:350px;margin-top:26px;border-radius:30px;border:10px solid {SOL};background:url(file://{REPO}/fotos/casa-8.jpg) 50% 55%/cover"></div>
<div style="font-size:27px;line-height:1.42;font-weight:600;color:{MA};margin-top:22px">Em recesso até 3/1, com a Kika no site para dúvidas e agendamentos. De volta em 4 de janeiro.<br><b style="color:#B83A1C">Mande para quem merece um desses convites.</b></div>
<div class="tag" style="background:{PT};color:{CR};margin-top:18px">kncasadeintegracao.com · link na bio</div>
<div style="font:italic 600 28px CG;color:{MA};margin-top:14px">Cuidar de pessoas. Formar profissionais. Transformar realidades.</div><div style="font-size:18px;font-weight:500;color:{MA};margin-top:4px">© 2026 KN Casa de Integração®. Todos os direitos reservados.</div></div>''',sc=PT,fc=MA,pg="7/7")
# ---------- CAPAS ----------
# segunda, Reels (1080x1920; a grade mostra o miolo de y=240 a y=1680)
add("seg_reels_capa",TQ,svg(rays(620,900,1500,18,"#35B3B1",.8)+c(640,860,400,SOL)+conf(4,[CO,CR,BE,RO],22,380,1050),1920)+f'<img class="st" src="{P}5740551_cut2.png" style="width:900px;left:130px;top:395px">'
 +svg(p("M0 1130C260 1040 480 1180 760 1110S1000 1060 1080 1100V1920H0Z",CO)+l("M0 1130C260 1040 480 1180 760 1110S1000 1060 1080 1100",CR,14),1920)+f'<div class="tx" style="top:1172px;text-align:center"><h1 style="color:{CR};font-size:104px">Qual foi o melhor presente <i>que você já ganhou?</i></h1></div>',H=1920)
# quarta, Reels: mesa vista de cima
pl="".join(prato(540+285*math.cos(a)*1.32,782+278*math.sin(a),104,A,B,A) for a,A,B in [(math.radians(d),*q) for d,q in zip(range(-90,270,60),((CO,SOL),(SOL,CO),(BE,RO),(CR,TQ),(LA,CR),(PT,SOL)))])
fl="".join(g(540,782,.82,i*45,f'<ellipse cx="0" cy="-104" rx="28" ry="58" fill="{TQ if i%2 else PT}"/>') for i in range(8))+"".join(c(540+76*math.cos(i*math.pi/4+.4),782+76*math.sin(i*math.pi/4+.4),14,CO) for i in range(8))+c(540,782,50,SOL,'class="pul"')+c(540,782,28,CR)
add("qua_reels_capa",BE,svg(c(540,782,640,"#8C5A2B")+c(540,782,612,"#B9793C")+"".join(c(540,782,q,"none",'stroke="#A4682F" stroke-width="5"') for q in(500,430,330,230))+pl+fl+p("M0 1150Q540 1290 1080 1150V1920H0Z",BE)+l("M0 1150Q540 1290 1080 1150",SOL,14)+r(0,0,1080,372,0,BE),1920)
 +f'<div class="tx" style="top:1265px;text-align:center"><h1 style="color:{CR};font-size:108px">Neste Natal, eu quero <i>estar à mesa de verdade.</i></h1></div>',H=1920)
# quinta 12h30: mãos que brindam
def vela(x,y,f,d,cl): return c(x,y-62,96,SOL,'opacity=".28"')+g(x,y-10,1,0,p("M0 -128C46 -72 50 -44 50 -28A50 50 0 0 1 -50 -28C-50 -44 -46 -72 0 -128Z",SOL)+p("M0 -80C24 -48 26 -34 26 -22A26 26 0 0 1 -26 -22C-26 -34 -24 -48 0 -80Z",CR),"pul "+cl)+l(f"M{x} {y+8}V{y+36}",MA,9)+r(x-68,y+34,136,560,20,f)+"".join(p(f"M{x-68} {y+q}L{x+68} {y+q-46}V{y+q}L{x-68} {y+q+46}Z",d) for q in(130,240,350,460))+p(f"M{x-68} {y+54}Q{x-68} {y+34} {x-48} {y+34}H{x+48}Q{x+68} {y+34} {x+68} {y+54}V{y+76}q-17 34 -34 0q-17 40 -34 6q-17 30 -34 -4q-17 26 -34 -2Z",CR if f!=CR else SOL)
def mao(x,y,rot,pele,manga,copo,liq,cl): return g(x,y,1.15,rot,r(-62,120,124,560,20,manga)+r(-72,110,144,54,24,CR)+r(-44,20,88,110,30,pele)+p("M-78 -210H78L62 -10Q58 14 34 14H-34Q-58 14 -62 -10Z",copo)+p("M-70 -130H70L60 -14Q56 6 34 6H-34Q-56 6 -60 -14Z",liq)+"".join(r(-70,-74+i*30,122,27,14,pele) for i in range(4))+r(24,-96,40,86,20,pele,'transform="rotate(-14 44 -50)"'),cl)
add("qui_c01",CO,svg(rays(540,400,1300,16,"#F0693F",.9)+''
 +"".join(vela(*v) for v in((130,470,TQ,PT,""),(335,400,BE,RO,"d1"),(540,340,SOL,CO,"d2"),(745,410,CR,TQ,"d1"),(950,480,LA,BE,""))) +spark(210,250,4,CR)+spark(860,240,4,SOL,"pul d1")+spark(420,190,3,CR,"pul d2")
 +p("M0 800C240 740 420 850 640 800S960 760 1080 800V1350H0Z",MA))+f'<div class="n" style="left:60px;top:890px;font-size:400px;color:{SOL}">5</div><div style="position:absolute;left:346px;right:50px;top:890px"><h1 style="font-size:98px;color:{CR}">gestos que <i>aquecem a ceia</i></h1><div style="margin-top:26px"><span class="tag" style="background:{SOL};color:{MA}">É hoje! Arraste →</span></div></div>',pg="1/7")
# quinta 19h30: crianças
bl="".join(g(x,y,1,ro,r(-74,-74,148,148,22,f)+r(-74,-74,148,34,22,"#fff",'opacity=".18"')+f'<text x="0" y="38" text-anchor="middle" style="font:900 106px FR" fill="{t}">{L}</text>') for x,y,ro,f,t,L in((236,836,-8,CO,CR,"N"),(390,846,5,SOL,MA,"A"),(544,834,-4,CR,PT,"T"),(698,846,7,BE,CR,"A"),(852,836,-6,LA,CR,"L")))
add("inv_c01",TQ,f'<div style="position:absolute;top:132px;left:0;right:0;height:690px;background:url({P}8422207.jpg) 22% 50%/cover"></div><div style="position:absolute;top:0;left:0;right:0;height:132px;background:{SOL}"></div>'+svg(p("M0 822H1080V1350H0Z",PT)+bl+heart(985,930,6,RO,12,"pul")+spark(90,960,4,SOL))
 +T(945,"O que as crianças <i>guardam do Natal</i>","Muitas vezes, a melhor lembrança não tem preço.",CR,CR,"center",98),sc=MA,fc=CR,pg="1/6")
# sexta 00h10: retrato da Dra. Katheryne
ret=f'<div style="position:absolute;left:220px;top:462px;width:640px;height:640px;border-radius:50%;border:22px solid {CR};box-shadow:0 0 0 20px {CO},0 24px 60px rgba(60,20,0,.35);background:url(file://{REPO}/midia/2026-12-natal/noi_reels_capa.jpg);background-size:1182px auto;background-position:-293px -503px"></div>'
add("noi_reels_capa",BE,svg(rays(540,750,1600,20,CO,.55)+conf(21,[SOL,CR,RO,TQ],34,380,1090),1920)+ret+svg(g(540,470,1.1,0,"".join(g(0,0,1,q,p("M0 0C50 -70 150 -60 180 0C140 50 50 50 0 0Z",f)) for q,f in((-28,TQ),(208,TQ),(4,PT),(176,PT)))+c(-24,4,25,SOL)+c(24,4,25,SOL)+c(0,34,25,SOL)),1920)
 +f'<div class="tx" style="top:1166px;text-align:center"><h1 style="color:{CR};font-size:122px">Agora é oficial: <i style="color:{SOL}">é Natal!</i></h1><div class="s" style="color:{CR};margin-top:12px;font-size:36px">Um beijo da Kathy</div></div>',H=1920)
# domingo: três frases
def bal(x,y,w,h,f,ct,t,rot): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{f};color:{ct};border-radius:44px;transform:rotate({rot}deg);display:flex;align-items:center;justify-content:center;text-align:center;font:italic 600 47px/1.12 FR;padding:0 34px;box-shadow:0 14px 0 rgba(78,45,12,.14)">{t}</div>'
add("dom_c01",RO,svg(c(960,250,230,SOL)+c(90,760,210,LA)+c(1010,820,120,TQ))+bal(70,165,680,170,PT,CR,"“Cada pessoa que chega acende uma luz.”",-3)+bal(330,390,680,170,CO,CR,"“Família é também quem a gente escolhe.”",2.5)+bal(100,612,680,170,SOL,MA,"“Presença é olhar para quem está ali.”",-2)
 +svg(p("M0 880C240 820 420 930 640 880S960 840 1080 880V1350H0Z",BE)+heart(880,700,10,BE,12,"pul"))+T(950,"Para guardar <i>desta semana</i>","Três frases para levar com você. Arraste →",CR,CR,"left",112),sc=BE,fc=CR,pg="1/5")
if __name__=="__main__":
    only=sys.argv[1:]
    with sync_playwright() as pw:
        b=pw.chromium.launch(args=["--allow-file-access-from-files"])
        for id,(H,h,an) in X.items():
            if only and id not in only: continue
            f=f"{S}/build/html/v_{id}.html"; open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}</style>{h}')
            pg=b.new_page(viewport=dict(width=1080,height=H)); pg.goto("file://"+f); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(250)
            see=lambda t: pg.evaluate("t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t})",t)
            see(500); pg.screenshot(path=f"{OUT}/{id}.jpg",type="jpeg",quality=93)
            if os.environ.get("VIDEO") and an:
                pr=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-","-c:v","libx264","-preset","fast","-crf","20","-vf","scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",f"{OUT}/{id}.mp4"],stdin=subprocess.PIPE)
                for i in range(180): see(i*1000/30); pr.stdin.write(pg.screenshot(type="jpeg",quality=93))
                pr.stdin.close(); assert pr.wait()==0
            pg.close(); print("ok",id,flush=True)
