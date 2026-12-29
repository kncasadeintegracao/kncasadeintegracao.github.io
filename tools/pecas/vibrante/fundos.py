# Fundos sem degradê (pedido da Dra. Katheryne em 29/12/2026): cor lisa em vários tons e texturas, tudo tom sobre tom.
# Uso: h=troca(id,h,SPEC) · SPEC[id ou "id#cena"]=(cor,textura,cor2). "raios" mantém os raios, agora em cor lisa.
import re
T={"liso":(0,0,lambda c:""),
"bolinha":(60,60,lambda c:f'<circle cx="15" cy="15" r="8" fill="{c}"/><circle cx="45" cy="45" r="8" fill="{c}"/>'),
"bolona":(180,180,lambda c:f'<circle cx="45" cy="45" r="34" fill="{c}"/><circle cx="135" cy="135" r="34" fill="{c}"/>'),
"xadrez":(180,180,lambda c:f'<path d="M0 0H90V90H0ZM90 90H180V180H90Z" fill="{c}"/>'),
"vichy":(120,120,lambda c:f'<path d="M0 0H60V120H0Z" fill="{c}" opacity=".5"/><path d="M0 0H120V60H0Z" fill="{c}" opacity=".5"/>'),
"quadradinho":(72,72,lambda c:f'<rect x="8" y="8" width="26" height="26" rx="5" fill="{c}"/><rect x="44" y="44" width="26" height="26" rx="5" fill="{c}"/>'),
"listra":(108,108,lambda c:f'<path d="M0 0H54V108H0Z" fill="{c}"/>'),
"diagonal":(120,120,lambda c:f'<path d="M0 60L60 0H120L0 120ZM60 120L120 60V120Z" fill="{c}"/>'),
"pauta":(90,90,lambda c:f'<path d="M0 42H90V47H0Z" fill="{c}"/>'),
"quadriculado":(60,60,lambda c:f'<path d="M0 0H60V4H4V60H0Z" fill="{c}"/>'),
"triangulo":(120,120,lambda c:f'<path d="M12 48L36 8L60 48ZM72 108L96 68L120 108Z" fill="{c}"/>'),
"onda":(120,60,lambda c:f'<path d="M0 30Q30 0 60 30T120 30" fill="none" stroke="{c}" stroke-width="9"/>'),
"tijolo":(160,120,lambda c:f'<path d="M0 0H160V6H0ZM0 60H160V66H0ZM40 0H46V60H40ZM120 60H126V120H120Z" fill="{c}"/>')}
def fundo(k,cor,tx,c2):
    w,h,f=T[tx]
    if tx=="liso":return f'<div class="mesh" style="background:{cor}!important;animation:none"></div>'
    dx,dy=(0,h) if tx=="listra" else (w,0) if tx in("pauta","onda","tijolo") else (w,h)
    if tx=="listra":dx,dy=w,0
    n="fx"+re.sub(r"\W","",k)
    return f'<style>@keyframes {n}{{to{{transform:translate({dx}px,{dy}px)}}}}</style><div class="mesh" style="background:{cor};animation:none;overflow:hidden"><svg width="1440" height="2280" style="position:absolute;left:-180px;top:-180px;animation:{n} 6s linear infinite"><defs><pattern id="{n}" width="{w}" height="{h}" patternUnits="userSpaceOnUse">{f(c2)}</pattern></defs><rect width="1440" height="2280" fill="url(#{n})"/></svg></div>'
def troca(id,h,S):
    ps=re.split(r'(?=<div id="s\d+" class="scn")',h);o=ps[0]
    for i,x in enumerate(ps[1:]):
        s=S.get(f"{id}#{i}") or (S.get(id) if i==0 else None)
        assert s,("sem fundo",id,i)
        cor,tx,c2=s;r=tx=="raios"
        assert 'class="mesh"' in x,(id,i)
        x=re.sub(r'<div class="mesh"[^>]*></div>',lambda m:painel(f"{id}{i}",cor,tx,c2,c2) if tx in("esfumacado","degrade","transparente") or tx.startswith("esv:") else fundo(f"{id}{i}",cor,"liso" if r else tx,c2),x,count=1)
        R=re.search(r'<svg class="a"[^>]*><g opacity="[\d.]+"><g style="transform-origin:540px 900px.*?</g></g>(.*?)</svg>',x,re.S)
        if R:x=x[:R.start()]+(x[R.start():R.start(1)]+'</svg>' if r else '')+x[R.end():]
        if tx!="liso":x=re.sub(r'<g class="flt".*?</g>','',x,flags=re.S)
        o+=x
    return o

