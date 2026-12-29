# Semana 18 a 24/1/2027 · São Paulo, pressa e ansiedade · direção de arte orgânica
import sys,os,subprocess,math
only=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
import vivo,semana as W, organico as O, exp as EX
W.its=W.its.replace("adolescentes e adultos","adolescentes, adultos e idosos")
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v3.js").read();OUT=f"{S}/jan3";W.OUT=OUT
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
D0=os.path.dirname(os.path.abspath(__file__));JS=JS+open(D0+"/arte_ter29.js").read()+open(D0+"/arte_sem28b.js").read()+open(D0+"/arte_jan1.js").read()+open(D0+"/arte_jan2.js").read()+open(D0+"/arte_jan3.js").read()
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
# SEGUNDA 18/1, 12h30
cv("sp_seg_c01",TQ,"coracaotenis",f"São Paulo corre. {hl('Seu peito também?',SOL)}","Semana de São Paulo","1/6",seed=71,fs=82,hc="")
card("sp_seg_c02","2/6",A("predios",(SOL,CR,PT,CR),"A cidade <i>fala alto.</i>","Em 1903, Georg Simmel já notava: a metrópole mexe com os nervos. E ele nem conheceu a Marginal."+FT("As grandes cidades e a vida do espírito, 1903"),n=1,fs=86),True)
card("sp_seg_c03","3/6",F("sp_cross2",(FRA,FRA,CO,CR),"“Na correria” virou <i>resposta.</i>","Alguém pergunta se está tudo bem, e a gente responde com a agenda.",n=2,fio=SOL,pos="38% 50%",fs=78),True)
card("sp_seg_c04","4/6",A("ampulheta",(RO,CR,FRA,CR),"Passou. <i>E você viu?</i>","A psicanalista Maria Rita Kehl escreveu sobre isso: na pressa, a vida acontece, e a experiência não tem tempo de chegar."+FT("O tempo e o cão, 2009"),n=3,fs=80),True)
card("sp_seg_c05","5/6",A("campainha",(PT,"",SOL,MA),"A ansiedade <i>toca a campainha.</i>","Ela insiste porque tem recado. Atender e perguntar o que houve funciona melhor que fingir que não há ninguém em casa.",n=4,fs=74),True)
fech("sp_seg_c06","6/6","Qual é a sua <i>hora do rush?</i>","casa-8.jpg","Mande para quem almoça em pé.",(SOL,FRA,TQ,CO,SOL),KK,SV1,True)
# SEGUNDA 18/1, 19h30 · Reels
reels("sp_segr",PT,"",f"Trânsito parado? {hl('Respire comigo.',SOL)}",[
 A("fila",(CO,"",PT,CR),"O engarrafamento <i>que virou bairro</i>","No conto de Julio Cortázar, a fila demora tanto que os motoristas viram vizinhos."+FT("A autoestrada do sul, 1966"),fs=90),
 A("respiro",(SOL,CR,FRA,CR),"Entra em quatro, <i>sai em seis.</i>","O médico Herbert Benson deu nome ao que vem depois: resposta de relaxamento."+FT("The relaxation response, 1975"),fs=96),
 A("coracaocalmo",(TQ,CR,SOL,MA),"Agora, <i>repare:</i>",lst=["o ombro desceu","a mão soltou o volante","o sinal nem abriu"])],
 W.fim(FRA,"#C43A63","casa-9.jpg","Seu caminho pode ter <i>uma pausa</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio",fs=84),[0,4.2,9,14.6,20],73,foto=("sp_rain3","blob"))
