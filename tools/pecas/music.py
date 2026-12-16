import numpy as np, wave, sys
sr=44100; dur=float(sys.argv[2]); out=sys.argv[1]
N=int(sr*dur); y=np.zeros(N); L=np.zeros(N); R=np.zeros(N)
def f(n): return 440*2**((n-69)/12)
def piano(n,t0,d,v=0.25,pan=0.5):
    i0=int(t0*sr); m=int(min(d+1.5,dur-t0)*sr)
    if m<=0: return
    t=np.arange(m)/sr; fr=f(n)
    s=sum(a*np.sin(2*np.pi*fr*k*t*(1+0.0004*k))*np.exp(-t*(1.6+k*0.9)) for k,a in zip(range(1,7),[1,.5,.28,.16,.08,.04]))
    s*=np.minimum(1,t/0.006)*v
    L[i0:i0+m]+=s*(1-pan); R[i0:i0+m]+=s*pan
def pad(ns,t0,d,v=0.05):
    i0=int(t0*sr); m=int(min(d,dur-t0)*sr); t=np.arange(m)/sr
    env=np.minimum(1,t/0.8)*np.minimum(1,(d-t)/0.8)
    s=sum(np.sin(2*np.pi*f(n)*t)+0.3*np.sin(2*np.pi*f(n)*2.003*t) for n in ns)*env*v
    L[i0:i0+m]+=s; R[i0:i0+m]+=s
bpm=84; b=60/bpm; bar=4*b
prog=[([48,55,64,67],[60,64,67]),([47,55,62,67],[59,62,67]),([45,52,60,64],[57,60,64]),([41,53,60,65],[57,60,65])]
mel=[[76,74,72,74],[74,72,71,72],[72,71,69,72],[69,72,74,76]]
t=0; k=0
while t<dur-0.5:
    bassn,ch=prog[k%4]
    piano(bassn[0]-12+12,t,bar,0.22,0.45)
    pad(ch,t,bar+0.4)
    for j in range(8):
        n=ch[[0,1,2,1][j%4]]+12
        piano(n,t+j*b/2,b,0.09,0.35+0.3*(j%2))
    if k>=1:
        m=mel[k%4]
        for j,n in enumerate(m): piano(n+12 if k>=5 else n,t+j*b,b*1.5,0.16,0.6)
    t+=bar; k+=1
st=np.stack([L,R],1)
# reverb simples
for d,g in [(0.031,0.35),(0.047,0.3),(0.071,0.25),(0.113,0.18),(0.17,0.12)]:
    s=int(d*sr); st[s:]+=st[:-s]*g*0.5
fade=np.ones(N); fi=int(0.4*sr); fo=int(2.5*sr)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
st*=fade[:,None]; st/=np.abs(st).max()/0.7
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
