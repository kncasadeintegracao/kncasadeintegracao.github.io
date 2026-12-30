"""Stories de segunda, 19h30 (janeiro/2027): modelo aprovado pela Dra. Katheryne em 30/12/2026.
Copia das cenas (Python + PIL + OpenCV + ffmpeg). Depende de base de cores, fontes (Fraunces, Montserrat,
Cormorant Garamond) e selo: se faltar novo.py, refaça F, W, H, ss, ent, cola, u8, np_, bgr, novo e selo."""
from novo import *  # base local; ver docstring
import sys,subprocess
MAR=(78,45,12);AG=(127,208,207);LAR=(244,135,43);ROS=(249,175,163);GR=(196,205,210)
SS=2
class Des:
    def __init__(s,t):s.im=Image.new('RGBA',(W*SS,1000*SS),(0,0,0,0));s.d=ImageDraw.Draw(s.im);s.b=int(t*5);s.n=0
    def jit(s,p,a):
        s.n+=1;r=np.random.default_rng(s.n*97+s.b%3);n=len(p);k=max(6,n//7);x=np.interp(np.arange(n)/n*k,np.arange(k+1),np.r_[(v:=r.normal(0,a,k)),v[0]]);y=np.interp(np.arange(n)/n*k,np.arange(k+1),np.r_[(v:=r.normal(0,a,k)),v[0]]);return p+np.c_[x,y]
    def forma(s,p,cor,a=2.2):
        p=np.array(p,float);q=[]
        for i in range(len(p)):
            A,B=p[i],p[(i+1)%len(p)];n=max(1,int(np.hypot(*(B-A))/14));q+=[A+(B-A)*k/n for k in range(n)]
        s.d.polygon([tuple(v*SS) for v in s.jit(np.array(q),a)],fill=cor+(255,))
    def el(s,cx,cy,rx,ry,cor,rot=0,a=2):
        t=np.linspace(0,2*np.pi,48,endpoint=False);s.forma(R_(np.c_[rx*np.cos(t),ry*np.sin(t)],rot)+[cx,cy],cor,a)
    def rr(s,cx,cy,w,h,r,cor,rot=0,a=2,o=(0,0)):
        s.forma(R_(rret(w,h,r)+o,rot)+[cx,cy],cor,a)
    def li(s,p,cor,w):
        p=np.array(p,float);t=np.linspace(0,1,len(p));tt=np.linspace(0,1,max(24,len(p)));q=np.c_[np.interp(tt,t,p[:,0]),np.interp(tt,t,p[:,1])];s.n+=1;r=np.random.default_rng(s.n*31+s.b%3);q+=r.normal(0,.8,q.shape);s.d.line([tuple(v*SS) for v in q],fill=cor+(255,),width=int(w*SS),joint='curve')
        for v in(q[0],q[-1]):s.d.ellipse([(v[0]-w/2)*SS,(v[1]-w/2)*SS,(v[0]+w/2)*SS,(v[1]+w/2)*SS],fill=cor+(255,))
    def rosto(s,cx,cy,k,t,dorme=False,rot=0,cor=MAR,boca=True):
        P=lambda x,y:R_(np.array([[x*k,y*k]]),rot)[0]+[cx,cy];pisca=(t%2.7)<.13
        for x in(-1,1):
            if dorme or pisca:s.li([P(x*26-11,0),P(x*26,7 if dorme else 1),P(x*26+11,0)],cor,6*k)
            else:e=P(x*26,0);s.el(e[0],e[1],7.5*k,9.5*k,cor,a=.4)
            c=P(x*48,17);s.el(c[0],c[1],12*k,8*k,ROS if cor==MAR else CO,a=.5)
        if boca:s.li([P(-15,16),P(-6,25),P(6,25),P(15,16)],cor,6*k)
    def tx(s,t,x,y,f,tam,cor,rot=0,al=255):
        F_=ImageFont.truetype(f+'.ttf',tam*SS);w=int(F_.getlength(t))+40*SS;h=int(tam*SS*1.8);i=Image.new('RGBA',(w,h),(0,0,0,0));ImageDraw.Draw(i).text((w/2,h/2),t,font=F_,fill=cor+(al,),anchor='mm');i=i.rotate(-rot,Image.BICUBIC,expand=True);s.im.alpha_composite(i,(int(x*SS-i.width/2),int(y*SS-i.height/2)))
    def fim(s):return np_(s.im.resize((W,1000),Image.LANCZOS))
def R_(p,g):c,n=math.cos(math.radians(g)),math.sin(math.radians(g));p=np.asarray(p,float);return np.c_[p[:,0]*c-p[:,1]*n,p[:,0]*n+p[:,1]*c]
def rret(w,h,r):
    q=[]
    for cx,cy,a in((w/2-r,-h/2+r,-90),(w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180)):
        for k in range(0,91,15):q.append((cx+r*math.cos(math.radians(a+k)),cy+r*math.sin(math.radians(a+k))))
    return np.array(q)
def cora(cx,cy,k):
    t=np.linspace(0,2*np.pi,40,endpoint=False);return np.c_[cx+k*16*np.sin(t)**3,cy-k*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))]
