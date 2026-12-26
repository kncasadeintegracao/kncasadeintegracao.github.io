# Semana de 21 a 27/12 no visual vibrante. python3 semana.py [ids] | FRAME=1 só quadros de conferência
import sys, os, subprocess
from playwright.sync_api import sync_playwright
from vivo import *
from vivo import X as CAPAS
JS=open(f"{S}/arte_v.js").read(); Q=[]
def cena(d,H,i=0):
    st=H>1500
    if d.get("capa"):
        return CAPAS[d["capa"]][1].replace("<body style=\"",f'<div id="s{i}" class="scn" style="',1)+"</div>"
    bg,disc,base,ct=d["cor"]; L=bool(d.get("lst")); w=(960 if L else 1110) if st else 790; top=372 if st else 132
    esc=ct==CR; sc=d.get("sc",CR if bg in(PT,BE,CO,MA,TQ) else MA); b=""
    if d["tp"]=="foto":
        b+=f'<div style="position:absolute;top:0;left:0;right:0;height:{top}px;background:{bg}"></div><div style="position:absolute;top:{top}px;left:0;right:0;height:{w-top+70}px;overflow:hidden"><div data-zoom style="position:absolute;inset:0;background:url({P}{d["f"]}.jpg) {d.get("pos","50% 50%")}/cover"></div></div>'
    else:
        cy=(top+w)//2
        if d.get("raio"): b+=svg(rays(540,cy,1500,16,d["raio"],.75),H)
        if d["tp"]=="corte": b+=svg(c(540,cy+30,350,disc),H)+f'<div style="position:absolute;top:{top}px;left:0;right:0;height:{w-top+60}px;overflow:hidden"><img class="st" src="{P}{d["f"]}_cut.png" style="width:{d["w"]}px;left:{d["x"]}px;top:{d["y"]}px"></div>'+svg(heart(150,cy-150,8,d.get("cc",CR),-14,"pul")+heart(945,cy-190,6,CR,12,"pul d1")+spark(930,cy+90,4,CR)+spark(140,cy+110,3.6,CR,"pul d1"),H)
        else:
            k=(w-top)/760*(1.0 if st else .98); b+=f'<div data-art="{d["a"]}" data-hc="{disc}" style="position:absolute;left:50%;width:1080px;height:760px;margin-left:-540px;top:{top+(6 if not st else 0)}px;transform:scale({min(k,1):.3f});transform-origin:50% 0"></div>'
    y=w
    b+=svg(p(f"M0 {y+20}C250 {y-50} 420 {y+60} 660 {y+15}S960 {y-30} 1080 {y+20}V{H}H0Z",base)+(l(f"M0 {y+20}C250 {y-50} 420 {y+60} 660 {y+15}S960 {y-30} 1080 {y+20}",d["fio"],14) if d.get("fio") else ""),H)
    n=d.get("n"); nb=f'<div style="position:absolute;left:76px;top:{y-18}px;width:104px;height:104px;border-radius:50%;background:{d.get("nc",SOL if base!=SOL else CO)};color:{MA if d.get("nc",SOL if base!=SOL else CO)==SOL else CR};font:900 66px/100px FR;text-align:center">{n}</div>' if n else ""
    al="center" if st or not n else "left"
    fs=d.get("fs",(76 if L else 112) if st else 96); lst="".join(f'<div data-li style="background:{f};color:{t};font-weight:700;font-size:40px;padding:20px 38px;border-radius:99px">{x}</div>' for x,(f,t) in zip(d.get("lst",[]),((CR,PT),(SOL,MA),(RO,MA)) if base!=SOL else ((CR,PT),(CO,CR),(BE,CR))))
    kk=f'<div style="font-weight:700;font-size:34px;color:{ct};margin-bottom:18px">{d["k"]}</div>' if d.get("k") else ""
    b+=nb+f'<div class="tx" data-tx style="top:{y+(80 if st else (100 if n else 66))}px;text-align:{al}">{kk}<h1 style="font-size:{fs}px;color:{ct}">{d["t"]}</h1>'+(f'<div class="s" style="color:{ct};margin-top:20px;font-size:{40 if st else 34}px">{d["s"]}</div>' if d.get("s") else "")+(f'<div style="display:flex;flex-direction:column;align-items:center;gap:18px;margin-top:30px">{lst}</div>' if L else "")+"</div>"
    return f'<div id="s{i}" class="scn" style="background:{bg}">{b}{seal(sc,276 if st else 38)}{foot(ct,d.get("pg",""),262 if st else 32)}</div>'