# ---- Escolha automática (diretriz de 29/12/2026): grafismo + subtons de cada cor da paleta, sem repetir textura vizinha ----
import random,zlib
T.update({
"escama":(120,120,lambda c:"".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="7"/>' for x,y in((60,0),(0,60),(120,60),(60,120)) for r in(52,30))),
"losango":(120,160,lambda c:f'<path d="M60 14L106 80L60 146L14 80Z" fill="{c}"/>'),
"ziguezague":(120,80,lambda c:f'<path d="M0 60L30 20L60 60L90 20L120 60" fill="none" stroke="{c}" stroke-width="13"/>'),
"cruzinha":(110,110,lambda c:f'<path d="M28 12V44M12 28H44M83 67V99M67 83H99" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'),
"tracinho":(140,120,lambda c:f'<path d="M20 24L46 40M96 14L82 42M30 84L22 112M88 92L118 84" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'),
"folhinha":(150,150,lambda c:f'<path d="M20 60Q26 20 66 14Q62 54 20 60ZM92 132Q98 92 138 86Q134 126 92 132Z" fill="{c}"/>'),
"arquinho":(180,180,lambda c:"".join(f'<path d="M{x-r} {y}A{r} {r} 0 0 1 {x+r} {y}" fill="none" stroke="{c}" stroke-width="9"/>' for x,y in((50,70),(140,160)) for r in(38,22))),
"confete":(200,200,lambda c:f'<g fill="{c}"><circle cx="30" cy="40" r="12"/><rect x="100" y="22" width="34" height="14" rx="7" transform="rotate(35 117 29)"/><path d="M160 90l24 10l-20 18z"/><circle cx="76" cy="112" r="8"/><rect x="26" y="150" width="34" height="14" rx="7" transform="rotate(-30 43 157)"/><path d="M116 150l26 6l-14 24z"/></g>'),
})
def rgb(h):return [int(h[i:i+2],16) for i in(1,3,5)]
def mix(a,b,k):return "#%02X%02X%02X"%tuple(round(x+(y-x)*k) for x,y in zip(rgb(a),rgb(b)))
# subtons: fortes (texto creme) e claros (texto marrom)
FORTE={"#0D5F64":["#0D5F64","#12757A","#0A4A4E","#2C7F82"],"#1B9A9C":["#1B9A9C","#158588","#127A7D"],"#E4512F":["#E4512F","#D2452A","#EC6A47"],"#A3234E":["#A3234E","#8A1C42","#B93C65"],"#B98A2E":["#B98A2E"]}
CLAROS={"#0D5F64":["#CBE1E1","#A9CDCD"],"#1B9A9C":["#CDEBE8","#7FD0CF","#A9DEDC"],"#E4512F":["#FBD3C2","#F7A88B","#F58A66"],"#A3234E":["#F5CEDA","#EBA9BE","#FAE3EA"],"#FFBD2E":["#FFBD2E","#FFD36E","#FFEDBF","#F9A94A"],"#F9AFA3":["#F9AFA3","#FBC4BA","#FDE0DA"]}
PALIDO=["#FFF3D6","#E3F4F1","#FDE9E4","#EAF6EE","#FBEAF0","#FFF1C9","#F4EADD","#E6EFF0"]
SAT={"#0D5F64":"#0D5F64","#1B9A9C":"#1B9A9C","#E4512F":"#E4512F","#A3234E":"#A3234E","#FFBD2E":"#F4872B","#F9AFA3":"#E4512F"}
SIMPLES=["bolinha","xadrez","quadradinho","listra","diagonal","triangulo","onda","escama","losango","ziguezague","cruzinha","tracinho","folhinha","arquinho","confete","bolona","vichy","quadriculado","pauta","tijolo"]
ESPECIAIS=["esfumacado","esv:bolinha","transparente","esv:listra","degrade","esv:xadrez","esv:diagonal","esfumacado","esv:losango","transparente","esv:onda"]
def painel(k,cor,tx,c2,c3):
    n="fx"+re.sub(r"\W","",k)
    if tx=="esfumacado":
        return f'<style>@keyframes {n}{{from{{transform:translate(-40px,-30px)}}to{{transform:translate(50px,40px)}}}}</style><div class="mesh" style="background:{cor};animation:none;overflow:hidden"><div style="position:absolute;inset:-220px;animation:{n} 3s ease-in-out infinite alternate;background:radial-gradient(ellipse 46% 24% at 24% 24%,{c3} 0,transparent 100%),radial-gradient(ellipse 40% 20% at 80% 40%,{c2} 0,transparent 100%),radial-gradient(ellipse 50% 22% at 30% 78%,{c2} 0,transparent 100%),radial-gradient(ellipse 34% 18% at 84% 84%,{c3} 0,transparent 100%)"></div></div>'
    if tx=="degrade":return f'<div class="mesh" style="background:linear-gradient(168deg,{c3} 0,{cor} 62%)!important;animation:none"></div>'
    if tx=="transparente":
        cs="".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c3}" opacity=".3"/>' for x,y,r in((120,210,250),(400,130,210),(960,300,290),(800,560,200),(90,820,230),(1000,1020,260),(320,1230,300),(860,1500,310),(200,1720,250)))
        return f'<style>@keyframes {n}{{from{{transform:translateY(-18px)}}to{{transform:translateY(24px)}}}}</style><div class="mesh" style="background:{cor};animation:none;overflow:hidden"><svg width="1080" height="1920" style="position:absolute;left:0;top:0;animation:{n} 3s ease-in-out infinite alternate">{cs}</svg></div>'
    if tx.startswith("esv:"):
        d=fundo(k,cor,tx[4:],c3);m="linear-gradient(180deg,#000 0,rgba(0,0,0,.55) 28%,transparent 62%)"
        return d.replace('<div class="mesh" style="',f'<div class="mesh" style="background:{cor}!important;animation:none"></div><div class="mx" style="position:absolute;inset:0;-webkit-mask-image:{m};mask-image:{m};',1).replace("animation:none;overflow","overflow",1)
    return fundo(k,cor,tx,c2)
