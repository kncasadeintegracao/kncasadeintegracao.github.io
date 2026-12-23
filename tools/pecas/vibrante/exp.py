# Reels experimental (23/12): degradês, rabiscos, geometria, duotone e fotos criativas
import sys,os,subprocess,math,random
sys.argv=[sys.argv[0]]
import semana as W
from vivo import *
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v2.js").read();F2=f"file://{S}/fotos2/";H=1920
FRA="#A3234E"
EXTRA="""
@keyframes grow{to{background-size:100% 52%}}
@keyframes draw{from{stroke-dashoffset:var(--L)}to{stroke-dashoffset:0}}
@keyframes flow{0%{background-position:0% 0%}50%{background-position:100% 60%}100%{background-position:0% 0%}}
@keyframes flt{0%,100%{transform:translate(0,0) rotate(0)}50%{transform:translate(14px,-22px) rotate(8deg)}}
@keyframes pop{0%{transform:scale(0) rotate(-12deg)}70%{transform:scale(1.08) rotate(3deg)}100%{transform:scale(1) rotate(var(--r,0deg))}}
.mesh{position:absolute;inset:0;background-size:180% 180%;animation:flow 10s ease-in-out infinite}
.grain{position:absolute;inset:0;mix-blend-mode:overlay;opacity:.22;pointer-events:none}
.flt{transform-box:fill-box;transform-origin:center;animation:flt 5s ease-in-out infinite}
.dr{stroke-dasharray:var(--L);animation:draw 1.4s cubic-bezier(.6,0,.2,1) both}
.tagx{display:inline-block;font-weight:700;font-size:40px;padding:18px 34px;border-radius:14px;animation:pop .6s both;box-shadow:6px 6px 0 #4E2D0C}
.hl{position:relative;z-index:0;white-space:nowrap}.hl svg{position:absolute;left:-4%;width:108%;z-index:-1}
"""
DEFS='''<svg width="0" height="0" style="position:absolute"><defs>
<filter id="rough" x="-20%" y="-300%" width="140%" height="700%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="12"/></filter>
<filter id="rough2" x="-20%" y="-300%" width="140%" height="700%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="8"/><feDisplacementMap in="SourceGraphic" scale="7"/></filter>
<filter id="duoF"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="table" tableValues=".64 .99"/><feFuncG type="table" tableValues=".14 .80"/><feFuncB type="table" tableValues=".31 .74"/></feComponentTransfer></filter>
<filter id="duoP"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="table" tableValues=".05 1"/><feFuncG type="table" tableValues=".37 .79"/><feFuncB type="table" tableValues=".39 .18"/></feComponentTransfer></filter>
<filter id="noise"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 1.3 -.2"/></filter>
</defs></svg>'''
def mesh(base,spots):return f'<div class="mesh" style="background:{",".join(f"radial-gradient(circle at {x}% {y}%,{c} 0,transparent {r}%)" for x,y,c,r in spots)},{base}"></div>'
GRAIN=f'<svg class="grain" width="1080" height="{H}"><rect width="1080" height="{H}" filter="url(#noise)"/></svg>'
def memphis(seed,cols,n,y0,y1,avoid=None):
    q=random.Random(seed);o=""
    for i in range(n):
        x,y=q.uniform(40,1040),q.uniform(y0,y1)
        if avoid and avoid[0]<x<avoid[2] and avoid[1]<y<avoid[3]:continue
        f=q.choice(cols);k=i%6;d=f'style="animation-delay:-{q.uniform(0,5):.1f}s"'
        sh=[f'<circle cx="{x}" cy="{y}" r="{q.uniform(18,34):.0f}" fill="none" stroke="{f}" stroke-width="9"/>',
            f'<path d="M{x-28} {y+22}L{x} {y-26}L{x+28} {y+22}Z" fill="{f}"/>',
            f'<path d="M{x-50} {y}q12.5 -22 25 0t25 0t25 0t25 0" fill="none" stroke="{f}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M{x-22} {y}H{x+22}M{x} {y-22}V{y+22}" stroke="{f}" stroke-width="10" stroke-linecap="round"/>',
            "".join(f'<circle cx="{x+a*22}" cy="{y+b*22}" r="5" fill="{f}"/>' for a in range(3) for b in range(3)),
            f'<path d="M{x-30} {y+15}A30 30 0 0 1 {x+30} {y+15}Z" fill="{f}"/>'][k]
        o+=f'<g class="flt" {d}>{sh}</g>'
    return o
def scrib(d,col,w,L,delay,flt="rough2",extra=""):return f'<path class="dr" d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" filter="url(#{flt})" style="--L:{L};animation-delay:{delay}s" {extra}/>'
def loop(cx,cy,rx,ry,col,w,delay):
    pts=[];
    for i in range(0,400,8):
        a=i/360*2*math.pi;rr=1+.05*math.sin(a*3);pts.append(f"{cx+rx*rr*math.cos(a-1.2):.0f} {cy+ry*rr*math.sin(a-1.2):.0f}")
    return scrib("M"+"L".join(pts),col,w,int(2*math.pi*max(rx,ry)*1.2),delay)
