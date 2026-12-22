import sys,os,subprocess,math
sys.argv=[sys.argv[0]]+sys.argv[1:]
import semana as W
from vivo import *
import vivo
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v2.js").read()
KC=f"file://{S}/fotos/kathy2_cut.png";KI=f"file://{S}/fotos/kitty_perfil.png"
def chapeu(x,y,s,rot,a,b):return g(x,y,s,rot,p("M-60 0L0 -150L60 0Z",a)+"".join(p(f"M{-60+i*24} 0L{-36+i*24} 0L0 -150Z",b) for i in(1,3))+c(0,-158,20,CR)+r(-70,-8,140,22,11,CR))
AAA='*Kitty faz parte da KN Casa de Integração® e é cão de Atividade Assistida por Animais (AAA).'
def fog(L):return "".join(g(x,y,s,0,"".join(l(f"M0 0L{90*math.cos(k*math.pi/6):.0f} {90*math.sin(k*math.pi/6):.0f}",f,9) for k in range(12))+c(0,0,14,f),"pul "+d) for x,y,s,f,d in L)
def capa_story():
    H=1920;b=svg(rays(540,1150,1700,22,"#C43A63",.7)+conf(27,[SOL,CR,RO,TQ],30,800,1440)+fog(((90,840,.8,SOL,""),(1000,880,.9,RO,"d1"),(540,1330,.7,TQ,"d2"),(90,1250,.6,CR,"d1"))),H)
    b+=f'<img class="st" src="{KC}" style="width:600px;left:20px;top:900px"><img class="st" src="{KI}" style="width:640px;left:500px;top:930px">'
    b+=svg(chapeu(232,990,.95,-12,SOL,CO)+chapeu(925,1062,.85,22,TQ,SOL)+heart(575,1090,7,SOL,0,"pul")+spark(520,900,4,CR)+spark(610,1120,3,CR,"pul d1")+p("M0 1470C260 1400 480 1520 760 1460S1000 1410 1080 1450V1920H0Z",PT)+l("M0 1470C260 1400 480 1520 760 1460S1000 1410 1080 1450",SOL,14),H)
    b+=f'<div class="tx" style="top:380px;text-align:center"><h1 style="color:{CR};font-size:112px">Agora é oficial:</h1><div style="font:900 300px/.86 FR;letter-spacing:-.04em;color:{SOL};margin-top:6px;text-shadow:0 10px 0 rgba(78,45,12,.25)">2027!</div></div>'
    b+=f'<div class="tx" style="top:1545px;text-align:center"><div class="s" style="color:{CR};font-size:44px">Feliz Ano Novo!</div><div style="font:italic 600 40px FR;color:{SOL};margin-top:6px">Um beijo da Kathy e da Kitty*</div><div style="font-size:19px;font-weight:500;color:{CR};margin-top:16px;opacity:.85">{AAA}</div></div>'
    return f'<body style="background:{BE};width:1080px;height:{H}px">{b}{seal(CR,276)}{foot(CR,"",110)}'
vivo.X['ano_capa']=(1920,capa_story(),False)
def final(i):
    H=1920;b=svg(rays(540,900,1600,20,"#12757A",.8)+conf(33,[SOL,CR,RO,CO],30,380,1400)+fog(((120,500,.8,SOL,""),(960,470,.9,RO,"d1"))),H)
    b+=f'<div class="tx" style="top:400px;text-align:center"><h1 style="color:{CR};font-size:120px">Feliz <i style="color:{SOL}">2027!</i></h1></div>'
    b+=f'<img class="st" src="{KC}" style="width:520px;left:40px;top:760px"><img class="st" src="{KI}" style="width:560px;left:500px;top:790px">'
    b+=svg(chapeu(222,840,.85,-12,CO,SOL)+chapeu(895,912,.75,22,SOL,CO)+p("M0 1290C260 1220 480 1340 760 1280S1000 1230 1080 1270V1920H0Z",SOL),H)
    b+=f'<div class="tx" style="top:1370px;text-align:center"><div class="s" style="color:{MA};font-size:40px">A KN Casa de Integração® volta no dia 4 de janeiro.</div><div style="font:italic 600 42px FR;color:{FR};margin-top:14px">Um beijo da Kathy e da Kitty*</div><div class="tag pul" style="background:{PT};color:{CR};font-size:34px;margin-top:22px">Para agendar, link na bio</div><div style="font-size:19px;font-weight:500;color:{MA};margin-top:18px">{AAA}</div></div>'
    return f'<div id="s{i}" class="scn" style="background:{PT}">{b}{seal(CR,276)}{foot(MA,"",110)}</div>'
FR='#A3234E'
CEN=[("toast",(CO,CR,PT,CR),"#F0693F","Novas <i>celebrações</i>","Motivo para brindar até nas pequenas vitórias."),
 ("cortina",(PT,"#12757A",SOL,MA),None,"Novos <i>espetáculos</i>","Que a vida abra as cortinas para encontros que emocionam."),
 ("table",(SOL,CR,CO,CR),"#FFCF62","Novas <i>comidas</i>","Mesa farta de sabores novos e de gente querida."),
 ("cores",(TQ,CR,BE,CR),"#35B3B1","Novas <i>cores</i>","Dias com tons que a gente ainda nem conhece."),
 ("espelho",(RO,"",PT,CR),None,"Um <i>novo eu</i>","Drummond já sabia, na “Receita de Ano Novo”: o ano novo não vem de fora. Ele cochila dentro da gente, esperando a nossa vez de fazê-lo novo."),
 ("sol",(BE,"",SOL,MA),"#B53A62","Novas <i>energias</i>","Um sol que nasce por dentro, um dia de cada vez.")]
