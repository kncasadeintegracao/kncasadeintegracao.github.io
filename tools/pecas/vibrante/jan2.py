# Semana 11 a 17/1/2027 · férias, brincar e telas · direção de arte orgânica
import sys,os,subprocess,math
only=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
from fundos import Auto
import vivo,semana as W, organico as O, exp as EX
W.its=W.its.replace("adolescentes e adultos","adolescentes, adultos e idosos")
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v3.js").read();OUT=f"{S}/jan2";W.OUT=OUT
FRA="#A3234E";W.Q.clear();Q=[]
K26=W.KIKA;K27="A Kika já agenda pelo site e pelo WhatsApp. A KN Casa de Integração® volta na segunda, 4 de janeiro."
def capa(id,bg,ph,shape,title,k="",cta="Arraste →",duo=None,H=1350,seed=1,pg="",fs=None,ct=CR,pos="xMidYMid slice"):
    st=H>1500;spots={TQ:[TQ,"#35B3B1",SOL,PT],SOL:["#FFD86E","#F4872B",RO,"#FFE7A8"],CO:["#F28A3C",FRA,"#FF7A59",SOL],PT:[TQ,"#12757A",SOL,"#0A4A4E"],RO:["#F06A8E",SOL,"#FDD0C6",CO],BE:[CO,"#F06A8E",SOL,"#C43A63"]}[bg]
    m=EX.mesh(bg,[(15,12,spots[0],55),(85,25,spots[1],50),(70,82,spots[2],45),(10,85,spots[3],50)])
    if st:x,y,w,h=150,380,780,760
    else:x,y,w,h=170,120,740,560
    if shape in("arco","blob") and not st:y,h=(150,530)
    cx,cy=x+w/2,y+h/2
    if shape=="blob":clip=f'<path d="{EX.blobclip(cx,cy,min(w,h)/2,seed)}"/>';back=f'<path d="{EX.blobclip(cx+26,cy+22,min(w,h)/2,seed)}" fill="{SOL if bg!=SOL else CO}"/>'
    elif shape=="arco":clip=f'<path d="M{x} {y+h}V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w} {y+w/2}V{y+h}Z"/>';back=f'<path d="M{x-24} {y+h+24}V{y+w/2}A{w/2+24} {w/2+24} 0 0 1 {x+w+24} {y+w/2}V{y+h+24}Z" fill="{SOL if bg!=SOL else FRA}"/>'
    else:clip=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w,h)/2}"/>';back=f'<rect x="{x+22}" y="{y+22}" width="{w}" height="{h}" rx="{min(w,h)/2}" fill="{RO if bg!=RO else SOL}"/>'
    flt=f'filter="url(#{duo})"' if duo else ""
    svgp=f'<svg class="a" {"data-zoom" if st else ""} width="1080" height="{H}"><defs><clipPath id="cp{id}">{clip}</clipPath></defs>{back}<g clip-path="url(#cp{id})"><image href="{P}{ph}.jpg" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{pos}" {flt}/></g>{EX.loop(cx,cy,min(w,h)/2+(44 if st else 26),min(w,h)/2+(44 if st else 22),CR if bg!=SOL else FRA,8,.2) if shape=="blob" else ""}{EX.memphis(seed,[SOL,CR,TQ,RO,CO],14,y-60,y+h+60,(x-20,y-80,x+w+20,y+h+80))}</svg>'
    ty=y+h+(70 if st else 50);kk=f'<div class="tagx" style="background:{SOL if bg!=SOL else PT};color:{MA if bg!=SOL else CR};font-size:{30 if not st else 36}px;animation-delay:.3s;--r:-2deg;margin-bottom:18px">{k}</div><br>' if k else ""
    cc=f'<div style="margin-top:20px"><span class="tag" style="background:{MA if bg!=MA else SOL};color:{CR};font-size:{28 if not st else 34}px">{cta}</span></div>' if cta else ""
    tx=f'<div class="tx" style="top:{ty}px;text-align:center">{kk}<h1 style="color:{ct};font-size:{fs or (100 if st else 88)}px">{title}</h1>{cc}</div>'
    gr=f'<svg class="grain" width="1080" height="{H}"><rect width="1080" height="{H}" filter="url(#noise)"/></svg>'
    return lambda i:f'<div id="s{i}" class="scn" style="background:{bg}">{m}{svgp}{tx}{gr}{seal(ct,276 if st else 38)}{foot(ct,pg,262 if st else 32)}</div>'
