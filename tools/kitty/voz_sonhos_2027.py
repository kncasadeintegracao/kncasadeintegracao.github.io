exec(open('base.py').read())
sr=44100;tm,leg=json.load(open('v1.json'));y,_=sf.read('v1_b.wav',dtype='float32');V={l:y[int(a*sr):int(b*sr)] for l,(a,b) in zip(leg,tm)}
ref=np.sqrt(np.mean([np.mean(x**2) for x in V.values()]))

t2,l2=json.load(open('sonhos.json'));y2,_=sf.read('sonhos_b.wav',dtype='float32')
for l,(a,b) in zip(l2,t2):V.setdefault(l,y2[int(a*sr):int(b*sr)])
ref=np.sqrt(np.mean([np.mean(x**2) for x in V.values()]))
N={'Eu também fiz a minha lista, tá?': ['Eu também fiz a minha lista, tá?'], 'Não pular nas visitas…': ['Não pular nas visitas.'], 'Não roubar petisco…': ['Não roubar petisco.'], 'Deita, rola… e faz cara de santa.': ['Deita, rola, e faz cara de santa.'], 'Comigo SEMPRE funciona!': ['Comigo, sempre funciona!', 'Comigo sempre funciona!']}
A={'Eu também fiz a minha lista, tá?': 'eu tambem fiz a minha lista ta', 'Não pular nas visitas…': 'nao pular nas visitas', 'Não roubar petisco…': 'nao roubar petisco', 'Deita, rola… e faz cara de santa.': 'deita rola e faz cara de santa', 'Comigo SEMPRE funciona!': 'comigo sempre funciona'}
for n,vs in N.items():
    b=None
    for k in range(10):
        vv=vs
        g=s.GenerationConfig();g.sid=0;g.speed=.9;g.num_steps=14;g.extra={"lang":"pt"};a=t.generate(vv[k%len(vv)],g);x=np.array(a.samples,np.float32);i=np.flatnonzero(np.abs(x)>.012)
        if len(i)<2000:continue
        x=x[max(0,i[0]-900):i[-1]+2600];h=ouve(x,sr);q=difflib.SequenceMatcher(None,nz(h),nz(A[n])).ratio()
        if b is None or q>b[0]:b=(q,x,h,vv[k%len(vv)])
        if q>=.99:break
    print(n,round(b[0],2),'|',b[2],'|',b[3],flush=True);x=b[1]*ref/np.sqrt((b[1]**2).mean());x[:200]*=np.linspace(0,1,200);x[-1200:]*=np.linspace(1,0,1200);V[n]=x
for nome,R in (('sonhos3',[('Au, au, au!', 0.5), ('Tá… vou HABLAR!', 0.9), ('Oi, gente! Kitty de novo!', 0.7), ('Sentiram saudade?', 0.6), ('CLARO que sim!', 0.9), ('Hoje o assunto é SÉRIO…', 0.7), ('META de Ano Novo!', 0.9), ('Vocês, humanos, fazem uma lista ENORME…', 0.7), ('e, em fevereiro… cadê a lista?', 0.6), ('AFF…', 0.9), ('Eu também fiz a minha lista, tá?', 0.8), ('Não pular nas visitas…', 0.8), ('QUASE!', 0.5), ('AFF…', 0.8), ('Não roubar petisco…', 0.8), ('QUASE!', 0.5), ('DEMOROU…', 1.0), ('Querem saber a MINHA meta para 2027?', 1.0), ('UM petisco de cada vez!', 0.9), ('Viu? Sonho bom é o que cabe na pata!', 1.0), ('Quer caminhar? Começa até a esquina.', 0.6), ('E leva um cachorro, que AJUDA!', 0.9), ('Quer mudar a vida?', 0.6), ('Começa por UMA coisinha… HOJE!', 0.9), ('E, se um dia não der… tudo bem!', 0.7), ('Deita, rola… e faz cara de santa.', 0.7), ('Comigo SEMPRE funciona!', 0.9), ('De toda a equipe da KN Casa de Integração®:', 0.5), ('um 2027 cheio de sonhos possíveis!', 1.0), ('Por mais carinhos… e petiscos!', 0.7), ('Em troca: puladas e LAMBEIJOS!', 0.8), ('Barriga à disposição. Que mais?', 0.8), ('Tá? Sempre isso!', 0.9), ('Au, au, au!', 0.5), ('Pateado: Kitty!', 0.4)]),):
    o=[];tt=[];pos=0
    for l,p in R:x=V[l];o+=[x,np.zeros(int(p*sr),np.float32)];tt.append([pos/sr,(pos+len(x))/sr]);pos+=len(x)+int(p*sr)
    z=np.concatenate(o);sf.write(nome+'_b.wav',z/np.abs(z).max()*.9,sr);json.dump([tt,[l for l,_ in R]],open(nome+'.json','w'),ensure_ascii=False)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',nome+'_b.wav','-af','rubberband=pitch=1.09:formant=shifted:pitchq=quality,rubberband=pitch=1.16:formant=preserved:pitchq=quality,highpass=f=100,equalizer=f=3500:t=q:w=1.2:g=2,equalizer=f=9000:t=h:w=4000:g=2,acompressor=threshold=-20dB:ratio=2:makeup=2,loudnorm=I=-15:TP=-1.5','-ar','44100',nome+'.wav'],check=True);print('FIM',nome,round(len(z)/sr,1),flush=True)
