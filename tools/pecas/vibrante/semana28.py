# Semana 28/12/2026 a 3/1/2027 · "Ano novo com sonhos possíveis" · direção de arte orgânica
import sys,os,subprocess,math
only=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
import semana as W, organico as O, exp as EX
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v3.js").read()
FRA="#A3234E";W.Q.clear();Q=[]
K26=W.KIKA;K27="A Kika já agenda pelo site e pelo WhatsApp. A KN Casa de Integração® volta na segunda, 4 de janeiro."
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
# ---------- SEGUNDA 28/12, 12h30 ----------
piece("an_seg_c01",1350,0,[dict(html=capa("segc","TQ" and TQ,"35370605","blob",f"Ano novo com {hl('sonhos possíveis',CO)}","Tema da semana",seed=3,pg="1/6"))])
card("an_seg_c02","2/6",A("calendario",(SOL,CR,PT,CR),"Celebre o que <i>deu certo.</i>","Antes de planejar 2027, olhe com carinho para o que 2026 trouxe de bom.",raio="#FFCF62"))
card("an_seg_c03","3/6",F("4763942",(PT,PT,CO,CR),"Pequenos começos <i>também contam.</i>","Uma caminhada, um telefonema, um livro na cabeceira.",pos="40% 50%",fio=SOL))
card("an_seg_c04","4/6",A("caderno",(CO,CR,BE,CR),"Metas gentis, <i>uma de cada vez.</i>","Melhor uma meta que cabe na semana do que dez que só cabem no papel.",raio="#F0693F"))
card("an_seg_c05","5/6",A("passos",(BE,CR,SOL,MA),"Esperança com os <i>pés no chão.</i>","Nesta semana: sonhos possíveis, pequenos passos e a Kitty contando o plano dela para 2027.",k="Nesta semana",raio="#C43A63",fs=88))
fecho("an_seg_c06","6/6","Um 2027 com <i>sonhos possíveis</i>","casa-3.jpg","Mande para quem vai começar o ano com você.",(TQ,SOL,CO,FRA,TQ),K26)
# ---------- SEGUNDA 28/12, 19h30 · Reels ----------
SEGR=capa("segr",SOL,"34311543","capsula",f"Eu ia fazer 30 metas para 2027. {hl('Fiz três.',FRA)}","Reels",cta="",H=1920,seed=5,ct=MA,fs=96)
piece("an_segr_capa",1920,0,[dict(html=SEGR)])
piece("an_segr",1920,24,[dict(html=SEGR),A("caderno",(TQ,CR,PT,CR),"E a primeira é <i>celebrar o que deu certo.</i>",raio="#35B3B1",fs=96),
 F("35442798",(CO,CO,CO,CR),"Em 2026 teve…",lst=["um reencontro","uma conquista pequena","um dia bom de verdade"],fio=SOL,pos="50% 40%"),
 A("calendario",(PT,"#12757A",SOL,MA),"Sonho possível é o que cabe <i>na semana que vem.</i>",fs=92),
 F("2880897",(SOL,SOL,FRA,CR),"Qual é a <i>sua primeira?</i>","Conte nos comentários.",fio=CO),
 W.fim(BE,CO,"casa-6.jpg","Um lugar para <i>começar com calma</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="seg")
# ---------- TERÇA 29/12, 12h30 ----------
piece("an_ter_c01",1350,0,[dict(html=capa("terc",CO,"29562278","capsula",f"5 pequenos começos {hl('para janeiro',SOL)}","Para salvar",seed=7,pg="1/7",pos="xMidYMid slice"))])
card("an_ter_c02","2/7",A("passos",(PT,CR,SOL,MA),"Caminhar <i>até a esquina.</i>","Dez minutos por dia já mudam o humor. Amanhã, quem sabe, até a padaria.",n=1,raio=TQ))
card("an_ter_c03","3/7",F("38201279",(SOL,SOL,PT,CR),"Ler <i>dez páginas.</i>","Por dia, antes de dormir. Em um mês, um livro inteiro.",n=2,pos="88% 45%",fio=CO))
card("an_ter_c04","4/7",A("houses",(TQ,CR,CO,CR),"Ligar para <i>alguém querido.</i>","Uma vez por semana, sem motivo especial.",n=3,raio="#35B3B1"))
card("an_ter_c05","5/7",A("lua",(PT,"",FRA,CR),"Dormir <i>meia hora mais cedo.</i>","O corpo agradece, e a paciência também.",n=4))
card("an_ter_c06","6/7",A("caderno",(BE,CR,SOL,MA),"Anotar <i>uma alegria por dia.</i>","Pequena ou grande. No fim do ano, serão 365 motivos.",n=5,raio="#C43A63"))
fecho("an_ter_c07","7/7","Comece pequeno, <i>comece hoje</i>","casa-8.jpg","Mande para quem vai começar junto com você.",(CO,TQ,SOL,BE,CO),K26)
# ---------- QUARTA 30/12, 19h30 · Reels ----------
QUA=capa("qua",PT,"6633771","arco",f"O que eu levo de 2026 {hl('para 2027?',CO)}","Reels",cta="",H=1920,seed=9)
piece("an_qua_capa",1920,0,[dict(html=QUA)])
piece("an_qua",1920,24,[dict(html=QUA),F("5290393",(SOL,SOL,PT,CR),"Levo as pessoas que <i>ficaram perto.</i>",fio=CO,pos="50% 45%"),
 A("hammock",(CO,"",BE,CR),"Deixo a pressa de <i>dar conta de tudo.</i>",sc=CR),
 A("semente",(TQ,CR,PT,CR),"E trago:",lst=["mais pausas","mais encontros","mais gentileza comigo"],raio="#35B3B1"),
 A("sol",(BE,"",SOL,MA),"“Tudo vale a pena <i>se a alma não é pequena.</i>”","Fernando Pessoa, em “Mar Português”",fs=92),
 W.fim(TQ,"#35B3B1","casa-3.jpg","Um lugar para <i>cuidar dos seus sonhos</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="qua")
# ---------- QUINTA 31/12, 19h30 ----------
piece("an_qui_c01",1350,0,[dict(html=capa("quic",RO,"8543122","blob",f"Metas gentis: {hl('cuidar de si em 2027',SOL)}","Antes da virada",seed=11,pg="1/6",ct=MA,fs=84))])
card("an_qui_c02","2/6",A("espelho",(CO,"",PT,CR),"Troque “tenho que” <i>por “quero”.</i>","A meta fica mais leve quando nasce do desejo, e não da cobrança.",n=1))
card("an_qui_c03","3/6",A("semente",(SOL,CR,FRA,CR),"Uma meta <i>por vez.</i>","Quando ela virar hábito, chega a vez da próxima.",n=2,raio="#FFCF62"))
card("an_qui_c04","4/6",A("toast",(PT,CR,CO,CR),"Celebre o passo, <i>não só a chegada.</i>","Cada pequeno avanço merece um brinde.",n=3,raio=TQ))
card("an_qui_c05","5/6",A("hug",(BE,CR,SOL,MA),"Se escorregar, <i>recomece sem culpa.</i>","Recomeçar faz parte do caminho e não é sinal de fracasso.",n=4,raio="#C43A63",nc=TQ))
fecho("an_qui_c06","6/6","Em 2027, comece <i>cuidando de você</i>","casa-5.jpg","Mande para quem vai começar o ano com você.",(RO,TQ,SOL,CO,FRA),"A KN Casa de Integração® volta na segunda, 4 de janeiro, com psicoterapia, avaliação e orientação. A Kika já agenda pelo site.")
# ---------- SEXTA 1/1, 12h30 ----------
piece("an_sex_c01",1350,0,[dict(html=capa("sexc",TQ,"18176512","capsula",f"Uma intenção {hl('para 2027',CO)}","Feliz 2027!",seed=13,pg="1/5"))],y27=True)
card("an_sex_c02","2/5",A("caderno",(SOL,CR,PT,CR),"Escolha <i>uma palavra.</i>","Calma, coragem, presença… a palavra que você quer ver mais no seu ano.",raio="#FFCF62"),True)
card("an_sex_c03","3/5",A("luz",(CO,"",BE,CR),"Escreva onde <i>você possa ver.</i>","Na geladeira, no espelho, na tela do celular.",sc=CR),True)
card("an_sex_c04","4/5",F("26448080",(PT,PT,SOL,MA),"Volte a ela <i>quando precisar.</i>","A intenção é bússola, e não cobrança.",fio=CO,pos="50% 35%"),True)
fecho("an_sex_c05","5/5","Feliz 2027, <i>com calma e afeto</i>","casa-6.jpg","Mande para quem vai escolher uma palavra com você.",(TQ,CO,SOL,FRA,TQ),K27,True)
# ---------- SÁBADO 2/1 ----------
piece("an_sab_story1",1920,6,[A("calendario",(BE,"#C43A63",SOL,MA),"Qual é o seu <i>sonho possível</i> para 2027?","Responda por mensagem. Eu leio todas, com carinho.",k="Pergunta da semana",fs=84)],y27=True)
piece("an_sab_story2",1920,6,[W.fim(TQ,"#35B3B1","casa-3.jpg","A KN volta <i>segunda, 4/1</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=88)],y27=True)
# ---------- DOMINGO 3/1, 19h30 ----------
def bal(x,y,w,h,f,ct,t,rot):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{f};color:{ct};border-radius:44px;transform:rotate({rot}deg);display:flex;align-items:center;justify-content:center;text-align:center;font:italic 600 44px/1.12 FR;padding:0 34px;box-shadow:8px 10px 0 rgba(78,45,12,.18)">{t}</div>'
def domcapa(i):
    m=EX.mesh(SOL,[(15,15,"#FFD86E",50),(85,15,"#F4872B",45),(50,60,"#FFE7A8",40),(80,90,RO,45)])
    b=svg(EX.memphis(17,[FRA,PT,CO,CR],18,100,860,(60,140,1020,820)))+bal(70,150,700,170,PT,CR,"“Sonho possível é o que cabe na semana que vem.”",-3)+bal(320,380,690,170,CO,CR,"“Pequenos começos também contam.”",2.5)+bal(90,610,720,170,FRA,CR,"“Tudo vale a pena se a alma não é pequena.”",-2)
    b+=svg(p("M0 880C240 820 420 930 640 880S960 840 1080 880V1350H0Z",TQ)+heart(900,720,9,CR,12,"pul"))+f'<div class="tx" style="top:950px;text-align:left"><h1 style="color:{CR};font-size:108px">Para guardar <i>desta semana</i></h1><div class="s" style="color:{CR};margin-top:18px">Três frases para levar com você. Arraste →</div></div>'
    return f'<div id="s{i}" class="scn" style="background:{SOL}">{m}{b}<svg class="grain" width="1080" height="1350"><rect width="1080" height="1350" filter="url(#noise)"/></svg>{seal(MA)}{foot(CR,"1/5")}</div>'
piece("an_dom_c01",1350,0,[dict(html=domcapa)],y27=True)
card("an_dom_c02","2/5",A("calendario",(PT,"#12757A",SOL,MA),"“Sonho possível é o que cabe <i>na semana que vem.</i>”",fs=80),True)
card("an_dom_c03","3/5",A("semente",(CO,CR,PT,CR),"“Pequenos começos <i>também contam.</i>”",raio="#F0693F"),True)
card("an_dom_c04","4/5",A("sol",(BE,"",SOL,MA),"“Tudo vale a pena <i>se a alma não é pequena.</i>”","Fernando Pessoa, em “Mar Português”",fs=84),True)
fecho("an_dom_c05","5/5","Que venha um ano <i>cheio de começos</i>","casa-8.jpg","Mande para quem vai viver 2027 com você.",(SOL,TQ,CO,FRA,SOL),K27,True)
# ---------- stories (depois das capas) ----------
story("an_seg_story",TQ,"#35B3B1","an_seg_c01","Tema da semana","Ver o post")
story("an_segr_story",SOL,"#FFCF62","an_segr_capa","Reels novo","Assistir",MA,(PT,CR),True)
story("an_qua_story",PT,TQ,"an_qua_capa","Reels novo","Assistir",reel=True)
story("an_qui_story",RO,"#F06A8E","an_qui_c01","Post novo no feed","Ver o post",MA,(PT,CR))
story("an_sex_story",TQ,"#35B3B1","an_sex_c01","Feliz 2027!","Ver o post",y27=True)
story("an_dom_story",SOL,"#FFCF62","an_dom_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
MUS={"seg":("/home/claude/kncasadeintegracao.github.io/posts/_musicas/2026-12-28/seg-1930-abertura_pixabay-582642_gr0za-celebration.mp3"),"qua":("/home/claude/kncasadeintegracao.github.io/posts/_musicas/2026-12-28/qua-1930-reels_pixabay-508015_the-mountain-festive.mp3")}
def best(f,d):
    import numpy as np
    raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","8000","-f","s16le","-"],capture_output=True).stdout
    a=np.frombuffer(raw,"<i2").astype(float);r=np.array([np.sqrt((a[i*8000:(i+1)*8000]**2).mean()) for i in range(len(a)//8000)])
    w=int(d);s=[r[i:i+w].mean() for i in range(0,len(r)-w-2)];return max(range(len(s)),key=lambda i:s[i]*(1 if i>3 else .9))
os.makedirs(f"{S}/w28",exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(args=["--allow-file-access-from-files"])
    for d in Q:
        if only and d["id"] not in only:continue
        H=d["H"];h=""
        for i,s in enumerate(d["sc"]):
            if "html" in s:x=s["html"](i) if callable(s["html"]) else s["html"];h+=x if 'class="mesh"' in x else O.org(x,seed=hash(d["id"])%97+i)
            else:h+=O.org(W.cena(dict(s,a=s["art"]) if s.get("art") else s,H,i),seed=hash(d["id"])%97+i)
        if d["y27"]:h=h.replace("© 2026","© 2027")
        f=f"{S}/build/html/w28_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS}{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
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