def piece(id,H,dur,sc,tm=None,mus=None,y27=False):Q.append(dict(id=id,H=H,dur=dur,sc=sc,tm=tm or [0],mus=mus,y27=y27))
def A(art,cor,t,s="",**k):return dict(tp="arte",art=art,cor=cor,t=t,s=s,**k)
def F(f,cor,t,s="",**k):return dict(tp="foto",f=f,cor=cor,t=t,s=s,**k)
def card(id,pg,d,y27=False):piece(id,1350,6 if d["tp"]=="arte" else 0,[dict(d,pg=pg)],y27=y27)
def fecho(id,pg,t,casa,share,cs,kika,y27=False):W.fecho(id,pg,t,casa,share,cs,kika);d=W.Q.pop();Q.append(dict(id=id,H=1350,dur=0,sc=d["sc"],tm=[0],y27=y27))
def story(id,cor,ray,img,k,cta,ct=CR,pill=(SOL,MA),reel=False,y27=False):W.story(id,cor,ray,img,k,cta,ct,pill,reel);d=W.Q.pop();Q.append(dict(id=id,H=1920,dur=6,sc=d["sc"],tm=[0],y27=y27))
hl=lambda w,c=CO:EX.under(w,c,.6)

# RESTO DA SEMANA (30/12 a 3/1) · versão nova, sem arte nem frase repetida (pedido da Dra. Katheryne em 28/12/2026)
D0=os.path.dirname(os.path.abspath(__file__));JS=JS+open(D0+"/arte_ter29.js").read()+open(D0+"/arte_sem28b.js").read()+open(D0+"/arte_jan1.js").read()+open(D0+"/arte_jan2.js").read()
import re
FT=lambda x:f'<div style="font:italic 600 27px CG;opacity:.92;margin-top:14px">{x}</div>'
def SV(x):
    q=iter(x);return re.sub(r">([^<>]+)</div>",lambda m:">"+next(q)+"</div>",ITS0)
ITS0=W.its
def fech(id,pg,t,casa,share,cs,kika,serv,y27=False):
    W.its=SV(serv);fecho(id,pg,t,casa,share,cs,kika,y27);W.its=ITS0
def capart(id,bg,art,title,k="",cta="Arraste →",H=1350,seed=1,pg="",fs=None,ct=CR,hc=CR,dy=0,sc=None):
    st=H>1500;sp={TQ:["#35B3B1",PT,SOL,TQ],SOL:["#FFD86E","#F4872B",RO,"#FFE7A8"],CO:["#F28A3C",FRA,"#FF7A59",SOL],PT:[TQ,"#12757A","#1B9A9C","#0A4A4E"],RO:["#F06A8E",SOL,"#FDD0C6",CO],BE:[CO,"#F06A8E","#7E173A","#C43A63"]}[bg]
    m=EX.mesh(bg,[(15,12,sp[0],55),(85,25,sp[1],50),(70,82,sp[2],45),(10,85,sp[3],50)]);z=sc or (1.0 if st else .86);y0=(390 if st else 120)+dy;ty=y0+760*z+(30 if st else 20)
    a=f'<div data-art="{art}" data-hc="{hc}" style="position:absolute;left:0;width:1080px;height:760px;top:{y0}px;transform:scale({z});transform-origin:50% 0"></div>'
    mm=f'<svg class="a" width="1080" height="{H}">{EX.memphis(seed,[SOL,CR,TQ,RO,CO],14,y0,y0+700*z,(150,y0-90,930,y0+800))}</svg>'
    kk=f'<div class="tagx" style="background:{SOL if bg!=SOL else PT};color:{MA if bg!=SOL else CR};font-size:{36 if st else 30}px;animation-delay:.3s;--r:-2deg;margin-bottom:18px">{k}</div><br>' if k else ""
    cc=f'<div style="margin-top:22px"><span class="tag" style="background:{MA};color:{CR};font-size:28px">{cta}</span></div>' if cta else ""
    tx=f'<div class="tx" style="top:{ty}px;text-align:center">{kk}<h1 style="color:{ct};font-size:{fs or (100 if st else 88)}px">{title}</h1>{cc}</div>'
    gr=f'<svg class="grain" width="1080" height="{H}"><rect width="1080" height="{H}" filter="url(#noise)"/></svg>'
    sl=CR if bg not in(SOL,RO) else MA
    return lambda i:f'<div id="s{i}" class="scn" style="background:{bg}">{m}{mm}{a}{tx}{gr}{seal(sl,276 if st else 38)}{foot(sl,pg,262 if st else 32)}</div>'
