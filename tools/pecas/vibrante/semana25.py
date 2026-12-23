# Semana 25 a 31/1/2027 · "Volta às aulas: escola nova e adolescência" · direção de arte orgânica
import sys,os,subprocess,math
only=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
import semana as W, organico as O, exp as EX
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v5.js").read()
FRA="#A3234E";W.Q.clear();Q=[]
K="A Kika responde na hora, pelo site. Para agendar: WhatsApp (11) 94977-2000, de segunda a sexta, das 10h às 16h."
OUT=f"{S}/w25";W.OUT=OUT
def capa(id,bg,ph,shape,title,k="",cta="Arraste →",duo=None,H=1350,seed=1,pg="",fs=None,ct=CR,pos="xMidYMid slice"):
    st=H>1500;spots={TQ:[TQ,"#35B3B1",SOL,PT],SOL:["#FFD86E","#F4872B",RO,"#FFE7A8"],CO:["#F28A3C",FRA,"#FF7A59",SOL],PT:[TQ,"#12757A",SOL,"#0A4A4E"],RO:["#F06A8E",SOL,"#FDD0C6",CO],BE:[CO,"#F06A8E",SOL,"#C43A63"]}[bg]
    m=EX.mesh(bg,[(15,12,spots[0],55),(85,25,spots[1],50),(70,82,spots[2],45),(10,85,spots[3],50)])
    if st:x,y,w,h=150,380,780,760
    else:x,y,w,h=170,120,740,560
    cx,cy=x+w/2,y+h/2
    if shape=="blob":clip=f'<path d="{EX.blobclip(cx,cy,min(w,h)/2,seed)}"/>';back=f'<path d="{EX.blobclip(cx+26,cy+22,min(w,h)/2,seed)}" fill="{SOL if bg!=SOL else CO}"/>'
    elif shape=="arco":clip=f'<path d="M{x} {y+h}V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w} {y+w/2}V{y+h}Z"/>';back=f'<path d="M{x-24} {y+h+24}V{y+w/2}A{w/2+24} {w/2+24} 0 0 1 {x+w+24} {y+w/2}V{y+h+24}Z" fill="{SOL if bg!=SOL else FRA}"/>'
    else:clip=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w,h)/2}"/>';back=f'<rect x="{x+22}" y="{y+22}" width="{w}" height="{h}" rx="{min(w,h)/2}" fill="{RO if bg!=RO else SOL}"/>'
    flt=f'filter="url(#{duo})"' if duo else ""
    svgp=f'<svg class="a" width="1080" height="{H}"><defs><clipPath id="cp{id}">{clip}</clipPath></defs>{back}<g clip-path="url(#cp{id})"><image href="{P}{ph}.jpg" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{pos}" {flt}/></g>{EX.loop(cx,cy,w/2+40,h/2+40,CR if bg!=SOL else FRA,8,.2) if shape=="blob" else ""}{EX.memphis(seed,[SOL,CR,TQ,RO,CO],14,y-60,y+h+60,(x-20,y-80,x+w+20,y+h+80))}</svg>'
    ty=y+h+(70 if st else 50);kk=f'<div class="tagx" style="background:{SOL if bg!=SOL else PT};color:{MA if bg!=SOL else CR};font-size:{30 if not st else 36}px;animation-delay:.3s;--r:-2deg;margin-bottom:18px">{k}</div><br>' if k else ""
    cc=f'<div style="margin-top:20px"><span class="tag" style="background:{MA if bg!=MA else SOL};color:{CR};font-size:{28 if not st else 34}px">{cta}</span></div>' if cta else ""
    tx=f'<div class="tx" style="top:{ty}px;text-align:center">{kk}<h1 style="color:{ct};font-size:{fs or (100 if st else 88)}px">{title}</h1>{cc}</div>'
    gr=f'<svg class="grain" width="1080" height="{H}"><rect width="1080" height="{H}" filter="url(#noise)"/></svg>'
    return lambda i:f'<div id="s{i}" class="scn" style="background:{bg}">{m}{svgp}{tx}{gr}{seal(CR if bg!=SOL else MA,276 if st else 38)}{foot(CR if bg!=SOL else MA,pg,262 if st else 32)}</div>'
