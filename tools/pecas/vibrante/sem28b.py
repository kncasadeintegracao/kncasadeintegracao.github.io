# Semana 28/12/2026 a 3/1/2027 · "Ano novo com sonhos possíveis" · direção de arte orgânica
import sys,os,subprocess,math
only=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
from fundos import Auto
import vivo,semana as W, organico as O, exp as EX
W.its=W.its.replace("adolescentes e adultos","adolescentes, adultos e idosos")
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v3.js").read();OUT=f"{S}/w28b";W.OUT=OUT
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
D0=os.path.dirname(os.path.abspath(__file__));JS=JS+open(D0+"/arte_ter29.js").read()+open(D0+"/arte_sem28b.js").read()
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
# QUARTA 30/12, 19h30 · Reels
QUA=capart("qua",FRA if False else BE,"mala",f"O que vai na mala {hl('para 2027?',SOL)}","Reels",cta="",H=1920,seed=9)
piece("an_qua_capa",1920,0,[dict(html=QUA)])
piece("an_qua",1920,24,[dict(html=QUA),F("5290393",(SOL,SOL,PT,CR),"Vai quem <i>ficou por perto.</i>","Melanie Klein diria que quem nos fez bem passa a morar dentro da gente. E não paga excesso de bagagem."+FT("Inveja e gratidão, 1957"),fs=96,fio=CO,pos="50% 45%"),
 A("caracol",(TQ,CR,CO,CR),"A pressa <i>fica em casa.</i>","Ela nunca chegou na hora mesmo."),
 A("esteira",(RO,CR,FRA,CR),"E ainda cabe:",lst=["um cochilo sem culpa","um abraço demorado","um “não” bem-educado"]),
 A("barquinho",("#35B3B1" if False else PT,"",SOL,MA),"“Tudo vale a pena <i>se a alma não é pequena.</i>”","Fernando Pessoa, em “Mar Português”"+FT("Mensagem, 1934"),fs=92,sc=CR),
 W.fim(CO,"#F0693F","casa-4.jpg","Boa viagem <i>até 2027!</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,12.4,17,20.8])
# QUINTA 31/12, 19h30
piece("an_qui_c01",1350,0,[dict(html=capa("quic",PT,"cap_pepino","blob",f"Cuidar de si {hl('sem virar projeto',SOL)}","Antes da virada",seed=11,pg="1/6",pos="xMidYMid slice"))])
card("an_qui_c02","2/6",F("QUI2",(PT,PT,CO,CR),"","",n=1) if False else A("montanha",("#35B3B1" if False else TQ,"",FRA,CR),"Comemore <i>no meio do caminho.</i>","Guimarães Rosa ensinou que o real se dispõe para a gente “é no meio da travessia”. Com sorte, tem até sanduíche."+FT("Grande sertão: veredas, 1956"),n=1,fs=86))
card("an_qui_c03","3/6",A("patinhos",(CO,"",PT,CR),"Um hábito <i>de cada vez.</i>","Hábito nasce de repetição, não de perfeição. Cinco juntos brigam pela vaga. Em fila, todos passam.",n=2,fs=86))
card("an_qui_c04","4/6",A("banana",(FRA,CR,SOL,MA),"Escorregou? <i>Ria e volte.</i>","Para Freud, no humor aquela voz severa que cobra a gente muda de papel e consola. Casca de banana agradece."+FT("O humor, 1927"),n=3,fs=86))
card("an_qui_c05","5/6",A("bolo",(PT,CR,RO,MA),"Divida <i>a última fatia.</i>","Alegria repartida não engorda a culpa. Só a amizade." if False else "Cuidado também se recebe em companhia. Dois garfos, um prato e nenhuma cerimônia.",n=4,fs=86))
fech("an_qui_c06","6/6","Feliz virada, <i>com leveza!</i>","casa-5.jpg","Mande para quem merece uma fatia.",(RO,TQ,SOL,CO,FRA),"A KN Casa de Integração® volta na segunda, 4 de janeiro. A Kika já recebe pedidos de agendamento pelo site.",["Psicoterapia para todas as idades","Avaliação neuropsicológica","Orientação profissional","Psicopedagogia"])
# SEXTA 1/1, 0h10 · carrossel tipográfico (o Reels da virada fica como foi aprovado)
FV=[("“Vamos marcar!”","Quinta, às quatro, <i>com bolo.</i>",(PT,CO),"A espera já faz parte da festa. Clarice Lispector sabia adiar uma alegria para ela durar mais.","Felicidade clandestina, 1971"),("A louça boa, só para visita","Ovo mexido na <i>porcelana da avó.</i>",(FRA,SOL)),("Pedir desculpa por descansar","Cochilo com <i>dia, hora e travesseiro.</i>",(CO,TQ)),("Responder “tudo bem” no automático","Contar a verdade <i>para quem escuta.</i>",(TQ,FRA),"Winnicott chamou de falso self a polidez que nos protege. Com quem escuta, ela descansa.","Distorção do ego em termos de falso e verdadeiro self, 1960"),("Rir só com “kkk”","Gargalhada <i>de perder o fôlego.</i>",(SOL,PT))]
def fv(k,a,b,cs,s="",ft=""):
    A_,B_=cs;ca=MA if A_==SOL else CR;cb=MA if B_==SOL else CR
    def h(i):
        m=EX.mesh(A_,[(20,10,{PT:TQ,FRA:"#C43A63",CO:"#F28A3C",TQ:"#35B3B1",SOL:"#FFD86E"}[A_],55),(85,30,{PT:"#12757A",FRA:"#7E173A",CO:"#FF7A59",TQ:PT,SOL:"#F4872B"}[A_],50),(50,50,A_,30),(10,45,A_,30)])
        n=len(a);fa=92 if n<20 else 78
        linhas=2 if n*fa*.52>880 else 1;ys=[336] if linhas==1 else [322,322+fa*1.04]
        risco="".join(EX.scrib(f"M{70+j*10} {y+8}C300 {y-20} 560 {y+24} {(110+min(n,(20 if linhas==1 else 18))*fa*.5) if linhas==1 else 800-j*40:.0f} {y-6}",SOL if A_!=SOL else CO,13,1000,1.0+j*.5) for j,y in enumerate(ys))
        b0=svg(EX.memphis(20+k,[SOL if A_!=SOL else CO,CR,RO],14,150,560,(10,120,990,600))+p("M0 640C250 570 420 690 660 640S960 590 1080 640V1350H0Z",B_)+l("M0 640C250 570 420 690 660 640S960 590 1080 640",CR,12))
        return f'<div id="s{i}" class="scn" style="background:{A_}">{m}{b0}<div class="tx" style="top:178px;text-align:left"><div class="tagx" style="background:{CR};color:{MA};font-size:30px;--r:-2deg">Fica em 2026</div><h1 style="color:{ca};font-size:{fa}px;margin-top:34px;opacity:.92">{a}</h1></div><svg class="a" width="1080" height="1350">{risco}</svg><div class="tx" style="top:740px;text-align:left"><div class="tagx" style="background:{SOL if B_!=SOL else PT};color:{MA if B_!=SOL else CR};font-size:30px;--r:2deg;animation-delay:1.9s">Vem para 2027</div><h1 style="color:{cb};font-size:{88 if s else 112}px;margin-top:{26 if s else 34}px;--hb:{EX.brush(CO if B_ in(SOL,PT) else (SOL if B_!=TQ else FRA))}">{b}</h1>{f'<div style="font:600 37px/1.34 MS;color:{cb};margin-top:22px;max-width:900px">{s}{FT(ft)}</div>' if s else ""}</div><svg class="grain" width="1080" height="1350"><rect width="1080" height="1350" filter="url(#noise)"/></svg>{seal(ca)}{foot(cb,f"{k}/7")}</div>'
    return h
def fvcapa(i):
    m=EX.mesh(TQ,[(20,15,"#35B3B1",55),(85,20,SOL,45),(75,85,PT,55),(10,90,CO,40)])
    b0=svg(EX.memphis(41,[SOL,CR,CO,RO],22,110,1180,(40,200,1040,1140)))
    return f'<div id="s{i}" class="scn" style="background:{TQ}">{m}{b0}<div class="tx" style="top:220px;text-align:center"><div style="font:900 270px/.9 FR;letter-spacing:-.04em;color:{CR};opacity:.8">2026</div></div><svg class="a" width="1080" height="1350">{EX.scrib("M190 420C380 280 520 420 880 300M200 330C420 420 640 300 890 400",CO,22,1700,.8)}</svg><div class="tx" style="top:500px;text-align:center"><div style="font:900 380px/.9 FR;letter-spacing:-.05em;color:{SOL};text-shadow:0 12px 0 rgba(78,45,12,.28)">2027</div><h1 style="color:{CR};font-size:84px;margin-top:56px">O que fica <i>e o que vem</i></h1><div style="margin-top:28px"><span class="tag" style="background:{MA};color:{CR};font-size:30px">Arraste e faça a troca →</span></div></div><svg class="grain" width="1080" height="1350"><rect width="1080" height="1350" filter="url(#noise)"/></svg>{seal(CR)}{foot(CR,"1/7")}</div>'
piece("ano_c01",1350,6,[dict(html=lambda i:fvcapa(i).replace('style="background:'+TQ,'style="--hb:'+EX.brush(CO)+';background:'+TQ,1))],y27=True)
for q,v_ in enumerate(FV):piece(f"ano_c0{q+2}",1350,6,[dict(html=fv(q+2,*v_))],y27=True)
fech("ano_c07","7/7","E você, <i>o que troca?</i>","casa-6.jpg","Mande para quem vive dizendo “vamos marcar!”.",(TQ,CO,SOL,FRA,TQ),K27,["Psicoterapia para todas as idades","Avaliação psicodiagnóstica","Atendimento a famílias","Grupos e minicursos"],True)
# SEXTA 1/1, 12h30
piece("an_sex_c01",1350,6,[dict(html=capart("sexc",FRA if False else BE,"sopinha",f"Sua palavra {hl('para o ano novo',SOL)}","Primeiro de janeiro",seed=13,pg="1/5",fs=84))],y27=True)
card("an_sex_c02","2/5",A("varal",("#8ED6D2" if False else TQ,"",SOL,MA),"Pendure <i>onde bata sol.</i>","Drummond via em cada palavra “mil faces secretas”. No sol, elas aparecem. Guardada, a palavra amassa."+FT("“Procura da poesia”, em A rosa do povo, 1945"),fs=86),True)
card("an_sex_c03","3/5",F("26448080",(PT,PT,CO,CR),"Conte para <i>alguém.</i>","“Cura pela fala”: foi assim que a paciente Anna O. chamou o tratamento que abriu caminho para a psicanálise."+FT("Breuer e Freud, Estudos sobre a histeria, 1895"),fs=86,fio=SOL,pos="50% 35%"),True)
card("an_sex_c04","4/5",A("geladeira",(SOL,CR,FRA,CR),"Esqueceu em março? <i>Normal.</i>","Desejo não some, só cochila. Ele espera na porta da geladeira, ao lado do ímã de tomate.",fs=86),True)
fech("an_sex_c05","5/5","Qual é <i>a sua palavra?</i>","casa-7.jpg","Mande para quem fala bonito sem perceber.",(TQ,CO,SOL,FRA,CO),K27,["Psicoterapia para todas as idades","Avaliação psicológica e neuropsicológica","Orientação a pais","Supervisão clínica"],True)
# SÁBADO 2/1
piece("an_sab_story1",1920,6,[A("genio",(PT,"",FRA,CR),"O gênio está de férias: <i>um desejo só.</i>","Pedir três é fácil. Escolher um conta muito sobre você, e a psicanálise adora essa conversa. Qual é o seu?",k="Pergunta da semana",fs=88)],y27=True)
piece("an_sab_story2",1920,6,[W.fim(SOL,"#FFCF62","casa-3.jpg","Segunda, a porta <i>abre de novo</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=92)],y27=True)
# DOMINGO 3/1, 19h30
piece("an_dom_c01",1350,0,[dict(html=capa("domc",FRA if False else RO,"cap_corgi","capsula",f"Manual do último {hl('domingo de férias',CO)}","Para rir e salvar",seed=17,pg="1/5",fs=80,ct=MA))],y27=True)
card("an_dom_c02","2/5",A("cafeteira",(TQ,CR,SOL,MA),"Acorde <i>sem plateia.</i>","Se alguém chamar, responda como Macunaíma: “Ai! que preguiça!”. É literatura, ninguém discute."+FT("Mário de Andrade, Macunaíma, 1928"),n=1,fs=86),True)
card("an_dom_c03","3/5",F("8417399",(RO,RO,PT,CR),"Não abra <i>o e-mail.</i>","Ferenczi estudou as “neuroses do domingo”: a correria para e o aperto aparece. O e-mail só daria carona a ele."+FT("Neuroses do domingo, 1919"),n=2,fs=86,fio=SOL,pos="50% 50%"),True)
card("an_dom_c04","4/5",F("6838576",(SOL,SOL,FRA,CR),"Domingo não é <i>véspera.</i>","Descanso não é prêmio de quem produziu. É necessidade da alma. A segunda que espere na calçada.",n=3,fs=86,fio=TQ,pos="50% 50%"),True)
fech("an_dom_c05","5/5","Amanhã <i>a gente volta!</i>","casa-4.jpg","Mande para quem já está com cara de segunda." if False else "Mande para quem ainda está de chinelo.",(SOL,TQ,CO,FRA,SOL),"Amanhã, 4 de janeiro, a KN Casa de Integração® reabre. A Kika já recebe pedidos de agendamento pelo site e pelo WhatsApp.",["Psicoterapia para todas as idades","Avaliação neuropsicológica","Orientação profissional","NR-1 para empresas"],True)
story("an_qua_story",TQ,"#35B3B1","an_qua_capa","Reels novo","Assistir",reel=True)
story("an_qui_story",FRA,"#C43A63","an_qui_c01","Post novo no feed","Ver o post")
story("an_sex_story",PT,TQ,"an_sex_c01","Feliz 2027!","Ver o post",y27=True)
story("an_dom_story",SOL,"#FFCF62","an_dom_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
OV={"ano_c01#0":("#0D5F64","confete")}
FUN=Auto(281,OV)
MUS={};SEED=dict(an_ter_c02=12,an_ter_c03=23,an_ter_c04=34,an_ter_c05=45,an_ter_c06=56,an_ter_c07=70)
os.makedirs(f"{S}/w28b",exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(args=["--allow-file-access-from-files"])
    for d in Q:
        H=d["H"];h=""
        for i,s in enumerate(d["sc"]):
            if "html" in s:x=s["html"](i) if callable(s["html"]) else s["html"];h+=x if 'class="mesh"' in x else O.org(x,seed=(sum(map(ord,d["id"]))*7%97)+i)
            else:
                x=O.org(W.cena(dict(s,a=s["art"]) if s.get("art") else s,H,i),seed=(sum(map(ord,d["id"]))*7%97)+i)
                if len(s.get("cor",()))>3 and s["cor"][3]==CR:x=x.replace(O.brush(CR),O.brush(SOL if s["cor"][2] in(PT,FRA,BE,TQ) else FRA))
                if s.get("tp")=="foto":x=re.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",x,flags=re.S)
                h+=x
        if d["id"][-4:] in("_c05","_c06","_c07") and "scn" in h and "grid-template-columns" in h:import re as _r;h=_r.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",h,flags=_r.S)
        if d["id"].endswith("_story"):h=re.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",h,flags=re.S)
        h=FUN(d["id"],h)
        if d["y27"]:h=h.replace("© 2026","© 2027")
        if only and d["id"] not in only:continue
        f=f"{S}/build/html/w28b_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.tx{{z-index:4}}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS.replace(chr(60)+"filter id="+chr(34)+"rough"+chr(34),chr(60)+"filter x="+chr(34)+"-20%"+chr(34)+" width="+chr(34)+"140%"+chr(34)+" id="+chr(34)+"rough"+chr(34))}{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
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