def blobclip(cx,cy,R,seed):
    q=random.Random(seed);pts=[]
    for i in range(10):
        a=i/10*2*math.pi;r=R*q.uniform(.86,1.08);pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    d=f"M{(pts[0][0]+pts[-1][0])/2:.0f} {(pts[0][1]+pts[-1][1])/2:.0f}"
    for i in range(10):
        p=pts[i];n=pts[(i+1)%10];d+=f"Q{p[0]:.0f} {p[1]:.0f} {(p[0]+n[0])/2:.0f} {(p[1]+n[1])/2:.0f}"
    return d+"Z"
def brush(col):
    import urllib.parse
    d="M6 22C40 10 90 14 140 9S250 6 300 11S370 8 396 16C399 26 392 34 396 44C330 52 260 47 200 53S90 50 40 54S8 48 4 40C2 33 7 29 6 22Z"
    sv='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 60" preserveAspectRatio="none"><path d="'+d+'" fill="'+col+'"/></svg>'
    return "url(&apos;data:image/svg+xml,"+urllib.parse.quote(sv)+"&apos;)"
def hl(word,col,delay,thick=0):return f'<span style="background:{brush(col)} no-repeat 0 92%/0% 52%;animation:grow .8s cubic-bezier(.6,0,.2,1) {delay}s forwards;padding:0 .08em;white-space:nowrap">{word}</span>'
def under(word,col,delay):return f'<span class="hl">{word}<svg viewBox="0 0 400 40" preserveAspectRatio="none" style="bottom:-.28em;height:.32em">{scrib("M6 22C120 8 250 36 394 14",col,9,420,delay)}</svg></span>'
def titulo(top,html,ct,fs=104,sub="",subc=None):return f'<div class="tx" data-tx style="top:{top}px;text-align:center"><h1 style="color:{ct};font-size:{fs}px">{html}</h1>'+(f'<div class="s" style="color:{subc or ct};margin-top:26px;font-size:42px">{sub}</div>' if sub else "")+"</div>"
def scene(i,a,bg,body):return f'<div id="s{i}" class="scn" style="background:{bg}">{body}{GRAIN}{seal(CR if bg!=SOL else MA,276)}{foot(CR if bg!=SOL else MA,"",262)}</div>'
TM=[0,4.2,8.2,13,17,20.6]
S0=scene(0,0,FRA,mesh(FRA,[(15,12,CO,55),(85,25,"#F06A8E",50),(70,80,SOL,45),(10,85,"#C43A63",50)])
 +svg(memphis(1,[SOL,CR,TQ,RO],26,330,1250,(150,380,930,1180)),H)
 +f'<svg class="a" width="1080" height="{H}"><defs><clipPath id="b0"><path d="{blobclip(540,770,370,4)}"/></clipPath></defs><path d="{blobclip(570,800,380,4)}" fill="{SOL}"/><g clip-path="url(#b0)"><image href="{F2}3757999.jpg" x="110" y="330" width="900" height="900" preserveAspectRatio="xMidYMid slice"/></g>{loop(540,770,420,410,CR,8,.2)}</svg>'
 +titulo(1230,f"Neste Natal, eu quero estar à {hl('mesa de verdade.',CO,.6)}",CR,100))
S1=scene(1,4.2,PT,mesh(PT,[(20,20,TQ,55),(80,35,"#12757A",50),(50,90,"#0A4A4E",60),(90,85,SOL,30)])
 +svg(memphis(2,[SOL,RO,"#7FD0CF",CR],24,330,1200,(170,400,910,1150)),H)
 +f'<div data-art="basket" data-hc="{CR}" style="position:absolute;left:0;width:1080px;height:760px;top:400px;filter:url(#rough)"></div>'
 +svg(scrib("M820 470c40-30 80-10 60 30s-60 40-40 80",SOL,9,320,4.8)+scrib("M200 560l70-20M210 610l80 0M205 660l70 20",CR,10,300,5.1),H)
 +titulo(1210,f"O celular descansa {hl('no cestinho.',CO,4.9)}",CR,104,"E a conversa acorda.",SOL))
lst="".join(f'<div class="tagx" style="background:{b};color:{c};--r:{r}deg;animation-delay:{8.9+j*.55}s;margin-top:18px">{t}</div><br>' for j,(t,b,c,r) in enumerate((("cozinhar sem pressa",SOL,MA,-3),("ouvir a história até o fim",CR,FRA,2),("rir da mesma piada de sempre",RO,MA,-2))))
S2=scene(2,8.2,CO,mesh(CO,[(10,10,"#F28A3C",50),(90,20,FRA,45),(60,70,"#FF7A59",55),(20,95,SOL,35)])
 +f'<svg class="a" width="1080" height="{H}"><defs><clipPath id="b2"><rect x="120" y="380" width="840" height="640" rx="320"/></clipPath></defs><circle cx="900" cy="420" r="120" fill="{SOL}"/><path d="M90 1060A120 120 0 0 1 330 1060Z" fill="{TQ}"/><g clip-path="url(#b2)"><image href="{F2}5738245.jpg" x="120" y="380" width="840" height="640" preserveAspectRatio="xMidYMid slice"/></g>{scrib("M130 360C300 330 700 340 950 372",CR,9,840,8.4)}</svg>'
 +svg(memphis(3,[SOL,CR,TQ],14,1080,1600,(120,1080,960,1620)),H)
 +f'<div class="tx" style="top:1090px;text-align:center"><h1 style="color:{CR};font-size:96px">Dá tempo de…</h1><div style="margin-top:14px">{lst}</div></div>')
