# Semana 25 a 31/1/2027 · Aniversário de São Paulo e volta às aulas · direção de arte orgânica
import sys,os,subprocess,math
only=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
from fundos import troca
import vivo,semana as W, organico as O, exp as EX
W.its=W.its.replace("adolescentes e adultos","adolescentes, adultos e idosos")
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v3.js").read();OUT=f"{S}/jan4";W.OUT=OUT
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
D0=os.path.dirname(os.path.abspath(__file__));JS=JS+open(D0+"/arte_ter29.js").read()+open(D0+"/arte_sem28b.js").read()+open(D0+"/arte_jan1.js").read()+open(D0+"/arte_jan2.js").read()+open(D0+"/arte_jan3.js").read()+open(D0+"/arte_jan4.js").read()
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
    c=capa(id.replace("_",""),bg,foto[0],foto[1],t,"Reels",cta="",H=1920,seed=seed,fs=92) if foto else capart(id.replace("_",""),bg,art,t,"Reels",cta="",H=1920,seed=seed,fs=92,ct=MA if bg in(SOL,RO) else CR);piece(id+"_capa",1920,0,[dict(html=c)],y27=True);piece(id,1920,24,[dict(html=c)]+cenas+[fim],tm=tm,y27=True)
def ft(id,bg,ph,shape,t,k,pg,**q):piece(id,1350,0,[dict(html=capa(id.replace("_",""),bg,ph,shape,t,k,pg=pg,**q))],y27=True)
SV1=["Psicoterapia para todas as idades","Orientação a pais","Avaliação neuropsicológica","Psicopedagogia"]
# SEGUNDA 25/1, 12h30 · aniversário de São Paulo
AP=["Psicoterapia para todas as idades","Orientação a pais","Avaliação neuropsicológica","Psicopedagogia"]
ft("va_sp_c01",PT,"va_sky1","arco",f"473 anos. {hl('Ainda em obras.',CO)}","Parabéns, São Paulo","1/5",seed=91,fs=86,pos="xMidYMax slice")
card("va_sp_c02","2/5",A("colegio",(SOL,CR,PT,CR),"A cidade nasceu <i>em uma escola.</i>","Em 25 de janeiro de 1554, uma missa inaugurou o colégio dos jesuítas. São Paulo começou com lição de casa.",n=1,fs=80),True)
card("va_sp_c03","3/5",A("caixafosforo",(TQ,CR,FRA,CR),sc=MA,t="Aprendeu <i>com quem fala.</i>",s="Adoniran Barbosa ouviu a conversa da rua, com sotaque e tudo, e devolveu em samba. A cidade se reconheceu."+FT("Sambas paulistanos, décadas de 1950 e 1960"),n=2,fs=86),True)
card("va_sp_c04","4/5",A("obra",(CO,"",PT,CR),sc=MA,t="Gente também <i>vive em obras.</i>",s="O psicanalista Erik Erikson contou oito idades do desenvolvimento. A última é a velhice: ninguém recebe a chave pronta."+FT("Infância e sociedade, 1950"),n=3,fs=80),True)
fech("va_sp_c05","5/5","E a sua obra, <i>em que andar está?</i>","casa-3.jpg","Mande para quem constrói esta cidade.",(FRA,SOL,TQ,CO,SOL),KK,AP,True)
# SEGUNDA 25/1, 19h30 · Reels
reels("va_segr",SOL,"portao",f"Quem chora mais {hl('no portão?',CO)}",[
 A("astronauta",(PT,"",FRA,CR),"Explora longe <i>quem tem base.</i>","A psicóloga Mary Ainsworth observou: a criança se aventura mais quando sabe para onde voltar."+FT("Patterns of attachment, 1978"),fs=92),
 A("letras",(RO,CR,PT,CR),"A palavra começa <i>em casa.</i>","Bartolomeu Campos de Queirós contou em livro a sua ida para a escola: um menino levando a família inteira na memória."+FT("Ler, escrever e fazer conta de cabeça, 1996"),fs=92),
 A("tchau",(TQ,CR,SOL,MA),"Tchau <i>com assinatura:</i>",lst=["curto, sem novela","com hora de voltar","e com alguém que volta"])],
 W.fim(FRA,"#C43A63","casa-6.jpg","A volta às aulas <i>é da família toda</i>","KN Casa de Integração® · Mooca/SP","Para agendar, link na bio",fs=84),[0,4.2,9.2,14.8,20],93)