def sc(a,cor,raio,t,s,st=True,**k):return dict(tp="arte",a=a,cor=cor,raio=raio,t=t,s=s,**k)
REELS=[dict(capa="ano_capa")]+[sc(*x,fs=(104 if i!=4 else 96)) for i,x in enumerate(CEN)]+[dict(html=final)]
REELS[5]["s"]="Drummond já sabia: o ano novo não vem de fora. Ele cochila dentro da gente, esperando a nossa vez."
TM=[0,4,8,12,16,20,25,29];DUR=34
def capa_feed():
    H=1350;b=svg(rays(540,880,1300,22,"#C43A63",.7)+conf(27,[SOL,CR,RO,TQ],22,600,1100)+fog(((80,640,.7,SOL,""),(1010,640,.8,RO,"d1"))),H)
    b+=f'<img class="st" src="{KC}" style="width:470px;left:30px;top:640px"><img class="st" src="{KI}" style="width:500px;left:540px;top:660px">'
    b+=svg(chapeu(195,722,.8,-12,SOL,CO)+chapeu(895,780,.72,22,TQ,SOL)+heart(560,800,6,SOL,0,"pul")+p("M0 1120C260 1060 480 1160 760 1110S1000 1070 1080 1100V1350H0Z",PT)+l("M0 1120C260 1060 480 1160 760 1110S1000 1070 1080 1100",SOL,12),H)
    b+=f'<div class="tx" style="top:140px;text-align:center"><h1 style="color:{CR};font-size:96px">Agora é oficial:</h1><div style="font:900 250px/.86 FR;letter-spacing:-.04em;color:{SOL};margin-top:4px;text-shadow:0 8px 0 rgba(78,45,12,.25)">2027!</div></div>'
    b+=f'<div class="tx" style="top:1170px;text-align:center"><div style="font:italic 600 38px FR;color:{SOL}">Um beijo da Kathy e da Kitty* · arraste →</div><div style="font-size:17px;font-weight:500;color:{CR};margin-top:8px;opacity:.85">{AAA}</div></div>'
    return f'<div id="s0" class="scn" style="background:{BE}">{b}{seal(CR)}{foot(CR,"1/8",28)}</div>'
W.Q.clear()
W.Q.append(dict(id="ano_reels",H=1920,dur=DUR,sc=REELS,tm=TM))
W.Q.append(dict(id="ano_c01",H=1350,dur=0,sc=[dict(html=lambda i:capa_feed())],tm=[0]))
for n,x in enumerate(CEN):W.Q.append(dict(id=f"ano_c0{n+2}",H=1350,dur=6,sc=[sc(*x,pg=f"{n+2}/8",fs=(96 if n!=4 else 84))],tm=[0]))
W.fecho("ano_c08","8/8","Feliz 2027, <i>com afeto!</i>","casa-6.jpg","Mande para quem vai viver 2027 com você.",(CO,SOL,TQ,FR,SOL))
W.Q[-1]["tm"]=[0];W.Q[-1]["sc"][0]["html"]=W.Q[-1]["sc"][0]["html"].replace("© 2026","© 2027").replace("Em recesso até 3/1, com a Kika no site para dúvidas e agendamentos. De volta em 4 de janeiro.","Em recesso até 3/1, com a Kika no site para dúvidas e agendamentos. De volta na segunda, 4 de janeiro.")
only=sys.argv[1:];FRM=os.environ.get("FRAME")
with sync_playwright() as pw:
    br=pw.chromium.launch(args=["--allow-file-access-from-files"])
    for d in W.Q:
        if only and d["id"] not in only:continue
        H=d["H"];h="".join((s["html"](i) if callable(s["html"]) else s["html"]) if "html" in s else W.cena(s,H,i) for i,s in enumerate(d["sc"]))
        f=f"{S}/build/html/a_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{h}<script>{JS};const TM={d["tm"]};{W.R};go(0)</script>')
        pg=br.new_page(viewport=dict(width=1080,height=H));er=[];pg.on("pageerror",lambda e:er.append(str(e)));pg.goto("file://"+f);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(300)
        for j,a in enumerate(d["tm"]):pg.evaluate("t=>go(t)",a+2.8);pg.screenshot(path=f"{OUT}/{d['id']}{'_f%d'%j if len(d['tm'])>1 else ''}.jpg",type="jpeg",quality=93)
        if d["dur"] and not FRM:
            subprocess.run([sys.executable,"/tmp/kn_work/music_banda.py",f"{S}/{d['id']}.wav",str(d["dur"]),"festa"],check=True) if d["id"]=="ano_reels" else None
            au=["-i",f"{S}/{d['id']}.wav","-c:a","aac","-b:a","160k","-shortest"] if d["id"]=="ano_reels" else []
            pr=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-",*au,"-c:v","libx264","-preset","fast","-crf","20","-vf","scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",f"{OUT}/{d['id']}.mp4"],stdin=subprocess.PIPE)
            for i in range(int(d["dur"]*30)):pg.evaluate("t=>go(t)",i/30);pr.stdin.write(pg.screenshot(type="jpeg",quality=92))
            pr.stdin.close();assert pr.wait()==0
        pg.close();print("ok",d["id"],er[:1],flush=True)
