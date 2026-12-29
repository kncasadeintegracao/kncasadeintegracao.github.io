# Semana 4 a 10/1/2027 · cuidar de si · direção de arte orgânica
import sys,os,subprocess,math
only=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
from fundos import Auto
import vivo,semana as W, organico as O, exp as EX
W.its=W.its.replace("adolescentes e adultos","adolescentes, adultos e idosos")
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v3.js").read();OUT=f"{S}/jan1";W.OUT=OUT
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
D0=os.path.dirname(os.path.abspath(__file__));JS=JS+open(D0+"/arte_ter29.js").read()+open(D0+"/arte_sem28b.js").read()+open(D0+"/arte_jan1.js").read()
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
# SEGUNDA 4/1, 12h30
cv("ja_seg_c01",TQ,"casaacorda",f"A casa acordou. {hl('E você?',SOL)}","Estamos de volta","1/5",seed=31)
card("ja_seg_c02","2/5",A("anfora",(SOL,CR,PT,CR),"Cuidar de si é <i>assunto antigo.</i>","Na Grécia antiga, já era exercício diário, feito com os outros por perto. Foucault contou essa história."+FT("O cuidado de si, 1984"),n=1,fs=86),True)
card("ja_seg_c03","3/5",A("laranja",(FRA,CR,SOL,MA),"Você tem <i>duas almas.</i>","Uma olha de dentro para fora; a outra, de fora para dentro. Machado comparou a dupla a uma laranja."+FT("O espelho, 1882"),n=2,fs=86),True)
card("ja_seg_c04","4/5",A("cadeira",(PT,CR,CO,CR),"Reserve lugar <i>para a de dentro.</i>","A de fora já tem agenda cheia. A de dentro só pede uma poltrona e alguém que escute.",n=3,fs=86),True)
fech("ja_seg_c05","5/5","A porta <i>está aberta!</i>","casa-3.jpg","Mande para quem esqueceu de se colocar na agenda.",(TQ,CO,SOL,FRA,TQ),"A KN Casa de Integração® voltou. "+KK,["Psicoterapia para todas as idades","Avaliação psicológica e neuropsicológica","Orientação profissional","Psicopedagogia"],True)
# SEGUNDA 4/1, 19h30 · Reels
reels("ja_segr",PT,"cacto",f"Prometi cuidar de mim. {hl('E agora?',SOL)}",[
 A("camaleao",(SOL,CR,PT,CR),"Comece por <i>se aceitar.</i>","Carl Rogers notou um paradoxo curioso: só quando a gente se aceita como é, consegue mudar."+FT("Tornar-se pessoa, 1961"),fs=100),
 A("pipa",("#1B9A9C","",SOL,MA),"Mude a rota <i>quando ventar.</i>","Cecília Meireles ensinou que viver pede reinvenção. Pipa parada não conhece o céu."+FT("Vaga música, 1942"),fs=100,sc=CR),
 A("regador",(RO,CR,FRA,CR),"E regue o seu <i>primeiro.</i>",lst=["almoçar sentado","andar sem fone","marcar uma conversa"])],
 W.fim(TQ,"#35B3B1","casa-7.jpg","A KN <i>está de volta!</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio"),[0,4.4,9.6,14.8,20],33,foto=("cap_flor","arco"))