def art(id,pg,a,cor,t,s="",**k): Q.append(dict(id=id,H=1350,dur=6,sc=[dict(tp="arte",a=a,cor=cor,t=t,s=s,pg=pg,**k)]))
def foto(id,pg,f,cor,t,s="",**k): Q.append(dict(id=id,H=1350,dur=0,sc=[dict(tp="foto",f=f,cor=cor,t=t,s=s,pg=pg,**k)]))
def corte(id,pg,f,cor,t,s="",**k): Q.append(dict(id=id,H=1350,dur=6,sc=[dict(tp="corte",f=f,cor=cor,t=t,s=s,pg=pg,**k)]))
KIKA="Em recesso até 3/1, com a Kika no site para dúvidas e agendamentos. De volta em 4 de janeiro."
def fecho(id,pg,t,casa,share,cs,kika=KIKA,pill="kncasadeintegracao.com · link na bio"):
    A,B,C_,D,bd=cs
    b=svg(c(0,0,250,A)+c(1080,60,165,B)+c(1080,1350,190,C_)+c(0,1300,130,D))+f'''<div style="position:absolute;left:76px;right:76px;top:150px;text-align:center"><h1 style="font-size:76px;color:{PT};max-width:780px;margin:0 auto">{t}</h1><div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:30px">{its}</div><div style="height:350px;margin-top:26px;border-radius:30px;border:10px solid {bd};background:url(file://{REPO}/fotos/{casa}) 50% 55%/cover"></div>
<div style="font-size:27px;line-height:1.42;font-weight:600;color:{MA};margin-top:20px">{kika}<br><b style="color:#B83A1C">{share}</b></div><div class="tag" style="background:{PT};color:{CR};margin-top:16px">{pill}</div><div style="font:italic 600 28px CG;color:{MA};margin-top:12px">Cuidar de pessoas. Formar profissionais. Transformar realidades.</div><div style="font-size:18px;font-weight:500;color:{MA};margin-top:4px">© 2026 KN Casa de Integração®. Todos os direitos reservados.</div></div>'''
    Q.append(dict(id=id,H=1350,dur=0,sc=[dict(html=f'<div id="s0" class="scn" style="background:{CR}">{b}{seal(PT)}{foot(MA,pg)}</div>')]))
def fim(cor,ray,ft,t,s,cta,ret=False,fs=96):
    w,h=(620,640) if ret else (900,560); ct=CR if cor!=SOL else MA
    return dict(html=lambda i:f'<div id="s{i}" class="scn" style="background:{cor}">{svg(rays(540,900,1600,18,ray,.6),1920)}<div class="tx" style="top:410px;text-align:center"><h1 style="font-size:{fs}px;color:{ct}">{t}</h1></div><div style="position:absolute;left:{540-w//2}px;top:{690 if ret else 720}px;width:{w}px;height:{h}px;border-radius:{"50%" if ret else "36px"};border:18px solid {CR};box-shadow:0 0 0 14px {SOL if cor!=SOL else CO};overflow:hidden"><div data-zoom style="position:absolute;inset:0;background:url(file://{REPO}/fotos/{ft}) 50% 50%/cover"></div></div><div class="tx" style="top:1385px;text-align:center"><div class="s" style="font-size:38px;color:{ct}">{s}</div><div class="tag pul" style="background:{SOL if cor!=SOL else PT};color:{MA if cor!=SOL else CR};font-size:36px;margin-top:26px">{cta}</div></div>{seal(ct,276)}{foot(ct,"",190)}</div>')
