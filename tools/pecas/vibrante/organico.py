# Camada "orgânica" (pedido da Dra. Katheryne em 23/12/2026): degradês que se movem, granulado, rabisco à mão nos desenhos,
# pincelada nas palavras em itálico e figuras geométricas flutuando, por cima dos modelos do visual vibrante.
import re,random,sys
from vivo import *
import exp as EX
PAL={BE:[CO,"#F06A8E",SOL,"#C43A63"],CO:["#F28A3C",BE,"#FF7A59",SOL],SOL:["#FFD86E","#F4872B","#FFE7A8",RO],PT:[TQ,"#12757A","#0A4A4E",SOL],
     TQ:["#35B3B1",PT,"#7FD0CF",SOL],RO:["#FDD0C6","#F06A8E",SOL,"#FFE3DA"],CR:["#FFE7C2","#FDE3D6","#E6F5F1","#FFF1C9"],LA:["#FFB347",CO,SOL,RO],MA:["#6B4423",CO,"#3A2208",SOL]}
HB={BE:CO,CO:BE,SOL:CR,PT:TQ,TQ:PT,RO:CR,CR:SOL,LA:BE,MA:CO}
MEM={BE:[SOL,CR,TQ,RO],CO:[SOL,CR,PT],SOL:[BE,PT,CO,CR],PT:[SOL,RO,"#7FD0CF",CR],TQ:[SOL,CR,BE],RO:[SOL,BE,TQ],CR:[CO,TQ,SOL,BE],LA:[CR,PT,BE],MA:[SOL,CR,RO]}
SPOT=[(15,12,55),(85,25,50),(70,82,45),(10,85,50)]
CSSX=EX.EXTRA+"[data-art]{filter:url(#rough)}h1 i{background:var(--hb) no-repeat 0 calc(100% - .06em)/100% .3em;padding:0 .06em;-webkit-box-decoration-break:clone;box-decoration-break:clone}"
def brush(col):return EX.brush(col).replace("&apos;","'")
def org(html,seed=1):
    m=re.search(r'<div id="(s\d+|c\d+)" class="scn" style="background:(#[0-9A-Fa-f]{6})',html)
    if not m:return html
    bg=m.group(2).upper();bgk=next((k for k in PAL if k.upper()==bg),None)
    if not bgk:return html
    H=1920 if 'height:1920px' in html or 'top:276px' in html else 1350
    q=random.Random(seed);spots=[(x+q.randint(-8,8),y+q.randint(-8,8),c,r) for (x,y,r),c in zip(SPOT,q.sample(PAL[bgk],4))]
    mesh=EX.mesh(bgk,spots).replace('class="mesh"',f'class="mesh" style="animation-delay:-{q.uniform(0,8):.1f}s;' ,1).replace('style="animation-delay',' x="',0)
    mesh=EX.mesh(bgk,spots)
    head=html[:m.end()]+f';--hb:{brush(HB[bgk])}'
    rest=html[m.end():]
    k=rest.index('>')+1
    y0,y1=((360,1080) if H>1500 else (110,700))
    mem=f'<svg class="a" width="1080" height="{H}" style="pointer-events:none">{EX.memphis(seed,MEM[bgk],16,y0,y1,(175,0,905,9999))}</svg>'
    grain=f'<svg class="grain" width="1080" height="{H}"><rect width="1080" height="{H}" filter="url(#noise)"/></svg>'
    inner=rest[:k]+mesh+rest[k:]
    # faixa superior lisa do modelo foto vira transparente
    inner=re.sub(r'(<div style="position:absolute;top:0;left:0;right:0;height:\d+px;)background:#[0-9A-Fa-f]{6}"',r'\1background:transparent"',inner,count=1)
    j=inner.rindex('</div>')
    return head+inner[:j]+mem+grain+inner[j:]
