# Semana 28/12/2026 a 3/1/2027 · "Ano novo com sonhos possíveis" · direção de arte orgânica
import sys,os,subprocess,math
only=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
import vivo,semana as W, organico as O, exp as EX
W.its=W.its.replace("adolescentes e adultos","adolescentes, adultos e idosos")
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v3.js").read();OUT=f"{S}/w29";W.OUT=OUT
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

# TERÇA 29/12, 12h30 · versão nova, sem arte nem frase repetida (pedido da Dra. Katheryne em 28/12/2026)
JS=JS+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"arte_ter29.js")).read()
FT=lambda x:f'<div style="font:italic 600 27px CG;opacity:.92;margin-top:14px">{x}</div>'
piece("an_ter_c01",1350,0,[dict(html=capa("terc",CO,"29562278","capsula",f"5 começos sem cara de {hl('segunda-feira',SOL)}","Para salvar",seed=7,pg="1/7",pos="xMidYMin slice"))])
card("an_ter_c02","2/7",A("paozinho",(SOL,CR,PT,CR),"Dar a volta <i>no quarteirão.</i>","João do Rio chamava isso de flanar: “perambular com inteligência”. Se voltar com pão quentinho, melhor ainda."+FT("A alma encantadora das ruas, 1908"),n=1,fs=86))
card("an_ter_c03","3/7",F("38201279",(SOL,SOL,CO,CR),"Ler <i>dez páginas.</i>","Para Proust, quem lê um livro lê também a si mesmo. E, de quebra, ainda descobre quem é o culpado."+FT("O tempo redescoberto, 1927"),n=2,pos="88% 45%",fio=PT,fs=86))
card("an_ter_c04","4/7",A("latinhas",(FRA,CR,SOL,MA),"Ligar para quem <i>faz falta.</i>","A voz leva um afeto que a mensagem não carrega. Às vezes, basta um “alô” para a saudade mudar de tamanho.",n=3,fs=86))
card("an_ter_c05","5/7",A("carneiro",(PT,"",BE,CR),"Dormir <i>meia hora antes.</i>","Freud dizia que o sonho é o guardião do sono. Dê meia hora extra a ele e folga aos carneirinhos."+FT("A interpretação dos sonhos, 1900"),n=4,fs=86))
card("an_ter_c06","6/7",A("pote",(RO,CR,PT,CR),"Guardar uma <i>alegria no pote.</i>","O que a gente nota e põe em palavras custa mais a ir embora. Em dezembro, é só abrir e rir de novo.",n=5,fs=86))
fecho("an_ter_c07","7/7","Escolha um.<br><i>Os outros esperam.</i>","casa-8.jpg","Mande para quem sempre promete começar na segunda.",(CO,TQ,SOL,BE,CO),K26)
MUS={};SEED=dict(an_ter_c02=12,an_ter_c03=23,an_ter_c04=34,an_ter_c05=45,an_ter_c06=56,an_ter_c07=70)
os.makedirs(f"{S}/w29",exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(args=["--allow-file-access-from-files"])
    for d in Q:
        if only and d["id"] not in only:continue
        H=d["H"];h=""
        for i,s in enumerate(d["sc"]):
            if "html" in s:x=s["html"](i) if callable(s["html"]) else s["html"];h+=x if 'class="mesh"' in x else O.org(x,seed=SEED.get(d["id"],11)+i)
            else:h+=O.org(W.cena(dict(s,a=s["art"]) if s.get("art") else s,H,i),seed=SEED.get(d["id"],11)+i)
        if d["id"].endswith("c07"):import re as _r;h=_r.sub(r'<svg class="a"[^>]*pointer-events:none">.*?</svg>',"",h,flags=_r.S)
        if d["y27"]:h=h.replace("© 2026","© 2027")
        f=f"{S}/build/html/w29_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS.replace(chr(60)+"filter id="+chr(34)+"rough"+chr(34),chr(60)+"filter x="+chr(34)+"-20%"+chr(34)+" width="+chr(34)+"140%"+chr(34)+" id="+chr(34)+"rough"+chr(34))}{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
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