# TERÇA 26/1, 12h30
ft("va_ter_c01",TQ,"va_leao","blob",f"Escola nova {hl('pede ensaio',CO)}","Volta às aulas","1/7",seed=95,fs=90,ct=MA)
card("va_ter_c02","2/7",A("bussola",(SOL,CR,FRA,CR),"Ensaie <i>o caminho.</i>","Vão juntos antes do primeiro dia. A padaria, o portão e o cachorro da esquina viram conhecidos.",n=1,fs=86),True)
card("va_ter_c03","3/7",A("rodinhas",(TQ,CR,PT,CR),"Tire as rodinhas <i>aos poucos.</i>","O psicólogo Jerome Bruner chamou de andaime a ajuda que sustenta e sai de cena quando a criança já dá conta."+FT("Wood, Bruner e Ross, 1976"),n=2,fs=80),True)
card("va_ter_c04","4/7",F("va_gato",(PT,PT,SOL,MA),"Acerte o relógio <i>antes.</i>","Deite todos um pouco mais cedo a cada noite. Quem fica acordado negociando geralmente é o adulto.",n=3,fio=CO,pos="0% 100%",fs=86),True)
card("va_ter_c05","5/7",A("boletim",(CO,"",FRA,CR),sc=MA,t="Nota ruim <i>não é destino.</i>",s="Daniel Pennac foi péssimo aluno. Virou professor, romancista e defensor dos últimos da turma."+FT("Diário de escola, 2007"),n=4,fs=86),True)
card("va_ter_c06","6/7",A("falas",(RO,"",TQ,CR),"Troque <i>a pergunta.</i>","“Como foi?” rende “legal”. “Quem fez você rir hoje?” rende uma história.",n=5,fs=90),True)
fech("va_ter_c07","7/7","Qual dica <i>entra na mochila?</i>","casa-4.jpg","Mande para quem já etiquetou até o apontador.",(SOL,TQ,FRA,CO,PT),KK,["Orientação a pais","Psicopedagogia","Avaliação neuropsicológica","Psicoterapia para todas as idades"],True)
# QUARTA 27/1, 19h30 · Reels
reels("va_qua",BE,"cardume",f"E se ninguém {hl('falar comigo?',SOL)}",[
 A("plateia",(PT,"",FRA,CR),"A plateia <i>é imaginária.</i>","O psicólogo David Elkind explicou: o adolescente se sente em um palco. E cada um está ocupado com o seu."+FT("Egocentrism in adolescence, 1967"),fs=96),
 A("bone",(SOL,"",TQ,CR),"Holden <i>e o boné vermelho</i>","No romance de Salinger, o garoto expulso do colégio vaga por Nova York, cercado de gente e sozinho."+FT("O apanhador no campo de centeio, 1951"),fs=92),
 A("bancovago",(CO,"",PT,CR),sc=MA,t="Em casa, <i>vale:</i>",lst=["ouvir até o fim","perguntar depois","oferecer a carona"])],
 W.fim(TQ,"#35B3B1","casa-5.jpg","Tem conversa que <i>precisa de lugar</i>","KN Casa de Integração® · Mooca/SP","Para agendar, link na bio",fs=84),[0,4.2,9.4,15,20.2],97)