# TERÇA 19/1, 12h30
cv("sp_ter_c01",CO,"onibus",f"5 pausas que {hl('cabem no caminho',SOL)}","Para salvar","1/7",seed=75,fs=84,hc="")
card("sp_ter_c02","2/7",A("borboleta",(RO,"",PT,CR),"Siga <i>uma borboleta.</i>","Rubem Braga seguiu uma, amarela, pelo centro do Rio. Rendeu três crônicas e nenhum minuto perdido."+FT("A borboleta amarela, 1955"),n=1,fs=86),True)
card("sp_ter_c03","3/7",A("cabide",(SOL,CR,FRA,CR),"Ombro não é <i>brinco.</i>","Se ele subiu até a orelha, solte o ar e devolva ao lugar. Repita a cada estação.",n=2,fs=86),True)
card("sp_ter_c04","4/7",F("sp_mus2",(TQ,TQ,CO,CR),"Leve <i>trilha sonora.</i>","Uma música inteira, sem pular. O refrão também merece esperar a sua vez.",n=3,fio=PT,pos="50% 62%",fs=86),True)
card("sp_ter_c05","5/7",A("binoculo",(PT,"",SOL,MA),"Abra <i>o foco.</i>","Marion Milner, psicanalista, anotou em um diário o que a alegrava. Descobriu que a atenção solta enxerga mais."+FT("A life of one’s own, 1934"),n=4,fs=86),True)
card("sp_ter_c06","6/7",A("pantufa",(TQ,CR,RO,MA),"Saia cinco minutos <i>antes.</i>","É a única máquina do tempo que já funciona em São Paulo.",n=5,fs=80),True)
fech("sp_ter_c07","7/7","Em qual você <i>embarca?</i>","casa-7.jpg","Mande para quem mora no trânsito.",(FRA,SOL,CO,TQ,PT),KK,["Psicoterapia para todas as idades","Orientação profissional","Avaliação neuropsicológica","Grupos e minicursos"],True)
# QUARTA 20/1, 19h30 · Reels
reels("sp_qua",TQ,"",f"“Pânico” vem de {hl('um deus meio bode',SOL)}",[
 A("flauta",(PT,"",SOL,MA),"Pã assustava <i>no mato.</i>","Na mitologia grega, ele causava um medo súbito, sem motivo à vista. Daí veio a palavra."+FT("Mitologia grega: Pã, deus dos bosques"),fs=100),
 A("torrada",(RO,CR,FRA,CR),"O alarme toca <i>sem incêndio.</i>","O psiquiatra Randolph Nesse compara: o corpo prefere disparar pela torrada a falhar no fogo."+FT("Good reasons for bad feelings, 2019"),fs=92),
 A("onda",(CO,"",PT,CR),"A onda sobe. <i>E desce.</i>",lst=["a crise passa","há tratamento","o corpo pede consulta médica"])],
 W.fim(SOL,"#FFCF62","casa-3.jpg","Ninguém precisa atravessar <i>sozinho</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio",fs=84),[0,4.6,9.6,15,20.2],77,foto=("sp_goatw","capsula"))
