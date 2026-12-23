# Skins das falas da Kitty de 14/1/2027 (brincar) e 21/1/2027 (Sampa). Cenário em SVG + recorte novo (fotos de 23/12/2026), sem mudar pose nem expressão.
import sys
from PIL import Image,ImageFilter
from playwright.sync_api import sync_playwright
K='/home/claude/kncasadeintegracao.github.io/tools/kitty/skins/recortes/';W,H=1079,1440
def bunt(y,cs):return ''.join(f'<path d="M{x} {y}l45 70l45 -70z" fill="{cs[i%len(cs)]}"/>' for i,x in enumerate(range(-20,W,90)))+f'<path d="M-20 {y}H{W}" stroke="#4E2D0C" stroke-width="4"/>'
BR=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="820" fill="#CDEDEA"/>
<g opacity=".9" fill="none" stroke-width="46"><path d="M110 760A430 430 0 0 1 970 760" stroke="#E4512F"/><path d="M156 760A384 384 0 0 1 924 760" stroke="#FFBD2E"/><path d="M202 760A338 338 0 0 1 878 760" stroke="#1B9A9C"/><path d="M248 760A292 292 0 0 1 832 760" stroke="#F9AFA3"/></g>
<circle cx="140" cy="230" r="70" fill="#FFF8EC"/><circle cx="200" cy="215" r="55" fill="#FFF8EC"/><circle cx="880" cy="300" r="60" fill="#FFF8EC"/><circle cx="935" cy="290" r="46" fill="#FFF8EC"/>
{bunt(40,["#E4512F","#FFBD2E","#1B9A9C","#A3234E","#7FD0CF"])}
<rect y="800" width="{W}" height="640" fill="#F6DCC3"/><rect y="800" width="{W}" height="16" fill="#FFF8EC"/>
<ellipse cx="540" cy="1250" rx="520" ry="150" fill="#F9AFA3" opacity=".7"/>
<g transform="translate(110 1130)"><circle r="70" fill="#E4512F"/><path d="M-70 0A70 70 0 0 1 70 0" fill="#FFBD2E"/><circle r="70" fill="none" stroke="#4E2D0C" stroke-width="4"/></g>
<g transform="translate(860 1240) rotate(-20)"><rect x="-120" y="-10" width="240" height="20" rx="10" fill="#8B5A2B"/><rect x="40" y="-24" width="12" height="20" rx="5" fill="#8B5A2B" transform="rotate(30 46 -14)"/></g>
<g transform="translate(920 1000)"><rect x="-60" y="-60" width="90" height="90" fill="#1B9A9C"/><rect x="-20" y="-150" width="90" height="90" fill="#FFBD2E"/><rect x="40" y="-60" width="90" height="90" fill="#A3234E"/><text x="-15" y="5" font-size="60" font-family="Arial Black" fill="#FFF8EC" text-anchor="middle">K</text></g>
<g transform="translate(150 960) rotate(15)"><path d="M0 0c20 -40 60 -40 70 0l10 90c0 20 -30 25 -40 10l-10 -30c-20 10 -40 0 -30 -70z" fill="#FFF8EC" stroke="#E4512F" stroke-width="6"/><path d="M5 20h70" stroke="#E4512F" stroke-width="8"/></g></svg>'''
SP=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><defs><linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD98A"/><stop offset=".6" stop-color="#F9AFA3"/><stop offset="1" stop-color="#FDE7D6"/></linearGradient></defs>
<rect width="{W}" height="900" fill="url(#c)"/><circle cx="820" cy="250" r="110" fill="#FFBD2E"/>
<g fill="#6FA6A8">{''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{900-y}"/>' for x,y,w in [(0,520,90),(80,430,70),(160,560,110),(280,380,80),(370,500,90),(470,300,70),(550,450,100),(660,360,85),(760,520,90),(860,410,80),(950,480,129)])}<rect x="497" y="230" width="16" height="70"/></g>
<g fill="#FFF8EC" opacity=".55">{''.join(f'<rect x="{x+12}" y="{y+20+k*40}" width="14" height="18"/>' for x,y,w in [(80,430,70),(280,380,80),(470,300,70),(660,360,85),(860,410,80)] for k in range(8))}</g>
<rect y="780" width="{W}" height="660" fill="#7FBF7A"/><path d="M0 780C200 740 400 800 600 770S900 740 1079 780V830H0Z" fill="#5FA864"/>
{''.join(f'<g transform="translate({x} {y})"><rect x="-10" y="0" width="20" height="120" fill="#8B5A2B"/><circle cy="-30" r="{r}" fill="#3E8E5A"/><circle cx="{r*.5}" cy="-60" r="{r*.7}" fill="#5FB36B"/></g>' for x,y,r in [(70,680,90),(1000,700,80),(180,760,60)])}
<g transform="translate(860 1150)"><rect x="-150" y="-60" width="300" height="24" rx="8" fill="#B9855A"/><rect x="-150" y="-20" width="300" height="24" rx="8" fill="#B9855A"/><rect x="-130" y="0" width="16" height="70" fill="#4E2D0C"/><rect x="114" y="0" width="16" height="70" fill="#4E2D0C"/></g>
{''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/><circle cx="{x}" cy="{y}" r="4" fill="#FFBD2E"/>' for x,y,c in [(120,1000,"#FFF8EC"),(210,1080,"#F9AFA3"),(320,1260,"#FFF8EC"),(760,1300,"#F9AFA3"),(980,1010,"#FFF8EC"),(60,1300,"#F9AFA3")])}
<path d="M140 150c20-14 40-14 60 0c20-14 40-14 60 0" stroke="#4E2D0C" stroke-width="6" fill="none"/><path d="M640 110c14-10 28-10 42 0c14-10 28-10 42 0" stroke="#4E2D0C" stroke-width="5" fill="none"/></svg>'''
ES=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="820" fill="#FFF0C4"/>
<rect x="140" y="110" width="800" height="430" rx="18" fill="#8B5A2B"/><rect x="165" y="135" width="750" height="380" rx="8" fill="#0D5F64"/>
<text x="230" y="250" font-family="Georgia" font-size="96" fill="#FFF8EC" opacity=".9">ABC</text><text x="640" y="250" font-family="Georgia" font-size="80" fill="#FFBD2E" opacity=".9">1+1=</text>
<path d="M230 330c60-30 120 30 180 0s120 30 180 0" stroke="#F9AFA3" stroke-width="8" fill="none"/><circle cx="820" cy="420" r="40" fill="none" stroke="#7FD0CF" stroke-width="7"/><path d="M790 420l20 20 40-45" stroke="#7FD0CF" stroke-width="8" fill="none"/>
<rect y="800" width="{W}" height="640" fill="#E9C9A0"/><rect y="800" width="{W}" height="16" fill="#FFF8EC"/>
<g transform="translate(130 1130) rotate(-6)"><rect x="-90" y="-120" width="180" height="230" rx="40" fill="#E4512F"/><rect x="-60" y="-20" width="120" height="90" rx="20" fill="#C43A2A"/><path d="M-50 -120c0-70 100-70 100 0" stroke="#4E2D0C" stroke-width="14" fill="none"/></g>
<g transform="translate(930 1180)"><circle r="60" fill="#E4512F"/><path d="M0 -60c-4 -20 6 -34 20 -40" stroke="#4E2D0C" stroke-width="7" fill="none"/><path d="M8 -70c20 -20 44 -14 50 -4c-20 10 -38 10 -50 4z" fill="#3E8E5A"/></g>
{''.join(f'<g transform="translate({x} {y}) rotate({r})"><rect x="-10" y="-90" width="20" height="160" fill="{c}"/><path d="M-10 70h20l-10 26z" fill="#F6DCC3"/><path d="M-4 86h8l-4 10z" fill="#4E2D0C"/></g>' for x,y,r,c in [(820,980,20,"#FFBD2E"),(860,1000,35,"#1B9A9C"),(780,990,8,"#A3234E")])}</svg>'''
J={'escola':(ES,'olhar_doce_gravata',1.75,0),'brincar':(BR,'sorriso_gravata',1.62,0),'sampa':(SP,'risada_de_lado',1.52,-60)}
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport=dict(width=W,height=H))
    def png(s,n):g.set_content('<style>*{margin:0}body{background:transparent}</style>'+s);g.screenshot(path=n,omit_background=True);return Image.open(n).convert('RGBA')
    for k,(bg,rc,S,X) in J.items():
        B=png(bg,'b.png');r=Image.open(K+rc+'.webp').convert('RGBA');r=r.resize((int(r.width*S),int(r.height*S)),Image.LANCZOS)
        a=r.getchannel('A');r=r.filter(ImageFilter.UnsharpMask(2,60,2));r.putalpha(a)
        x=(W-r.width)//2+X;y=H-r.height-20
        L=Image.new('RGBA',(W,H),(0,0,0,0));L.paste(r,(x,y));sh=Image.new('RGBA',(W,H),(70,40,20,255));sh.putalpha(L.getchannel('A').filter(ImageFilter.GaussianBlur(24)).point(lambda v:int(v*.33)));B.alpha_composite(sh);B.alpha_composite(L)
        B.convert('RGB').save(f'kitty_{k}_2027.jpg',quality=95);print(k,r.size,x,y)
