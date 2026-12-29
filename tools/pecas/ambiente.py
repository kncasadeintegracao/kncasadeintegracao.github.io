# Sons de ambiente para Reels, no lugar de música (pedido da Dra. Katheryne em 23/12/2026: as trilhas de banda ficaram "chatas").
# Padrão para Reels até a Dra. Katheryne pedir outra coisa (23/12/2026): sons de natureza, singelos. Ela aprovou mar, mar com brilhos e chuva leve.
# Tudo sintetizado aqui, sem gravação de terceiros. Uso: python3 ambiente.py saida.wav duracao estilo   (estilo: mar | chuva | brilhos | passaros | riacho | sinos | grilos | vidro | mata | fogueira)
import sys,wave,numpy as np
from scipy.signal import butter,lfilter
sr=44100;d=float(sys.argv[2]);est=sys.argv[3];n=int(sr*d);rng=np.random.default_rng(23);t=np.arange(n)/sr
lp=lambda x,f:lfilter(*butter(2,f/(sr/2)),x);hp=lambda x,f:lfilter(*butter(2,f/(sr/2),'high'),x);bp=lambda x,a,b:lfilter(*butter(2,[a/(sr/2),b/(sr/2)],'band'),x)
def ondas(ch):
    w=rng.standard_normal(n);b=np.cumsum(w);b-=lp(b,2);b/=np.abs(b).max()
    env=np.zeros(n);p=rng.uniform(0,2)
    while p<d:   # cada onda: sobe, quebra, recua
        L=rng.uniform(5,8.5);i=np.arange(int(p*sr),min(n,int((p+L)*sr)));u=(i/sr-p)/L
        env[i]+=np.where(u<.45,(u/.45)**2,np.exp(-(u-.45)*6))*rng.uniform(.7,1);p+=L*rng.uniform(.55,.8)
    corpo=lp(b,500+ch*40)*(.25+env)*.9
    espuma=hp(rng.standard_normal(n),2500)*np.clip(env-.5,0,1)**1.5*.18
    return corpo+espuma
def chuva(ch):
    x=bp(rng.standard_normal(n),900,9000)*.10
    for k in range(int(d*70)):
        i=int(rng.uniform(0,n-2000));m=int(rng.uniform(150,500));g=rng.uniform(.05,.35)*np.exp(-np.arange(m)/(m/5))
        x[i:i+m]+=bp(rng.standard_normal(m+64),rng.uniform(1500,4000),7000)[64:]*g
    return x
def brilhos(ch):
    x=np.zeros(n);esc=[1046.5,1174.7,1318.5,1568,1760,2093,2349.3,2637]
    p=.3
    while p<d-1.5:
        f=esc[rng.integers(len(esc))];m=int(2.2*sr);u=np.arange(m)/sr;i=int(p*sr)
        s=(np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*f*2.76*u)+.15*np.sin(2*np.pi*f*5.4*u))*np.exp(-u*3.2)*rng.uniform(.10,.22)
        e=min(m,n-i);x[i:i+e]+=s[:e];p+=rng.choice([.25,.5,.75,1.0])
    y=x.copy()
    for k,dl in enumerate([.21,.37,.53]):j=int(dl*sr*(1+.03*ch));y[j:]+=x[:-j]*(.45/(k+1))
    return y
def passaros(ch):
    x=hp(rng.standard_normal(n),300)*.012  # brisa
    x=lp(x,1500)
    p=rng.uniform(.2,.8)
    while p<d-1:
        f0=rng.uniform(2600,4200);k=rng.integers(2,6);i=int(p*sr)
        for j in range(k):   # um canto = 2 a 5 trinados
            m=int(rng.uniform(.06,.14)*sr);u=np.arange(m)/sr;sw=f0*(1+rng.uniform(-.25,.35)*u/u[-1])
            s_=np.sin(2*np.pi*np.cumsum(sw)/sr+2*np.sin(2*np.pi*rng.uniform(25,45)*u))*np.sin(np.pi*u/u[-1])**2*rng.uniform(.10,.2)
            a=i+j*int(m*1.3);e=min(m,n-a)
            if e>0:x[a:a+e]+=s_[:e]*(.6 if ch else 1)
        p+=rng.uniform(.5,1.8)
    return x
def riacho(ch):
    x=bp(rng.standard_normal(n),300,3000)*.05
    for k in range(int(d*45)):
        i=int(rng.uniform(0,n-4000));m=int(rng.uniform(600,2500));u=np.arange(m)/sr;f=rng.uniform(400,1400)*(1+u*rng.uniform(2,6))
        x[i:i+m]+=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-u*rng.uniform(25,60))*rng.uniform(.04,.12)
    return x+passaros(ch)*.35
def sinos(ch):
    x=lp(rng.standard_normal(n),700)*.04*(1+.6*np.sin(2*np.pi*t/7+ch));esc=[784,880,1046.5,1174.7,1318.5,1568]
    p=.4
    while p<d-2:
        for j in range(rng.integers(1,4)):
            f=esc[rng.integers(len(esc))];m=int(3*sr);u=np.arange(m)/sr;i=int((p+j*rng.uniform(.08,.2))*sr)
            s_=(np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*2.4*u)+.25*np.sin(2*np.pi*f*4.1*u))*np.exp(-u*1.6)*rng.uniform(.06,.13)
            e=min(m,n-i);x[i:i+e]+=s_[:e]
        p+=rng.uniform(1.2,2.6)
    return x
