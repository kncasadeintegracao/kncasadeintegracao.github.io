import sys,os,subprocess
args=sys.argv[1:];sys.argv=[sys.argv[0]]
from vivo import *
import semana as W, organico as O, exp as EX
import vivo
from playwright.sync_api import sync_playwright
JS=open(f"{S}/arte_v2.js").read()
# peças da semana que ainda não saíram (texto e horário iguais)
keep=["qui_c02","qui_c03","qui_c04","qui_c05","qui_c06","qui_c07","inv_c02","inv_c03","inv_c04","inv_c05","inv_c06","inv_story","noi_reels","sex_story","sab_story1","sab_story2","dom_c02","dom_c03","dom_c04","dom_c05","dom_story"]
Q=[d for d in W.Q if d["id"] in keep]
for c in ["qui_c01","inv_c01","dom_c01"]:Q.insert(0,dict(id=c,H=1350,dur=0,sc=[dict(capa=c)]))
Q.insert(0,dict(id="noi_reels_capa",H=1920,dur=0,sc=[dict(capa="noi_reels_capa")]))
W.story("qua_story",SOL,"#FFCF62","exp_capa","Reels novo","Assistir",MA,(PT,CR),True);Q.append(W.Q[-1])
if args:Q=[d for d in Q if d["id"] in args]
def tm(d):return [s.get("a_",s.get("a",0)) if not isinstance(s.get("a"),str) else 0 for s in d["sc"]]
with sync_playwright() as pw:
    br=pw.chromium.launch(args=["--allow-file-access-from-files"])
    for n,d in enumerate(Q):
        H=d["H"];h=""
        for i,s in enumerate(d["sc"]):
            if "nm" in s:s["a_"]=s.get("a");s=dict(s,a=s["nm"])
            x=(s["html"](i) if callable(s["html"]) else s["html"]) if "html" in s else W.cena(s,H,i)
            h+=O.org(x,seed=n*7+i)
        T=[x or 0 for x in tm(d)]
        f=f"{S}/build/html/o_{d['id']}.html";open(f,"w").write(f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}{O.CSSX}.scn{{position:absolute;inset:0;overflow:hidden;width:1080px;height:{H}px}}</style><body style="width:1080px;height:{H}px">{EX.DEFS}{h}<script>{JS};const TM={T};{W.R};go(0)</script>')
        pg=br.new_page(viewport=dict(width=1080,height=H));er=[];pg.on("pageerror",lambda e:er.append(str(e)));pg.goto("file://"+f);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(1200)
        os.makedirs(f"{S}/o",exist_ok=True)
        for j,a in enumerate(T if os.environ.get("FRAME") or not d["dur"] else [0]):pg.evaluate("t=>go(t)",a+2.8);pg.screenshot(path=f"{S}/o/{d['id']}{'_f%d'%j if len(T)>1 and os.environ.get('FRAME') else ''}.jpg",type="jpeg",quality=93)
        if d["dur"] and not os.environ.get("FRAME"):
            pr=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-","-c:v","libx264","-preset","fast","-crf","20","-vf","scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",f"{S}/o/{d['id']}.mp4"],stdin=subprocess.PIPE)
            for i in range(int(d["dur"]*30)):pg.evaluate("t=>go(t)",i/30);pr.stdin.write(pg.screenshot(type="jpeg",quality=92))
            pr.stdin.close();assert pr.wait()==0
        pg.close();print("ok",d["id"],er[:1],flush=True)
