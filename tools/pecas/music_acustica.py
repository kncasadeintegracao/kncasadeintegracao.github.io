# Versão ACÚSTICA: trilha original e animada tocada com instrumentos acústicos gravados de verdade (banco GeneralUser GS, de S. Christian Collins:
# uso livre, inclusive comercial). Composição e arranjo do Claude. Acústico alegre (violões, piano, baixo acústico, assovio, palmas, pandeiro e shaker), 118 bpm, Ré maior (D A Bm G).
# Uso: python3 music_banda.py saida.wav duracao [festa]   (festa = guizos de Natal)   SF2 em $KN_SF2
import sys, os, wave, numpy as np, tinysoundfont as tsf
from scipy.signal import fftconvolve, butter, lfilter
sr=44100; dur=float(sys.argv[2]); festa=len(sys.argv)>3; rng=np.random.default_rng(7)
SF=os.environ.get("KN_SF2","/tmp/kn_work/mus/sf/gu.sf2")
s=tsf.Synth(samplerate=sr,gain=-6); sf=s.sfload(SF)
P={0:0,1:25,2:32,3:24,4:12,5:48,6:78}   # piano, violão de aço, baixo acústico, violão de náilon, marimba, cordas, assovio
for c,p in P.items(): s.program_select(c,sf,0,p)
s.program_select(9,sf,128,40,True)   # kit de vassourinha
bt=60/118; bar=4*bt; e8=bt/2; s16=bt/4; E=[]
def nt(t,c,k,v,d):
    t=max(0,t+rng.normal(0,.004)); v=int(np.clip(v+rng.integers(-7,8),1,127)); E.append((t,1,c,k,v)); E.append((t+d,0,c,k,0))
def dr(t,k,v): nt(t,9,k,v,.1)
CH=[[50,54,57,62,66],[45,52,57,61,64],[47,54,59,62,66],[43,50,55,59,62]]; RT=[38,45,47,43]   # D A Bm G
MEL=[[(0,78,1),(1,81,1),(2,86,2),(4,85,1),(5,86,1),(6,81,2)],[(0,88,1),(1,85,1),(2,81,2),(4,83,1),(5,85,1),(6,88,2)],
     [(0,86,1),(1,83,1),(2,78,2),(4,81,1),(5,83,1),(6,86,2)],[(0,83,2),(2,81,1),(3,79,1),(4,78,1),(5,76,1),(6,81,2)]]
nb=int(np.ceil(dur/bar))+1
for b in range(nb):
    t0=b*bar; c=b%4; ch=CH[c]; intro=b<2; ref=b>=6
    nt(t0,5,ch[1],50 if not ref else 62,bar*.98); nt(t0,5,ch[3],46 if not ref else 58,bar*.98)
    for i,(q,dn) in enumerate([(0,1),(2,1),(3,0),(5,0),(6,1),(7,0)]):            # violão: batida pop
        for j,k in enumerate(ch if dn else ch[::-1]): nt(t0+q*e8+j*.011,1,k+12,(88 if dn else 66),e8*1.6)
    for q in (1,3,5,7):                                                          # piano no contratempo
        for k in ch[1:]: nt(t0+q*e8,0,k+12,62 if not intro else 54,e8*.7)
    if b==1:
        for q in range(4): dr(t0+4*e8+q*e8,39,80+q*8)
    for q in range(4):
        tb=t0+q*bt
        if not intro: dr(tb,36,92)
        if q in(1,3): dr(tb,38,84 if not intro else 60); dr(tb,39,96)
        if not intro or q>0:
            dr(tb+e8,69,52)
        for x in range(4): dr(tb+x*s16,82,44 if x%2 else 60); dr(tb+x*s16,54,30 if x%2 else 42)
        if festa:
            for x in range(2): dr(tb+x*e8,83,72 if x else 92)
        if not intro:
            nt(tb,2,RT[c],105,e8*.85); nt(tb+e8,2,RT[c]+(12 if q%2 else 7),92,e8*.8)
    pass
    if not intro:
        for st,k,l in MEL[c]:
            nt(t0+st*e8,6,k,96 if ref else 88,l*e8*.95)
            if ref: nt(t0+st*e8,4,k,84,l*e8)
    if not intro:
        for q,k in enumerate([ch[0]+12,ch[2]+12,ch[3]+12,ch[4]+12,ch[3]+12,ch[2]+12,ch[4]+12,ch[3]+12]): nt(t0+q*e8,3,k,70,e8*1.8)
E.sort()
n=int((dur+1)*sr); out=np.zeros((n,2),np.float32); pos=0
for t,on,c,k,v in E:
    i=min(int(t*sr),n)
    if i>pos: out[pos:i]=np.frombuffer(s.generate(i-pos),np.float32).reshape(-1,2); pos=i
    (s.noteon(c,k,v) if on else s.noteoff(c,k))
if pos<n: out[pos:]=np.frombuffer(s.generate(n-pos),np.float32).reshape(-1,2)
ir=rng.standard_normal(int(1.1*sr))*np.exp(-np.linspace(0,7,int(1.1*sr))); b_,a_=butter(2,5000/(sr/2)); ir=lfilter(b_,a_,ir); ir/=np.sqrt((ir**2).sum())
wet=np.stack([fftconvolve(out[:,0],ir)[:n],fftconvolve(out[:,1],ir[::-1].copy())[:n]],1)
x=(out+.14*wet)[:int(dur*sr)]; m=len(x); x*=np.minimum(1,(m-np.arange(m))/(1.6*sr))[:,None]
x=np.tanh(1.2*x/np.abs(x).max())/np.tanh(1.2)*.9
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