KK="A Kika recebe seu pedido de agendamento a qualquer hora, pelo site e pelo WhatsApp."
def cv(id,bg,art,t,k,pg,**q):piece(id,1350,6,[dict(html=capart(id.replace("_",""),bg,art,t,k,pg=pg,**q))],y27=True)
def reels(id,bg,art,t,cenas,fim,tm,seed,foto=None):
    c=capa(id.replace("_",""),bg,foto[0],foto[1],t,"Reels",cta="",H=1920,seed=seed,fs=92) if foto else capart(id.replace("_",""),bg,art,t,"Reels",cta="",H=1920,seed=seed,fs=92);piece(id+"_capa",1920,0,[dict(html=c)],y27=True);piece(id,1920,24,[dict(html=c)]+cenas+[fim],tm=tm,y27=True)
def ft(id,bg,ph,shape,t,k,pg,**q):piece(id,1350,0,[dict(html=capa(id.replace("_",""),bg,ph,shape,t,k,pg=pg,**q))],y27=True)
SV1=["Psicoterapia para todas as idades","Orientação a pais","Avaliação neuropsicológica","Psicopedagogia"]
# SEGUNDA 11/1, 12h30
ft("fr_seg_c01",FRA if False else BE,"fe_cabeca","capsula",f"“Tô entediado!” {hl('Que ótima notícia.',SOL)}","Férias","1/5",seed=51,fs=80)
card("fr_seg_c02","2/5",A("salaespera",(SOL,CR,PT,CR),"O tédio é uma <i>sala de espera.</i>","Para o psicanalista Adam Phillips, é ali que a criança aguarda a chegada do próprio desejo. Ele vem, mas não marca hora."+FT("On being bored, 1993"),n=1,fs=80),True)
card("fr_seg_c03","3/5",F("fe_almofada",(TQ,TQ,SOL,MA),"Não salve <i>tão depressa.</i>","Antes de oferecer a tela, conte até cem. Lá pelo oitenta e três costuma nascer uma cabana.",n=2,fio=CO,pos="50% 60%",fs=86),True)
card("fr_seg_c04","4/5",A("cerca",(PT,"",CO,CR),"Obrigação cansa. <i>Escolha diverte.</i>","Tom Sawyer convenceu os amigos de que pintar a cerca era um privilégio. Até pagaram para entrar na brincadeira."+FT("Mark Twain, As aventuras de Tom Sawyer, 1876"),n=3,fs=80),True)
fech("fr_seg_c05","5/5","Do que você <i>brincava?</i>","casa-1.jpg","Mande para quem ouviu “tô entediado” hoje.",(TQ,CO,SOL,FRA,TQ),KK,SV1,True)
# SEGUNDA 11/1, 19h30 · Reels
reels("fr_segr",TQ,"piao",f"Do que você {hl('brincava?',SOL)}",[
 A("gatinhos",(RO,CR,PT,CR),"Brincar veio <i>antes da escola.</i>","O historiador Johan Huizinga notou: os bichos já brincavam muito antes de haver gente para ensinar."+FT("Homo ludens, 1938"),fs=100),
 A("tenisasas",(CO,"",SOL,MA),"Onde você guardou <i>o vento nos pés?</i>","O Menino Maluquinho, de Ziraldo, tinha de sobra."+FT("O Menino Maluquinho, 1980"),fs=96),
 A("cincomarias",(PT,CR,FRA,CR),"Ainda dá <i>tempo.</i>",lst=["cinco-marias","esconde-esconde","amarelinha"])],
 W.fim(SOL,"#FFCF62","casa-7.jpg","Brincar é <i>coisa séria.</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio"),[0,4.4,9.8,15,20.2],53)