def story(id,cor,ray,img,k,cta,ct=CR,pill=(SOL,MA),reel=False):
    h=f'<div id="s0" class="scn" style="background:{cor}">{svg(rays(540,900,1600,18,ray,.7)+conf(sum(map(ord,id)),[SOL,CR,RO,CO if cor!=CO else PT],26,360,1560),1920)}<div class="tx" style="top:372px;text-align:center"><h1 style="font-size:92px;color:{ct}">{k}</h1></div><div style="position:absolute;left:170px;top:520px;width:740px;height:{925 if not reel else 987}px;border-radius:36px;border:14px solid {CR};background:url(file://{OUT}/{img}.jpg) 50% 50%/cover;box-shadow:0 26px 50px rgba(50,15,0,.3)" class="bal"></div><div style="position:absolute;top:1545px;left:0;right:0;text-align:center"><span class="tag pul" style="background:{pill[0]};color:{pill[1]};font-size:42px;padding:22px 56px">{cta}</span></div>{seal(ct,270)}{foot(ct,"",190)}</div>'
    Q.append(dict(id=id,H=1920,dur=6,sc=[dict(html=h)]))
# QUARTA
Q.append(dict(id="qua_reels",H=1920,dur=24,mus="music.py",sc=[dict(a=0,capa="qua_reels_capa"),
 dict(a=4.2,tp="arte",art=1,**{"cor":(SOL,CR,PT,CR),"raio":"#FFCF62","t":"O celular descansa <i>no cestinho.</i>","s":"E a conversa acorda.","nm":"basket"}),
 dict(a=8.2,tp="foto",f="4261791",pos="68% 50%",cor=(CO,CO,CO,CR),fio=SOL,t="Dá tempo de…",lst=["cozinhar sem pressa","ouvir a história até o fim","rir da mesma piada de sempre"]),
 dict(a=13,tp="arte",nm="toast",cor=(TQ,CR,BE,CR),raio="#35B3B1",t="Um brinde a quem veio <i>e a quem está chegando.</i>",fs=100),
 dict(a=17,tp="foto",f="3811108",pos="55% 50%",cor=(PT,PT,SOL,MA),fio=CO,t="Presença é olhar <i>para quem está ali.</i>"),
 dict(a=20.6,**fim(PT,TQ,"casa-3.jpg","Um lugar para ser <i>escutado com calma</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio"))]))