# TERÇA 5/1, 12h30
cv("ja_ter_c01",SOL,"porta",f"Primeira consulta: {hl('o que acontece lá?',CO)}","Sem prova oral","1/6",seed=35,ct=MA,fs=80)
card("ja_ter_c02","2/6",A("balao",(CO,CR,PT,CR),"Você fala <i>com a Kika.</i>","Ela responde a qualquer hora e recebe o seu pedido. Depois, nossa secretaria confirma pelo WhatsApp.",n=1,fs=86),True)
card("ja_ter_c03","3/6",A("novelo",(TQ,CR,FRA,CR),"Comece <i>por qualquer ponta.</i>","Rubem Alves sonhava com um curso de “escutatória”. Aqui, essa matéria é obrigatória. Para nós, claro."+FT("O amor que acende a lua, 1999"),n=2,fs=86),True)
card("ja_ter_c04","4/6",A("guardachuva",(PT,"",RO,MA),"O que pesa <i>encontra companhia.</i>","Bion mostrou que o sentimento difícil fica mais pensável quando alguém o acolhe junto com a gente."+FT("Aprender com a experiência, 1962"),n=3,fs=80),True)
card("ja_ter_c05","5/6",A("placa",("#8ED6D2" if False else TQ,"",SOL,MA),"O caminho é <i>combinado.</i>","Adultos e idosos: presencial, online ou nos dois formatos. Crianças e adolescentes: presencial, na Mooca/SP.",n=4,fs=86),True)
fech("ja_ter_c06","6/6","Vamos <i>conversar?</i><br><span style=\"font-size:.7em\">Agende sua consulta</span>","casa-6.jpg","Mande para quem está ensaiando esse primeiro passo.",(CO,TQ,SOL,FRA,CO),KK,["Psicoterapia para todas as idades","Avaliação psicodiagnóstica","Orientação a pais","Orientação profissional"],True)
# QUARTA 6/1, 19h30 · Reels
reels("ja_qua",CO,"lagarta",f"“Quem é você?”, {hl('perguntou a Lagarta',SOL)}",[
 A("espelhinho",(FRA,CR,RO,MA),"Alice <i>não soube responder.</i>","Acontece com todo mundo. Há fases em que a gente se olha e só encontra perguntas."+FT("Lewis Carroll, Alice no País das Maravilhas, 1865"),fs=100),
 A("quebracabeca",(SOL,CR,TQ,CR),"A avaliação junta <i>as peças.</i>",lst=["atenção e memória","emoções e vínculos","dificuldades e talentos"]),
 A("botaoflor",(TQ,CR,CO,CR),"E procura o que está <i>para florescer.</i>","Vygotsky pedia atenção também aos “brotos”: aquilo que a pessoa ainda vai conseguir, com apoio."+FT("A formação social da mente, 1978"),fs=92)],
 W.fim(FRA,"#C43A63","casa-8.jpg","Não é prova. <i>É conversa.</i>","KN Casa de Integração® · Mooca/SP","Para agendar, link na bio"),[0,4.4,9.4,14.6,20],37,foto=("cap_lagarta","blob"))