# TERÇA 12/1, 12h30
ft("fr_ter_c01",SOL,"fe_cabana","arco",f"5 brincadeiras {hl('sem tomada',CO)}","Para salvar","1/7",seed=55,ct=MA)
card("fr_ter_c02","2/7",A("castelo",(FRA,CR,SOL,MA),"Cabana <i>de lençol.</i>","Duas cadeiras, um lençol, e pronto: castelo. Piaget chamou isso de jogo simbólico, uma coisa que vira outra."+FT("A formação do símbolo na criança, 1945"),n=1,fs=86),True)
card("fr_ter_c03","3/7",F("fe_aviao",(CO,CO,PT,CR),"Avião <i>de papel.</i>","Voa mal, cai bem e dispensa senha. Avôs e avós costumam ser ótimos engenheiros.",n=2,fio=SOL,pos="50% 40%",fs=86),True)
card("fr_ter_c04","4/7",A("panelas",(TQ,CR,RO,MA),"Banda <i>de panelas.</i>","Meia hora de show, com hora para acabar. O vizinho também merece férias.",n=3,fs=86),True)
card("fr_ter_c05","5/7",A("mapa",(PT,CR,CO,CR),"Caça <i>ao tesouro.</i>","Em 1881, em férias de chuva, Stevenson desenhou um mapa para distrair o enteado. O mapa virou livro."+FT("A ilha do tesouro, 1883"),n=4,fs=86),True)
card("fr_ter_c06","6/7",A("sombras",(PT,"",SOL,MA),"Teatro <i>de sombras.</i>","Uma parede, uma lanterna e duas mãos. O cachorro sai com cara de jacaré, e tudo bem.",n=5,fs=86),True)
fech("fr_ter_c07","7/7","Qual vai <i>ser a de hoje?</i>","casa-3.jpg","Mande para quem tem criança e lençol em casa.",(CO,SOL,TQ,FRA,CO),KK,["Psicoterapia para todas as idades","Orientação a pais","Grupos e minicursos","Psicopedagogia"],True)
# QUARTA 13/1, 19h30 · Reels
reels("fr_qua",FRA if False else BE,"lago",f"Narciso também {hl('não largava a tela',SOL)}",[
 A("narciso",(TQ,CR,SOL,MA),"Era <i>um lago.</i>","No mito contado por Ovídio, ele se encantou tanto com o reflexo que se esqueceu de todo o resto."+FT("Metamorfoses, ano 8"),fs=110),
 F("fe_jogando",(CO,CO,PT,CR),"E não é só <i>com criança.</i>","Sherry Turkle estudou isso: estamos juntos na sala e, ao mesmo tempo, cada um sozinho na sua tela."+FT("Alone together, 2011"),fio=SOL,pos="50% 100%",fs=96),
 A("balanca",(SOL,CR,FRA,CR),"Observe <i>a balança:</i>",lst=["o sono","os amigos","o humor"])],
 W.fim(TQ,"#35B3B1","casa-6.jpg","Dá para combinar, <i>sem guerra.</i>","Orientação a pais na KN Casa de Integração®","Para agendar, link na bio",fs=84),[0,4.4,9.4,14.8,20],57)