class Auto:
    def __init__(s,semente,ov=None):s.q=random.Random(semente);s.ov=ov or {};s.m={};s.ult=[];s.tons=[];s.v=0
    def tex(s,esp):
        L=ESPECIAIS if esp else SIMPLES
        for x in s.q.sample(L,len(L)):
            if x not in s.ult[-9:]:break
        s.ult.append(x);return x
    def escolhe(s,key,x):
        bg=re.search(r'class="scn" style=".*?background:(#[0-9A-Fa-f]{6})',x,re.S)[1].upper()
        card='data-tx' in x;hist='giro' in x;dois='Fica em 2026' in x
        if bg=="#FFF8EC":fam="pal";op=PALIDO
        else:
            fam=bg;esc=bg in FORTE
            if not esc:op=CLAROS[bg]
            elif hist or dois:op=FORTE[bg]
            else:
                s.v+=1;op=CLAROS[bg] if (card and s.v%5!=0) or (not card and s.v%3==0) else FORTE[bg]
        c=[t for t in op if t not in s.tons[-5:]] or op;cor=s.q.choice(c);s.tons.append(cor)
        tx=s.tex(len(s.ult)%4==1)
        if hist and s.q.random()<.4:tx="raios"
        return cor,tx
    def __call__(s,id,h):
        ps=re.split(r'(?=<div id="s\d+" class="scn")',h);o=ps[0]
        for i,x in enumerate(ps[1:]):
            key=(id[:-5] if id.endswith("_capa") else id)+f"#{i}"
            bg0=re.search(r'class="scn" style=".*?background:(#[0-9A-Fa-f]{6})',x,re.S)[1].upper()
            if key not in s.m:s.m[key]=s.escolhe(key,x)
            cor,tx=s.m[key]
            if key in s.ov:
                a=s.ov[key];cor=a[0] or cor;tx=a[1] or tx
            claro=sum(a*b for a,b in zip(rgb(cor),(.3,.59,.11)))>150
            sat=SAT.get(bg0,"#D9A441")
            if claro:c2=mix(cor,sat,.13 if bg0!="#FFF8EC" else .10);c3=mix(cor,sat,.44 if bg0!="#FFF8EC" else .2)
            else:c2=mix(cor,"#FFFFFF",.10);c3=mix(cor,"#FFFFFF",.32)
            if tx in("pauta","quadriculado","tijolo"):c2=mix(cor,sat,.24) if claro else mix(cor,"#FFFFFF",.17)
            assert 'class="mesh"' in x,(id,i)
            r=tx=="raios"
            x=re.sub(r'<div class="mesh"[^>]*></div>',lambda m:fundo(key,cor,"liso","") if r or tx=="liso" else painel(key,cor,tx,c2,c3),x,count=1)
            R=re.search(r'<svg class="a"[^>]*><g opacity="[\d.]+"><g style="transform-origin:540px 900px.*?</g></g>(.*?)</svg>',x,re.S)
            if R:
                raio=re.sub(r'fill="#[0-9A-Fa-f]{6}"',f'fill="{c3}"',x[R.start():R.start(1)])
                x=x[:R.start()]+(raio+'</svg>' if r else '')+x[R.end():]
            if tx not in("liso","degrade"):x=re.sub(r'<g class="flt".*?</g>','',x,flags=re.S)
            if claro and bg0 in FORTE:
                x=re.sub(r'(class="seal" style="top:\d+px;color:)#FFF8EC',r'\1#4E2D0C',x)
                if 'data-tx' not in x:
                    x=x.replace('<h1 style="color:#FFF8EC','<h1 style="color:#4E2D0C');x=re.sub(r'(class="foot" style="color:)#FFF8EC',r'\1#4E2D0C',x)
            o+=x
        return o
