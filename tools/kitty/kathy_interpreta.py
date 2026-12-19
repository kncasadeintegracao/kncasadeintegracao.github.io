"""Carrossel "Kathy interpreta" (1080x1350), publicado logo depois do Reels da Kitty.
Uso: python3 kathy_interpreta.py conteudo.json pasta_saida   (conteudo: foto_kathy, foto_kitty, tema, frase, cartoes[], fonte, pergunta, final)"""
import sys, os, json
from playwright.sync_api import sync_playwright
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); F = os.environ["KITTY_FONTES"]; D = json.load(open(sys.argv[1], encoding="utf-8")); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
ff = lambda n, p, w, s: f"@font-face{{font-family:{n};font-weight:{w};font-style:{s};src:url('file://{F}/fontsource-{p}-5.3.0/files/{p}-latin-{w}-{s}.woff2')}}"
CSS = ff("CG", "cormorant-garamond", 600, "normal") + ff("CG", "cormorant-garamond", 600, "italic") + "".join(ff("MS", "montserrat", w, "normal") for w in (400, 500, 600, 700)) + f"@font-face{{font-family:BL;font-weight:700;src:url('file://{AQUI}/baloo-2-latin-700-normal.woff2')}}" + """
*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1350px;overflow:hidden;font-family:MS;color:#4B2F29;background:linear-gradient(165deg,#FFF3EC,#FBD9CE 60%,#F6BFB1);position:relative}
.s{position:absolute;top:40px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:18px;color:#1F5558}.s img{height:56px}.s i{width:2px;height:48px;background:#1F5558;opacity:.5}.s b{font:600 28px/1.1 CG;display:block}.s span{font-size:17px}
.f{position:absolute;bottom:34px;left:0;right:0;text-align:center;font-size:20px;letter-spacing:.06em;color:#7A382E}.f em{position:absolute;right:54px;font-style:normal}
.m{position:absolute;top:130px;bottom:90px;left:78px;right:78px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:34px}
.k{font-weight:700;font-size:30px;letter-spacing:.16em;text-transform:uppercase;color:#A8483A}.q{font:italic 600 58px/1.16 CG;color:#7A382E;background:rgba(255,253,248,.85);border-radius:34px;padding:34px 44px;text-wrap:balance}
.t{font:600 72px/1.2 CG;text-wrap:balance;color:#5A2C24}.c{border-radius:50%;object-fit:cover;border:10px solid #FFFDF8;box-shadow:0 14px 34px rgba(122,56,46,.28)}"""
PAW = '<svg width="150" height="110" viewBox="0 0 96 72"><path d="M0 36H96" stroke="#C0756A" stroke-width="4" stroke-dasharray="1 10" stroke-linecap="round"/><circle cx="48" cy="36" r="27" fill="#FFFDF8" stroke="#C0756A" stroke-width="3"/><g fill="#1F5558" transform="translate(38 38) scale(.46)"><ellipse cy="12" rx="17" ry="14"/><ellipse cx="-18" cy="-8" rx="7" ry="10"/><ellipse cx="-6" cy="-18" rx="7" ry="10"/><ellipse cx="8" cy="-18" rx="7" ry="10"/><ellipse cx="20" cy="-7" rx="7" ry="10"/></g><path d="M59 47C50 40 52 33 56 33.5C58 33.7 59 36 59 36C59 36 60 33.7 62 33.5C66 33 68 40 59 47Z" fill="#C0756A"/></svg>'
kathy = lambda n: f'<img class="c" src="file://{D["foto_kathy"]}" style="width:{n}px;height:{n}px">'
N = len(D["cartoes"]) + 2
P = [f'''<div class="m"><div style="display:flex;align-items:center"><img class="c" src="file://{D["foto_kitty"]}" style="width:270px;height:270px;object-position:50% 50%">{PAW}{kathy(400)}</div>
<div class="k">A Kitty habla…</div><div style="font:700 104px/1 BL;color:#A8483A;margin-top:-14px">Kathy interpreta</div><div class="q">{D["frase"]}</div><div style="font-weight:600;font-size:31px;color:#7A382E">{D["tema"]} · arraste →</div></div>''']
pata = lambda x, y, r, s, o: f'<g transform="translate({x} {y}) rotate({r}) scale({s})" opacity="{o}"><ellipse cy="12" rx="17" ry="14"/><ellipse cx="-18" cy="-8" rx="7" ry="10"/><ellipse cx="-6" cy="-18" rx="7" ry="10"/><ellipse cx="8" cy="-18" rx="7" ry="10"/><ellipse cx="20" cy="-7" rx="7" ry="10"/></g>'
for n, c in enumerate(D["cartoes"]):  # a trilha de patinhas passa de um cartão para o outro
    t = "".join(pata(60 + k*190, 1155 + (34 if k % 2 else -12), 78, 1.9, .16 + .05*k) for k in range(6))
    P.append(f'<svg width="1080" height="1350" style="position:absolute;inset:0" fill="#C0756A">{t}</svg><div class="m" style="bottom:270px;gap:44px">{kathy(240)}<div class="t">{c}</div></div>')
P.append(f'''<div class="m" style="gap:28px"><div class="t" style="font-size:62px;line-height:1.14">{D["pergunta"]}</div>{kathy(300)}<div style="font:600 48px CG;color:#7A382E">Com carinho, Kathy</div><div style="font-size:30px;line-height:1.5;font-weight:500">{D["final"]}</div>
<div style="background:#1F5558;color:#fff;border-radius:99px;padding:18px 46px;font-weight:600;font-size:29px">Para agendar, link na bio</div><div style="font-size:21px;line-height:1.5">Katheryne Solange Muniz Nazer – RT · Psicóloga · CRP 06/117.713<br>{D["fonte"]}<br>{D["cr"]}</div></div>''')
with sync_playwright() as pw:
    g = pw.chromium.launch(args=["--allow-file-access-from-files"]).new_page(viewport=dict(width=1080, height=1350))
    for i, p in enumerate(P, 1):
        h = os.path.abspath(f"{OUT}/p.html"); open(h, "w", encoding="utf-8").write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body><div class="s"><img src="file://{AQUI}/../pecas/logo_green.png"><i></i><div><b>Katheryne Solange Muniz Nazer – RT</b><span>Psicóloga · Neuropsicóloga · CRP 06/117.713</span></div></div>{p}<div class="f">@kncasadeintegracao · www.kncasadeintegracao.com<em>{i}/{N}</em></div>')
        g.goto("file://" + h); g.evaluate("document.fonts.ready"); g.wait_for_timeout(300); g.screenshot(path=f"{OUT}/p.png"); im = Image.open(f"{OUT}/p.png").convert("RGB"); Image.frombytes("RGB", im.size, im.tobytes()).save(f"{OUT}/c{i:02d}.jpg", quality=94)
    os.remove(h); os.remove(f"{OUT}/p.png"); print("ok", N)
