# Skin da fala da Kitty de 25/12/2026 (dia seguinte à ceia): sala clara, árvore, pisca-pisca, mesa da ceia e guardanapos amassados no chão.
import sys
from PIL import Image,ImageFilter
from playwright.sync_api import sync_playwright
K=sys.argv[1];OUT=sys.argv[2];RC=sys.argv[3] if len(sys.argv)>3 else 'culpada';S=float(sys.argv[4]) if len(sys.argv)>4 else 1.0;X=int(sys.argv[5]) if len(sys.argv)>5 else 0
W,H=1079,1440
luz=''.join(f'<circle cx="{x}" cy="{70+30*((x//90)%2)}" r="13" fill="{c}"/>' for x,c in zip(range(30,W,90),["#E4512F","#FFBD2E","#1B9A9C","#F9AFA3","#3E8E5A"]*3))
arv='<g transform="translate(905 760)"><rect x="-18" y="-10" width="36" height="60" fill="#8B5A2B"/><path d="M0 -520L140 -260H70L170 -40H-170L-70 -260H-140Z" fill="#3E8E5A"/><path d="M0 -520L60 -400H-60Z" fill="#5FB36B"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}"/>' for x,y,c in [(-40,-330,"#E4512F"),(50,-250,"#FFBD2E"),(-90,-140,"#F9AFA3"),(80,-110,"#1B9A9C"),(0,-190,"#E4512F"),(-20,-430,"#FFBD2E")])+'<path d="M0 -580l14 30 32 4-24 22 6 32-28-16-28 16 6-32-24-22 32-4z" fill="#FFBD2E"/></g>'
pres=''.join(f'<g transform="translate({x} {y})"><rect x="-{w//2}" y="-{h}" width="{w}" height="{h}" rx="6" fill="{c}"/><rect x="-8" y="-{h}" width="16" height="{h}" fill="#FFF8EC"/><path d="M0 -{h}c-30-30-50 0 0 0c30-30 50 0 0 0" stroke="#FFF8EC" stroke-width="8" fill="none"/></g>' for x,y,w,h,c in [(800,860,120,90,"#E4512F"),(960,870,100,120,"#1B9A9C"),(880,880,90,60,"#F9AFA3")])
mesa='<g transform="translate(150 640)"><rect x="-200" y="0" width="420" height="26" rx="8" fill="#B9855A"/><path d="M-200 26h420l-20 80h-380z" fill="#FFF8EC"/><path d="M-200 26h420" stroke="#E4512F" stroke-width="6"/><rect x="-170" y="100" width="18" height="160" fill="#8B5A2B"/><rect x="170" y="100" width="18" height="160" fill="#8B5A2B"/><ellipse cx="-60" cy="-8" rx="70" ry="14" fill="#FFF8EC"/><ellipse cx="90" cy="-8" rx="60" ry="12" fill="#FFF8EC"/><rect x="10" y="-60" width="16" height="52" rx="4" fill="#A3234E"/></g>'
guard=''.join(f'<g transform="translate({x} {y}) rotate({r})"><path d="M-36 -20l20 -14 26 8 28 -6 10 24 -8 26 -30 10 -28 -6 -22 -18z" fill="#FFF8EC" stroke="#E4512F" stroke-width="4"/><path d="M-20 -4l30 6M-10 14l26 -8" stroke="#F9AFA3" stroke-width="4"/></g>' for x,y,r in [(110,1240,-15),(220,1330,20),(960,1290,35),(70,1080,8)])
BG=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><defs><linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF3E0"/><stop offset="1" stop-color="#FDE2CF"/></linearGradient></defs>
<rect width="{W}" height="900" fill="url(#p)"/><path d="M0 70Q270 120 540 80T1079 80" stroke="#3E8E5A" stroke-width="5" fill="none"/>{luz}
<rect x="380" y="170" width="320" height="380" rx="14" fill="#CDEDEA" stroke="#FFF8EC" stroke-width="18"/><path d="M540 170V550M380 360H700" stroke="#FFF8EC" stroke-width="12"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#FFF8EC"/>' for x,y in [(430,230),(620,260),(470,420),(650,470),(520,300)])}
{mesa}{arv}{pres}
<rect y="880" width="{W}" height="560" fill="#E9C9A0"/><rect y="880" width="{W}" height="14" fill="#FFF8EC"/>
<ellipse cx="540" cy="1300" rx="500" ry="130" fill="#C0503F" opacity=".25"/>{guard}</svg>'''
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport=dict(width=W,height=H))
    g.set_content('<style>*{margin:0}body{background:transparent}</style>'+BG);g.screenshot(path=OUT+'.bg.png');B=Image.open(OUT+'.bg.png').convert('RGBA')
r=Image.open(K+RC+'.webp').convert('RGBA');r=r.resize((int(r.width*S),int(r.height*S)),Image.LANCZOS)
a=r.getchannel('A');r=r.filter(ImageFilter.UnsharpMask(2,60,2));r.putalpha(a)
x=(W-r.width)//2+X;y=H-r.height-20
L=Image.new('RGBA',(W,H),(0,0,0,0));L.paste(r,(x,y),r);sh=Image.new('RGBA',(W,H),(70,40,20,255));sh.putalpha(L.getchannel('A').filter(ImageFilter.GaussianBlur(24)).point(lambda v:int(v*.33)));B.alpha_composite(sh);B.alpha_composite(L)
B.convert('RGB').save(OUT,quality=95);print(r.size,x,y)
