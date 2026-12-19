import re,math
from PIL import Image,ImageFilter,ImageEnhance
from playwright.sync_api import sync_playwright
W,H=1079,1440
h=open('skin.py').read();c=h[h.index('r=random.Random'):h.index('with sync_playwright')]
import random
exec(c)
def hat2(x,y,r,s):return re.sub(r'translate\(492 224\) rotate\(-13\) scale\(\.88\)',f'translate({x} {y}) rotate({r}) scale({s})',hat)
piso=lambda:f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect y="700" width="{W}" height="740" fill="#F6DCC3"/><rect y="700" width="{W}" height="16" fill="#FFFDF8"/>'+''.join(f'<rect x="{x}" y="{y}" width="26" height="11" rx="3" fill="{c}" transform="rotate({x*7%180} {x} {y})"/>' for x,y,c in[((k*173)%1079,760+(k*97)%640,["#D9B86E","#C0756A","#518E91","#FFFDF8"][k%4]) for k in range(34)])+'</svg>'
P=dict(lingua=('linguaM3',1.17,-22,None,(548,236,4,.82)),risada=('risada3',1.72,-70,None,(560,132,-6,.0)))
def limpa(r,k):
    if k!='lingua':return r
    import numpy as np
    a=np.array(r);y,x=np.mgrid[0:a.shape[0],0:a.shape[1]];a[...,3][(x>692)&(y>660)]=0;return Image.fromarray(a)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport=dict(width=W,height=H))
    def png(s,n):g.set_content('<style>*{margin:0}body{background:transparent}</style>'+s);g.screenshot(path=n,omit_background=True);return Image.open(n).convert('RGBA')
    B=png(bg,'b1.png');B.alpha_composite(png(piso(),'b2.png'));B.alpha_composite(png(bal_svg,'b3.png'))
    for k,(f,s,x,_,ht) in P.items():
        r=Image.open(f'rec/{f}.png');r=limpa(r,k) #fiapo
        r=r.resize((int(r.width*s),int(r.height*s)),Image.LANCZOS);y=H-r.height
        if k=='risada':rgb=ImageEnhance.Contrast(r.convert('RGB')).enhance(1.12);a=r.getchannel('A');r=rgb.convert('RGBA');r.putalpha(a)
        o=B.copy();L=Image.new('RGBA',(W,H),(0,0,0,0));L.paste(r,(x,y));a=L.getchannel('A');sh=Image.new('RGBA',(W,H),(70,40,20,255));sh.putalpha(a.filter(ImageFilter.GaussianBlur(24)).point(lambda v:int(v*.33)));o.alpha_composite(sh);o.alpha_composite(L)
        if ht[3]:o.alpha_composite(png(hat2(*ht),'h.png'))
        o.convert('RGB').save(f'sonhos_{k}.jpg',quality=95);print(k,r.size,y)
