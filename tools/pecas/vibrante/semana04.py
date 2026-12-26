# Semana 4 a 10/1/2027 · "Começar o ano cuidando de si" · direção de arte orgânica
import sys,os,subprocess,math
only=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
import semana as W, organico as O, exp as EX
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v4.js").read()
FRA="#A3234E";W.Q.clear();Q=[]
K="Agende sua consulta pelo link da bio, com a Kika. Ela responde na hora, a qualquer dia e horário."
OUT=f"{S}/w04";W.OUT=OUT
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
# ---------- SEGUNDA 4/1, 12h30 ----------
piece("ja_seg_c01",1350,0,[dict(html=capa("segc",TQ,"11012771","blob",f"Começar o ano {hl('cuidando de si',CO)}","Tema da semana",seed=3,pg="1/6",pos="xMidYMid slice"))],y27=True)
card("ja_seg_c02","2/6",A("porta",(SOL,CR,PT,CR),"A KN voltou. <i>A porta está aberta.</i>","Desde hoje, com psicoterapia, avaliação e orientação profissional, na Mooca/SP e online.",raio="#FFCF62",fs=88),True)
card("ja_seg_c03","3/6",F("32832431",(PT,PT,CO,CR),"Cuidar de si <i>não é luxo.</i>","É o que sustenta todo o resto: o trabalho, a família, os sonhos.",pos="40% 50%",fio=SOL),True)
card("ja_seg_c04","4/6",A("cha",(CO,CR,BE,CR),"Pedir ajuda <i>também é começo.</i>","Não é preciso esperar a crise para conversar com alguém.",raio="#F0693F"),True)
card("ja_seg_c05","5/6",A("caderno",(BE,CR,SOL,MA),"Nesta <i>semana</i>","Como é a primeira consulta, para que serve a avaliação e a Kitty contando como ela se cuida… QUASE!",k="Nesta semana",raio="#C43A63",fs=88),True)
fecho("ja_seg_c06","6/6","Um ano para <i>cuidar de você</i>","casa-1.jpg","Mande para quem também merece esse cuidado.",(TQ,SOL,CO,FRA,TQ),K,True)
# ---------- SEGUNDA 4/1, 19h30 · Reels ----------
SEGR=capa("segr",SOL,"5427045","capsula",f"Janeiro chegou e eu prometi {hl('cuidar de mim.',FRA)}","Reels",cta="",H=1920,seed=5,ct=MA,fs=92)
piece("ja_segr_capa",1920,0,[dict(html=SEGR)],y27=True)
piece("ja_segr",1920,24,[dict(html=SEGR),A("caderno",(TQ,CR,PT,CR),"Sem lista <i>impossível.</i>",raio="#35B3B1",fs=100),
 F("4426932",(CO,CO,CO,CR),"Cuidar de si é…",lst=["dormir melhor","dizer não sem culpa","conversar com alguém"],fio=SOL,pos="50% 40%"),
 A("cha",(PT,"#12757A",SOL,MA),"Às vezes, é marcar <i>a primeira conversa.</i>",fs=92),
 F("4781473",(SOL,SOL,FRA,CR),"Por onde <i>você vai começar?</i>","Conte nos comentários.",fio=CO),
 W.fim(BE,CO,"casa-6.jpg","Um lugar para <i>cuidar de você</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="seg",y27=True)
# ---------- TERÇA 5/1, 12h30 ----------
piece("ja_ter_c01",1350,0,[dict(html=capa("terc",CO,"6255881","capsula",f"A {hl('primeira consulta',SOL)} na KN","Passo a passo",seed=7,pg="1/7",fs=92))],y27=True)
card("ja_ter_c02","2/7",A("porta",(PT,CR,SOL,MA),"Você manda um “Oi” <i>para a Kika.</i>","Nossa assistente virtual responde na hora, a qualquer dia e horário, e mostra as opções.",n=1,raio=TQ),True)
card("ja_ter_c03","3/7",F("23496577",(SOL,SOL,PT,CR),"Você agenda <i>com a secretaria.</i>","Pela Kika, no link da bio: você deixa duas opções de dia e período, e a secretaria confirma.",n=2,fio=CO,pos="60% 40%"),True)
card("ja_ter_c04","4/7",A("cha",(TQ,CR,CO,CR),"Conversa de <i>acolhimento.</i>","Você conta o que trouxe você até aqui, no seu tempo. Não existe resposta certa.",n=3,raio="#35B3B1"),True)
card("ja_ter_c05","5/7",F("6255875",(PT,PT,SOL,MA),"Escuta <i>sem julgamento.</i>","O primeiro encontro serve para conhecer você, a sua história e o que você espera.",n=4,fio=SOL),True)
card("ja_ter_c06","6/7",A("passos",(BE,CR,SOL,MA),"O caminho é <i>combinado com você.</i>","Psicoterapia, avaliação ou orientação: presencial na Mooca/SP ou online.",n=5,raio="#C43A63"),True)
fecho("ja_ter_c07","7/7","O primeiro passo <i>pode ser hoje</i>","casa-3.jpg","Mande para quem está pensando em começar.",(CO,TQ,SOL,BE,CO),K,True)
# ---------- QUARTA 6/1, 19h30 · Reels ----------
QUA=capa("qua",PT,"7025515","arco",f"Avaliação psicológica: {hl('para que serve?',CO)}","Reels",cta="",H=1920,seed=9,fs=92)
piece("ja_qua_capa",1920,0,[dict(html=QUA)],y27=True)
piece("ja_qua",1920,24,[dict(html=QUA),A("prancheta",(SOL,CR,PT,CR),"Para entender como você <i>pensa, sente e aprende.</i>",raio="#FFCF62",fs=86,sc=MA),
 F("8466780",(CO,CO,PT,CR),"Ela olha para…",lst=["atenção e memória","emoções e vínculos","dificuldades e potencialidades"],fio=SOL,pos="50% 45%"),
 A("cha",(TQ,CR,BE,CR),"São várias sessões, <i>no seu ritmo.</i>","Com entrevistas, instrumentos e observação.",raio="#35B3B1",fs=92),
 A("caderno",(BE,"",SOL,MA),"E termina com uma <i>devolutiva cuidadosa.</i>","Um documento técnico e uma conversa para explicar tudo.",fs=86),
 W.fim(TQ,"#35B3B1","casa-3.jpg","Para compreender <i>com cuidado</i>","Avaliação psicológica e neuropsicológica · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="qua",y27=True)
# ---------- QUINTA 7/1, 19h30 ----------
piece("ja_qui_c01",1350,0,[dict(html=capa("quic",RO,"13461110","blob",f"Quando é hora de {hl('pedir ajuda?',SOL)}","Para guardar",seed=11,pg="1/7",ct=MA,fs=86))],y27=True)
card("ja_qui_c02","2/7",A("lua",(PT,"",FRA,CR),"O sono mudou <i>e não volta.</i>","Dormir demais ou quase nada, por semanas seguidas.",n=1),True)
card("ja_qui_c03","3/7",A("espelho",(CO,"",PT,CR),"A tristeza ou a irritação <i>não passam.</i>","E começam a ocupar quase todos os dias.",n=2),True)
card("ja_qui_c04","4/7",A("hammock",(SOL,CR,FRA,CR),"O que dava prazer <i>perdeu a graça.</i>","Os encontros, os passeios, aquilo que você gostava de fazer.",n=3,raio="#FFCF62"),True)
card("ja_qui_c05","5/7",A("houses",(TQ,CR,CO,CR),"Quem está perto <i>se preocupa.</i>","Às vezes, os outros percebem antes da gente.",n=4,raio="#35B3B1"),True)
card("ja_qui_c06","6/7",A("hug",(BE,CR,SOL,MA),"Não precisa <i>esperar a crise.</i>","Conversar cedo é cuidado. Em sofrimento intenso, ligue 188 (CVV) ou procure um pronto-socorro.",k="Importante",raio="#C43A63",nc=TQ,fs=88),True)
fecho("ja_qui_c07","7/7","Pedir ajuda é <i>um ato de coragem</i>","casa-5.jpg","Mande para quem pode precisar ler isto hoje.",(RO,TQ,SOL,CO,FRA),K,True)
# ---------- SEXTA 8/1, 12h30 ----------
piece("ja_sex_c01",1350,0,[dict(html=capa("sexc",TQ,"30967915","capsula",f"Pequenos cuidados {hl('para cada dia',CO)}","Para salvar",seed=13,pg="1/6",pos="xMidYMid slice"))],y27=True)
card("ja_sex_c02","2/6",A("semente",(SOL,CR,FRA,CR),"Cinco minutos <i>de pausa.</i>","Entre uma tarefa e outra, respire e olhe pela janela.",n=1,raio="#FFCF62"),True)
card("ja_sex_c03","3/6",F("1786713",(PT,PT,SOL,MA),"Um pouco de <i>sol e de verde.</i>","Uma volta no quarteirão, uma planta na janela.",n=2,fio=CO,pos="50% 50%"),True)
card("ja_sex_c04","4/6",A("cha",(CO,CR,PT,CR),"Uma conversa <i>sem tela.</i>","Com quem mora com você, com uma amiga, com a vizinha.",n=3,raio="#F0693F"),True)
card("ja_sex_c05","5/6",A("caderno",(BE,CR,SOL,MA),"Um “não” <i>sem culpa.</i>","Dizer não para o que pesa é dizer sim para você.",n=4,raio="#C43A63"),True)
fecho("ja_sex_c06","6/6","Cuidar de si <i>cabe no dia</i>","casa-8.jpg","Mande para quem vive cuidando de todo mundo.",(TQ,CO,SOL,FRA,TQ),K,True)
# ---------- SÁBADO 9/1 ----------
piece("ja_sab_story1",1920,6,[A("cha",(BE,"#C43A63",SOL,MA),"Como você vai <i>cuidar de si</i> nesta semana?","Responda por mensagem. Eu leio todas, com carinho.",k="Pergunta da semana",fs=84)],y27=True)
piece("ja_sab_story2",1920,6,[W.fim(TQ,"#35B3B1","casa-3.jpg","Agenda de janeiro <i>aberta</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=88)],y27=True)
# ---------- DOMINGO 10/1, 19h30 ----------
def bal(x,y,w,h,f,ct,t,rot):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{f};color:{ct};border-radius:44px;transform:rotate({rot}deg);display:flex;align-items:center;justify-content:center;text-align:center;font:italic 600 44px/1.12 FR;padding:0 34px;box-shadow:8px 10px 0 rgba(78,45,12,.18)">{t}</div>'
def domcapa(i):
    m=EX.mesh(TQ,[(15,15,"#35B3B1",50),(85,15,SOL,45),(50,60,"#7FD0CF",40),(80,90,PT,45)])
    b=svg(EX.memphis(19,[SOL,CR,CO,RO],18,100,860,(60,140,1020,820)))+bal(70,150,700,170,CO,CR,"“Cuidar de si não é luxo.”",-3)+bal(320,380,690,170,SOL,MA,"“Pedir ajuda também é se cuidar.”",2.5)+bal(90,610,720,170,FRA,CR,"“Tirar as pedras, plantar roseiras e recomeçar.”",-2)
    b+=svg(p("M0 880C240 820 420 930 640 880S960 840 1080 880V1350H0Z",PT)+heart(900,720,9,CR,12,"pul"))+f'<div class="tx" style="top:950px;text-align:left"><h1 style="color:{CR};font-size:108px">Para guardar <i>desta semana</i></h1><div class="s" style="color:{CR};margin-top:18px">Três frases para levar com você. Arraste →</div></div>'
    return f'<div id="s{i}" class="scn" style="background:{TQ}">{m}{b}<svg class="grain" width="1080" height="1350"><rect width="1080" height="1350" filter="url(#noise)"/></svg>{seal(CR)}{foot(CR,"1/5")}</div>'
piece("ja_dom_c01",1350,0,[dict(html=domcapa)],y27=True)
card("ja_dom_c02","2/5",A("porta",(CO,CR,SOL,MA),"“Cuidar de si <i>não é luxo.</i>”",raio="#F0693F",fs=88),True)
card("ja_dom_c03","3/5",A("cha",(SOL,CR,PT,CR),"“Pedir ajuda também <i>é se cuidar.</i>”","A Kitty, que nunca esquece de pedir colo",raio="#FFCF62",fs=88,sc=MA),True)
card("ja_dom_c04","4/5",A("semente",(BE,CR,SOL,MA),"“Tirar as pedras, plantar roseiras <i>e recomeçar.</i>”","Inspirado em Cora Coralina, “Aninha e suas pedras”",raio="#C43A63",fs=80),True)
fecho("ja_dom_c05","5/5","Uma semana para <i>começar com cuidado</i>","casa-6.jpg","Mande para quem vai se cuidar junto com você.",(TQ,SOL,CO,FRA,TQ),K,True)
# ---------- stories (depois das capas) ----------
story("ja_seg_story",TQ,"#35B3B1","ja_seg_c01","Tema da semana","Ver o post",y27=True)
story("ja_segr_story",SOL,"#FFCF62","ja_segr_capa","Reels novo","Assistir",MA,(PT,CR),True,y27=True)
story("ja_qua_story",PT,TQ,"ja_qua_capa","Reels novo","Assistir",reel=True,y27=True)
story("ja_qui_story",RO,"#F06A8E","ja_qui_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
story("ja_sex_story",TQ,"#35B3B1","ja_sex_c01","Post novo no feed","Ver o post",y27=True)
story("ja_dom_story",TQ,"#35B3B1","ja_dom_c01","Post novo no feed","Ver o post",y27=True)
MUS={"seg":os.environ.get("MUS_SEG",f"{S}/mus/ja_seg.wav"),"qua":os.environ.get("MUS_QUA",f"{S}/mus/ja_qua.wav")}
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
        f=f"{S}/build/html/w04_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS}{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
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
