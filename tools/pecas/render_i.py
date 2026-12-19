# Modelos claros (pedido da Dra. Katheryne em 19/12/2026): fotos com luz do dia, sem filtro escuro por cima, e ilustrações próprias em movimento (arte.js).
# Uso: KN_WORK=... OUTDIR=out_i python3 render_i.py [ids...]   (FRAME=1 gera só um quadro de cada vídeo, para conferência)
import sys, os, subprocess, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_i import pieces, S, CR
from playwright.sync_api import sync_playwright
OUT = S + "/" + os.environ.get("OUTDIR", "out_i"); os.makedirs(OUT, exist_ok=True); os.makedirs(S + "/build/html", exist_ok=True)
JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "arte.js")).read()
LOGO = f"file://{S}/logo_green.png"
def ff(n, w, st, pk):
    return f"@font-face{{font-family:{n};src:url('file://{S}/fonts/fontsource-{pk}-5.3.0/files/{pk}-latin-{w}-{st}.woff2');font-weight:{w};font-style:{st}}}"
FONT = "".join(ff("CG", w, s, "cormorant-garamond") for w in (500, 600, 700) for s in ("normal", "italic")) + "".join(ff("MS", w, "normal", "montserrat") for w in (400, 500, 600, 700))
CSS = """*{box-sizing:border-box;margin:0;padding:0}html,body{overflow:hidden}body{font-family:MS;position:relative;-webkit-font-smoothing:antialiased}
.scn{position:absolute;inset:0;overflow:hidden}.seal{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:18px;color:#1F5558}
.seal img{height:58px}.seal .bar{width:2px;height:50px;background:#1F5558;opacity:.5}.seal .sn{font:600 29px/1.1 CG}.seal .sc{font-size:17px;letter-spacing:.04em;margin-top:3px}
.foot{position:absolute;bottom:34px;left:0;right:0;text-align:center;font-size:20px;letter-spacing:.06em;opacity:.8}.foot .pg{position:absolute;right:56px}
.k{font-size:24px;font-weight:600;letter-spacing:.16em;text-transform:uppercase}.t{font-family:CG;font-weight:600;line-height:1.04;text-wrap:balance}.t i{font-weight:500}
.s{line-height:1.42;text-wrap:pretty;font-weight:500}.pill{display:inline-block;padding:22px 52px;border-radius:99px;font-weight:600;font-size:32px;background:#1F5558;color:#fff}
.num{width:92px;height:92px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 56px CG;color:#fff;position:absolute}
.lst{display:flex;flex-direction:column;gap:20px;font-size:42px;font-weight:600}.lst div{padding:20px 40px;border-radius:99px;background:#FFFDF8;color:#1F5558;box-shadow:0 8px 24px rgba(78,45,12,.10)}
.ph{position:absolute;inset:0}.txt{position:absolute;left:84px;right:84px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}"""
def seal(y): return f'<div class="seal" style="top:{y}px"><img src="{LOGO}"><span class="bar"></span><div><div class="sn">Katheryne Solange Muniz Nazer – RT</div><div class="sc">Psicóloga · Neuropsicóloga · CRP 06/117.713</div></div></div>'
def foot(p, pg=""): return f'<div class="foot" style="color:{p["fg"]}">@kncasadeintegracao · www.kncasadeintegracao.com<span class="pg">{pg}</span></div>'
def scene(d, i, W, H):
    p = d["pal"]; st = H > 1500; kind = d["tpl"]; y0 = 190 if st else 132
    bg = f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,#FFFDF8 0%,{p["bg"]} 70%)"></div>'
    tx = lambda top, bot, fs, extra="": f"""<div class="txt" style="top:{top}px;bottom:{bot}px;gap:{26 if st else 18}px">
      {f'<div class="num" style="position:static;flex:none;width:78px;height:78px;font-size:48px;background:{p["ac"]}">{d["num"]}</div>' if d.get("num") and kind=="art" else ""}{f'<div class="k" style="color:{p["ac"]}">{d["k"]}</div>' if d.get("k") else ""}<div class="t" style="font-size:{fs}px;color:{p["fg"]}">{d["t"]}</div>
      {f'<div class="s" style="font-size:{40 if st else 33}px;color:{p["sub"]}">{d["s"]}</div>' if d.get("s") else ""}
      {f'<div class="lst">{"".join(f"<div>{x}</div>" for x in d["lst"])}</div>' if d.get("lst") else ""}
      {f'<div class="k" style="color:{p["ac"]};letter-spacing:.06em;text-transform:none;font-size:27px">{d["cta"]}</div>' if d.get("cta") and kind!="story" else ""}{extra}</div>"""
    num = lambda x, y: f'<div class="num" style="left:{x}px;top:{y}px;background:{p["ac"]}">{d["num"]}</div>' if d.get("num") else ""
    if kind == "photo":
        ph = 960 if st else 730; e = y0 + ph
        body = f"""<div style="position:absolute;top:{y0}px;left:0;right:0;height:{ph}px;overflow:hidden"><div class="ph" data-zoom style="background:url('file://{d['photo']}') {d.get('pos','50% 50%')}/cover"></div></div>
        <svg width="{W}" height="130" viewBox="0 0 1080 130" style="position:absolute;top:{e-112}px"><path data-wave d="" fill="#D9B86E" transform="translate(0 -12)"/><path data-wave d="" fill="{p['soft']}"/></svg>
        <div style="position:absolute;top:{e+16}px;left:0;right:0;bottom:0;background:{p['soft']}"></div>{num(494, e-104)}"""
        body += tx(e + (14 if not d.get("num") else 22), 330 if st else 84, d.get("fs", (96 if not d.get("lst") else 72) if st else 80))
    elif kind == "art":
        h = 820 if st else 700; top = 330 if st else 140
        rt = f'<div style="position:absolute;left:260px;top:{top+120}px;width:560px;height:560px;border-radius:50%;overflow:hidden"><div class="ph" data-zoom style="background:url(\'file://{d["photo"]}\') 50% 50%/cover"></div></div>' if d.get("photo") else ""
        body = bg + rt + f'<div data-art="{d["art"]}" style="position:absolute;left:0;width:{W}px;top:{top}px;height:{760 if st else h}px"></div>' + tx(top + (790 if st else h + 14), 330 if st else 84, d.get("fs", 100 if st else 82))
    elif kind == "story":
        body = bg + f"""<div data-art="strand" style="position:absolute;left:0;top:170px;width:1080px;height:760px;"></div>
        <div style="position:absolute;top:640px;left:140px;right:140px;height:890px;border-radius:400px 400px 40px 40px;overflow:hidden;border:14px solid #FFFDF8;box-shadow:0 30px 70px rgba(78,45,12,.18)"><div class="ph" data-zoom style="background:url('file://{d['photo']}') {d.get('pos','50% 50%')}/cover"></div></div>
        <div style="position:absolute;top:1575px;left:0;right:0;text-align:center"><span class="pill" data-pulse>{d['cta']}</span></div>"""
        c = dict(d); d["s"] = None; body += tx(350, 1300, d.get("fs", 92)); d.update(c)
    elif kind == "closing":
        body = bg + f"""<div class="txt" style="top:56px;bottom:84px;gap:19px;justify-content:space-between"><img src="{LOGO}" style="width:210px"><div class="t" style="font-size:62px;color:#1F5558">{d['t']}</div>
        <div style="font-size:26px;line-height:1.62;color:#3F5F5C;font-weight:500">{"".join(f"<div>{x}</div>" for x in d["items"])}</div>
        <div style="width:100%;height:330px;border-radius:30px;border:10px solid #FFFDF8;background:url('file://{d['photo']}') 50% 55%/cover;box-shadow:0 18px 40px rgba(78,45,12,.14)"></div>
        <div class="s" style="font-size:27px;color:#3F5F5C">{d['s']}<br><b style="color:#8A6424">{d['share']}</b></div><div class="pill" style="padding:17px 44px;font-size:28px">kncasadeintegracao.com · link na bio</div>
        <div style="font-size:21px;line-height:1.5;color:#3F5F5C"><span style="font:600 30px CG;color:#1F5558">Katheryne Solange Muniz Nazer – RT</span><br>Psicóloga · Neuropsicóloga · CRP 06/117.713<br><i style="font:italic 600 28px CG;color:#8A6424">Cuidar de pessoas. Formar profissionais. Transformar realidades.</i><br><span style="font-size:18px">{CR}</span></div></div>"""
        return f'<div class="scn" id="s{i}">{body}{foot(p, d.get("page",""))}</div>'
    elif kind == "end":
        body = bg + f"""<div class="txt" style="top:230px;bottom:330px;gap:34px"><img src="{LOGO}" style="width:290px"><div class="t" style="font-size:88px;color:#1F5558">{d['t']}</div>
        <div style="width:{640 if d.get("retrato") else 912}px;height:{660 if d.get("retrato") else 540}px;flex:none;border-radius:400px 400px 40px 40px;border:14px solid #FFFDF8;overflow:hidden;position:relative;box-shadow:0 30px 70px rgba(78,45,12,.18)"><div class="ph" data-zoom style="background:url('file://{d['photo']}') {d.get('pos','50% 55%')}/cover"></div></div>
        <div class="s" style="font-size:36px;color:#3F5F5C">{d.get("s") or "KN Casa de Integração® · Mooca/SP e online"}<br><b style="color:#8A6424">{d.get("cta") or "Para agendar, link na bio"}</b></div></div>"""
        return f'<div class="scn" id="s{i}">{body}{foot(p)}</div>'
    top = f'<div style="position:absolute;top:0;left:0;right:0;height:{y0}px;background:#FFFDF8"></div>' if kind == "photo" else ""
    cr = f'<div style="position:absolute;bottom:10px;left:0;right:0;text-align:center;font-size:16px;opacity:.65;color:{p["fg"]}">{CR}</div>' if st and not d.get("inreel") else ""
    return f'<div class="scn" id="s{i}">{body}{top}{seal(100 if st else 38)}{foot(p, d.get("page",""))}{cr}</div>'
