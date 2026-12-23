# Semana 11 a 17/1/2027 · "Férias das crianças: brincar, tédio e telas" · direção de arte orgânica
import sys,os,subprocess,math
only=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
import semana as W, organico as O, exp as EX
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v5.js").read()
FRA="#A3234E";W.Q.clear();Q=[]
K="A Kika responde na hora, pelo site. Para agendar: WhatsApp (11) 94977-2000, de segunda a sexta, das 10h às 16h."
OUT=f"{S}/w11";W.OUT=OUT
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
# ---------- SEGUNDA 11/1, 12h30 ----------
piece("fr_seg_c01",1350,0,[dict(html=capa("segc",SOL,"8576384","blob",f"Férias: {hl('o tédio faz bem',CO)}","Tema da semana",seed=21,pg="1/6",ct=MA))],y27=True)
card("fr_seg_c02","2/6",A("pipa",(TQ,CR,SOL,MA),"Do tédio nasce <i>a brincadeira.</i>","Quando nada está programado, a criança inventa: um castelo de almofadas, uma história, um jogo novo.",raio="#35B3B1"),True)
card("fr_seg_c03","3/6",F("7104402",(CO,CO,SOL,MA),"Brincar é <i>trabalho de criança.</i>","É brincando que ela aprende a esperar, a perder, a imaginar e a conviver.",fio=SOL,pos="50% 40%"),True)
card("fr_seg_c04","4/6",A("tela",(PT,CR,SOL,MA),"A tela não precisa <i>ser vilã.</i>","Ela só não pode ocupar o lugar de todo o resto. Combinados ajudam mais do que proibições.",raio=TQ),True)
card("fr_seg_c05","5/6",A("caderno",(BE,CR,SOL,MA),"Nesta <i>semana</i>","Brincadeiras sem tela, sinais de que a tela está pesando e a Kitty contando que brincar é coisa séria.",k="Nesta semana",raio="#C43A63",fs=88),True)
fecho("fr_seg_c06","6/6","Férias com <i>tempo para brincar</i>","casa-2b.jpg","Mande para quem está de férias com as crianças.",(SOL,TQ,CO,FRA,SOL),K,True)
# ---------- SEGUNDA 11/1, 19h30 · Reels ----------
SEGR=capa("segr",TQ,"8576381","capsula",f"Mãe, tô entediado! {hl('Que bom.',SOL)}","Reels",cta="",H=1920,seed=25,fs=96)
piece("fr_segr_capa",1920,0,[dict(html=SEGR)],y27=True)
piece("fr_segr",1920,24,[dict(html=SEGR),A("pipa",(SOL,CR,CO,CR),"O tédio é o começo <i>da invenção.</i>",raio="#FFCF62",fs=92,sc=MA),
 F("4200824",(CO,CO,PT,CR),"Quando a tela <i>vira o único brinquedo…</i>",fio=SOL,pos="50% 50%"),
 A("tela",(PT,"#12757A",SOL,MA),"…falta tempo <i>para inventar.</i>",fs=92),
 F("8576384",(SOL,SOL,FRA,CR),"Do que <i>você brincava?</i>","Conte nos comentários.",fio=CO,pos="50% 35%"),
 W.fim(BE,CO,"casa-6.jpg","Um lugar para <i>brincar e crescer</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="seg",y27=True)
# ---------- TERÇA 12/1, 12h30 ----------
piece("fr_ter_c01",1350,0,[dict(html=capa("terc",CO,"8576397","capsula",f"5 brincadeiras {hl('sem tela',SOL)}","Para salvar",seed=27,pg="1/7"))],y27=True)
card("fr_ter_c02","2/7",A("houses",(TQ,CR,SOL,MA),"Cabana <i>de lençol.</i>","Duas cadeiras, um lençol e uma lanterna viram um acampamento na sala.",n=1,raio="#35B3B1"),True)
card("fr_ter_c03","3/7",A("pipa",(SOL,CR,CO,CR),"Avião de papel <i>e bolhas de sabão.</i>","Dobrar, enfeitar e ver quem voa mais longe.",n=2,raio="#FFCF62",sc=MA),True)
card("fr_ter_c04","4/7",A("music",(PT,CR,SOL,MA),"Banda <i>de panelas.</i>","Colheres de pau, potes e tampas: barulho bom, por meia hora.",n=3,raio=TQ),True)
card("fr_ter_c05","5/7",A("caderno",(CO,CR,PT,CR),"Caça <i>ao tesouro.</i>","Pistas desenhadas pela casa, e o tesouro pode ser um bilhete carinhoso.",n=4,raio="#F0693F"),True)
card("fr_ter_c06","6/7",F("8576381",(BE,BE,SOL,MA),"Combinados <i>de tela.</i>","Horário certo, nada de tela nas refeições e antes de dormir, e adultos dando o exemplo.",n=5,fio=SOL),True)
fecho("fr_ter_c07","7/7","Brincar junto <i>também é cuidar</i>","casa-3.jpg","Mande para quem vai passar as férias com as crianças.",(CO,TQ,SOL,BE,CO),K,True)
# ---------- QUARTA 13/1, 19h30 · Reels ----------
QUA=capa("qua",PT,"4200824","arco",f"Quando a tela {hl('pesa demais',CO)}","Reels",cta="",H=1920,seed=29,fs=96)
piece("fr_qua_capa",1920,0,[dict(html=QUA)],y27=True)
piece("fr_qua",1920,24,[dict(html=QUA),A("lua",(PT,"",FRA,CR),"O sono <i>fica bagunçado.</i>",fs=96),
 A("tela",(CO,CR,SOL,MA),"A birra explode <i>quando a tela desliga.</i>",raio="#F0693F",fs=90),
 A("houses",(TQ,CR,CO,CR),"Os amigos <i>ficam de lado.</i>",raio="#35B3B1",fs=96),
 A("hug",(SOL,CR,FRA,CR),"Dá para <i>reorganizar.</i>","Orientação a pais na KN, presencial ou online.",raio="#FFCF62",sc=MA,nc=TQ),
 W.fim(TQ,"#35B3B1","casa-3.jpg","Menos tela, <i>mais encontro</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="qua",y27=True)
# ---------- QUINTA 14/1, 19h30 ----------
piece("fr_qui_c01",1350,0,[dict(html=capa("quic",RO,"3661450","blob",f"Sinais de que a tela {hl('está pesando',SOL)}","Para guardar",seed=31,pg="1/7",ct=MA,fs=84))],y27=True)
card("fr_qui_c02","2/7",A("lua",(PT,"",FRA,CR),"O sono <i>mudou.</i>","Demora para dormir, acorda cansada ou a tela vai junto para a cama.",n=1),True)
card("fr_qui_c03","3/7",A("espelho",(CO,"",PT,CR),"Birra quando <i>a tela desliga.</i>","Uma explosão de vez em quando é normal. Todos os dias, vale olhar com atenção.",n=2),True)
card("fr_qui_c04","4/7",A("houses",(SOL,CR,FRA,CR),"Os amigos <i>ficaram de lado.</i>","Prefere a tela a brincar com outras crianças.",n=3,raio="#FFCF62"),True)
card("fr_qui_c05","5/7",A("caderno",(TQ,CR,CO,CR),"Fala menos <i>do que sente.</i>","Fica mais calada, irritada ou sem vontade de fazer outras coisas.",n=4,raio="#35B3B1"),True)
card("fr_qui_c06","6/7",A("hug",(BE,CR,SOL,MA),"Dá para <i>reorganizar.</i>","Na orientação a pais da KN, a família monta combinados que cabem na rotina.",k="Na KN",raio="#C43A63",nc=TQ),True)
fecho("fr_qui_c07","7/7","Menos tela, <i>mais encontro</i>","casa-5.jpg","Mande para quem está de olho nas telas das crianças.",(RO,TQ,SOL,CO,FRA),K,True)
# ---------- SEXTA 15/1, 12h30 ----------
piece("fr_sex_c01",1350,0,[dict(html=capa("sexc",TQ,"7117348","capsula",f"A tarde {hl('sem programação',CO)}","Para salvar",seed=33,pg="1/5"))],y27=True)
card("fr_sex_c02","2/5",A("hammock",(SOL,CR,CO,CR),"Deixe o tédio <i>chegar.</i>","Sem curso, sem passeio marcado, sem tela: só tempo livre.",n=1,raio="#FFCF62",sc=MA),True)
card("fr_sex_c03","3/5",A("toys",(CO,CR,PT,CR),"Materiais <i>simples.</i>","Papel, sucata, massinha, caixa de papelão. O resto a criança inventa.",n=2,raio="#F0693F"),True)
card("fr_sex_c04","4/5",A("hug",(PT,CR,SOL,MA),"Dez minutos junto, <i>depois saia de cena.</i>","Comece a brincadeira com ela e deixe que ela continue sozinha.",n=3,raio=TQ,nc=SOL),True)
fecho("fr_sex_c05","5/5","Tempo livre <i>também educa</i>","casa-8.jpg","Mande para quem vive com a agenda das crianças lotada.",(TQ,CO,SOL,FRA,TQ),K,True)
# ---------- SÁBADO 16/1 ----------
piece("fr_sab_story1",1920,6,[A("toys",(BE,"#C43A63",SOL,MA),"Qual era a sua <i>brincadeira preferida?</i>","Responda por mensagem. Eu leio todas, com carinho.",k="Pergunta da semana",fs=84)],y27=True)
piece("fr_sab_story2",1920,6,[W.fim(TQ,"#35B3B1","casa-3.jpg","Orientação a pais <i>na KN</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=88)],y27=True)
# ---------- DOMINGO 17/1, 19h30 ----------
def bal(x,y,w,h,f,ct,t,rot):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{f};color:{ct};border-radius:44px;transform:rotate({rot}deg);display:flex;align-items:center;justify-content:center;text-align:center;font:italic 600 44px/1.12 FR;padding:0 34px;box-shadow:8px 10px 0 rgba(78,45,12,.18)">{t}</div>'
def domcapa(i):
    m=EX.mesh(SOL,[(15,15,"#FFD86E",50),(85,15,"#F4872B",45),(50,60,"#FFE7A8",40),(80,90,RO,45)])
    b=svg(EX.memphis(35,[FRA,PT,CO,CR],18,100,860,(60,140,1020,820)))+bal(70,150,700,170,PT,CR,"“O tédio é o começo da invenção.”",-3)+bal(320,380,690,170,CO,CR,"“Brincar é trabalho de criança.”",2.5)+bal(90,610,720,170,FRA,CR,"“O melhor brinquedo é gente que brinca junto.”",-2)
    b+=svg(p("M0 880C240 820 420 930 640 880S960 840 1080 880V1350H0Z",TQ)+heart(900,720,9,CR,12,"pul"))+f'<div class="tx" style="top:950px;text-align:left"><h1 style="color:{CR};font-size:108px">Para guardar <i>desta semana</i></h1><div class="s" style="color:{CR};margin-top:18px">Três frases para levar com você. Arraste →</div></div>'
    return f'<div id="s{i}" class="scn" style="background:{SOL}">{m}{b}<svg class="grain" width="1080" height="1350"><rect width="1080" height="1350" filter="url(#noise)"/></svg>{seal(MA)}{foot(CR,"1/5")}</div>'
piece("fr_dom_c01",1350,0,[dict(html=domcapa)],y27=True)
card("fr_dom_c02","2/5",A("pipa",(PT,CR,SOL,MA),"“O tédio é o começo <i>da invenção.</i>”",raio=TQ,fs=88),True)
card("fr_dom_c03","3/5",A("toys",(CO,CR,PT,CR),"“Brincar é trabalho <i>de criança.</i>”",raio="#F0693F",fs=88),True)
card("fr_dom_c04","4/5",A("hug",(BE,CR,SOL,MA),"“O melhor brinquedo é gente <i>que brinca junto.</i>”","A Kitty, especialista no assunto",raio="#C43A63",fs=80,nc=TQ),True)
fecho("fr_dom_c05","5/5","Uma semana para <i>brincar mais</i>","casa-6.jpg","Mande para quem vai brincar com você nestas férias.",(SOL,TQ,CO,FRA,SOL),K,True)
story("fr_seg_story",SOL,"#FFCF62","fr_seg_c01","Tema da semana","Ver o post",MA,(PT,CR),y27=True)
story("fr_segr_story",TQ,"#35B3B1","fr_segr_capa","Reels novo","Assistir",reel=True,y27=True)
story("fr_qua_story",PT,TQ,"fr_qua_capa","Reels novo","Assistir",reel=True,y27=True)
story("fr_qui_story",RO,"#F06A8E","fr_qui_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
story("fr_sex_story",TQ,"#35B3B1","fr_sex_c01","Post novo no feed","Ver o post",y27=True)
story("fr_dom_story",SOL,"#FFCF62","fr_dom_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
MUS={"seg":f"{S}/mus/w11_seg.wav","qua":f"{S}/mus/w11_qua.wav"}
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
        f=f"{S}/build/html/w11_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS}{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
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
