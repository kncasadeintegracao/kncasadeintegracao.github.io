"""Voz nova da Kitty (19/12/2026): menina de uns 12 anos, clara e brasileira (a primeira, do kitty.py, foi reprovada por soar artificial).
Uso: python3 voz_menina.py 0 saida 1.09 1.16 0.92   (voz, nome, tom com timbre, tom sem timbre, velocidade). Cada frase é transcrita e regravada até sair clara.
Baixar antes, na pasta de trabalho (github.com/k2-fsa/sherpa-onnx/releases): tts-models/sherpa-onnx-supertonic-tts-int8-2026-03-06 (OpenRAIL-M) e asr-models/sherpa-onnx-whisper-small (na pasta acima)."""
import sys,re,json,subprocess,difflib,unicodedata,numpy as np,soundfile as sf,sherpa_onnx as s
S='sherpa-onnx-supertonic-tts-int8-2026-03-06/';d='../sherpa-onnx-whisper-small'
t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=S+'duration_predictor.int8.onnx',text_encoder=S+'text_encoder.int8.onnx',vector_estimator=S+'vector_estimator.int8.onnx',vocoder=S+'vocoder.int8.onnx',tts_json=S+'tts.json',unicode_indexer=S+'unicode_indexer.bin',voice_style=S+'voice.bin'),num_threads=1)))
r=s.OfflineRecognizer.from_whisper(encoder=d+'/small-encoder.int8.onnx',decoder=d+'/small-decoder.int8.onnx',tokens=d+'/small-tokens.txt',language='pt',num_threads=1)
# (legenda, como se diz, pausa depois)
F=[("Tá… vou HABLAR!","Tá! Vou ablar!",.9),("Oi, gente! Eu sou a Kitty!","Oi, gente! Eu sou a Quíti!",.7),("Sim… eu FALO!","Sim! Eu falo!",.5),("Surpresos?","Surpresos?",.8),
("Vim contar um segredo…","Vim contar um segredo.",.8),("Sabe o que vocês, humanos, esquecem?","Sabe o que vocês humanos esquecem?",1.0),("De PARAR!","De parar!",.8),
("Vocês correm, correm, correm…","Vocês correm, correm, correm...",.6),("e nem é atrás de bolinha, né?","E nem é atrás de bolinha, né?",.9),
("De agenda, não entendo NADA.","De agenda, não entendo nada!",.6),("De companhia… sou CRAQUE!","De companhia, sou craque!",.8),
("Fico pertinho, sem pressa, quietinha…","Fico pertinho, sem pressa, quietinha.",.7),("QUASE!","Quase!",.8),("Às vezes, é só disso que alguém precisa.","Às vezes, é só disso que alguém precisa.",1.0),
("Neste Natal, além de presente…","Neste Natal, além de presente,",.5),("dá PRESENÇA!","Dá presença!",.9),("No Ano Novo: mais encontro, mais abraço e menos pressa!","No Ano Novo, mais encontro, mais abraço, e menos pressa!",.9),
("Chega perto de quem ama, olha no olho…","Chega perto de quem ama. Olha no olho.",.6),("e, se tiver rabo, ABANA!","E se tiver rabo, abana!",1.0),
("De toda a equipe da KN Casa de Integração®:","De toda a equipe da Cá Ene, Casa de Integração,",.5),("Feliz Natal e um Ano Novo cheio de afeto!","Feliz Natal, e um Ano Novo cheio de afeto!",.9),
("Por mais carinhos… e petiscos!","Por mais carinhos, e petiscos!",.7),("Em troca: puladas e LAMBEIJOS!","Em troca, puladas e lambeijos!",.8),("Barriga à disposição. Que mais?","Barriga à disposição! Que mais?",.8),
("Tá? Sempre isso!","Tá? Sempre isso!",.9),("Pateado: Kitty!","Pateado, Quíti!",.4)]
nz=lambda x:re.sub(r'[^a-z]','',unicodedata.normalize('NFD',x.lower()).replace('kitty','quiti').replace('kn','caene'))
def ouve(x,sr):
    y=np.interp(np.arange(0,len(x),sr/16000),np.arange(len(x)),x).astype(np.float32);y=np.concatenate([np.zeros(4000,np.float32),y,np.zeros(6000,np.float32)]);z=r.create_stream();z.accept_waveform(16000,y);r.decode_stream(z);return z.result.text
sid=int(sys.argv[1]);nome=sys.argv[2];p1=float(sys.argv[3]);p2=float(sys.argv[4]);vel=float(sys.argv[5]);o=[];tm=[];pos=0;sr=44100
for leg,dito,pa in F:
    best=None
    for k in range(4):
        g=s.GenerationConfig();g.sid=sid;g.speed=vel;g.num_steps=12;g.extra={"lang":"pt"};a=t.generate(dito,g);x=np.array(a.samples,np.float32);e=np.abs(x)>.012;i=np.flatnonzero(e);x=x[max(0,i[0]-900):i[-1]+2600]
        h=ouve(x,sr);q=difflib.SequenceMatcher(None,nz(h),nz(dito)).ratio()
        if best is None or q>best[0]:best=(q,x,h)
        if q>.93:break
    q,x,h=best;x=x/np.sqrt((x**2).mean())*.09;n=200;x[:n]*=np.linspace(0,1,n);x[-1200:]*=np.linspace(1,0,1200);print(round(q,2),'|',leg,'|',h,flush=True);o+=[x,np.zeros(int(pa*sr),np.float32)];tm.append([pos/sr,(pos+len(x))/sr]);pos+=len(x)+int(pa*sr)
y=np.concatenate(o);sf.write(nome+'_b.wav',y/np.abs(y).max()*.9,sr);json.dump([tm,[f[0] for f in F]],open(nome+'.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',nome+'_b.wav','-af',f'rubberband=pitch={p1}:formant=shifted:pitchq=quality,rubberband=pitch={p2}:formant=preserved:pitchq=quality,highpass=f=100,equalizer=f=3500:t=q:w=1.2:g=2,equalizer=f=9000:t=h:w=4000:g=2,acompressor=threshold=-20dB:ratio=2:makeup=2,loudnorm=I=-15:TP=-1.5','-ar','44100',nome+'.wav'],check=True);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',nome+'.wav','-b:a','192k',nome+'.mp3'],check=True);print('FIM',round(len(y)/sr,1))
