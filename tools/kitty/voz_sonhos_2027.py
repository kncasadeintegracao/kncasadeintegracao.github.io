exec(open('base.py').read())
sr=44100;tm,leg=json.load(open('v1.json'));y,_=sf.read('v1_b.wav',dtype='float32');V={l:y[int(a*sr):int(b*sr)] for l,(a,b) in zip(leg,tm)}
t2,l2=json.load(open('sonhos3.json'));y2,_=sf.read('sonhos3_b.wav',dtype='float32')
for l,(a,b) in zip(l2,t2):V[l]=y2[int(a*sr):int(b*sr)]
ref=np.sqrt(np.mean([np.mean(V[l]**2) for l in l2]))
# legenda: (dito[], o que o Whisper deve ouvir)
N={'Mas EU tenho um plano, tá?':(['Mas eu tenho um plano, tá?'],'mas eu tenho um plano ta'),
'Então mudei o plano:':(['Então, mudei o plano.','Então mudei o plano!'],'entao mudei o plano'),
'E o plano da minha mãe?':(['E o plano da minha mãe?'],'e o plano da minha mae'),
'Fala, mãe!':(['Fala, mãe!'],'fala mae'),
'E VOCÊS, humanos? Qual é o plano?':(['E vocês, humanos? Qual é o plano?'],'e voces humanos qual e o plano'),
'Conta aqui para mim!':(['Conta aqui para mim!'],'conta aqui para mim')}
for n,(vs,al) in N.items():
    b=None
    for k in range(12):
        g=s.GenerationConfig();g.sid=0;g.speed=.92;g.num_steps=14;g.extra={"lang":"pt"};a=t.generate(vs[k%len(vs)],g);x=np.array(a.samples,np.float32);i=np.flatnonzero(np.abs(x)>.012)
        if len(i)<2000:continue
        x=x[max(0,i[0]-900):i[-1]+2600];h=ouve(x,sr);q=difflib.SequenceMatcher(None,nz(h),nz(al)).ratio()
        if b is None or q>b[0]:b=(q,x,h)
        if q>=.99:break
    print(n,round(b[0],2),'|',b[2],flush=True);x=b[1]*ref/np.sqrt((b[1]**2).mean());x[:200]*=np.linspace(0,1,200);x[-1200:]*=np.linspace(1,0,1200);V[n]=x
R=[('Au, au, au!',.4),('Tá… vou HABLAR!',.6),('Oi, gente! Kitty de novo!',.55),('Hoje o assunto é SÉRIO…',.5),('META de Ano Novo!',.65),('Vocês, humanos, fazem uma lista ENORME…',.45),('e, em fevereiro… cadê a lista?',.5),('AFF…',.65),
('Mas EU tenho um plano, tá?',.6),('Não pular nas visitas…',.6),('QUASE!',.4),('AFF…',.55),('Não roubar petisco…',.6),('QUASE!',.4),('DEMOROU…',.65),('Então mudei o plano:',.5),('UM petisco de cada vez!',.6),('Viu? Sonho bom é o que cabe na pata!',.75),
('E o plano da minha mãe?',.45),('Fala, mãe!',.6),'K',
('E VOCÊS, humanos? Qual é o plano?',.7),('Quer caminhar? Começa até a esquina.',.45),('E leva um cachorro, que AJUDA!',.65),('E, se um dia não der… tudo bem!',.5),('Deita, rola… e faz cara de santa.',.5),('Comigo SEMPRE funciona!',.65),('Conta aqui para mim!',.7),
('De toda a equipe da KN Casa de Integração®:',.4),('um 2027 cheio de sonhos possíveis!',.7),('Por mais carinhos… e petiscos!',.5),('Em troca: puladas e LAMBEIJOS!',.55),('Barriga à disposição. Que mais?',.6),('Tá? Sempre isso!',.65),('Au, au, au!',.5),('Pateado: Kitty!',.4)]
o=[];tt=[];L=[];pos=0;corte=None
for r_ in R:
    if r_=='K':corte=pos/sr;continue
    l,p=r_;x=V[l];o+=[x,np.zeros(int(p*sr),np.float32)];L.append(l);tt.append([pos/sr,(pos+len(x))/sr]);pos+=len(x)+int(p*sr)
z=np.concatenate(o);sf.write('sonhos4_b.wav',z/np.abs(z).max()*.9,sr);json.dump([tt,L,corte],open('sonhos4.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','sonhos4_b.wav','-af','rubberband=pitch=1.09:formant=shifted:pitchq=quality,rubberband=pitch=1.16:formant=preserved:pitchq=quality,highpass=f=100,equalizer=f=3500:t=q:w=1.2:g=2,equalizer=f=9000:t=h:w=4000:g=2,acompressor=threshold=-20dB:ratio=2:makeup=2,loudnorm=I=-15:TP=-1.5','-ar','44100','sonhos4.wav'],check=True);print('FIM',round(len(z)/sr,1),'corte',round(corte,2),flush=True)
