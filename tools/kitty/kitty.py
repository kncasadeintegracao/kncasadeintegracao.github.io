"""Modelo "A Kitty fala" da KN Casa de Integração®: foto parada, balão de gibi, voz da Kitty e legenda.
Uso:  python3 kitty.py falas.txt --saida Kitty_tema [--voz travessa|doce|adolescente] [--foto foto.jpg] [--balao "Ouça o que eu|estou pensando…"] [--tema "Natal e|Ano Novo"] [--so-foto]
falas.txt: uma fala curta por linha (cada linha já termina em pausa). Dentro da linha: reticências = pausa média; / = pausa curta; // = pausa longa (as barras não aparecem na legenda). Só a foto do modelo: --so-foto. Saída: <saida>.jpg (capa) e <saida>.mp4 (Reels e story).
Precisa de: ffmpeg com rubberband, playwright/chromium e pip install kokoro-onnx pyworld soundfile pillow. O modelo de voz (licença Apache 2.0, uso comercial livre) é baixado na primeira vez."""
import argparse, json, math, os, re, subprocess, sys, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__)); CACHE = os.environ.get("KITTY_CACHE", os.path.expanduser("~/.cache/kitty_voz"))
URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
VOZ = dict(travessa=(1.62, 1.20, 1.5, 1.08), doce=(1.48, 1.18, 1.2, .98), adolescente=(1.25, 1.10, 1.35, 1.05))  # tom, timbre, expressividade, ritmo
FONEMAS = [("ˈeny", "ˈeni"), ("ablˈar", "ablˈaɾ")]  # a leitura natural já sai "QUÍ-tchi" e "CÁ-tchi"; alongar a vogal embola os nomes
PAUSA = {"/": .35, "//": 1.0, "…": .6, "...": .6}  # segundos
DIZ = [(r"\bKitty\b", "Quíti"), (r"\bKathy\b", "Cáti"), (r"\bKN\b", "cá êne"), (r"\b[Hh](ablar|ABLAR)\b", "ablar"), (r"®", ""), (r"…", "...")]  # pronúncia definida pela Dra. Kathy

