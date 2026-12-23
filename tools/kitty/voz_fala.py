# Fala semanal da Kitty, voz A, a partir de um roteiro em JSON (desde 23/12/2026).
# Uso, na pasta do modelo (com base.py = voz_base.py e frases_prontas.* ao lado): python3 voz_fala.py roteiro.json saida
# roteiro.json: {"novas": {"Legenda": ["como se diz", ...]}, "ouvir": {"Legenda": "o que o Whisper deve ouvir"}, "ordem": [["Legenda", pausa], "K", ...]}
# "K" marca o corte do story (depois de "Ela conta no próximo post!"). Frases fixas (Au, au, au!; Tá… vou HABLAR!; QUASE!; AFF…; fecho) vêm de frases_prontas.
import sys as _s;_A=_s.argv[1:];_s.argv=[_s.argv[0]]
exec(open('base.py').read())
import json as J
RJ=J.load(open(_A[0]));nome=_A[1]
sr=44100;tm,leg=J.load(open('frases_prontas.json'));y,_=sf.read('frases_prontas.flac',dtype='float32');V={l:y[int(a*sr):int(b*sr)] for l,(a,b) in zip(leg,tm)}
ref=np.sqrt(np.mean([np.mean(V[l]**2) for l in leg]))
for n,vs in RJ['novas'].items():
    al=RJ['ouvir'][n];b=None
    for k in range(12):
        g=s.GenerationConfig();g.sid=0;g.speed=.92;g.num_steps=14;g.extra={"lang":"pt"};a=t.generate(vs[k%len(vs)],g);x=np.array(a.samples,np.float32);i=np.flatnonzero(np.abs(x)>.012)
        if len(i)<2000:continue
        x=x[max(0,i[0]-900):i[-1]+2600];h=ouve(x,sr);q=difflib.SequenceMatcher(None,nz(h),nz(al)).ratio()
        if b is None or q>b[0]:b=(q,x,h)
        if q>=.99:break
    print(n,round(b[0],2),'|',b[2],flush=True);x=b[1]*ref/np.sqrt((b[1]**2).mean());x[:200]*=np.linspace(0,1,200);x[-1200:]*=np.linspace(1,0,1200);V[n]=x
o=[];tt=[];L=[];pos=0;corte=None
for r_ in RJ['ordem']:
    if r_=='K':corte=pos/sr;continue
    l,p=r_;x=V[l];o+=[x,np.zeros(int(p*sr),np.float32)];L.append(l);tt.append([pos/sr,(pos+len(x))/sr]);pos+=len(x)+int(p*sr)
z=np.concatenate(o);sf.write(nome+'_b.wav',z/np.abs(z).max()*.9,sr);J.dump([tt,L,corte],open(nome+'.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',nome+'_b.wav','-af','rubberband=pitch=1.09:formant=shifted:pitchq=quality,rubberband=pitch=1.16:formant=preserved:pitchq=quality,highpass=f=100,equalizer=f=3500:t=q:w=1.2:g=2,equalizer=f=9000:t=h:w=4000:g=2,acompressor=threshold=-20dB:ratio=2:makeup=2,loudnorm=I=-15:TP=-1.5','-ar','44100',nome+'.wav'],check=True);print('FIM',round(len(z)/sr,1),'corte',round(corte,2),flush=True)