# QUINTA 28/1, 19h30
ft("va_qui_c01",SOL,"va_bal1","arco",f"Só é brincadeira {hl('quando todos riem',CO)}","Bullying","1/7",seed=99,fs=80,ct=MA)
card("va_qui_c02","2/7",A("risadas",(PT,"",FRA,CR),"Um lado ri. <i>Sempre o mesmo.</i>","O psicólogo Dan Olweus definiu o bullying por três marcas: há intenção, há repetição e as forças são desiguais."+FT("Bullying at school, 1993"),n=1,fs=80),True)
card("va_qui_c03","3/7",A("mochilapedra",(RO,CR,FRA,CR),"A mochila <i>ficou pesada.</i>","Barriga que dói nas manhãs de aula, vontade de faltar, silêncio na volta. O corpo conta antes da boca.",n=2,fs=86),True)
card("va_qui_c04","4/7",F("va_lapis",(TQ,TQ,PT,CR),"O material <i>volta quebrado.</i>","Uma vez pode ser descuido. Toda semana, é pergunta a fazer, com calma e sem interrogatório.",n=3,fio=SOL,pos="20% 50%",fs=86),True)
card("va_qui_c05","5/7",A("concha",(PT,"",SOL,MA),"Devolva <i>a concha.</i>","No romance de William Golding, quem segura a concha tem direito à palavra. Em casa, pode valer a mesma regra."+FT("O senhor das moscas, 1954"),fs=90),True)
card("va_qui_c06","6/7",A("agenda",(SOL,CR,FRA,CR),"Escreva <i>e procure a escola.</i>","Data, lugar, o que houve. A Lei 13.185, de 2015, dá à escola o dever de prevenir e combater o bullying.",fs=80),True)
fech("va_qui_c07","7/7","Quem segura <i>a concha aí?</i>","casa-1.jpg","Mande para outra família da turma.",(PT,CO,SOL,TQ,FRA),KK,["Psicoterapia para todas as idades","Orientação a pais","Avaliação psicodiagnóstica","Grupos e minicursos"],True)
# SEXTA 29/1, 12h30
cv("va_sex_c01",CO,"lancheira",f"A véspera {hl('salva a manhã',SOL)}","Sexta-feira","1/6",seed=101,fs=88,hc="")
card("va_sex_c02","2/6",A("meia",(TQ,CR,CO,CR),sc=MA,t="Capture a meia <i>à noite.</i>",s="Às sete da manhã, ela corre mais que vocês. Uniforme separado, paz garantida até o portão.",n=1,fs=84),True)
card("va_sex_c03","3/6",A("travesseiro",(PT,"",TQ,CR),"O travesseiro <i>também estuda.</i>","Em 1924, Jenkins e Dallenbach testaram: quem dorme depois de aprender esquece menos do que quem fica acordado."+FT("Obliviscence during sleep and waking, 1924"),n=2,fs=80),True)
card("va_sex_c04","4/6",A("embrulho",(RO,CR,FRA,CR),"O nó <i>também assina.</i>","No romance de Carlos Heitor Cony, o filho recebe um embrulho e reconhece o pai pelo jeito do nó. Lancheira também fala."+FT("Quase memória, 1995"),n=3,fs=88),True)
card("va_sex_c05","5/6",F("va_lanche",(PT,PT,SOL,MA),"Combine <i>o cardápio.</i>","Quem ajuda a escolher costuma gostar mais do que escolheu. E a uva volta menos para casa.",n=4,fio=CO,pos="50% 50%",fs=86),True)
fech("va_sex_c06","6/6","O que não falta <i>na sua lancheira?</i>","casa-7.jpg","Mande para quem procura meia às sete.",(TQ,SOL,CO,FRA,SOL),KK,["Orientação a pais","Psicopedagogia","Psicoterapia para todas as idades","Orientação profissional"],True)
# SÁBADO 30/1 · stories
piece("va_sab_story1",1920,6,[A("maca",(TQ,CR,SOL,MA),sc=MA,t="Qual professor <i>você nunca esqueceu?</i>",s="Conte o nome e o motivo. Quem sabe ele lê.",k="Pergunta da semana",fs=88)],y27=True)
piece("va_sab_story2",1920,6,[W.fim(CO,"#F0693F","casa-4.jpg","Fevereiro começa. <i>Que tal começar por você?</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=80)],y27=True)
# DOMINGO 31/1, 19h30
ft("va_dom_c01",RO,"va_coelho2","blob",f"Saiu o boletim {hl('de janeiro',CO)}","Reunião de adultos","1/5",seed=103,ct=MA,pos="22% 50%")
MAT=["Dormi na hora (uma vez)","Pedi ajuda","Disse não sem explicar","Li mais de duas páginas","Ri de mim","Liguei em vez de mandar áudio"]
def bol(i):
    cs=[CO,TQ,FRA,PT,RO,TQ]
    d="".join(f'<div style="position:absolute;left:110px;top:{372+k*122}px;width:860px;height:104px;border-radius:26px;background:#fff;display:flex;align-items:center"><span style="width:18px;height:60px;border-radius:9px;background:{cs[k]};margin:0 26px 0 28px"></span><span style="font:800 35px/1.1 MS;color:{MA};flex:1">{x}</span><span style="width:74px;height:74px;box-sizing:border-box;border-radius:50%;border:8px solid {cs[k]};margin-right:26px"></span></div>' for k,x in enumerate(MAT))
    return f'<div id="s{i}" class="scn" style="background:{SOL}">{EX.mesh(SOL,[(10,10,"#FFE7A8",45),(90,20,RO,40),(85,90,"#F4872B",50),(10,90,"#FFD86E",40)])}<div class="tx" style="top:134px;text-align:center"><h1 style="font-size:78px;color:{MA};white-space:nowrap">Boletim <i style="background:none">dos adultos</i></h1><div style="font:700 34px/1.35 MS;color:{MA};margin-top:6px">Notas possíveis: A, B ou “ainda”</div></div>{d}<div class="tx" style="top:1130px;text-align:center;font:600 34px/1.35 MS;color:{MA}">Recuperação livre, o ano inteiro.<br>Não precisa de assinatura do responsável.</div>{seal(MA)}{foot(MA,"2/5")}</div>'
piece("va_dom_c02",1350,0,[dict(html=bol)],y27=True)
card("va_dom_c03","3/5",A("ainda",(CO,"",PT,CR),sc=MA,t="“Ainda” <i>encosta a porta.</i>",s="A psicóloga Carol Dweck prefere “ainda não” a “não consigo”. Uma palavrinha, e a porta deixa de estar trancada."+FT("Mindset, 2006"),n=1,fs=86),True)
card("va_dom_c04","4/5",A("interroga",(TQ,CR,FRA,CR),sc=MA,t="Nota dez para <i>“não sei”.</i>",s="Ao receber o Nobel, a poeta Wisława Szymborska elogiou essas duas palavras: pequenas, e com asas."+FT("Discurso do Prêmio Nobel, 1996"),n=2,fs=86),True)
fech("va_dom_c05","5/5","Em que matéria <i>você passou?</i>","casa-8.jpg","Mande para um colega de turma.",(PT,RO,CO,SOL,TQ),KK,["Psicoterapia para todas as idades","Orientação profissional","Avaliação neuropsicológica","Orientação a pais"],True)
for a,cor,ray,q in(("sp",FRA,"#C43A63",{}),("qui",TQ,"#35B3B1",{}),("sex",PT,TQ,{}),("dom",CO,"#F0693F",{})):story(f"va_{a}_story",cor,ray,f"va_{a}_c01","Post novo no feed","Ver o post",y27=True)
for a,cor,ray in(("segr",TQ,"#35B3B1"),("qua",FRA,"#C43A63")):story(f"va_{a}_story",cor,ray,f"va_{a}_capa","Reels novo","Assistir",reel=True,y27=True)
FU={"va_sp_c01":("#0D5F64","xadrez","#12696E"),"va_sp_c02":("#FFD36E","bolinha","#FFC850"),"va_sp_c03":("#6FC7C5","quadradinho","#84D0CE"),"va_sp_c04":("#FBD3C2","tijolo","#F6BFA9"),"va_sp_c05":("#FFF6E2","degrade","#FFD98A"),
"va_segr_capa":("#FFEDBF","pauta","#A9D9D6"),"va_segr#0":("#FFEDBF","pauta","#A9D9D6"),"va_segr#1":("#0A4A4E","bolinha","#12595E"),"va_segr#2":("#F5CEDA","diagonal","#F1BFCE"),"va_segr#3":("#1B9A9C","bolona","#2FA6A7"),"va_segr#4":("#A3234E","raios",""),
"va_ter_c01":("#DDF1EF","vichy","#7CCBC9"),"va_ter_c02":("#BFE6EA","bolinha","#AFDDE3"),"va_ter_c03":("#12757A","diagonal","#1A8085"),"va_ter_c04":("#E4512F","liso",""),"va_ter_c05":("#FDE0DA","esv:triangulo","#EF8E7C"),"va_ter_c06":("#F5CEDA","quadriculado","#ECB3C6"),"va_ter_c07":("#E3F4F1","bolinha","#D0ECE7"),
"va_qua_capa":("#A3234E","bolinha","#B23A62"),"va_qua#0":("#A3234E","bolinha","#B23A62"),"va_qua#1":("#12757A","listra","#0F6B70"),"va_qua#2":("#FBC4BA","diagonal","#F9B9AE"),"va_qua#3":("#F58A66","xadrez","#F79A7A"),"va_qua#4":("#12757A","quadradinho","#1D8287"),
"va_qui_c01":("#FFBD2E","quadradinho","#FFCA55"),"va_qui_c02":("#0D5F64","bolona","#146A6F"),"va_qui_c03":("#FDE0DA","listra","#FBD0C7"),"va_qui_c04":("#1B9A9C","liso",""),"va_qui_c05":("#12757A","onda","#23868B"),"va_qui_c06":("#FFD36E","pauta","#FFC03A"),"va_qui_c07":("#FDE9E4","quadriculado","#F9D9D1"),
"va_sex_c01":("#1B9A9C","listra","#2AA4A6"),"va_sex_c02":("#D8F0ED","transparente","#5FC0BE"),"va_sex_c03":("#0D5F64","triangulo","#156A6F"),"va_sex_c04":("#FDE4E6","vichy","#F39DB3"),"va_sex_c05":("#A3234E","liso",""),"va_sex_c06":("#FFF6DD","vichy","#FFE7AC"),
"va_sab_story1":("#CDEBE8","quadriculado","#B3DEDA"),"va_sab_story2":("#E4512F","raios",""),
"va_dom_c01":("#FDE0DA","bolona","#FAC9C0"),"va_dom_c02":("#FFEDBF","quadriculado","#FFDD92"),"va_dom_c03":("#F58A66","diagonal","#F79775"),"va_dom_c04":("#8FD6D4","esfumacado","#3FAEAE"),"va_dom_c05":("#EAF6EE","listra","#DDF0E3"),
"va_sp_story":("#A3234E","raios",""),"va_qui_story":("#1B9A9C","vichy","#12757A"),"va_sex_story":("#0D5F64","bolona","#166C71"),"va_dom_story":("#E4512F","triangulo","#EB6847"),"va_segr_story":("#12757A","raios",""),"va_qua_story":("#A3234E","xadrez","#AF3059")}
MUS={};SEED=dict(va_ter_c02=14,va_sex_c02=31,va_dom_c04=52,va_qui_c05=8,va_sex_c04=66,an_ter_c02=12,an_ter_c03=23,an_ter_c04=34,an_ter_c05=45,an_ter_c06=56,an_ter_c07=70)
os.makedirs(f"{S}/jan4",exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(args=["--allow-file-access-from-files"])
    for d in Q:
        if only and d["id"] not in only:continue
        H=d["H"];h=""
        for i,s in enumerate(d["sc"]):
            if "html" in s:x=s["html"](i) if callable(s["html"]) else s["html"];x=x if 'class="mesh"' in x else O.org(x,seed=SEED.get(d["id"],sum(map(ord,d["id"]))*7%97)+i);h+=re.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",x,flags=re.S) if "casa-" in x else x
            else:
                x=O.org(W.cena(dict(s,a=s["art"]) if s.get("art") else s,H,i),seed=SEED.get(d["id"],sum(map(ord,d["id"]))*7%97)+i)
                if len(s.get("cor",()))>3 and s["cor"][3]==CR:x=x.replace(O.brush(CR),O.brush(SOL if s["cor"][2] in(PT,FRA,BE,TQ) else FRA))
                if s.get("tp")=="foto" or d["id"]=="ja_seg_c03":x=re.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",x,flags=re.S)
                h+=x
        if d["id"][-4:] in("_c05","_c06","_c07","_c04") and "scn" in h and "grid-template-columns" in h:import re as _r;h=_r.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",h,flags=_r.S)
        if d["id"].endswith("_story"):h=re.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",h,flags=re.S)
        h=troca(d["id"],h,FU)
        if d["y27"]:h=h.replace("© 2026","© 2027")
        f=f"{S}/build/html/jan4_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.tx{{z-index:4}}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS.replace(chr(60)+"filter id="+chr(34)+"rough"+chr(34),chr(60)+"filter x="+chr(34)+"-20%"+chr(34)+" width="+chr(34)+"140%"+chr(34)+" id="+chr(34)+"rough"+chr(34))}{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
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