def build(d):
    W, H = (1080, 1350) if d["size"] == "feed" else (1080, 1920)
    sc = d.get("scenes") or [dict(d, a=0, b=99)]
    html = "".join(scene(dict(s, inreel=True) if d.get("scenes") else s, i, W, H) for i, s in enumerate(sc))
    times = [[s["a"], s["b"]] for s in sc]
    js = JS + f"""const TM={times};window.render=function(t){{TM.forEach(([a,b],i)=>{{const e=document.getElementById('s'+i),u=t-a;const vis=u>=0&&t<b+.5;e.style.display=vis?'':'none';if(!vis)return;e.style.zIndex=i;
      e.style.opacity=i?Math.min(1,u/.5):1;e.querySelectorAll('[data-art]').forEach(x=>x.innerHTML=art(x.dataset.art,u+.6));
      e.querySelectorAll('[data-zoom]').forEach(x=>x.style.transform='scale('+(1.01+.012*u)+')');e.querySelectorAll('[data-pulse]').forEach(x=>x.style.transform='scale('+(1+.03*Math.sin(u*3))+')');
      e.querySelectorAll('[data-wave]').forEach((x,j)=>{{let p='M0 130V60';for(let X=0;X<=1080;X+=30)p+='L'+X+' '+(58+26*Math.sin(X/190+u*.9+j*.5)+8*Math.sin(X/80-u*.7)).toFixed(1);x.setAttribute('d',p+'V130Z')}});
      if(TM.length>1){{e.querySelectorAll('.lst div').forEach((x,j)=>{{const q=ez((u-.6-j*.55)/.5);x.style.opacity=q;x.style.transform='translateY('+30*(1-q)+'px)'}});const x=e.querySelector('.txt .t');if(x&&i)x.style.transform='translateY('+26*(1-ez((u-.1)/.7))+'px)'}}}})}};render(0)"""
    return W, H, f'<!doctype html><meta charset="utf-8"><style>{FONT}{CSS}html,body{{width:{W}px;height:{H}px}}</style><body>{html}<script>{js}</script>'