story("qua_story",SOL,"#FFCF62","qua_reels_capa","Reels novo","Assistir",MA,(PT,CR),True)
# QUINTA 12h30
art("qui_c02","2/7","basket",(SOL,CR,PT,CR),"Um cestinho <i>para os celulares.</i>","Antes, uma foto com todo mundo. Depois, eles descansam até a sobremesa.",n=1,raio="#FFCF62")
art("qui_c03","3/7","music",(BE,RO,CO,CR),"Uma música que todos <i>saibam cantar.</i>","Vale desafinar. O mais velho da casa escolhe a primeira.",n=2,raio="#B53A62",fs=92)
art("qui_c04","4/7","lights",(PT,"#12757A",SOL,MA),"Uma alegria do ano <i>contada por cada um.</i>","Pequena ou grande. Quem escuta bate palmas.",n=3,fs=88)
foto("qui_c05","5/7","5082874",(CR,CR,BE,CR),"Uma tarefa <i>para cada criança.</i>","Dobrar os guardanapos, enfeitar os biscoitos, avisar que a sobremesa chegou.",n=4,pos="30% 50%",sc=PT,fio=SOL)
art("qui_c06","6/7","toast",(TQ,CR,CO,CR),"Um brinde <i>a quem cozinhou.</i>","De pé, com palmas e com pedido de receita.",n=5,raio="#35B3B1")
fecho("qui_c07","7/7","Uma linda noite <i>para você e para os seus</i>","casa-1.jpg","Mande para quem vai estar na mesma ceia.",(CO,TQ,SOL,BE,CO))
# QUINTA 19h30
art("inv_c02","2/6","toys",(PT,CR,BE,CR),"O tempo <i>de brincar junto.</i>","Sentar no chão e entrar na brincadeira é um presente e tanto.",n=1,raio="#12757A")
corte("inv_c03","3/6","35842212",(TQ,SOL,PT,CR),"O orgulho <i>de ter ajudado.</i>","O biscoito torto que elas fizeram é o mais bonito da mesa.",n=2,raio="#35B3B1",w=560,x=270,y=16,cc=CO)
art("inv_c04","4/6","hammock",(RO,"",CO,CR),"O descanso entre <i>uma festa e outra.</i>","Sono, colo e um pouco de sossego deixam a alegria durar mais.",n=3,sc=BE)
art("inv_c05","5/6","hug",(SOL,CR,BE,CR),"A certeza de que <i>são queridas.</i>","Se quiser conversar sobre os seus filhos, a KN faz orientação a pais e atende crianças e adolescentes.",n=4,raio="#FFCF62",nc=TQ,fs=90)
fecho("inv_c06","6/6","Em janeiro, <i>a gente se encontra</i>","casa-5.jpg","Mande para quem tem criança por perto neste Natal.",(TQ,CO,SOL,BE,TQ),"Em recesso até 3/1, e a Kika, nossa assistente virtual, agenda para janeiro. De volta em 4 de janeiro.","Kika no WhatsApp: (11) 91201-6881")
story("inv_story",CO,"#F0693F","inv_c01","Post novo no feed","Ver o post")
# SEXTA 00h10
Q.append(dict(id="noi_reels",H=1920,dur=34,mus="music_festa.py",sc=[dict(a=0,capa="noi_reels_capa"),
 dict(a=4,tp="arte",nm="lights",cor=(PT,"#12757A",SOL,MA),t="Lá fora, <i>as luzes se acenderam.</i>"),
 dict(a=8,tp="arte",nm="luz",cor=(RO,"",CO,CR),sc=BE,t="E, aqui dentro <i>da gente, também.</i>"),
 dict(a=12,tp="corte",f="32058716",cor=(SOL,CO,BE,CR),raio="#FFCF62",w=640,x=220,y=20,cc=BE,t="Um abraço diz tudo <i>sem usar palavras.</i>",fs=104),
 dict(a=16,tp="arte",nm="pulso",cor=(BE,CR,PT,CR),raio="#B53A62",t="De um coração <i>para o outro:</i>",lst=["que bom que você veio","eu senti a sua falta","conte comigo"]),
 dict(a=22,tp="foto",f="4473314",pos="50% 40%",cor=(SOL,SOL,SOL,MA),fio=CO,t="Hoje, abrace <i>um pouco mais.</i>",s="E demore um pouco para soltar."),
 dict(a=26,tp="arte",nm="people",cor=(TQ,CR,CO,CR),raio="#35B3B1",t="Que essa luz fique acesa <i>o ano inteiro.</i>"),
 dict(a=30,**fim(BE,CO,"katheryne.jpg","Feliz Natal, <i>com afeto!</i>","Somos a KN Casa de Integração®<br>Saúde e educação na Mooca/SP e online","Venha conhecer a gente · link na bio",True))]))