def grilos(ch):
    # noite calma: brisa bem baixa, tres grilinhos em alturas diferentes e um sapinho ao longe
    q=np.random.default_rng(5);x=hp(lp(q.standard_normal(n),900),200)*.022*(1+.4*np.sin(2*np.pi*t/9+ch))
    for f0,per,g0,pan,puls in((4350,.92,.17,(1,.45),4),(4820,1.17,.11,(.4,1),3),(3950,1.55,.07,(.8,.8),5)):
        p=q.uniform(0,.8)
        while p<d-.5:
            f=f0*q.uniform(.995,1.005);v=g0*q.uniform(.75,1)*pan[ch]
            for j in range(puls):
                i=int((p+j*.042)*sr);m=int(.030*sr);u=np.arange(m)/sr;e=min(m,n-i)
                if e>0:x[i:i+e]+=((np.sin(2*np.pi*f*u)+.18*np.sin(4*np.pi*f*u))*np.sin(np.pi*u/u[-1])**1.5*v*(.6+.4*j/puls))[:e]
            p+=per*q.uniform(.92,1.1)+(q.uniform(1,2.2) if q.random()<.12 else 0)
    p=2.6
    while p<d-1:
        for j in range(2):
            i=int((p+j*.28)*sr);m=int(.16*sr);u=np.arange(m)/sr;e=min(m,n-i)
            if e>0:x[i:i+e]+=(np.sin(2*np.pi*(410-160*u)*u)*(.6+.4*np.sin(2*np.pi*46*u))*np.sin(np.pi*u/u[-1])**2*.045*(1,.7)[ch])[:e]
        p+=q.uniform(4.5,7)
    return x
def vidro(ch):   # chuva mansa no vidro do carro, com pingos soltos e trovoada bem longe
    x=lp(chuva(ch),2600)*.9+lp(rng.standard_normal(n),900)*.05
    for k in range(int(d*7)):
        i=int(rng.uniform(0,n-5000));m=int(rng.uniform(900,2200));u=np.arange(m)/sr;f=rng.uniform(700,1500)
        x[i:i+m]+=np.sin(2*np.pi*f*(1-u*3)*u)*np.exp(-u*rng.uniform(90,160))*rng.uniform(.05,.14)
    for p in (6.5,17):
        i=int(p*sr);m=min(int(4*sr),n-i);u=np.arange(m)/sr;x[i:i+m]+=hp(lp(rng.standard_normal(m),260),90)*np.sin(np.pi*u/u[-1])**2*.22
    return x
def mata(ch):    # vento nas folhas, grilos ao longe e sapinhos
    v=bp(rng.standard_normal(n),500,5000)*.07*(.45+.55*np.sin(2*np.pi*t/9+ch*.4)**2);x=v+grilos(ch)*.35;q=np.random.default_rng(77);p=1.4
    while p<d-1.5:
        f=q.uniform(520,760);r=q.integers(2,5)
        for j in range(r):
            i=int((p+j*.21)*sr);m=int(.11*sr);u=np.arange(m)/sr;e=min(m,n-i)
            if e>0:x[i:i+e]+=(np.sin(2*np.pi*(f+500*u)*u)*(.55+.45*np.sin(2*np.pi*70*u))*np.sin(np.pi*u/u[-1])**1.5*.09*(1,.65)[(ch+j)%2])[:e]
        p+=q.uniform(1.8,3.6)
    return x
def fogueira(ch):   # fogueira calma: sopro do fogo, estalinhos de lenha e um grilo distante
    q=np.random.default_rng(31);x=hp(lp(q.standard_normal(n),650),120)*.07*(1+.35*np.sin(2*np.pi*t/5.3)+.2*np.sin(2*np.pi*t/1.9+ch))
    p=.2
    while p<d-.6:   # estalos em grupinhos
        for j in range(q.integers(1,6)):
            i=int((p+j*q.uniform(.02,.09))*sr);m=int(q.uniform(120,700));g=q.uniform(.08,.42)*np.exp(-np.arange(m)/(m/6))
            if i+m<n:x[i:i+m]+=bp(q.standard_normal(m+64),q.uniform(700,1800),q.uniform(3500,7000))[64:]*g*(1 if (j+ch)%2 else .6)
        p+=q.uniform(.12,.75)
    return x+grilos(ch)*.22
if est=='mar':L=[ondas(c) for c in range(2)]
elif est=='chuva':L=[chuva(c) for c in range(2)]
elif est=='brilhos':L=[ondas(c)*.55+brilhos(c) for c in range(2)]
else:L=[globals()[est](c) for c in range(2)]
x=np.stack(L,1);x/=np.abs(x).max()+1e-9;x*=.8
fi=int(1.2*sr);x[:fi]*=np.linspace(0,1,fi)[:,None];fo=int(2*sr);x[-fo:]*=np.linspace(1,0,fo)[:,None]
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