S3=scene(3,13,SOL,mesh(SOL,[(15,15,"#FFD86E",50),(85,15,"#F4872B",45),(50,60,"#FFE7A8",40),(80,90,RO,45),(10,80,"#F4872B",40)])
 +svg(memphis(4,[FRA,PT,CO,CR],26,330,1220,(170,400,910,1150)),H)
 +f'<div data-art="toast" data-hc="{CR}" style="position:absolute;left:0;width:1080px;height:760px;top:400px;filter:url(#rough)"></div>'
 +svg(loop(540,760,330,330,FRA,9,13.3),H)
 +titulo(1220,f"Um brinde a quem veio e a quem está {under('chegando.',FRA,13.8)}",MA,100))
S4=scene(4,17,FRA,mesh(FRA,[(80,15,"#F06A8E",50),(15,40,CO,45),(60,95,SOL,35)])
 +f'<svg class="a" width="1080" height="{H}"><defs><clipPath id="b4"><path d="M210 1160V750A330 330 0 0 1 870 750V1160Z"/></clipPath></defs><path d="M170 1190V750A370 370 0 0 1 910 750V1190Z" fill="{RO}"/><g clip-path="url(#b4)"><image href="{F2}11923466.jpg" x="210" y="420" width="660" height="740" preserveAspectRatio="xMidYMid slice" filter="url(#duoF)"/></g>{memphis(5,[SOL,CR,TQ],12,360,1250,(130,380,950,1210))}</svg>'
 +titulo(1240,f"Presença é {hl('olhar',CO,17.5)} para quem está ali.",CR,104))
S5=scene(5,20.6,PT,mesh(PT,[(85,10,TQ,50),(10,60,"#12757A",50),(70,95,SOL,30)])
 +f'<svg class="a" width="1080" height="{H}"><rect x="150" y="660" width="780" height="560" rx="44" fill="{SOL}" transform="rotate(-3 540 940)"/><defs><clipPath id="b5"><rect x="170" y="680" width="740" height="520" rx="36"/></clipPath></defs><g clip-path="url(#b5)"><image href="file://{REPO}/fotos/casa-3.jpg" x="170" y="680" width="740" height="520" preserveAspectRatio="xMidYMid slice"/></g>{memphis(6,[SOL,RO,CR],10,560,640,(0,0,0,0))+memphis(7,[SOL,RO,CR],8,1520,1640,(0,0,0,0))}</svg>'
 +titulo(400,f"Um lugar para ser {hl('escutado com calma',CO,21)}",CR,96)
 +f'<div class="tx" style="top:1300px;text-align:center"><div class="s" style="font-size:38px;color:{CR}">KN Casa de Integração® · Mooca/SP e online</div><div class="tagx" style="background:{SOL};color:{MA};margin-top:26px;animation-delay:21.2s">Para agendar, link na bio</div></div>')
CAPA=S0.replace('id="s0"','id="c0"')
def html(body,tm):return f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{EXTRA}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{DEFS}{body}<script>{JS};const TM={tm};{W.R};go(0)</script>'
if __name__=="__main__":
    with sync_playwright() as pw:
        br=pw.chromium.launch(args=["--allow-file-access-from-files"]);pg=br.new_page(viewport=dict(width=1080,height=H));er=[];pg.on("pageerror",lambda e:er.append(str(e)))
        f=f"{S}/build/html/exp.html";open(f,"w").write(html(S0+S1+S2+S3+S4+S5,TM));pg.goto("file://"+f);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(500)
        for j,a in enumerate(TM):pg.evaluate("t=>go(t)",a+3.3);pg.screenshot(path=f"{OUT}/exp_f{j}.jpg",type="jpeg",quality=92)
        pg.evaluate("t=>go(t)",3.5);pg.screenshot(path=f"{OUT}/exp_capa.jpg",type="jpeg",quality=93);print(er)
        if os.environ.get("VIDEO"):
            pr=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-","-i","/tmp/kn_work/mus/banda.wav","-map","0:v","-map","1:a","-c:v","libx264","-preset","fast","-crf","20","-vf","scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-af","loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",f"{OUT}/exp_reels.mp4"],stdin=subprocess.PIPE)
            for i in range(24*30):pg.evaluate("t=>go(t)",i/30);pr.stdin.write(pg.screenshot(type="jpeg",quality=92))
            pr.stdin.close();assert pr.wait()==0
    