# QUINTA 21/1, 19h30
cv("sp_qui_c01",FRA if False else BE,"painel",f"4 luzes do painel {hl('que pedem parada',SOL)}","Ansiedade no corpo","1/7",seed=79,fs=80,hc="")
card("sp_qui_c02","2/7",A("motor",(TQ,CR,CO,CR),"Motor acelerado, <i>carro parado.</i>","O fisiologista Walter Cannon descreveu a reação de luta ou fuga: o corpo se arma para correr, mesmo sentado."+FT("Bodily changes in pain, hunger, fear and rage, 1915"),n=1,fs=78),True)
card("sp_qui_c03","3/7",A("nozes",(SOL,CR,PT,CR),"Maxilar <i>de quebra-nozes.</i>","Se a mandíbula acorda cansada, é porque passou a noite no batente.",n=2,fs=80),True)
card("sp_qui_c04","4/7",F("sp_owl",(PT,PT,SOL,MA),"Farol alto <i>às três da manhã.</i>","O corpo deita, e a lista de amanhã levanta. Com frequência, isso pede cuidado.",n=3,fio=CO,pos="50% 22%",fs=78),True)
card("sp_qui_c05","5/7",A("pinguim",(RO,"",TQ,CR),"Frio na barriga <i>fora de época.</i>","Antes da prova, faz sentido. Todo dia, em pleno janeiro, vale investigar.",n=4,fs=78),True)
card("sp_qui_c06","6/7",A("mirante",(CO,"",FRA,CR),"Vertigem <i>também é vista.</i>","Kierkegaard comparou a angústia à tontura de quem olha para o possível. Acompanhado, dá para apreciar a paisagem."+FT("O conceito de angústia, 1844"),fs=84),True)
fech("sp_qui_c07","7/7","Qual luz <i>acendeu aí?</i>","casa-4.jpg","Mande para quem vive no farol alto.",(CO,TQ,FRA,SOL,CO),KK,["Psicoterapia para todas as idades","Avaliação neuropsicológica","Avaliação psicodiagnóstica","Orientação a pais"],True)
# SEXTA 22/1, 12h30
ft("sp_sex_c01",SOL,"sp_dinoc","arco",f"São Paulo {hl('também é quintal',CO)}","Sexta-feira","1/5",seed=81,ct=MA,pos="xMidYMid slice")
card("sp_sex_c02","2/5",A("bancobarco",(TQ,"",CO,CR),"O banco <i>é um navio.</i>","Para o psicólogo James Gibson, as coisas nos convidam a agir. O adulto vê onde sentar; a criança, onde zarpar."+FT("The ecological approach to visual perception, 1979"),n=1,fs=86),True)
card("sp_sex_c03","3/5",A("tartaruga",(RO,"",PT,CR),"Passeie <i>de tartaruga.</i>","Baudelaire admirava o flâneur, que anda sem pressa e repara em tudo. Conta-se que alguns levavam uma para ditar o passo."+FT("O pintor da vida moderna, 1863"),n=2,fs=86),True)
card("sp_sex_c04","4/5",F("sp_feira2",(FRA,FRA,SOL,MA),"Feira <i>é museu.</i>","Tem cor, cheiro, conta de troco e uma aula sobre o ponto da manga. A visita guiada termina em pastel.",n=3,fio=CO,pos="50% 55%",fs=86),True)
fech("sp_sex_c05","5/5","Qual é o seu <i>quintal aqui?</i>","casa-6.jpg","Mande para quem topa um passeio sem mapa.",(TQ,CO,SOL,FRA,TQ),KK,["Psicoterapia para todas as idades","Orientação a pais","Grupos e minicursos","Psicopedagogia"],True)
# SÁBADO 23/1 · stories
piece("sp_sab_story1",1920,6,[A("esquina",(SOL,CR,TQ,CR),"Qual esquina <i>guarda uma história sua?</i>","A cidade também é feita de lembranças. Conte a sua por mensagem.",k="Pergunta da semana",fs=88)],y27=True)
piece("sp_sab_story2",1920,6,[W.fim(PT,"#12757A","casa-1.jpg","Na semana que vem, <i>reserve uma hora sua</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=80)],y27=True)
# DOMINGO 24/1, 19h30
cv("sp_dom_c01",FRA if False else PT,"metro",f"Próxima estação: {hl('respiro',SOL)}","Domingo é dia de passear","1/5",seed=83,fs=88,hc="")
EST=["Café sem celular","Janela aberta","Conversa fiada","Cochilo ao sol","Bolo da tarde","Abraço de tchau"]
def linha(i):
    cs=[CO,SOL,TQ,FRA,RO,PT];y0=330;dy=140
    d="".join(f'<div style="position:absolute;top:{y0+k*dy}px;{"left" if k%2==0 else "right"}:{610 if k%2==0 else 610}px;width:400px;text-align:{"left" if k%2==0 else "right"};font:800 38px/80px MS;color:{MA};white-space:nowrap">{x}</div><div style="position:absolute;left:{496}px;top:{y0+k*dy-4}px;width:88px;height:88px;box-sizing:border-box;border-radius:50%;background:{CR};border:15px solid {cs[k]}"></div>' for k,x in enumerate(EST))
    return f'<div id="s{i}" class="scn" style="background:{CR}">{EX.mesh(CR,[(10,10,SOL,45),(90,20,RO,40),(85,90,"#CDEDE7",50),(10,90,RO,30)])}<div class="tx" style="top:136px;text-align:center"><h1 style="font-size:68px;color:{MA};white-space:nowrap">Mapa da <i style="background:none">Linha Respiro</i></h1></div><div style="position:absolute;left:526px;top:290px;width:28px;height:{5*dy+140}px;border-radius:14px;background:{PT}"></div>{d}<div class="tx" style="top:1158px;text-align:center;font:600 34px/1.35 MS;color:{MA}">Baldeação livre. Ninguém fiscaliza<br>quem fica mais tempo na estação.</div>{seal(MA)}{foot(MA,"2/5")}</div>'
piece("sp_dom_c02",1350,0,[dict(html=linha)],y27=True)
card("sp_dom_c03","3/5",A("buque",(SOL,CR,FRA,CR),"Um dia comum <i>dá um livro.</i>","Virginia Woolf fez um romance inteiro com um só dia em Londres. Começa com uma ida à floricultura."+FT("Mrs. Dalloway, 1925"),n=1,fs=80),True)
card("sp_dom_c04","4/5",A("bolha",(TQ,"",SOL,MA),"O agora dura <i>uma bolha.</i>","O psiquiatra Daniel Stern estudou o momento presente: são poucos segundos, e é neles que a vida acontece."+FT("The present moment, 2004"),n=2,fs=80),True)
fech("sp_dom_c05","5/5","Em qual estação <i>você desce?</i>","casa-5.jpg","Mande para a sua companhia de viagem.",(FRA,CO,TQ,SOL,FRA),KK,["Psicoterapia para todas as idades","Orientação a pais","Avaliação neuropsicológica","Orientação profissional"],True)
for a,cor,ray,q in(("seg",FRA,"#C43A63",{}),("qui",TQ,"#35B3B1",{}),("sex",PT,TQ,{}),("dom",CO,"#F0693F",{})):story(f"sp_{a}_story",cor,ray,f"sp_{a}_c01","Post novo no feed","Ver o post",y27=True)
for a,cor,ray in(("segr",TQ,"#35B3B1"),("qua",FRA,"#C43A63")):story(f"sp_{a}_story",cor,ray,f"sp_{a}_capa","Reels novo","Assistir",reel=True,y27=True)
MUS={};SEED=dict(an_ter_c02=12,an_ter_c03=23,an_ter_c04=34,an_ter_c05=45,an_ter_c06=56,an_ter_c07=70)
os.makedirs(f"{S}/jan3",exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(args=["--allow-file-access-from-files"])
    for d in Q:
        if only and d["id"] not in only:continue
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
        if d["y27"]:h=h.replace("© 2026","© 2027")
        f=f"{S}/build/html/jan3_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.tx{{z-index:4}}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS.replace(chr(60)+"filter id="+chr(34)+"rough"+chr(34),chr(60)+"filter x="+chr(34)+"-20%"+chr(34)+" width="+chr(34)+"140%"+chr(34)+" id="+chr(34)+"rough"+chr(34))}{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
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