if __name__ == "__main__":
    only = sys.argv[1:]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=["--allow-file-access-from-files"])
        for d in pieces:
            if only and d["id"] not in only: continue
            W, H, h = build(d); hp = f"{S}/build/html/{d['id']}.html"; open(hp, "w").write(h)
            pg = br.new_page(viewport=dict(width=W, height=H)); pg.goto("file://" + hp); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            if not d.get("dur"): pg.evaluate("render(1.2)"); pg.screenshot(path=f"{OUT}/{d['id']}.jpg", type="jpeg", quality=93)
            elif os.environ.get("FRAME"):
                for j, s in enumerate(d.get("scenes") or [dict(a=0)]): pg.evaluate(f"render({s['a']+3})"); pg.screenshot(path=f"{OUT}/{d['id']}_f{j}.jpg", type="jpeg", quality=85)
            else:
                n = int(d["dur"] * 30); au = []
                if d.get("music"):
                    subprocess.run([sys.executable, os.path.dirname(os.path.abspath(__file__)) + "/" + (d["music"] if isinstance(d["music"], str) else "music.py"), f"{S}/{d['id']}.wav", str(d["dur"])], check=True); au = ["-i", f"{S}/{d['id']}.wav", "-c:a", "aac", "-b:a", "160k", "-shortest"]
                pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", *au, "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-movflags", "+faststart", f"{OUT}/{d['id']}.mp4"], stdin=subprocess.PIPE)
                for i in range(n): pg.evaluate(f"render({i/30})"); pr.stdin.write(pg.screenshot(type="jpeg", quality=93))
                pr.stdin.close(); assert pr.wait() == 0
            pg.close(); print("ok", d["id"], flush=True)