def fala(linhas, voz, saida, ritmo=1.0, pausas=1.0):
    import numpy as np, pyworld as pw, soundfile as sf
    from kokoro_onnx import Kokoro
    os.makedirs(CACHE, exist_ok=True)
    for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        p = f"{CACHE}/{f}"
        if not os.path.exists(p): urllib.request.urlretrieve(URL + f, p + ".tmp"); os.rename(p + ".tmp", p)
    k = Kokoro(f"{CACHE}/kokoro-v1.0.onnx", f"{CACHE}/voices-v1.0.bin"); f0m, fm, ex, vel = VOZ[voz]; vel *= ritmo; o = []; tm = []; pos = 0
    sil = lambda s: np.zeros(int(s*pausas*vel*sr))
    for linha in linhas:
        partes = [q for q in re.split(r"(//|/|…|\.\.\.)", linha) if q.strip()]; ini = None; sr = 24000
        for q, tx in enumerate(partes):
            if tx in PAUSA:
                z = sil(PAUSA[tx]); o.append(z); pos += len(z); continue
            if not re.search(r"\w", tx): continue
            dito = tx.strip()
            for a, b in DIZ: dito = re.sub(a, b, dito)
            dito = re.sub(r"\b[A-ZÀ-Ú]{3,}\b", lambda w: w.group(0).lower(), dito)
            if q+1 < len(partes) and partes[q+1] in PAUSA and dito[-1].isalnum(): dito += ","
            viva = "!" in tx; fon = k.tokenizer.phonemize(dito, "pt-br")
            for c, d in FONEMAS: fon = fon.replace(c, d)
            x, sr = k.create(fon, voice="pf_dora", speed=1.04 if viva else 1.0, is_phonemes=True); x = np.trim_zeros(x).astype(np.float64)
            f0, t = pw.harvest(x, sr, f0_floor=90, f0_ceil=600); sp = pw.cheaptrick(x, f0, t, sr); ap = pw.d4c(x, f0, t, sr); v = f0 > 0; m = np.exp(np.log(f0[v]).mean())
            f1 = f0.copy(); f1[v] = m*(f0[v]/m)**ex*f0m*(1.07 if viva else 1.03 if "?" in tx else .98); n = sp.shape[1]; ix = np.arange(n)/fm; b = np.arange(n)
            y = pw.synthesize(f1, np.exp(np.stack([np.interp(ix, b, np.log(r)) for r in sp])).copy(order="C"), np.stack([np.interp(ix, b, r) for r in ap]).copy(order="C"), sr)
            ini = pos if ini is None else ini; o.append(y); pos += len(y); fim = pos
        tm.append([ini/sr/vel, fim/sr/vel]); z = sil(.75 if "?" in linha else .6); o.append(z); pos += len(z)
    y = np.concatenate(o); sf.write(saida + ".wav", y/np.abs(y).max()*.9, sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", saida + ".wav", "-af", f"rubberband=tempo={vel}:formant=preserved,highpass=f=120,equalizer=f=3200:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=2.5:makeup=3,loudnorm=I=-15:TP=-1.5", "-ar", "44100", saida + "_voz.wav"], check=True); os.remove(saida + ".wav")
    return tm

def html(linhas, tm, foto, balao, tema=""):
    n = 13; P = [(540+400*math.cos(i*2*math.pi/n-1.57), 372+150*math.sin(i*2*math.pi/n-1.57)) for i in range(n)]; d = f"M{P[0][0]:.0f} {P[0][1]:.0f}"
    for i in range(n): a, b = P[i], P[(i+1) % n]; r = math.dist(a, b)*.56; d += f"A{r:.0f} {r:.0f} 0 0 1 {b[0]:.0f} {b[1]:.0f}"
    F = os.environ.get("KITTY_FONTES", "")  # pasta com @fontsource de Cormorant Garamond e Montserrat; sem ela, usa as fontes do sistema
    ff = lambda nome, p, w: f"@font-face{{font-family:{nome};font-weight:{w};src:url('file://{F}/fontsource-{p}-5.3.0/files/{p}-latin-{w}-normal.woff2')}}"
    fontes = (ff("CG", "cormorant-garamond", 600) + "".join(ff("MS", "montserrat", w) for w in (400, 600))) if F else ""
    tag = f"""<div class=a style="left:34px;top:622px;transform:rotate(-6deg);background:#C0756A;color:#FFFDF8;border:6px solid #FFFDF8;border-radius:28px;padding:16px 28px 10px;text-align:center;box-shadow:0 12px 28px rgba(78,45,12,.3)"><div style="font:600 25px/1.2 MS">A Kitty fala de</div><div style="font:700 60px/.98 BL">{tema.replace('|', '<br>')}</div></div>""" if tema else ""
    return f"""<!doctype html><meta charset=utf-8><style>{fontes}@font-face{{font-family:BL;font-weight:700;src:url('file://{AQUI}/baloo-2-latin-700-normal.woff2')}}*{{box-sizing:border-box;margin:0;padding:0}}
    html,body{{width:1080px;height:1920px;overflow:hidden;background:#FFF6E6;font-family:MS,Montserrat,sans-serif;color:#1F5558}}.a{{position:absolute}}
    #c{{left:0;right:0;bottom:345px;display:flex;justify-content:center;padding:0 70px}}#c span{{font:700 58px/1.12 BL;color:#fff;background:#1F5558;border:6px solid #FFFDF8;border-radius:40px;padding:20px 40px 16px;text-align:center;text-wrap:balance;box-shadow:0 12px 30px rgba(78,45,12,.25)}}</style><body>
    <div class=a style="top:480px;left:0;width:1080px;height:1440px;overflow:hidden;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 110px)"><div id=p class=a style="inset:0;background:url('file://{foto}') 50% 100%/cover;transform-origin:50% 45%"></div></div>
    <svg width=1080 height=1920 viewBox="0 0 1080 1920" class=a style="inset:0"><g id=n><path d="{d}" fill="#FFFDF8" stroke="#1F5558" stroke-width="9" stroke-linejoin="round"/></g><g id=k>{''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFDF8" stroke="#1F5558" stroke-width="8"/>' for x, y, r in ((742, 590, 32), (716, 655, 21), (690, 703, 13)))}</g><g id=o></g></svg>
    <div id=t class=a style="top:262px;left:150px;right:150px;height:220px;display:flex;align-items:center;justify-content:center;text-align:center;font:700 84px/1 BL"><div>{balao.replace('|', '<br>')}</div></div>
    <div class=a style="left:800px;top:1262px;transform:rotate(-5deg);font:700 62px/1 BL;background:#FFFDF8;border:6px solid #1F5558;border-radius:26px;padding:14px 26px 8px">Kitty<span style="color:#C0756A">*</span></div>
    <div class=a style="top:1610px;left:0;right:0;text-align:center"><div style="display:inline-block;background:rgba(255,253,248,.93);border-radius:22px;padding:13px 30px;font-weight:600;font-size:27px;line-height:1.34"><span style="color:#A8574B">*</span>Kitty faz parte da KN Casa de Integração®<br>e é cão de Atividade Assistida por Animais (AAA).</div></div>{tag}<div id=c class=a></div>
    <div class=a style="top:64px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:18px"><img src="file://{AQUI}/../pecas/logo_green.png" style="height:58px"><span style="width:2px;height:50px;background:#1F5558;opacity:.5"></span><div><div style="font:600 29px/1.1 CG,'Cormorant Garamond',serif">Katheryne Solange Muniz Nazer – RT</div><div style="font-size:17px;letter-spacing:.04em;margin-top:3px">Psicóloga · Neuropsicóloga · CRP 06/117.713</div></div></div>
    <div class=a style="bottom:26px;left:0;right:0;text-align:center"><span style="background:rgba(255,253,248,.88);border-radius:99px;padding:9px 26px;font-size:20px;letter-spacing:.05em">@kncasadeintegracao · www.kncasadeintegracao.com</span></div>
    <script>const TM={json.dumps(tm)},LG={json.dumps(linhas, ensure_ascii=False)};let cur=-2;window.render=t=>{{p.style.transform='scale('+(1+.0022*t)+')';const y=5*Math.sin(t*1.9);n.setAttribute('transform','translate(0 '+y+')');document.getElementById('t').style.transform='translateY('+y+'px)';[...k.children].forEach((e,i)=>e.setAttribute('transform','translate(0 '+4*Math.sin(t*1.9-i*.7-.7)+')'));
     const i=TM.findIndex(([a,b],j)=>t>=a-.05&&t<(TM[j+1]?TM[j+1][0]-.05:b+.6));if(i!=cur){{cur=i;c.innerHTML='';if(i>=0){{const s=document.createElement('span');s.textContent=LG[i];c.append(s)}}}}const s=c.firstChild;if(s)s.style.transform='scale('+(1-.25*Math.exp(-(t-TM[i][0]+.05)*11)*Math.cos((t-TM[i][0])*18))+')';
     let q='';if(i>=0&&t<TM[i][1])for(let z=0;z<3;z++){{const u=(t*1.5+z/3)%1,r=40+u*70;for(const g of[-1,1])q+=`<path d="M${{540+g*(250+r)}} ${{1170-r*.75}}Q${{540+g*(262+r*1.35)}} 1170 ${{540+g*(250+r)}} ${{1170+r*.75}}" fill="none" stroke="#FFFDF8" stroke-width="9" stroke-linecap="round" opacity="${{Math.sin(u*Math.PI)*.95}}"/>`}}o.innerHTML=q}}</script>"""

if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("falas"); A.add_argument("--saida", default="Kitty"); A.add_argument("--voz", default="travessa", choices=VOZ); A.add_argument("--foto", default=AQUI + "/kitty_natal.jpg"); A.add_argument("--balao", default="Ouça o que eu|estou pensando…"); A.add_argument("--tema", default="", help="tema do dia na etiqueta, com | para quebrar a linha"); A.add_argument("--ritmo", type=float, default=1.0); A.add_argument("--pausas", type=float, default=1.0, help="multiplica todas as pausas"); A.add_argument("--so-audio", action="store_true"); A.add_argument("--so-foto", action="store_true"); a = A.parse_args()
    linhas = [l.strip() for l in open(a.falas, encoding="utf-8") if l.strip()]; tm = [] if a.so_foto else fala(linhas, a.voz, a.saida, a.ritmo, a.pausas); linhas = [re.sub(r"\s+", " ", l.replace("/", " ")).strip() for l in linhas];
    if a.so_audio: print("ok", round(tm[-1][1], 1), "s"); sys.exit()
    from playwright.sync_api import sync_playwright
    from PIL import Image
    pag = os.path.abspath(a.saida + ".html"); open(pag, "w", encoding="utf-8").write(html(linhas, tm, os.path.abspath(a.foto), a.balao, a.tema))
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--allow-file-access-from-files"]); g = b.new_page(viewport=dict(width=1080, height=1920)); g.goto("file://" + pag); g.evaluate("document.fonts.ready"); g.wait_for_timeout(500)
        g.evaluate("render(-1)"); g.screenshot(path=a.saida + ".png"); i = Image.open(a.saida + ".png").convert("RGB"); Image.frombytes("RGB", i.size, i.tobytes()).save(a.saida + ".jpg", quality=95); os.remove(a.saida + ".png")
        if tm:
            dur = tm[-1][1]+.7; pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-i", a.saida + "_voz.wav", "-af", "apad", "-t", str(dur), "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "160k", "-map_metadata", "-1", "-movflags", "+faststart", a.saida + ".mp4"], stdin=subprocess.PIPE)
            for i in range(int(dur*30)): g.evaluate(f"render({i/30})"); pr.stdin.write(g.screenshot(type="jpeg", quality=92))
            pr.stdin.close(); assert pr.wait() == 0; os.remove(a.saida + "_voz.wav")
    os.remove(pag); print("ok", a.saida, "fotos e vídeo" if tm else "só foto")