mola=lambda t,a:0 if t<a else 1+math.exp(-6*(t-a))*math.sin(14*(t-a)-math.pi/2)*(1 if t>a else 0) if t>a else 0
CY=640
def calend(D,t):
    r=2*math.sin(t*1.6);X,Y=540,CY+8*math.sin(t*1.6)
    P=lambda x,y:tuple(R_([[x,y]],r)[0]+[X,Y])
    x,y=P(12,16);D.rr(x,y,430,470,40,MAR,r);D.rr(X,Y,430,470,40,AG,r);x,y=P(0,-170);D.rr(x,y,430,132,40,CO,r);x,y=P(0,-122);D.rr(x,y,430,40,2,CO,r)
    for q in(-120,120):x,y=P(q,-242);D.rr(x,y,24,74,12,MAR,r)
    x,y=P(0,-172);D.rosto(x,y,1.25,t,rot=r,cor=MAR)
    k=0
    for j in range(3):
        for i in range(4):
            x,y=P(-147+98*i,-42+98*j);m=(i==2 and j==1)
            D.rr(x,y,78,78,16,SOL if m else CR,r,a=1.4)
            if m:
                z=mola(t,2.7);
                if z>0:D.forma(cora(x,y-2,1.75*z*(1+.10*max(0,math.sin(t*6)))),CO,.8)
            else:
                if t>.35+k*.19:u=min(1,(t-.35-k*.19)/.18);D.li([(x-18,y+2),(x-18+13*u,y+2+15*u)]+([(x-5+25*(u-.4)/.6,y+17-32*(u-.4)/.6)] if u>.4 else []),PT,9)
                k+=1
