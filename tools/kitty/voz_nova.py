exec(open('base.py').read())
sr=44100;tm,leg=json.load(open('final.json'));y,_=sf.read('final_b.wav',dtype='float32');V={l:y[int(a*sr):int(b*sr)] for l,(a,b) in zip(leg,tm)}
ref=np.sqrt(np.mean([np.mean(x**2) for x in V.values()]))
N={"Au, au, au!":["Au, au, au!","Au! Au! Au!","Au au au!"],"AFF…":["Áfi!","Afe!","Áff!"],"e NEM é atrás de uma bolinha, né?":["E nem é atrás de uma bolinha, né?"],"DÊ SUA PRESENÇA!":["Dê sua presença!","Dê a sua presença!"],"AFF! DEMOROU…":["Áfi! Demorou!","Afe! Demorou!"],"Pateado: Kitty!":["Pateado, Quíti!","Pateado pela Quíti!","Pateado. Quíti!"]}
A={"Au, au, au!":"au au au","AFF…":"afe","e NEM é atrás de uma bolinha, né?":"e nem e atras de uma bolinha ne","DÊ SUA PRESENÇA!":"de sua presenca","AFF! DEMOROU…":"afe demorou","Pateado: Kitty!":"pateado kitty"}
for n,vs in N.items():
    b=None
    for k in range(10):
        vv=vs[:1] if n.startswith('Pateado') else vs
        g=s.GenerationConfig();g.sid=0;g.speed=.9;g.num_steps=14;g.extra={"lang":"pt"};a=t.generate(vv[k%len(vv)],g);x=np.array(a.samples,np.float32);i=np.flatnonzero(np.abs(x)>.012)
        if len(i)<2000:continue
        x=x[max(0,i[0]-900):i[-1]+2600];h=ouve(x,sr);q=difflib.SequenceMatcher(None,nz(h),nz(A[n])).ratio()
        if b is None or q>b[0]:b=(q,x,h,vv[k%len(vv)])
        if q>=.99:break
    print(n,round(b[0],2),'|',b[2],'|',b[3],flush=True);x=b[1]*ref/np.sqrt((b[1]**2).mean());x[:200]*=np.linspace(0,1,200);x[-1200:]*=np.linspace(1,0,1200);V[n]=x
M=[("Tá… vou HABLAR!",.9),("Oi, gente! Eu sou a Kitty!",.7),("Sim… eu FALO!",.5),("AFF…",.9),("Vim contar um segredo…",.8),("Sabe o que vocês, humanos, esquecem?",1.0),("De PARAR!",.8),("Vocês correm, correm, correm…",.6),("e NEM é atrás de uma bolinha, né?",.9),
("De agenda, não entendo NADA.",.6),("De companhia… sou CRAQUE!",.8),("Fico pertinho, sem pressa, quietinha…",.7),("QUASE!",.5),("AFF…",.9),("Às vezes, é só disso que alguém precisa.",1.0),("Neste Natal, além de presente…",.5),("DÊ SUA PRESENÇA!",.9),
("No Ano Novo: mais encontro, mais abraço e menos pressa!",.9),("Chega perto de quem ama, olha no olho…",.6),("e, se tiver rabo, ABANA!",.6),("AFF! DEMOROU…",1.0),("De toda a equipe da KN Casa de Integração®:",.5),("Feliz Natal e um Ano Novo cheio de afeto!",.9),("Por mais carinhos… e petiscos!",.7),
("Em troca: puladas e LAMBEIJOS!",.8),("Barriga à disposição. Que mais?",.8),("Tá? Sempre isso!",.9)]
P=("Pateado: Kitty!",.4)
for nome,R in (("v1",[("Au, au, au!",.5)]+M+[("Au, au, au!",.5),("Tá… vou HABLAR!",.8),P]),("v2",M+[P])):
    o=[];tt=[];pos=0
    for l,p in R:x=V[l];o+=[x,np.zeros(int(p*sr),np.float32)];tt.append([pos/sr,(pos+len(x))/sr]);pos+=len(x)+int(p*sr)
    z=np.concatenate(o);sf.write(nome+'_b.wav',z/np.abs(z).max()*.9,sr);json.dump([tt,[l for l,_ in R]],open(nome+'.json','w'),ensure_ascii=False)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',nome+'_b.wav','-af','rubberband=pitch=1.09:formant=shifted:pitchq=quality,rubberband=pitch=1.16:formant=preserved:pitchq=quality,highpass=f=100,equalizer=f=3500:t=q:w=1.2:g=2,equalizer=f=9000:t=h:w=4000:g=2,acompressor=threshold=-20dB:ratio=2:makeup=2,loudnorm=I=-15:TP=-1.5','-ar','44100',nome+'.wav'],check=True);print('FIM',nome,round(len(z)/sr,1),flush=True)
