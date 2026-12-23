# Skin "Autocuidado" (fala de 7/1/2027): cantinho de spa em verde-água, toalha-turbante, xícara, vela, plantinha e bolhas. Pose e expressão da Kitty intactas (recorte sorriso_ano).
import sys
from PIL import Image,ImageFilter
from playwright.sync_api import sync_playwright
K='/home/claude/kncasadeintegracao.github.io/tools/kitty/skins/recortes/';W,H=1079,1440
S,X=float(sys.argv[1]) if len(sys.argv)>1 else 1.22,int(sys.argv[2]) if len(sys.argv)>2 else 0
tile=''.join(f'<rect x="{x}" y="{y}" width="132" height="132" rx="10" fill="{"#BFE6E2" if (x//135+y//135)%2 else "#CDEDEA"}"/>' for x in range(-20,W,135) for y in range(-20,760,135))
bub=''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" fill-opacity=".35" stroke="#FFFFFF" stroke-width="4" stroke-opacity=".9"/><circle cx="{cx-r*.35}" cy="{cy-r*.35}" r="{r*.18}" fill="#fff"/>' for cx,cy,r in [(110,180,38),(190,330,22),(930,250,30),(990,420,18),(860,120,16),(70,520,20),(1010,620,26)])
bg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="760" fill="#FFF8EC"/>{tile}
<rect y="740" width="{W}" height="700" fill="#F6DCC3"/><rect y="740" width="{W}" height="18" fill="#FFFDF8"/>
<g transform="translate(60 610)"><path d="M0 130h150l-18 90H18z" fill="#E4512F"/><rect x="-8" y="118" width="166" height="22" rx="8" fill="#C43A2A"/>
<path d="M75 120C40 60 20 20 30 -20 60 20 70 60 75 120zM75 120C90 40 120 0 150 -10 140 40 110 90 75 120zM75 120C60 50 70 -10 90 -60 110 0 95 70 75 120z" fill="#1B9A9C"/><path d="M75 120C70 60 80 10 90 -60" stroke="#0D5F64" stroke-width="5" fill="none"/></g>
<g transform="translate(860 660)"><rect x="0" y="40" width="120" height="130" rx="18" fill="#FFF8EC"/><rect x="0" y="40" width="120" height="30" rx="12" fill="#F9AFA3"/><path d="M60 40V10" stroke="#4E2D0C" stroke-width="5"/><path d="M60 -45C80 -15 78 8 60 10 42 8 40 -15 60 -45z" fill="#FFBD2E"/><path d="M60 -20C68 -6 66 4 60 5 54 4 52 -6 60 -20z" fill="#FFF3C4"/></g>
<g transform="translate(700 840)"><ellipse cx="80" cy="120" rx="120" ry="22" fill="#E8C6A6"/><path d="M10 20h140v60c0 40-30 55-70 55S10 120 10 80z" fill="#FFBD2E"/><path d="M150 40c40 0 40 50 0 50" stroke="#FFBD2E" stroke-width="14" fill="none"/>
<path d="M50 0c-15-25 15-35 0-60M90 0c-15-25 15-35 0-60" stroke="#FFFFFF" stroke-width="7" fill="none" stroke-linecap="round" opacity=".9"/><path d="M60 60c0-12 20-12 20 0 0-12 20-12 20 0 0 14-20 24-20 30 0-6-20-16-20-30z" fill="#E4512F"/></g>
<g transform="translate(120 1000) rotate(-8)"><rect width="230" height="110" rx="20" fill="#F9AFA3"/><rect y="70" width="230" height="16" fill="#FFF8EC"/><rect y="32" width="230" height="10" fill="#FFF8EC" opacity=".7"/></g>
{bub}</svg>'''
# toalha-turbante (rosa, com listras creme), por cima da cabeça
def turb(cx,cy,s):return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><g transform="translate({cx} {cy}) scale({s})">
<path d="M-255 50C-275 -60 -170 -150 -20 -165 130 -175 260 -90 255 50 120 15 -120 15 -255 50z" fill="#F9AFA3"/>
<path d="M-250 30C-150 -60 40 -95 230 -30L250 20C80 -40 -120 -10 -252 60z" fill="#F4A094"/>
<path d="M-235 -40C-120 -140 80 -160 215 -80L232 -40C90 -115 -110 -95 -246 0z" fill="#FBC2B8"/>
<path d="M-140 -130C-40 -185 110 -175 175 -120 80 -150 -40 -150 -140 -100z" fill="#F4A094"/>
<path d="M-252 52C-120 20 120 20 255 50" stroke="#FFF8EC" stroke-width="10" fill="none" stroke-dasharray="2 16" stroke-linecap="round"/>
<path d="M-30 -150C-10 -230 90 -250 120 -195 140 -150 80 -120 40 -150 20 -170 -10 -160 -30 -150z" fill="#F9AFA3" stroke="#E98E83" stroke-width="5"/>
<path d="M10 -175C40 -215 95 -215 100 -185" stroke="#E98E83" stroke-width="6" fill="none" stroke-linecap="round"/>
<path d="M-255 50C-275 -60 -170 -150 -20 -165 130 -175 260 -90 255 50" fill="none" stroke="#E98E83" stroke-width="6"/></g></svg>'''
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport=dict(width=W,height=H))
    def png(s,n):g.set_content('<style>*{margin:0}body{background:transparent}</style>'+s);g.screenshot(path=n,omit_background=True);return Image.open(n).convert('RGBA')
    B=png(bg,'b.png')
    r=Image.open(K+'sorriso_ano.webp').convert('RGBA');r=r.resize((int(r.width*S),int(r.height*S)),Image.LANCZOS);x=(W-r.width)//2+X;y=H-r.height
    L=Image.new('RGBA',(W,H),(0,0,0,0));L.paste(r,(x,y));sh=Image.new('RGBA',(W,H),(70,40,20,255));sh.putalpha(L.getchannel('A').filter(ImageFilter.GaussianBlur(24)).point(lambda v:int(v*.33)));B.alpha_composite(sh);B.alpha_composite(L)
    hx,hy=x+int(r.width*.5),y+int(r.height*.06)
    B.alpha_composite(png(turb(hx,hy,S*.78),'t.png'))
    B.convert('RGB').save('kitty_cuidado_2027.jpg',quality=95);print(r.size,x,y,hx,hy)
