# Semana 18 a 24/1/2027 · "Viver em São Paulo: pressa, trânsito e cansaço" · direção de arte orgânica
import sys,os,subprocess,math
only=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
import semana as W, organico as O, exp as EX
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v5.js").read()
FRA="#A3234E";W.Q.clear();Q=[]
K="A Kika responde na hora, pelo site. Para agendar: WhatsApp (11) 94977-2000, de segunda a sexta, das 10h às 16h."
OUT=f"{S}/w18";W.OUT=OUT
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
# ---------- SEGUNDA 18/1, 12h30 ----------
piece("sp_seg_c01",1350,0,[dict(html=capa("segc",CO,"20792616","arco",f"São Paulo e a {hl('pressa no corpo',SOL)}","Tema da semana",seed=41,pg="1/6"))],y27=True)
card("sp_seg_c02","2/6",A("cidade",(SOL,CR,PT,CR),"A cidade corre. <i>O corpo acompanha.</i>","Coração acelerado, ombro tenso, sono curto: a pressa mora no corpo.",raio="#FFCF62",sc=MA),True)
card("sp_seg_c03","3/6",F("17832444",(TQ,TQ,SOL,MA),"Ansiedade <i>é um sinal.</i>","Ela avisa que algo pede atenção. O problema é quando ela não desliga.",fio=SOL,pos="40% 40%"),True)
card("sp_seg_c04","4/6",A("respira",(PT,CR,CO,CR),"Pausas <i>possíveis.</i>","Um minuto de respiração no ônibus, no metrô, no semáforo.",raio=TQ),True)
card("sp_seg_c05","5/6",A("caderno",(BE,CR,SOL,MA),"Nesta <i>semana</i>","O que é ansiedade, a crise de pânico, pausas no trânsito e a Kitty passeando por Sampa… sem pressa. QUASE!",k="Nesta semana",raio="#C43A63",fs=88),True)
fecho("sp_seg_c06","6/6","Menos pressa, <i>mais você</i>","casa-4.jpg","Mande para quem vive correndo pela cidade.",(CO,TQ,SOL,FRA,CO),K,True)
# ---------- SEGUNDA 18/1, 19h30 · Reels ----------
SEGR=capa("segr",SOL,"4457915","capsula",f"Respira. {hl('Você está no trânsito.',FRA)}","Reels",cta="",H=1920,seed=43,ct=MA,fs=92)
piece("sp_segr_capa",1920,0,[dict(html=SEGR)],y27=True)
piece("sp_segr",1920,24,[dict(html=SEGR),A("cidade",(TQ,CR,PT,CR),"Buzina, metrô, <i>celular…</i>",raio="#35B3B1",fs=96),
 A("respira",(PT,"#12757A",SOL,MA),"Inspira contando até 4. <i>Solta contando até 6.</i>","Repita três vezes.",fs=84),
 F("17832444",(CO,CO,SOL,MA),"O corpo <i>agradece.</i>",fio=SOL,pos="40% 40%"),
 A("semente",(SOL,CR,FRA,CR),"Onde você <i>respira em Sampa?</i>","Conte nos comentários.",raio="#FFCF62",sc=MA,fs=90),
 W.fim(BE,CO,"casa-6.jpg","Um lugar para <i>desacelerar</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="seg",y27=True)
# ---------- TERÇA 19/1, 12h30 ----------
piece("sp_ter_c01",1350,0,[dict(html=capa("terc",PT,"17832444","blob",f"Pausas que cabem {hl('no trânsito',CO)}","Para salvar",seed=45,pg="1/7"))],y27=True)
card("sp_ter_c02","2/7",A("respira",(TQ,CR,SOL,MA),"Respiração <i>quadrada.</i>","Inspira em 4, segura em 4, solta em 4, espera em 4. Repita algumas vezes.",n=1,raio="#35B3B1"),True)
card("sp_ter_c03","3/7",A("music",(SOL,CR,CO,CR),"Uma música <i>que acalma.</i>","No fone, no carro, no metrô.",n=2,raio="#FFCF62",sc=MA),True)
card("sp_ter_c04","4/7",A("espelho",(CO,"",PT,CR),"Ombros <i>para baixo.</i>","Repare onde a tensão mora e solte devagar.",n=3),True)
card("sp_ter_c05","5/7",A("cidade",(PT,CR,SOL,MA),"Olhe <i>pela janela.</i>","Uma árvore, o céu, uma fachada bonita da cidade.",n=4,raio=TQ),True)
card("sp_ter_c06","6/7",A("calendario",(BE,CR,SOL,MA),"Saia cinco minutos <i>antes.</i>","A pressa diminui quando sobra um pouco de tempo.",n=5,raio="#C43A63",fs=88),True)
fecho("sp_ter_c07","7/7","A pausa <i>cabe no caminho</i>","casa-3.jpg","Mande para quem passa horas no trânsito.",(PT,TQ,SOL,CO,FRA),K,True)
# ---------- QUARTA 20/1, 19h30 · Reels ----------
QUA=capa("qua",BE,"4457915","arco",f"Ansiedade: {hl('quando vira transtorno?',SOL)}","Reels",cta="",H=1920,seed=47,fs=90)
piece("sp_qua_capa",1920,0,[dict(html=QUA)],y27=True)
piece("sp_qua",1920,24,[dict(html=QUA),A("respira",(TQ,CR,SOL,MA),"Toda pessoa <i>sente ansiedade.</i>",raio="#35B3B1",fs=96),
 A("lua",(PT,"",FRA,CR),"Vira transtorno quando <i>não desliga.</i>","Semanas de preocupação, insônia e tensão.",fs=90),
 A("espelho",(CO,"",PT,CR),"A crise de pânico <i>assusta.</i>","Coração disparado, falta de ar, medo de morrer. Ela passa, e tem tratamento.",fs=88),
 A("hug",(SOL,CR,FRA,CR),"A psicoterapia <i>ajuda.</i>","Na KN, presencial ou online.",raio="#FFCF62",sc=MA,nc=TQ),
 W.fim(TQ,"#35B3B1","casa-3.jpg","Um lugar para <i>respirar</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="qua",y27=True)
# ---------- QUINTA 21/1, 19h30 ----------
piece("sp_qui_c01",1350,0,[dict(html=capa("quic",RO,"8436428","blob",f"Ansiedade: {hl('sinais no corpo',SOL)}","Para guardar",seed=49,pg="1/7",ct=MA,fs=86))],y27=True)
card("sp_qui_c02","2/7",A("respira",(PT,CR,CO,CR),"Coração <i>acelerado.</i>","Sem esforço físico, do nada, ou só de pensar no que vem pela frente.",n=1,raio=TQ),True)
card("sp_qui_c03","3/7",A("espelho",(CO,"",PT,CR),"Ombros e mandíbula <i>tensos.</i>","Dor no pescoço, dente rangendo à noite.",n=2),True)
card("sp_qui_c04","4/7",A("lua",(PT,"",FRA,CR),"Sono <i>picado.</i>","Demora para dormir ou acorda pensando nos problemas.",n=3),True)
card("sp_qui_c05","5/7",A("caderno",(SOL,CR,FRA,CR),"Estômago <i>embrulhado.</i>","Aperto, enjoo ou intestino solto em dias de tensão.",n=4,raio="#FFCF62",sc=MA),True)
card("sp_qui_c06","6/7",A("hug",(BE,CR,SOL,MA),"Quando não passa, <i>converse com alguém.</i>","Psicoterapia na KN, presencial ou online. Sintomas físicos também merecem avaliação médica.",k="Na KN",raio="#C43A63",nc=TQ,fs=84),True)
fecho("sp_qui_c07","7/7","Ansiedade <i>tem cuidado</i>","casa-5.jpg","Mande para quem anda com o coração acelerado.",(RO,TQ,SOL,CO,FRA),K,True)
# ---------- SEXTA 22/1, 12h30 ----------
piece("sp_sex_c01",1350,0,[dict(html=capa("sexc",TQ,"7982172","capsula",f"A cidade também é {hl('lugar de brincar',CO)}","Para salvar",seed=51,pg="1/6",fs=84))],y27=True)
card("sp_sex_c02","2/6",A("semente",(SOL,CR,PT,CR),"Um parque, <i>uma bola.</i>","Correr na grama faz bem para a criança e para quem vai junto.",n=1,raio="#FFCF62",sc=MA),True)
card("sp_sex_c03","3/6",A("cidade",(CO,CR,SOL,MA),"Um museu <i>de manhã.</i>","Pouca gente, criança descansada e muita coisa para perguntar.",n=2,raio="#F0693F"),True)
card("sp_sex_c04","4/6",A("houses",(PT,CR,SOL,MA),"A praça <i>do bairro.</i>","Perto de casa, sem trânsito, com outras crianças.",n=3,raio=TQ),True)
card("sp_sex_c05","5/6",A("basket",(BE,CR,SOL,MA),"A feira <i>de domingo.</i>","Cores, cheiros e um pastel dividido.",n=4,raio="#C43A63"),True)
fecho("sp_sex_c06","6/6","São Paulo <i>para viver junto</i>","casa-8.jpg","Mande para quem vai passear com você.",(TQ,CO,SOL,FRA,TQ),K,True)
# ---------- SÁBADO 23/1 ----------
piece("sp_sab_story1",1920,6,[A("respira",(BE,"#C43A63",SOL,MA),"Onde você <i>respira em São Paulo?</i>","Responda por mensagem. Eu leio todas, com carinho.",k="Pergunta da semana",fs=84)],y27=True)
piece("sp_sab_story2",1920,6,[W.fim(TQ,"#35B3B1","casa-3.jpg","Psicoterapia <i>na KN</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=88)],y27=True)
# ---------- DOMINGO 24/1, 19h30 ----------
def bal(x,y,w,h,f,ct,t,rot):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{f};color:{ct};border-radius:44px;transform:rotate({rot}deg);display:flex;align-items:center;justify-content:center;text-align:center;font:italic 600 44px/1.12 FR;padding:0 34px;box-shadow:8px 10px 0 rgba(78,45,12,.18)">{t}</div>'
def domcapa(i):
    m=EX.mesh(TQ,[(15,15,"#35B3B1",50),(85,15,SOL,45),(50,60,"#7FD0CF",40),(80,90,PT,45)])
    b=svg(EX.memphis(53,[SOL,CR,CO,RO],18,100,860,(60,140,1020,820)))+bal(70,150,700,170,CO,CR,"“A pressa mora no corpo.”",-3)+bal(320,380,690,170,SOL,MA,"“Pausa também é cuidado.”",2.5)+bal(90,610,720,170,FRA,CR,"“A pausa cabe no caminho.”",-2)
    b+=svg(p("M0 880C240 820 420 930 640 880S960 840 1080 880V1350H0Z",PT)+heart(900,720,9,CR,12,"pul"))+f'<div class="tx" style="top:950px;text-align:left"><h1 style="color:{CR};font-size:108px">Para guardar <i>desta semana</i></h1><div class="s" style="color:{CR};margin-top:18px">Três frases para levar com você. Arraste →</div></div>'
    return f'<div id="s{i}" class="scn" style="background:{TQ}">{m}{b}<svg class="grain" width="1080" height="1350"><rect width="1080" height="1350" filter="url(#noise)"/></svg>{seal(CR)}{foot(CR,"1/5")}</div>'
piece("sp_dom_c01",1350,0,[dict(html=domcapa)],y27=True)
card("sp_dom_c02","2/5",A("cidade",(CO,CR,SOL,MA),"“A pressa mora <i>no corpo.</i>”",raio="#F0693F",fs=88),True)
card("sp_dom_c03","3/5",A("respira",(SOL,CR,PT,CR),"“Pausa também <i>é cuidado.</i>”","A Kitty, deitada na grama",raio="#FFCF62",fs=88,sc=MA),True)
card("sp_dom_c04","4/5",A("semente",(BE,CR,SOL,MA),"“A pausa cabe <i>no caminho.</i>”",raio="#C43A63",fs=88),True)
fecho("sp_dom_c05","5/5","Uma semana <i>com menos pressa</i>","casa-6.jpg","Mande para quem precisa desacelerar.",(TQ,SOL,CO,FRA,TQ),K,True)
story("sp_seg_story",CO,"#F0693F","sp_seg_c01","Tema da semana","Ver o post",y27=True)
story("sp_segr_story",SOL,"#FFCF62","sp_segr_capa","Reels novo","Assistir",MA,(PT,CR),True,y27=True)
story("sp_qua_story",PT,TQ,"sp_qua_capa","Reels novo","Assistir",reel=True,y27=True)
story("sp_qui_story",RO,"#F06A8E","sp_qui_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
story("sp_sex_story",TQ,"#35B3B1","sp_sex_c01","Post novo no feed","Ver o post",y27=True)
story("sp_dom_story",TQ,"#35B3B1","sp_dom_c01","Post novo no feed","Ver o post",y27=True)
MUS={"seg":f"{S}/mus/w18_seg.wav","qua":f"{S}/mus/w18_qua.wav"}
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
        f=f"{S}/build/html/w18_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS}{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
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