Q.append(dict(id="sex_story",H=1920,dur=6,sc=[dict(tp="arte",nm="tree",cor=(CO,CR,PT,CR),raio="#F0693F",t="Feliz <i>Natal!</i>",s="Com carinho, de toda a KN Casa de Integração®.",fs=170)]))
# SÁBADO
Q.append(dict(id="sab_story1",H=1920,dur=6,sc=[dict(tp="arte",nm="lights",cor=(BE,"#C43A63",SOL,MA),k="Pergunta da semana",t="Qual foi o momento <i>mais gostoso do seu Natal?</i>",s="Responda por mensagem. Eu leio todas, com carinho.",fs=74)]))
Q.append(dict(id="sab_story2",H=1920,dur=6,sc=[fim(TQ,"#35B3B1","casa-3.jpg","Janeiro já tem horários. <i>Reserve o seu</i>","KN Casa de Integração® · Mooca/SP e online","Link na bio",fs=82)]))
# DOMINGO
art("dom_c02","2/5","tree",(CO,CR,PT,CR),"“Cada pessoa que chega <i>acende uma luz.</i>”",raio="#F0693F")
art("dom_c03","3/5","people",(SOL,CR,BE,CR),"“Família é também <i>quem a gente escolhe.</i>”",raio="#FFCF62")
art("dom_c04","4/5","cups",(PT,SOL,CO,CR),"“Presença é olhar <i>para quem está ali.</i>”",raio=TQ)
fecho("dom_c05","5/5","Que venha um ano <i>cheio de encontros</i>","casa-8.jpg","Mande para quem esteve com você neste Natal.",(BE,TQ,CO,SOL,BE))
story("dom_story",PT,TQ,"dom_c01","Post novo no feed","Ver o post")
R="""window.go=function(t){TM.forEach((a,i)=>{const e=document.getElementById('s'+i),b=TM[i+1]??1e9,u=t-a,v=u>=0&&t<b+.45;e.style.display=v?'':'none';if(!v)return;e.style.zIndex=i;const q=i?Math.min(1,u/.45):1;e.style.clipPath=i&&q<1?`circle(${(q*q*(3-2*q)*118).toFixed(1)}% at 50% 45%)`:'none';
e.querySelectorAll('[data-art]').forEach(x=>{window.HC=x.dataset.hc;x.innerHTML=art(x.dataset.art,u+.6)});e.querySelectorAll('[data-zoom]').forEach(x=>x.style.transform='scale('+(1.02+.012*u)+')');
e.querySelectorAll('[data-li]').forEach((x,j)=>{const q=ez((u-.7-j*.55)/.5);x.style.opacity=q;x.style.transform='translateY('+30*(1-q)+'px)'});if(i){const x=e.querySelector('[data-tx] h1');if(x)x.style.transform='translateY('+30*(1-ez((u-.2)/.7))+'px)'}});
document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000})}"""
if __name__=="__main__":
    only=sys.argv[1:]; FR=os.environ.get("FRAME"); here=REPO+"/tools/pecas/"
    with sync_playwright() as pw:
        br=pw.chromium.launch(args=["--allow-file-access-from-files"])
        for d in Q:
            if only and d["id"] not in only: continue
            H=d["H"]; h=""
            for i,s in enumerate(d["sc"]):
                if "nm" in s: s["a_"]=s.get("a"); s=dict(s,a=s["nm"])
                h+=(s["html"](i) if callable(s["html"]) else s["html"]) if "html" in s else cena(s,H,i)
            TM=[s.get("a_",s.get("a",0)) if not isinstance(s.get("a"),str) else 0 for s in d["sc"]]
            f=f"{S}/build/html/w_{d['id']}.html"; open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{h}<script>{JS};const TM={[x or 0 for x in TM]};{R};go(0)</script>')
            pg=br.new_page(viewport=dict(width=1080,height=H)); er=[]; pg.on("pageerror",lambda e:er.append(str(e))); pg.goto("file://"+f); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            for j,a in enumerate(TM if FR or not d["dur"] else [0]): pg.evaluate("t=>go(t)",(a or 0)+2.6); pg.screenshot(path=f"{OUT}/{d['id']}{'_f%d'%j if len(TM)>1 else ''}.jpg",type="jpeg",quality=93)
            if d["dur"] and not FR:
                au=[]
                if d.get("mus"): subprocess.run([sys.executable,here+d["mus"],f"{S}/{d['id']}.wav",str(d["dur"])],check=True); au=["-i",f"{S}/{d['id']}.wav","-c:a","aac","-b:a","160k","-shortest"]
                pr=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-",*au,"-c:v","libx264","-preset","fast","-crf","20","-vf","scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",f"{OUT}/{d['id']}.mp4"],stdin=subprocess.PIPE)
                for i in range(int(d["dur"]*30)): pg.evaluate("t=>go(t)",i/30); pr.stdin.write(pg.screenshot(type="jpeg",quality=92))
                pr.stdin.close(); assert pr.wait()==0
            pg.close(); print("ok",d["id"],er[:1],flush=True)