def piece(id,H,dur,sc,tm=None,mus=None,y27=False):Q.append(dict(id=id,H=H,dur=dur,sc=sc,tm=tm or [0],mus=mus,y27=y27))
def A(art,cor,t,s="",**k):return dict(tp="arte",art=art,cor=cor,t=t,s=s,**k)
def F(f,cor,t,s="",**k):return dict(tp="foto",f=f,cor=cor,t=t,s=s,**k)
def card(id,pg,d,y27=False):piece(id,1350,6 if d["tp"]=="arte" else 0,[dict(d,pg=pg)],y27=y27)
def fecho(id,pg,t,casa,share,cs,kika,y27=False):W.fecho(id,pg,t,casa,share,cs,kika);d=W.Q.pop();Q.append(dict(id=id,H=1350,dur=0,sc=d["sc"],tm=[0],y27=y27))
def story(id,cor,ray,img,k,cta,ct=CR,pill=(SOL,MA),reel=False,y27=False):W.story(id,cor,ray,img,k,cta,ct,pill,reel);d=W.Q.pop();Q.append(dict(id=id,H=1920,dur=6,sc=d["sc"],tm=[0],y27=y27))
hl=lambda w,c=CO:EX.under(w,c,.6)
# ---------- SEGUNDA 25/1, 12h30 · especial São Paulo ----------
piece("va_sp_c01",1350,0,[dict(html=capa("spc",SOL,"20792616","capsula",f"Parabéns, {hl('São Paulo!',FRA)}","25 de janeiro",seed=61,pg="1/5",ct=MA,fs=96))],y27=True)
card("va_sp_c02","2/5",A("cidade",(TQ,CR,SOL,MA),"473 anos <i>de histórias.</i>","Fundada em 25 de janeiro de 1554, a cidade cresceu com gente do Brasil e do mundo inteiro.",raio="#35B3B1"),True)
card("va_sp_c03","3/5",A("houses",(CO,CR,PT,CR),"Da Mooca <i>para a cidade.</i>","A KN Casa de Integração® cuida de pessoas aqui, na Zona Leste, e online.",raio="#F0693F"),True)
card("va_sp_c04","4/5",A("pipa",(PT,CR,SOL,MA),"Uma cidade para <i>viver com calma.</i>","Com tempo para o parque, a praça, a feira e as pessoas que a gente ama.",raio=TQ),True)
fecho("va_sp_c05","5/5","Feliz aniversário, <i>São Paulo</i>","casa-1.jpg","Mande para quem ama São Paulo com você.",(SOL,TQ,CO,FRA,SOL),K,True)
# ---------- SEGUNDA 25/1, 19h30 · Reels ----------
SEGR=capa("segr",CO,"3877563","capsula",f"Mochila pronta. {hl('E o coração?',SOL)}","Reels",cta="",H=1920,seed=63,fs=96)
piece("va_segr_capa",1920,0,[dict(html=SEGR)],y27=True)
piece("va_segr",1920,24,[dict(html=SEGR),A("mochila",(TQ,CR,SOL,MA),"A volta às aulas mexe <i>com a casa toda.</i>",raio="#35B3B1",fs=90),
 F("8260484",(SOL,SOL,PT,CR),"Frio na barriga <i>é normal.</i>",fio=CO,pos="50% 50%"),
 A("hug",(PT,"#12757A",SOL,MA),"Despedida curta, <i>promessa cumprida.</i>","Eu volto para te buscar.",fs=90,nc=SOL),
 F("8457441",(CO,CO,SOL,MA),"Como foi o seu <i>primeiro dia de aula?</i>","Conte nos comentários.",fio=SOL,pos="50% 30%"),
 W.fim(BE,CO,"casa-6.jpg","Um lugar para <i>crescer com cuidado</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="seg",y27=True)
# ---------- TERÇA 26/1, 12h30 ----------
piece("va_ter_c01",1350,0,[dict(html=capa("terc",TQ,"8260484","blob",f"Escola nova: {hl('como preparar',CO)}","Para salvar",seed=65,pg="1/7"))],y27=True)
card("va_ter_c02","2/7",A("houses",(SOL,CR,CO,CR),"Visite a escola <i>antes.</i>","Conhecer o caminho, a sala e a professora diminui o medo do desconhecido.",n=1,raio="#FFCF62",sc=MA),True)
card("va_ter_c03","3/7",A("calendario",(CO,CR,PT,CR),"Fale da rotina <i>com antecedência.</i>","Quem leva, quem busca, que horas é o lanche.",n=2,raio="#F0693F",fs=88),True)
card("va_ter_c04","4/7",A("lua",(PT,"",FRA,CR),"Volte ao horário de sono <i>uma semana antes.</i>","Dormir cedo nas férias de novo ajuda o corpo a acordar para a escola.",n=3,fs=84),True)
card("va_ter_c05","5/7",A("hug",(BE,CR,SOL,MA),"Despedida <i>curta e carinhosa.</i>","Sair escondido aumenta a angústia. Diga tchau e quando volta.",n=4,raio="#C43A63",nc=TQ),True)
card("va_ter_c06","6/7",F("8466011",(TQ,TQ,SOL,MA),"Escute o que ela conta <i>(e o que não conta).</i>","Às vezes o medo aparece na hora do banho ou antes de dormir.",n=5,fio=SOL,pos="50% 40%"),True)
fecho("va_ter_c07","7/7","Um começo <i>com segurança</i>","casa-3.jpg","Mande para quem tem criança começando em escola nova.",(TQ,CO,SOL,FRA,TQ),K,True)
# ---------- QUARTA 27/1, 19h30 · Reels ----------
QUA=capa("qua",PT,"8457430","arco",f"E se ninguém {hl('falar comigo?',CO)}","Reels",cta="",H=1920,seed=67,fs=96)
piece("va_qua_capa",1920,0,[dict(html=QUA)],y27=True)
piece("va_qua",1920,24,[dict(html=QUA),F("34340803",(SOL,SOL,PT,CR),"Na adolescência, <i>o grupo é tudo.</i>",fio=CO,pos="50% 40%"),
 A("espelho",(CO,"",PT,CR),"O medo de não ser aceito <i>pesa.</i>",fs=92),
 A("caderno",(TQ,CR,SOL,MA),"Escute sem <i>diminuir o medo.</i>","“Isso é bobagem” fecha a conversa.",raio="#35B3B1",fs=90),
 A("hug",(BE,CR,SOL,MA),"Quando o medo isola, <i>vale ajuda.</i>","Psicoterapia para adolescentes na KN.",raio="#C43A63",nc=TQ,fs=90),
 W.fim(TQ,"#35B3B1","casa-3.jpg","Um lugar para <i>ser quem se é</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="qua",y27=True)
# ---------- QUINTA 28/1, 19h30 ----------
piece("va_qui_c01",1350,0,[dict(html=capa("quic",RO,"8457441","blob",f"Bullying: {hl('sinais e o que fazer',SOL)}","Para guardar",seed=69,pg="1/7",ct=MA,fs=86))],y27=True)
card("va_qui_c02","2/7",A("lua",(PT,"",FRA,CR),"Não quer <i>ir à escola.</i>","Dor de barriga ou de cabeça justo nas manhãs de aula.",n=1),True)
card("va_qui_c03","3/7",A("espelho",(CO,"",PT,CR),"Material e roupas <i>estragados.</i>","Ou perdidos com frequência, sem explicação.",n=2),True)
card("va_qui_c04","4/7",A("houses",(SOL,CR,FRA,CR),"Isolamento.","Deixa de falar dos colegas e do recreio.",n=3,raio="#FFCF62",sc=MA),True)
card("va_qui_c05","5/7",A("caderno",(TQ,CR,CO,CR),"Acolha <i>e registre.</i>","Acredite no que ela conta, anote o que acontece e procure a escola.",n=4,raio="#35B3B1"),True)
card("va_qui_c06","6/7",A("hug",(BE,CR,SOL,MA),"Cuidado para quem sofre <i>e para quem pratica.</i>","Na KN: psicoterapia de crianças e adolescentes e orientação a pais.",k="Na KN",raio="#C43A63",nc=TQ,fs=82),True)
fecho("va_qui_c07","7/7","Ninguém precisa <i>passar por isso sozinho</i>","casa-5.jpg","Mande para quem cuida de crianças e adolescentes.",(RO,TQ,SOL,CO,FRA),K,True)
# ---------- SEXTA 29/1, 12h30 ----------
piece("va_sex_c01",1350,0,[dict(html=capa("sexc",SOL,"4172977","capsula",f"A mochila {hl('arrumada na véspera',CO)}","Para salvar",seed=71,pg="1/6",ct=MA,fs=86))],y27=True)
card("va_sex_c02","2/6",A("mochila",(TQ,CR,SOL,MA),"Mochila pronta <i>na noite anterior.</i>","Sem correria de manhã, ninguém esquece o caderno.",n=1,raio="#35B3B1",fs=88),True)
card("va_sex_c03","3/6",A("cups",(CO,CR,PT,CR),"Lanche <i>combinado.</i>","Escolher junto o que vai na lancheira.",n=2,raio="#F0693F"),True)
card("va_sex_c04","4/6",A("caderno",(PT,CR,SOL,MA),"Uma conversa <i>curta.</i>","O que vai ter amanhã? Do que você tem vontade? Do que tem medo?",n=3,raio=TQ),True)
card("va_sex_c05","5/6",A("lua",(BE,"",SOL,MA),"Dormir <i>no horário.</i>","Criança descansada enfrenta o dia novo com mais calma.",n=4),True)
fecho("va_sex_c06","6/6","Rotina também <i>é carinho</i>","casa-8.jpg","Mande para quem está organizando a volta às aulas.",(SOL,TQ,CO,FRA,SOL),K,True)
# ---------- SÁBADO 30/1 ----------
piece("va_sab_story1",1920,6,[A("mochila",(BE,"#C43A63",SOL,MA),"Como foi o seu <i>primeiro dia de aula?</i>","Responda por mensagem. Eu leio todas, com carinho.",k="Pergunta da semana",fs=84)],y27=True)
piece("va_sab_story2",1920,6,[W.fim(TQ,"#35B3B1","casa-3.jpg","Crianças e adolescentes <i>na KN</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=84)],y27=True)
# ---------- DOMINGO 31/1, 19h30 ----------
def bal(x,y,w,h,f,ct,t,rot):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{f};color:{ct};border-radius:44px;transform:rotate({rot}deg);display:flex;align-items:center;justify-content:center;text-align:center;font:italic 600 44px/1.12 FR;padding:0 34px;box-shadow:8px 10px 0 rgba(78,45,12,.18)">{t}</div>'
def domcapa(i):
    m=EX.mesh(CO,[(15,15,"#F28A3C",50),(85,15,FRA,45),(50,60,"#FF7A59",40),(80,90,SOL,45)])
    b=svg(EX.memphis(73,[SOL,CR,TQ,RO],18,100,860,(60,140,1020,820)))+bal(70,150,700,170,PT,CR,"“Frio na barriga é normal.”",-3)+bal(320,380,690,170,SOL,MA,"“Eu volto para te buscar.”",2.5)+bal(90,610,720,170,FRA,CR,"“Ninguém precisa passar por isso sozinho.”",-2)
    b+=svg(p("M0 880C240 820 420 930 640 880S960 840 1080 880V1350H0Z",PT)+heart(900,720,9,CR,12,"pul"))+f'<div class="tx" style="top:950px;text-align:left"><h1 style="color:{CR};font-size:108px">Para guardar <i>desta semana</i></h1><div class="s" style="color:{CR};margin-top:18px">Três frases para levar com você. Arraste →</div></div>'
    return f'<div id="s{i}" class="scn" style="background:{CO}">{m}{b}<svg class="grain" width="1080" height="1350"><rect width="1080" height="1350" filter="url(#noise)"/></svg>{seal(CR)}{foot(CR,"1/5")}</div>'
piece("va_dom_c01",1350,0,[dict(html=domcapa)],y27=True)
card("va_dom_c02","2/5",A("mochila",(PT,CR,SOL,MA),"“Frio na barriga <i>é normal.</i>”",raio=TQ,fs=88),True)
card("va_dom_c03","3/5",A("hug",(SOL,CR,PT,CR),"“Eu volto para <i>te buscar.</i>”","A frase preferida da Kitty",raio="#FFCF62",fs=88,sc=MA,nc=TQ),True)
card("va_dom_c04","4/5",A("houses",(BE,CR,SOL,MA),"“Ninguém precisa passar <i>por isso sozinho.</i>”",raio="#C43A63",fs=80),True)
fecho("va_dom_c05","5/5","Um ano de escola <i>com cuidado</i>","casa-6.jpg","Mande para quem está voltando às aulas com você.",(CO,TQ,SOL,FRA,CO),K,True)
story("va_sp_story",SOL,"#FFCF62","va_sp_c01","Parabéns, São Paulo!","Ver o post",MA,(PT,CR),y27=True)
story("va_segr_story",CO,"#F0693F","va_segr_capa","Reels novo","Assistir",reel=True,y27=True)
story("va_qua_story",PT,TQ,"va_qua_capa","Reels novo","Assistir",reel=True,y27=True)
story("va_qui_story",RO,"#F06A8E","va_qui_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
story("va_sex_story",SOL,"#FFCF62","va_sex_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
story("va_dom_story",CO,"#F0693F","va_dom_c01","Post novo no feed","Ver o post",y27=True)
MUS={"seg":f"{S}/mus/w25_seg.wav","qua":f"{S}/mus/w25_qua.wav"}
def best(f,d):
    import numpy as np
    raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","8000","-f","s16le","-"],capture_output=True).stdout
    a=np.frombuffer(raw,"<i2").astype(float);r=np.array([np.sqrt((a[i*8000:(i+1)*8000]**2).mean()) for i in range(len(a)//8000)])
    w=int(d);s=[r[i:i+w].mean() for i in range(0,len(r)-w-2)];return max(range(len(s)),key=lambda i:s[i]*(1 if i>3 else .9))
os.makedirs(OUT,exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(args=["--allow-file-access-from-files"])
    for d in Q:
        if only and d["id"] not in only:continue
        H=d["H"];h=""
        for i,s in enumerate(d["sc"]):
            if "html" in s:x=s["html"](i) if callable(s["html"]) else s["html"];h+=x if 'class="mesh"' in x else O.org(x,seed=hash(d["id"])%97+i)
            else:h+=O.org(W.cena(dict(s,a=s["art"]) if s.get("art") else s,H,i),seed=hash(d["id"])%97+i)
        if d["y27"]:h=h.replace("© 2026","© 2027")
        f=f"{S}/build/html/w25_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS}{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
        pg=br.new_page(viewport=dict(width=1080,height=H));er=[];pg.on("pageerror",lambda e:er.append(str(e)));pg.goto("file://"+f);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(1200)
        for j,a in enumerate(d["tm"]):
            pg.evaluate("t=>go(t)",a+2.9);pg.screenshot(path=f"{OUT}/{d['id']}{'_f%d'%j if len(d['tm'])>1 else ''}.jpg",type="jpeg",quality=93)
        if d["dur"] and not os.environ.get("FRAME"):
            au=[]
            if d.get("mus"):
                m=MUS[d["mus"]];st=best(m,d["dur"])
                au=["-ss",str(st),"-t",str(d["dur"]),"-i",m,"-map","0:v","-map","1:a","-af",f"afade=t=in:d=0.3,afade=t=out:st={d['dur']-2.2}:d=2.2,loudnorm=I=-23:TP=-2:LRA=9","-c:a","aac","-b:a","192k","-ar","44100","-shortest"]
            pr=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-",*au,"-c:v","libx264","-preset","fast","-crf","20","-vf","scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-map_metadata","-1","-movflags","+faststart",f"{OUT}/{d['id']}.mp4"],stdin=subprocess.PIPE)
            for i in range(int(d["dur"]*30)):pg.evaluate("t=>go(t)",i/30);pr.stdin.write(pg.screenshot(type="jpeg",quality=92))
            pr.stdin.close();assert pr.wait()==0
        pg.close();print("ok",d["id"],er[:1],flush=True)