def vassoura(D,t):
    h=abs(math.sin(t*4.2));r=24+5*math.sin(t*4.2);X,Y=530,CY+30-26*h
    P=lambda x,y:tuple(R_([[x,y]],r)[0]+[X,Y])
    D.el(540,CY+262,205-40*h,17,ROS,a=1)
    D.li([P(0,-60),P(0,275)],MAR,26);D.li([P(-5,-60),P(-5,268)],LAR,10)
    base=[(-60,-120),(60,-120),(112,-262),(74,-286),(38,-268),(0,-296),(-38,-268),(-74,-286),(-112,-262)];D.forma([P(*p) for p in base],SOL,3)
    for q in(-54,-27,0,27,54):D.li([P(q*.8,-140),P(q*1.45,-250)],LAR,6)
    for s_ in(-1,1):D.forma([P(s_*92,-128),P(s_*150,-196-10*math.sin(t*4.2+s_)),P(s_*52,-150)],BE,1.6)
    x,y=P(0,-88);D.rr(x,y,226,128,44,CO,r);x,y=P(0,-42);D.el(x,y,72,44,ROS,r)
    for q in(-24,24):x,y=P(q,-54);D.el(x,y,7,10,MAR,r,a=.4)
    x,y=P(0,-112);D.rosto(x,y,1.45,t,rot=r,boca=False);D.li([P(-20,-26),P(-8,-17),P(8,-17),P(20,-26)],MAR,6)
    x=[P(-104,-60),P(-150,20),P(-110,92),P(-8,104)];b=[]
    for u in np.linspace(0,1,20):b.append(sum(np.array(p)*c for p,c in zip(x,((1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3))))
    D.li(b,PT,13);D.forma(cora(*P(-8,112),1.5),PT,.8)
    for i,(x,y,a) in enumerate(((300,520,-14),(262,650,8),(318,785,-8))):
        u=(t*.9+i*.33)%1;D.tx('pocotó',x-26*u,y-14*u,'FR600i',44,TQ if i%2 else BE,a,int(255*min(1,4*u,3*(1-u))))
def tenis(D,X,Y,k,cor,t,f,so):
    y=1+.022*math.sin(t*1.9+f);P=lambda a,b:(X+a*k,Y+b*k*y)
    S=[(-150,-120),(-120,-150),(-60,-146),(-30,-120),(20,-70),(70,-42),(140,-26),(172,0),(176,34),(-160,34),(-164,-40)]
    p=np.array(S,float)
    for _ in range(2):p=np.concatenate([np.stack([p*.75+np.roll(p,-1,0)*.25,p*.25+np.roll(p,-1,0)*.75],1).reshape(-1,2)])
    D.forma([P(*q) for q in p],cor,2);D.forma([P(*q) for q in [(-146,-132),(-122,-146),(-62,-142),(-44,-126),(-84,-108),(-132,-112)]],MAR,1)
    D.rr(X+6*k,Y+36*k,356*k,44*k,20*k,so,0);D.li([P(-150,34),P(160,34)],MAR,5*k)
    for a,b in((-14,-92),(16,-66),(48,-46)):D.li([P(a-12,b+22),P(a+20,b-6)],CR,9*k)
    D.rosto(X-72*k,Y-46*k,1.05*k,t,True)
def sapatos(D,t):
    D.rr(540,CY+196,560,92,26,MAR,0,o=(6,10));D.rr(540,CY+190,560,92,26,CO,0);D.tx('respire',540,CY+202,'FR600i',50,CR)
    for i in range(12):x=285+46*i;D.li([(x,CY+238),(x,CY+256)],MAR,6)
    tenis(D,590,CY-10,1.05,BE,t,1.2,ROS);tenis(D,470,CY+88,1.12,TQ,t,0,SOL)
    for i in range(3):
        u=(t*.33+i/3)%1;D.tx('z',650+70*u+16*math.sin(u*7),CY-120-150*u,'FR900',int(40+44*u),PT,-10+20*u,int(255*min(1,5*u,2.6*(1-u))))
def amigos(D,t):
    b=math.sin(t*2.4);r1,r2=-5+3*b,6+3*b;D.el(540,CY+250,235,18,ROS,a=1)
    X,Y=402,CY+40;P=lambda x,y:tuple(R_([[x,y]],r1)[0]+[X,Y+205])
    M=(545,CY+92+10*b);D.li([P(80,-150),(500,CY+130+8*b),M],MAR,15)
    x,y=P(0,-150);D.rr(x,y,196,310,46,CR,r1,o=(0,0));x,y=P(0,-150);D.rr(x,y,196,310,46,SOL,r1)
    x,y=P(0,-318);D.rr(x,y,126,46,16,LAR,r1);D.forma([P(-44,-338),P(44,-338),P(15,-428),P(-15,-428)],LAR,1.6);x,y=P(0,-430);D.rr(x,y,32,26,8,CO,r1,a=1)
    x,y=P(0,-92);D.rr(x,y,196,96,4,PT,r1,a=1.4);D.tx('COLA',x,y,'FR900',46,CR,r1);x,y=P(0,-205);D.rosto(x,y,1.35,t,rot=r1)
    X2,Y2=668,CY+22;Q=lambda x,y:tuple(R_([[x,y]],r2)[0]+[X2,Y2]);o=9+7*max(0,math.sin(t*2.4))
    for s_,c in((-1,GR),(1,(168,182,190))):
        B=R_([(-19,10),(19,10),(17,-196),(0,-222),(-17,-196)],s_*o);D.forma([Q(*p) for p in B],c,1.6)
    for s_ in(-1,1):
        B=R_([[s_*64,128]],s_*o*.5)[0];x,y=Q(*B);D.li([Q(0,8),(x,y-20)],BE,34);D.el(x,y,66,74,BE,r2+s_*-12);D.el(x,y,34,42,CR,r2+s_*-12,a=1.2)
    x,y=Q(0,6);D.el(x,y,62,56,BE);D.rosto(x,y-6,1.02,t,rot=r2,cor=CR);D.li([Q(-52,14),(596,CY+104+6*b),M],MAR,15)
    D.el(M[0],M[1],15,15,MAR,a=.6)
    z=mola(t,1.2)
    if z>0:D.forma(cora(545,CY-90-14*abs(math.sin(t*2.4)),4.1*z),CO,1.4)
def fundo(tipo,c,c2):
    im=Image.new('RGB',(W*2,H*2),c);d=ImageDraw.Draw(im)
    if tipo=='xadrez':
        for j in range(0,H*2,120):
            for i in range((j//120%2)*120,W*2,240):d.rectangle((i,j,i+119,j+119),fill=c2)
    if tipo=='listra':
        for i in range(-H*2,W*2,130):d.polygon([(i,0),(i+58,0),(i+58+H,H*2),(i+H,H*2)],fill=c2)
    if tipo=='bola':
        for j,y in enumerate(range(20,H*2,130)):
            for x in range(20+(j%2)*75,W*2,150):d.ellipse((x-24,y-24,x+24,y+24),fill=c2)
    if tipo=='tijolo':
        for j,y in enumerate(range(0,H*2,110)):
            d.line((0,y,W*2,y),fill=c2,width=9)
            for x in range((j%2)*120,W*2,240):d.line((x,y,x,y+110),fill=c2,width=9)
    im=im.resize((W,H),Image.LANCZOS);b=Des(0);b.el(540,CY,362,338,CR,a=3);im=im.convert('RGBA');im.alpha_composite(b.im.resize((W,1000),Image.LANCZOS));return np_(im)[...,:3].copy()
def sub(L,y0,cor,mar):   # linhas de titulo: [(texto,fonte,tam,cor,grifo)]
    im=novo();d=ImageDraw.Draw(im);y=y0
    for ln in L:
        w=sum(F(f,z).getlength(t) for t,f,z,c,g in ln);assert w<=985,(ln,w);x=(W-w)/2
        for t,f,z,c,g in ln:
            q=F(f,z).getlength(t)
            if g:
                r=np.random.default_rng(3);xs=np.linspace(x-4,x+q+4,14);d.line([(a,y+z*.40+r.normal(0,2)) for a in xs],fill=g+(255,),width=11,joint='curve')
            d.text((x,y),t,font=F(f,z),fill=c+(255,),anchor='lm');x+=q
        y+=max(z for _,_,z,_,_ in ln)*1.12
    return np_(im)
def corpo(L,y0,c,cred,cc):
    im=novo();d=ImageDraw.Draw(im);y=y0
    for t in L:assert F('MS600',36).getlength(t)<=940,(t,F('MS600',36).getlength(t));d.text((W/2,y),t,font=F('MS600',36),fill=c+(255,),anchor='mm');y+=49
    f=F('CG600',30);assert f.getlength(cred)<=960,cred;d.text((W/2,y+14),cred,font=f,fill=cc+(255,),anchor='mm');return np_(im)
def olho(t,c):im=novo();ImageDraw.Draw(im).text((W/2,1128),t,font=F('MS700',31),fill=c+(255,),anchor='mm');return np_(im)
def rod(c):im=novo();ImageDraw.Draw(im).text((W/2,1712),'@kncasadeintegracao · www.kncasadeintegracao.com',font=F('MS600',22),fill=c+(255,),anchor='mm');return np_(im)
f9,fi='FR900','FR600i'
ST={
'2027-01-04':dict(des=calend,fd=('xadrez',(255,233,178),(255,224,150)),bx=BE,c=CR,g=SOL,sel=MAR,
 t=[[('Sua agenda tem hora',f9,82,CR,None)],[('para todo mundo.',f9,82,CR,None)],[('E para você?',fi,92,CR,SOL)]],
 b=['Sêneca avisava: só o tempo é nosso.','E Erich Fromm lembrava: gostar de si','e gostar do outro andam juntos.'],r='Sêneca, Cartas a Lucílio · Fromm, A arte de amar, 1956'),
'2027-01-11':dict(des=vassoura,fd=('listra',(200,235,233),(182,226,224)),bx=PT,c=CR,g=SOL,sel=MAR,
 t=[[('Na sua casa,',f9,82,CR,None)],[('a vassoura já virou',f9,82,CR,None)],[('cavalo?',fi,100,CR,SOL)]],
 b=['Walter Benjamin reparou: com as sobras','do nosso mundo, a criança constrói o dela.','Para Susan Isaacs, é a fantasia em ação.'],r='Benjamin, Rua de mão única, 1928 · Isaacs, 1948'),
'2027-01-18':dict(des=sapatos,fd=('bola',(252,214,206),(249,196,186)),bx=SOL,c=MAR,g=CO,sel=MAR,
 t=[[('Chegou em casa',f9,92,MAR,None)],[('ou só estacionou',f9,86,MAR,None)],[('o corpo?',fi,98,MAR,CO)]],
 b=['Para Daniel Stern, o agora dura poucos','segundos. Byung-Chul Han convida:','demore-se neles, sem sapato e sem pressa.'],r='Stern, O momento presente, 2004 · Han, O aroma do tempo, 2016'),
'2027-01-25':dict(des=amigos,fd=('tijolo',(255,226,196),(251,211,172)),bx=TQ,c=CR,g=SOL,sel=MAR,
 t=[[('Quem foi seu',f9,88,CR,None)],[('primeiro amigo',f9,92,CR,None)],[('de escola?',fi,96,CR,SOL)]],
 b=['Aristóteles dizia: ninguém escolheria','viver sem amigos. Harry Stack Sullivan via','no melhor amigo da infância um milagre.'],r='Aristóteles, Ética a Nicômaco · Sullivan, 1953')}
xs=np.arange(W,dtype=np.float32)
def monta(k):
    e=ST[k];return dict(e,fun=fundo(*e['fd']),T=sub(e['t'],1215,e['c'],None),B=corpo(e['b'],1500,e['c'],e['r'],e['c']),O=olho('Boa noite, segunda-feira!',e['c']),R=rod(e['c']),S=np_(selo(196,MAR)))
def quadro(M,t):
    o=M['fun'].copy();D=Des(t);M['des'](D,t);v=D.fim();a=v[...,3:];o[:1000]=v[...,:3]*a+o[:1000]*(1-a)
    e=1052+17*np.sin(xs/115+t*1.0)+7*np.sin(xs/52-t*1.3);m=np.clip(np.arange(1020,H)[:,None]-e[None]+.5,0,1)[...,None].astype(np.float32);o[1020:]=np.array(bgr(M['bx']),np.float32)*m+o[1020:]*(1-m)
    cola(o,M['S']);cola(o,M['R']);cola(o,M['O'],float(ss(.1,.4,t)));ent(o,M['T'],t,.25);ent(o,M['B'],t,1.3);return o
if __name__=='__main__':
    if sys.argv[1]=='p':
        q=[]
        for k in ST:
            M=monta(k)
            q.append(cv2.resize(u8(quadro(M,4.6)),(620,1102),interpolation=cv2.INTER_AREA))
        cv2.imwrite('st/p.png',np.hstack(q))
    else:
        for k in (sys.argv[2:] or ST):
            M=monta(k);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -map_metadata -1 -movflags +faststart st/{k}.mp4'.split(),stdin=subprocess.PIPE)
            for i in range(300):p.stdin.write(u8(quadro(M,i/30)).tobytes())
            p.stdin.close();p.wait();print(k)
