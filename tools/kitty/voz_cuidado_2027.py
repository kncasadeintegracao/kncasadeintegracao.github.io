# Fala da Kitty de 7/1/2027 ("Kitty se cuida… QUASE!"): voz A. Rodar na pasta do modelo, com base.py (= voz_base.py) e frases_prontas.* ao lado.
exec(open('base.py').read())
sr=44100;tm,leg=json.load(open('frases_prontas.json'));y,_=sf.read('frases_prontas.flac',dtype='float32');V={l:y[int(a*sr):int(b*sr)] for l,(a,b) in zip(leg,tm)}
ref=np.sqrt(np.mean([np.mean(V[l]**2) for l in leg]))
# legenda: (como se diz[], o que o Whisper deve ouvir)
N={'Oi, gente! Kitty de novo!':(['Oi, gente! Quíti de novo!'],'oi gente quiti de novo'),
'Voltei das férias… e a KN também!':(['Voltei das férias! E a Cá Ene também!'],'voltei das ferias e a caene tambem'),
'Hoje o assunto é AUTOCUIDADO.':(['Hoje o assunto é autocuidado.'],'hoje o assunto e autocuidado'),
'Vocês, humanos, cuidam de todo mundo…':(['Vocês, humanos, cuidam de todo mundo.'],'voces humanos cuidam de todo mundo'),
'e de vocês mesmos… cadê?':(['E de vocês mesmos? Cadê?'],'e de voces mesmos cade'),
'Eu me cuido TODO dia, tá?':(['Eu me cuido todo dia, tá?'],'eu me cuido todo dia ta'),
'Tomo banho toda semana…':(['Tomo banho toda semana.'],'tomo banho toda semana'),
'Durmo cedinho, sem bagunça…':(['Durmo cedinho, sem bagunça.'],'durmo cedinho sem bagunca'),
'DEMOROU…':(['Demorou!','Demorou...'],'demorou'),
'Mas uma coisa eu NUNCA esqueço:':(['Mas uma coisa eu nunca esqueço.'],'mas uma coisa eu nunca esqueco'),
'pedir colo quando preciso!':(['Pedir colo quando preciso!'],'pedir colo quando preciso'),
'Viu? Pedir ajuda também é se cuidar.':(['Viu? Pedir ajuda também é se cuidar.'],'viu pedir ajuda tambem e se cuidar'),
'E o que a minha mãe acha disso?':(['E o que a minha mãe acha disso?'],'e o que a minha mae acha disso'),
'Ela conta no próximo post!':(['Ela conta no próximo póst!'],'ela conta no proximo post'),
'E VOCÊS, humanos? Como vão se cuidar este ano?':(['E vocês, humanos? Como vão se cuidar este ano?'],'e voces humanos como vao se cuidar este ano'),
'Conta aqui para mim!':(['Conta aqui para mim!'],'conta aqui para mim'),
'um 2027 com muito cuidado e carinho!':(['Um dois mil e vinte e sete com muito cuidado e carinho!'],'um dois mil e vinte e sete com muito cuidado e carinho')}
for n,(vs,al) in N.items():
    b=None
    for k in range(12):
        g=s.GenerationConfig();g.sid=0;g.speed=.92;g.num_steps=14;g.extra={"lang":"pt"};a=t.generate(vs[k%len(vs)],g);x=np.array(a.samples,np.float32);i=np.flatnonzero(np.abs(x)>.012)
        if len(i)<2000:continue
        x=x[max(0,i[0]-900):i[-1]+2600];h=ouve(x,sr);q=difflib.SequenceMatcher(None,nz(h),nz(al)).ratio()
        if b is None or q>b[0]:b=(q,x,h)
        if q>=.99:break
    print(n,round(b[0],2),'|',b[2],flush=True);x=b[1]*ref/np.sqrt((b[1]**2).mean());x[:200]*=np.linspace(0,1,200);x[-1200:]*=np.linspace(1,0,1200);V[n]=x
R=[('Au, au, au!',.4),('Tá… vou HABLAR!',.6),('Oi, gente! Kitty de novo!',.55),('Voltei das férias… e a KN também!',.6),('Hoje o assunto é AUTOCUIDADO.',.65),
('Vocês, humanos, cuidam de todo mundo…',.45),('e de vocês mesmos… cadê?',.5),('AFF…',.65),
('Eu me cuido TODO dia, tá?',.6),('Tomo banho toda semana…',.6),('QUASE!',.4),('AFF…',.55),('Durmo cedinho, sem bagunça…',.6),('QUASE!',.4),('DEMOROU…',.65),
('Mas uma coisa eu NUNCA esqueço:',.5),('pedir colo quando preciso!',.6),('Viu? Pedir ajuda também é se cuidar.',.75),
('E o que a minha mãe acha disso?',.45),('Ela conta no próximo post!',.65),'K',
('E VOCÊS, humanos? Como vão se cuidar este ano?',.7),('Conta aqui para mim!',.7),
('De toda a equipe da KN Casa de Integração®:',.4),('um 2027 com muito cuidado e carinho!',.7),('Por mais carinhos… e petiscos!',.5),('Em troca: puladas e LAMBEIJOS!',.55),('Barriga à disposição. Que mais?',.6),('Tá? Sempre isso!',.65),('Au, au, au!',.5),('Pateado: Kitty!',.4)]
o=[];tt=[];L=[];pos=0;corte=None
for r_ in R:
    if r_=='K':corte=pos/sr;continue
    l,p=r_;x=V[l];o+=[x,np.zeros(int(p*sr),np.float32)];L.append(l);tt.append([pos/sr,(pos+len(x))/sr]);pos+=len(x)+int(p*sr)
z=np.concatenate(o);sf.write('cuidado_b.wav',z/np.abs(z).max()*.9,sr);json.dump([tt,L,corte],open('cuidado.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','cuidado_b.wav','-af','rubberband=pitch=1.09:formant=shifted:pitchq=quality,rubberband=pitch=1.16:formant=preserved:pitchq=quality,highpass=f=100,equalizer=f=3500:t=q:w=1.2:g=2,equalizer=f=9000:t=h:w=4000:g=2,acompressor=threshold=-20dB:ratio=2:makeup=2,loudnorm=I=-15:TP=-1.5','-ar','44100','cuidado.wav'],check=True);print('FIM',round(len(z)/sr,1),'corte',round(corte,2),flush=True)