# QUINTA 7/1, 19h30
cv("ja_qui_c01",TQ,"boia",f"Quando é hora de {hl('pedir ajuda?',SOL)}","Para guardar","1/7",seed=39,hc="")
card("ja_qui_c02","2/7",A("luaacordada",(PT,"",SOL,MA),"O sono mudou <i>e não volta.</i>","Dormir demais ou quase nada, por semanas seguidas, é um recado do corpo.",n=1,fs=86),True)
card("ja_qui_c03","3/7",A("nuvemzinha",("#8ED6D2" if False else SOL,"",FRA,CR),"A tristeza <i>ocupa os dias.</i>","Ela ou a irritação deixam de ser visita e passam a morar em casa.",n=2,fs=86),True)
card("ja_qui_c04","4/7",A("vitrola",(CO,CR,TQ,CR),"O que dava prazer <i>perdeu a graça.</i>","O passeio, a música, os encontros. Tudo continua ali, mas parece longe.",n=3,fs=86),True)
card("ja_qui_c05","5/7",A("ponte",("#8ED6D2" if False else RO,"",PT,CR),"Quem está perto <i>já percebeu.</i>","“Nenhum homem é uma ilha”, escreveu John Donne. Às vezes, o outro enxerga antes da gente."+FT("Meditação XVII, 1624"),n=4,fs=86),True)
card("ja_qui_c06","6/7",A("xicaras",(BE,CR,SOL,MA),"Não espere <i>a crise.</i>","Para Fairbairn, amadurecer não é deixar de precisar dos outros. É aprender a contar com eles."+FT("Estudos psicanalíticos da personalidade, 1952"),n=5,fs=86),True)
fech("ja_qui_c07","7/7","Pedir ajuda <i>é um ato de coragem.</i>","casa-1.jpg","Em sofrimento intenso, ligue 188 (CVV), a qualquer hora, ou procure um pronto-socorro.",(TQ,FRA,SOL,CO,PT),KK,["Psicoterapia para todas as idades","Avaliação psicodiagnóstica","Atendimento a famílias","Orientação a pais"],True)
# SEXTA 8/1, 12h30
piece("ja_sex_c01",1350,0,[dict(html=capa("jasexc",SOL,"cap_bolso","arco",f"Cuidados que {hl('cabem no bolso',CO)}","Sexta-feira",seed=41,pg="1/6",ct=MA))],y27=True)
card("ja_sex_c02","2/6",A("janelaceu",(SOL,"",TQ,CR),"Veja uma nuvem <i>virar bicho.</i>","William James dizia que a nossa experiência é feita daquilo a que damos atenção. Dê um pouco ao céu."+FT("Princípios de psicologia, 1890"),n=1,fs=86),True)
card("ja_sex_c03","3/6",A("joaninha",(TQ,"",CO,CR),"Respeite as coisas <i>desimportantes.</i>","Manoel de Barros respeitava. Uma joaninha, uma folha, um besouro atrasado também fazem o dia."+FT("Memórias inventadas, 2003"),n=2,fs=80),True)
card("ja_sex_c04","4/6",A("avisoporta",(PT,"",SOL,MA),"Feche a porta <i>por dez minutos.</i>","O mundo bate, espera e sobrevive. Você volta mais inteiro.",n=3,fs=86),True)
card("ja_sex_c05","5/6",A("banco",("#8ED6D2" if False else SOL,"",FRA,CR),"Sente ao lado <i>de alguém.</i>","Conversa sem pauta, sem tela e sem hora para acabar. Pombo pode ouvir.",n=4,fs=86),True)
fech("ja_sex_c06","6/6","Qual vai <i>no seu bolso?</i>","casa-4.jpg","Mande para quem cuida de todo mundo e se esquece da joaninha.",(CO,SOL,TQ,FRA,CO),KK,["Psicoterapia para todas as idades","Grupos e minicursos","Psicopedagogia","NR-1 para empresas"],True)
# SÁBADO 9/1 · stories
piece("ja_sab_story1",1920,6,[A("gaveta",(TQ,CR,SOL,MA),"Qual pergunta você <i>guardou na gaveta?</i>","Toda gaveta emperrada tem uma história atrás. Conte por mensagem. Eu leio todas.",k="Pergunta da semana",fs=88)],y27=True)
piece("ja_sab_story2",1920,6,[W.fim(CO,"#F0693F","casa-5.jpg","A agenda de janeiro <i>está aberta</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=92)],y27=True)
# DOMINGO 10/1, 19h30
cv("ja_dom_c01",BE,"anzol",f"3 perguntas para {hl('pescar no domingo',SOL)}","Sem pressa de responder","1/5",seed=43,fs=80,hc="")
card("ja_dom_c02","2/5",A("roseira",(SOL,CR,FRA,CR),"Que pedra virou <i>canteiro?</i>","Cora Coralina removia pedras e plantava roseiras. O que você plantou nesta semana?"+FT("“Aninha e suas pedras”, em Vintém de cobre, 1983"),n=1,fs=86),True)
card("ja_dom_c03","3/5",A("cartaazul",(PT,CR,SOL,MA),"O que ainda <i>não tem resposta?</i>","Rilke aconselhava a viver as perguntas. Um dia, sem perceber, a gente chega à resposta."+FT("Cartas a um jovem poeta, 1929"),n=2,fs=86),True)
card("ja_dom_c04","4/5",F("36427365",(CO,CO,PT,CR),"Quem fez <i>você rir?</i>","Mande um bom-dia para essa pessoa amanhã. Segunda-feira também gosta de surpresa.",n=3,fs=86,fio=SOL,pos="50% 40%"),True)
fech("ja_dom_c05","5/5","Boa pescaria <i>e boa semana!</i>","casa-7.jpg","Mande para quem faz ótimas perguntas.",(SOL,TQ,CO,FRA,SOL),KK,["Psicoterapia para todas as idades","Avaliação neuropsicológica","Orientação profissional","Supervisão clínica"],True)
for a,cor,ray,q in(("seg",FRA,"#C43A63",{}),("qui",CO,"#F0693F",{}),("sex",PT,TQ,{}),("dom",PT,TQ,{})):story(f"ja_{a}_story",cor,ray,f"ja_{a}_c01","Post novo no feed","Ver o post",y27=True)
for a,cor,ray in(("segr",PT,TQ),("qua",TQ,"#35B3B1")):story(f"ja_{a}_story",cor,ray,f"ja_{a}_capa","Reels novo","Assistir",reel=True,y27=True)
OV={}
FUN=Auto(104,OV)
MUS={};SEED=dict(an_ter_c02=12,an_ter_c03=23,an_ter_c04=34,an_ter_c05=45,an_ter_c06=56,an_ter_c07=70)
os.makedirs(f"{S}/jan1",exist_ok=True)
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
        f=f"{S}/build/html/jan1_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.tx{{z-index:4}}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS.replace(chr(60)+"filter id="+chr(34)+"rough"+chr(34),chr(60)+"filter x="+chr(34)+"-20%"+chr(34)+" width="+chr(34)+"140%"+chr(34)+" id="+chr(34)+"rough"+chr(34))}{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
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