# QUINTA 14/1, 19h30
ft("fr_qui_c01",PT,"fe_tablet","blob",f"4 sinais de que {hl('a tela está pesando',SOL)}","Para guardar","1/7",seed=59,fs=80)
card("fr_qui_c02","2/7",A("camatela",(PT,"",RO,MA),"Ela foi <i>para a cama.</i>","E o sono, que não gosta de dividir travesseiro, foi embora. A criança demora a dormir e acorda cansada.",n=1,fs=86),True)
card("fr_qui_c03","3/7",A("vulcao",(SOL,"",FRA,CR),"Desligou, <i>explodiu.</i>","Protestar um pouco é do jogo. O sinal é a erupção de todos os dias, na mesma hora.",n=2,fs=86),True)
card("fr_qui_c04","4/7",A("gangorra",(TQ,"",CO,CR),"Os amigos <i>sumiram.</i>","Gangorra precisa de dois. Quando o convite para brincar perde a graça, vale prestar atenção.",n=3,fs=86),True)
card("fr_qui_c05","5/7",A("telaparede",(FRA,"",SOL,MA),"A tela fala <i>mais que a casa.</i>","Em 1953, Ray Bradbury imaginou salas com telas do tamanho das paredes e gente que já não conversava."+FT("Fahrenheit 451"),n=4,fs=80),True)
card("fr_qui_c06","6/7",A("semaforo",(CO,CR,PT,CR),"Dá para <i>reorganizar.</i>","A psicanalista Julieta Jerusalinsky fala em intoxicação eletrônica. O cuidado começa com presença e combinados que valem para todos."+FT("Intoxicações eletrônicas, 2017"),fs=86),True)
fech("fr_qui_c07","7/7","O que é combinado <i>não sai caro.</i>","casa-5.jpg","Mande para quem negocia cinco minutinhos todo dia.",(TQ,FRA,SOL,CO,PT),KK,["Orientação a pais","Psicoterapia para todas as idades","Avaliação neuropsicológica","Atendimento a famílias"],True)
# SEXTA 15/1, 12h30
cv("fr_sex_c01",PT,"foguete",f"A tarde {hl('sem programação',SOL)}","Sexta-feira","1/5",seed=61,hc="")
card("fr_sex_c02","2/5",A("jardineiro",(SOL,"",TQ,CR),"Seja <i>jardineiro.</i>","Alison Gopnik compara: o carpinteiro quer montar a criança; o jardineiro cuida da terra e se surpreende."+FT("The gardener and the carpenter, 2016"),n=1,fs=86),True)
card("fr_sex_c03","3/5",A("rede",(RO,"",FRA,CR),"Defenda <i>o ócio.</i>","O filósofo Bertrand Russell escreveu um livro a favor dele. A rede é por nossa conta."+FT("O elogio ao ócio, 1935"),n=2,fs=86),True)
card("fr_sex_c04","4/5",F("fe_dino",(TQ,TQ,CO,CR),"Fique dez <i>minutos por perto.</i>","Comece a brincadeira e saia de fininho. O dinossauro assume daí.",n=3,fio=SOL,pos="50% 45%",fs=86),True)
fech("fr_sex_c05","5/5","Agenda vazia, <i>tarde cheia.</i>","casa-6.jpg","Mande para quem tem a agenda mais lotada que a do ministro." if False else "Mande para quem tem criança com agenda de executivo.",(SOL,TQ,CO,FRA,SOL),KK,["Orientação a pais","Psicopedagogia","Psicoterapia para todas as idades","Grupos e minicursos"],True)
# SÁBADO 16/1 · stories
piece("fr_sab_story1",1920,6,[A("ursinho",(CO,CR,PT,CR),"Qual brinquedo você <i>nunca jogou fora?</i>","A gente guarda o que ajudou a crescer. Conte por mensagem. Eu leio todas.",k="Pergunta da semana",fs=88)],y27=True)
piece("fr_sab_story2",1920,6,[W.fim(FRA,"#C43A63","casa-8.jpg","Férias também são tempo <i>de conversar</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=84)],y27=True)
# DOMINGO 17/1, 19h30
ft("fr_dom_c01",CO,"fe_amarelinha","capsula",f"Bingo {hl('das férias',SOL)}","Domingo é dia de jogo","1/5",seed=63,fs=104)
CEL=["Fez uma cabana","Ouviu “tô com fome” dez vezes","Pisou em uma peça de montar","Riu sem saber por quê","Dormiu mais tarde","Inventou um jogo","Achou a meia perdida","Desligou a tela antes da hora","Abraço vale por dois"]
def bingo(i):
    cs=[(TQ,CR),(SOL,MA),(FRA,CR),(RO,MA),(PT,CR),(CO,CR),(SOL,MA),(FRA,CR),(TQ,CR)]
    g="".join(f'<div style="background:{a};color:{c_};border-radius:30px;height:268px;display:flex;align-items:center;justify-content:center;text-align:center;font:700 {33}px/1.24 MS;padding:18px;transform:rotate({(-1)**k*.8}deg)">{x}</div>' for k,(x,(a,c_)) in enumerate(zip(CEL,cs)))
    return f'<div id="s{i}" class="scn" style="background:{CR}">{EX.mesh(CR,[(10,10,RO,45),(90,15,SOL,40),(85,90,"#CDEDE7",50),(10,90,SOL,30)])}<div class="tx" style="top:136px;text-align:center"><h1 style="font-size:62px;color:{MA};white-space:nowrap">Marque o que <i style="background:none">já aconteceu</i></h1></div><div style="position:absolute;left:76px;right:76px;top:262px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px">{g}</div><div class="tx" style="top:1150px;text-align:center;font:600 34px/1.35 MS;color:{MA}">Três em linha valem um sorvete em família.<br>Todas? As férias já valeram.</div>{seal(MA)}{foot(MA,"2/5")}</div>'
piece("fr_dom_c02",1350,0,[dict(html=bingo)],y27=True)
card("fr_dom_c03","3/5",A("dado",(PT,CR,SOL,MA),"Dado não olha <i>diploma.</i>","Roger Caillois estudou os jogos de sorte: neles, neto e avó começam do mesmo tamanho."+FT("Os jogos e os homens, 1958"),n=1,fs=86),True)
card("fr_dom_c04","4/5",A("pena",(RO,CR,TQ,CR),"Leveza não é <i>descuido.</i>","Italo Calvino a defendia como outro jeito de olhar. Quem joga bem com uma criança conhece esse jeito."+FT("Seis propostas para o próximo milênio, 1988"),n=2,fs=86),True)
fech("fr_dom_c05","5/5","Deu <i>bingo aí?</i>","casa-4.jpg","Mande para a família e compare as cartelas.",(CO,TQ,SOL,FRA,CO),KK,["Psicoterapia para todas as idades","Orientação a pais","Avaliação psicodiagnóstica","Orientação profissional"],True)
for a,cor,ray,q in(("seg",PT,TQ,{}),("qui",CO,"#F0693F",{}),("sex",FRA,"#C43A63",{}),("dom",TQ,"#35B3B1",{})):story(f"fr_{a}_story",cor,ray,f"fr_{a}_c01","Post novo no feed","Ver o post",y27=True)
for a,cor,ray in(("segr",CO,"#F0693F"),("qua",PT,TQ)):story(f"fr_{a}_story",cor,ray,f"fr_{a}_capa","Reels novo","Assistir",reel=True,y27=True)
OV={}
FUN=Auto(111,OV)
MUS={};SEED=dict(an_ter_c02=12,an_ter_c03=23,an_ter_c04=34,an_ter_c05=45,an_ter_c06=56,an_ter_c07=70)
os.makedirs(f"{S}/jan2",exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(args=["--allow-file-access-from-files"])
    for d in Q:
        H=d["H"];h=""
        for i,s in enumerate(d["sc"]):
            if "html" in s:x=s["html"](i) if callable(s["html"]) else s["html"];x=x if 'class="mesh"' in x else O.org(x,seed=(sum(map(ord,d["id"]))*7%97)+i);h+=re.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",x,flags=re.S) if "casa-" in x else x
            else:
                x=O.org(W.cena(dict(s,a=s["art"]) if s.get("art") else s,H,i),seed=(sum(map(ord,d["id"]))*7%97)+i)
                if len(s.get("cor",()))>3 and s["cor"][3]==CR:x=x.replace(O.brush(CR),O.brush(SOL if s["cor"][2] in(PT,FRA,BE,TQ) else FRA))
                if s.get("tp")=="foto" or d["id"]=="ja_seg_c03":x=re.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",x,flags=re.S)
                h+=x
        if d["id"][-4:] in("_c05","_c06","_c07","_c04") and "scn" in h and "grid-template-columns" in h:import re as _r;h=_r.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",h,flags=_r.S)
        if d["id"].endswith("_story"):h=re.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",h,flags=re.S)
        h=FUN(d["id"],h)
        if d["y27"]:h=h.replace("© 2026","© 2027")
        if only and d["id"] not in only:continue
        f=f"{S}/build/html/jan2_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.tx{{z-index:4}}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS.replace(chr(60)+"filter id="+chr(34)+"rough"+chr(34),chr(60)+"filter x="+chr(34)+"-20%"+chr(34)+" width="+chr(34)+"140%"+chr(34)+" id="+chr(34)+"rough"+chr(34))}{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
        pg=br.new_page(viewport=dict(width=1080,height=H));er=[];pg.on("pageerror",lambda e:er.append(str(e)));pg.goto("file://"+f);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(1200)
        for j,a in enumerate(d["tm"]):
            pg.evaluate("t=>go(t)",a+2.9);pg.screenshot(path=f"{OUT}/{d['id']}{'_f%d'%j if len(d['tm'])>1 else ''}.jpg",type="jpeg",quality=93)
        if d["dur"] and not os.environ.get("FRAME"):
            au=[]
            if d.get("mus"):
                m=MUS[d["mus"]];st=best(m,d["dur"])
                au=["-ss",str(st),"-t",str(d["dur"]),"-i",m,"-map","0:v","-map","1:a","-af",f"afade=t=in:d=0.3,afade=t=out:st={d['dur']-2.2}:d=2.2,loudnorm=I=-14:TP=-1.5:LRA=9","-c:a","aac","-b:a","192k","-ar","44100","-shortest"]
            pr=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-",*au,"-c:v","libx264","-preset","fast","-crf","20","-vf","scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-map_metadata","-1","-movflags","+faststart",f"{OUT}/{d['id']}.mp4"],stdin=subprocess.PIPE)
            for i in range(int(d["dur"]*30)):pg.evaluate("t=>go(t)",i/30);pr.stdin.write(pg.screenshot(type="jpeg",quality=92))
            pr.stdin.close();assert pr.wait()==0
        pg.close();print("ok",d["id"],er[:1],flush=True)
