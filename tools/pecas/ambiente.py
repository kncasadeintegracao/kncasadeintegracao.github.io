# Sons de ambiente para Reels, no lugar de música (pedido da Dra. Katheryne em 23/12/2026: as trilhas de banda ficaram "chatas").
# Tudo sintetizado aqui, sem gravação de terceiros. Uso: python3 ambiente.py saida.wav duracao estilo   (estilo: mar | chuva | brilhos)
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
if est=='mar':L=[ondas(c) for c in range(2)]
elif est=='chuva':L=[chuva(c) for c in range(2)]
else:L=[ondas(c)*.55+brilhos(c) for c in range(2)]
x=np.stack(L,1);x/=np.abs(x).max()+1e-9;x*=.8
fi=int(1.2*sr);x[:fi]*=np.linspace(0,1,fi)[:,None];fo=int(2*sr);x[-fo:]*=np.linspace(1,0,fo)[:,None]
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
