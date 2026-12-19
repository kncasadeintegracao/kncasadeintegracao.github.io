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
