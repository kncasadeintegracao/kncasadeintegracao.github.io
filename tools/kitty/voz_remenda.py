exec(open('base.py').read())
sr=44100;tm,leg=json.load(open('Kitty_menina_A.json'));y,_=sf.read('Kitty_menina_A_b.wav',dtype='float32');alt={8:["E nem é atrás de bolinha, né?","E nem é, atrás de bolinha, né?"],22:["Em troca, puladas, e lambeijos!","Em troca, puladas e lambeijos!"],25:["Pateado, Quíti!","Pateado... Quíti!","Pateado: Quíti!"]}
assert leg[22].startswith('Em troca') and leg[25].startswith('Pateado') and leg[8].startswith('e nem'),leg
seg=[y[int(a*sr):int(b*sr)] for a,b in tm];pa=[tm[i+1][0]-tm[i][1] for i in range(len(tm)-1)]+[.4];ref=np.sqrt(np.mean([np.mean(x**2) for x in seg]))
for n,vs in alt.items():
    b=None;alvo=nz(F[n][1])
    for k in range(9):
        g=s.GenerationConfig();g.sid=0;g.speed=.88;g.num_steps=14;g.extra={"lang":"pt"};a=t.generate(vs[k%len(vs)],g);x=np.array(a.samples,np.float32);i=np.flatnonzero(np.abs(x)>.012);x=x[max(0,i[0]-900):i[-1]+2600];h=ouve(x,sr);q=difflib.SequenceMatcher(None,nz(h),alvo).ratio()
        if b is None or q>b[0]:b=(q,x,h)
        if q>=.99:break
    print(n,round(b[0],2),b[2],flush=True);x=b[1]*ref/np.sqrt((b[1]**2).mean());x[:200]*=np.linspace(0,1,200);x[-1200:]*=np.linspace(1,0,1200);seg[n]=x
o=[];tm=[];pos=0
for x,p in zip(seg,pa):o+=[x,np.zeros(int(p*sr),np.float32)];tm.append([pos/sr,(pos+len(x))/sr]);pos+=len(x)+int(p*sr)
y=np.concatenate(o);sf.write('final_b.wav',y/np.abs(y).max()*.9,sr);json.dump([tm,leg],open('final.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','final_b.wav','-af','rubberband=pitch=1.09:formant=shifted:pitchq=quality,rubberband=pitch=1.16:formant=preserved:pitchq=quality,highpass=f=100,equalizer=f=3500:t=q:w=1.2:g=2,equalizer=f=9000:t=h:w=4000:g=2,acompressor=threshold=-20dB:ratio=2:makeup=2,loudnorm=I=-15:TP=-1.5','-ar','44100','final.wav'],check=True);print('FIM',round(len(y)/sr,1))
