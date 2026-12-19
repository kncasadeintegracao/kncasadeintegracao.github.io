# Trilha original e festiva (sinos, guizos, palmas e baixo, 120 bpm) para o Reels da noite de Natal. Uso: python3 music_festa.py saida.wav duracao
import numpy as np, wave, sys
sr = 44100; dur = float(sys.argv[2]); N = int(sr*dur); L = np.zeros(N); R = np.zeros(N); rng = np.random.default_rng(7); b = .5
f = lambda n: 440*2**((n-69)/12)
def put(s, t0, v, pan=.5):
    i = int(t0*sr); m = min(len(s), N-i)
    if m > 0: L[i:i+m] += s[:m]*v*(1-pan)*1.4; R[i:i+m] += s[:m]*v*pan*1.4
T = lambda d: np.arange(int(d*sr))/sr
def bell(n, d=1.6):
    t = T(d); w = 2*np.pi*f(n); return (np.sin(w*t)*np.exp(-t*3.2)+.45*np.sin(w*2.76*t)*np.exp(-t*7)+.25*np.sin(w*5.4*t)*np.exp(-t*13)+.3*np.sin(w*2*t)*np.exp(-t*5))*np.minimum(1, t/.002)
def toll(n):
    t = T(4); w = 2*np.pi*f(n); return sum(a*np.sin(w*k*t)*np.exp(-t*q) for k, a, q in [(.5,.5,.7),(1,1,1),(1.19,.5,1.5),(1.5,.35,1.8),(2,.6,2),(2.52,.3,3),(3,.2,4)])
def pluck(n, d=.45):
    t = T(d); return sum(np.sin(2*np.pi*f(n)*k*t)/k*np.exp(-t*(5+2*k)) for k in range(1, 7))*np.minimum(1, t/.004)
def bass(n, d):
    t = T(d); return (np.sin(2*np.pi*f(n)*t)+.35*np.sin(4*np.pi*f(n)*t))*np.minimum(1, t/.008)*np.minimum(1, (d-t)/.05)*np.exp(-t*1.5)
def pad(ns, d):
    t = T(d); e = np.minimum(1, t/.25)*np.minimum(1, (d-t)/.25); return sum(np.sin(2*np.pi*f(n)*q*t)+.3*np.sin(4*np.pi*f(n)*q*t) for n in ns for q in (.998, 1.003))*e
def kick(): t = T(.28); return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))/2))*np.exp(-t*11)
def hp(x): return np.diff(x, prepend=0)
def clap(): t = T(.2); return hp(rng.standard_normal(len(t)))*(np.exp(-t*26)+.6*np.exp(-np.abs(t-.015)*200))
def sleigh(): t = T(.13); return hp(hp(rng.standard_normal(len(t))))*np.exp(-t*38)*.5+sum(np.sin(2*np.pi*q*t) for q in (5200, 6700, 8100))*np.exp(-t*34)*.18
CH = [([48], [60,64,67]), ([43], [59,62,67]), ([45], [60,64,69]), ([41], [60,65,69])]
MEL = [[(0,79),(.5,76),(1,79),(2,84),(3,83)], [(0,79),(1,74),(1.5,76),(2,79),(3,74)], [(0,76),(.5,79),(1,81),(2,84),(2.5,83),(3,81)], [(0,81),(1,77),(2,79),(2.5,77),(3,74)],
       [(0,84),(.5,83),(1,84),(2,88),(3,86)], [(0,83),(1,79),(1.5,81),(2,83),(3,86)], [(0,84),(.5,83),(1,81),(2,84),(3,88)], [(0,86),(.5,84),(1,81),(2,83),(3,86)]]
bars = int(dur/2); put(toll(60), 0, .5); put(toll(67), 1, .28)
for k in range(bars):
    t0 = k*2.; (bn,), ch = CH[k % 4]; last = k >= bars-1
    if last: bn, ch = 48, [60,64,67,72]
    put(pad(ch, 2.2), t0, .035)
    if last:
        for j, n in enumerate([72,76,79,84]): put(bell(n+(0 if j < 3 else 0), 2), t0+j*.04, .3)
        put(kick(), t0, .6); put(bass(bn, 1.8), t0, .4); continue
    for j in range(8): put(sleigh(), t0+j*.25, .34 if j % 2 == 0 else .2, .62)
    for j in range(8): put(pluck(ch[[0,1,2,1][j % 4]]+12), t0+j*.25, .09, .25+.5*(j % 2))
    if k >= 1:
        for q in (0, .75, 1, 1.5): put(bass(bn+(12 if q == 1.5 else 0), .42), t0+q, .34)
        for q in (.5, 1.5): put(clap(), t0+q, .3, .45)
    if k >= 2:
        for q in range(4): put(kick(), t0+q*b, .62)
    for q, n in MEL[(k+(4 if k >= 8 else 0)) % 8]:
        put(bell(n), t0+q*b, .26 if k else .15, .55)
        if k >= 11: put(bell(n+12, 1), t0+q*b, .09, .4)
X = np.stack([L, R], 1)
for d, g in [(.029,.3),(.053,.24),(.083,.2),(.131,.14),(.19,.1)]: s = int(d*sr); X[s:] += X[:-s]*g*.6
fo = int(1.2*sr); X[-fo:] *= np.linspace(1, 0, fo)[:, None]; X = np.tanh(X/np.abs(X).max()*1.9)*.8
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((X*32767).astype(np.int16).tobytes()); w.close()
