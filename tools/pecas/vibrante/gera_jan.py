# Gera semana11.py, semana18.py e semana25.py a partir de semana04.py (mesma cabeça e mesmo motor de render).
src=open('/tmp/kn_work/semana04.py').read()
head=src[:src.index('# ---------- SEGUNDA 4/1')]
tail=src[src.index('MUS={'):]
CORPO={}
CORPO['11']=r'''# ---------- SEGUNDA 11/1, 12h30 ----------
piece("fr_seg_c01",1350,0,[dict(html=capa("segc",SOL,"8576384","blob",f"Férias: {hl('o tédio faz bem',CO)}","Tema da semana",seed=21,pg="1/6",ct=MA))],y27=True)
card("fr_seg_c02","2/6",A("pipa",(TQ,CR,SOL,MA),"Do tédio nasce <i>a brincadeira.</i>","Quando nada está programado, a criança inventa: um castelo de almofadas, uma história, um jogo novo.",raio="#35B3B1"),True)
card("fr_seg_c03","3/6",F("7104402",(CO,CO,SOL,MA),"Brincar é <i>trabalho de criança.</i>","É brincando que ela aprende a esperar, a perder, a imaginar e a conviver.",fio=SOL,pos="50% 40%"),True)
card("fr_seg_c04","4/6",A("tela",(PT,CR,SOL,MA),"A tela não precisa <i>ser vilã.</i>","Ela só não pode ocupar o lugar de todo o resto. Combinados ajudam mais do que proibições.",raio=TQ),True)
card("fr_seg_c05","5/6",A("caderno",(BE,CR,SOL,MA),"Nesta <i>semana</i>","Brincadeiras sem tela, sinais de que a tela está pesando e a Kitty contando que brincar é coisa séria.",k="Nesta semana",raio="#C43A63",fs=88),True)
fecho("fr_seg_c06","6/6","Férias com <i>tempo para brincar</i>","casa-2b.jpg","Mande para quem está de férias com as crianças.",(SOL,TQ,CO,FRA,SOL),K,True)
# ---------- SEGUNDA 11/1, 19h30 · Reels ----------
SEGR=capa("segr",TQ,"8576381","capsula",f"Mãe, tô entediado! {hl('Que bom.',SOL)}","Reels",cta="",H=1920,seed=25,fs=96)
piece("fr_segr_capa",1920,0,[dict(html=SEGR)],y27=True)
piece("fr_segr",1920,24,[dict(html=SEGR),A("pipa",(SOL,CR,CO,CR),"O tédio é o começo <i>da invenção.</i>",raio="#FFCF62",fs=92,sc=MA),
 F("4200824",(CO,CO,PT,CR),"Quando a tela <i>vira o único brinquedo…</i>",fio=SOL,pos="50% 50%"),
 A("tela",(PT,"#12757A",SOL,MA),"…falta tempo <i>para inventar.</i>",fs=92),
 F("8576384",(SOL,SOL,FRA,CR),"Do que <i>você brincava?</i>","Conte nos comentários.",fio=CO,pos="50% 35%"),
 W.fim(BE,CO,"casa-6.jpg","Um lugar para <i>brincar e crescer</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="seg",y27=True)
# ---------- TERÇA 12/1, 12h30 ----------
piece("fr_ter_c01",1350,0,[dict(html=capa("terc",CO,"8576397","capsula",f"5 brincadeiras {hl('sem tela',SOL)}","Para salvar",seed=27,pg="1/7"))],y27=True)
card("fr_ter_c02","2/7",A("houses",(TQ,CR,SOL,MA),"Cabana <i>de lençol.</i>","Duas cadeiras, um lençol e uma lanterna viram um acampamento na sala.",n=1,raio="#35B3B1"),True)
card("fr_ter_c03","3/7",A("pipa",(SOL,CR,CO,CR),"Avião de papel <i>e bolhas de sabão.</i>","Dobrar, enfeitar e ver quem voa mais longe.",n=2,raio="#FFCF62",sc=MA),True)
card("fr_ter_c04","4/7",A("music",(PT,CR,SOL,MA),"Banda <i>de panelas.</i>","Colheres de pau, potes e tampas: barulho bom, por meia hora.",n=3,raio=TQ),True)
card("fr_ter_c05","5/7",A("caderno",(CO,CR,PT,CR),"Caça <i>ao tesouro.</i>","Pistas desenhadas pela casa, e o tesouro pode ser um bilhete carinhoso.",n=4,raio="#F0693F"),True)
card("fr_ter_c06","6/7",F("8576381",(BE,BE,SOL,MA),"Combinados <i>de tela.</i>","Horário certo, nada de tela nas refeições e antes de dormir, e adultos dando o exemplo.",n=5,fio=SOL),True)
fecho("fr_ter_c07","7/7","Brincar junto <i>também é cuidar</i>","casa-3.jpg","Mande para quem vai passar as férias com as crianças.",(CO,TQ,SOL,BE,CO),K,True)
# ---------- QUARTA 13/1, 19h30 · Reels ----------
QUA=capa("qua",PT,"4200824","arco",f"Quando a tela {hl('pesa demais',CO)}","Reels",cta="",H=1920,seed=29,fs=96)
piece("fr_qua_capa",1920,0,[dict(html=QUA)],y27=True)
piece("fr_qua",1920,24,[dict(html=QUA),A("lua",(PT,"",FRA,CR),"O sono <i>fica bagunçado.</i>",fs=96),
 A("tela",(CO,CR,SOL,MA),"A birra explode <i>quando a tela desliga.</i>",raio="#F0693F",fs=90),
 A("houses",(TQ,CR,CO,CR),"Os amigos <i>ficam de lado.</i>",raio="#35B3B1",fs=96),
 A("hug",(SOL,CR,FRA,CR),"Dá para <i>reorganizar.</i>","Orientação a pais na KN, presencial ou online.",raio="#FFCF62",sc=MA,nc=TQ),
 W.fim(TQ,"#35B3B1","casa-3.jpg","Menos tela, <i>mais encontro</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="qua",y27=True)
# ---------- QUINTA 14/1, 19h30 ----------
piece("fr_qui_c01",1350,0,[dict(html=capa("quic",RO,"3661450","blob",f"Sinais de que a tela {hl('está pesando',SOL)}","Para guardar",seed=31,pg="1/7",ct=MA,fs=84))],y27=True)
card("fr_qui_c02","2/7",A("lua",(PT,"",FRA,CR),"O sono <i>mudou.</i>","Demora para dormir, acorda cansada ou a tela vai junto para a cama.",n=1),True)
card("fr_qui_c03","3/7",A("espelho",(CO,"",PT,CR),"Birra quando <i>a tela desliga.</i>","Uma explosão de vez em quando é normal. Todos os dias, vale olhar com atenção.",n=2),True)
card("fr_qui_c04","4/7",A("houses",(SOL,CR,FRA,CR),"Os amigos <i>ficaram de lado.</i>","Prefere a tela a brincar com outras crianças.",n=3,raio="#FFCF62"),True)
card("fr_qui_c05","5/7",A("caderno",(TQ,CR,CO,CR),"Fala menos <i>do que sente.</i>","Fica mais calada, irritada ou sem vontade de fazer outras coisas.",n=4,raio="#35B3B1"),True)
card("fr_qui_c06","6/7",A("hug",(BE,CR,SOL,MA),"Dá para <i>reorganizar.</i>","Na orientação a pais da KN, a família monta combinados que cabem na rotina.",k="Na KN",raio="#C43A63",nc=TQ),True)
fecho("fr_qui_c07","7/7","Menos tela, <i>mais encontro</i>","casa-5.jpg","Mande para quem está de olho nas telas das crianças.",(RO,TQ,SOL,CO,FRA),K,True)
# ---------- SEXTA 15/1, 12h30 ----------
piece("fr_sex_c01",1350,0,[dict(html=capa("sexc",TQ,"7117348","capsula",f"A tarde {hl('sem programação',CO)}","Para salvar",seed=33,pg="1/5"))],y27=True)
card("fr_sex_c02","2/5",A("hammock",(SOL,CR,CO,CR),"Deixe o tédio <i>chegar.</i>","Sem curso, sem passeio marcado, sem tela: só tempo livre.",n=1,raio="#FFCF62",sc=MA),True)
card("fr_sex_c03","3/5",A("toys",(CO,CR,PT,CR),"Materiais <i>simples.</i>","Papel, sucata, massinha, caixa de papelão. O resto a criança inventa.",n=2,raio="#F0693F"),True)
card("fr_sex_c04","4/5",A("hug",(PT,CR,SOL,MA),"Dez minutos junto, <i>depois saia de cena.</i>","Comece a brincadeira com ela e deixe que ela continue sozinha.",n=3,raio=TQ,nc=SOL),True)
fecho("fr_sex_c05","5/5","Tempo livre <i>também educa</i>","casa-8.jpg","Mande para quem vive com a agenda das crianças lotada.",(TQ,CO,SOL,FRA,TQ),K,True)
# ---------- SÁBADO 16/1 ----------
piece("fr_sab_story1",1920,6,[A("toys",(BE,"#C43A63",SOL,MA),"Qual era a sua <i>brincadeira preferida?</i>","Responda por mensagem. Eu leio todas, com carinho.",k="Pergunta da semana",fs=84)],y27=True)
piece("fr_sab_story2",1920,6,[W.fim(TQ,"#35B3B1","casa-3.jpg","Orientação a pais <i>na KN</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=88)],y27=True)
# ---------- DOMINGO 17/1, 19h30 ----------
def bal(x,y,w,h,f,ct,t,rot):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{f};color:{ct};border-radius:44px;transform:rotate({rot}deg);display:flex;align-items:center;justify-content:center;text-align:center;font:italic 600 44px/1.12 FR;padding:0 34px;box-shadow:8px 10px 0 rgba(78,45,12,.18)">{t}</div>'
def domcapa(i):
    m=EX.mesh(SOL,[(15,15,"#FFD86E",50),(85,15,"#F4872B",45),(50,60,"#FFE7A8",40),(80,90,RO,45)])
    b=svg(EX.memphis(35,[FRA,PT,CO,CR],18,100,860,(60,140,1020,820)))+bal(70,150,700,170,PT,CR,"“O tédio é o começo da invenção.”",-3)+bal(320,380,690,170,CO,CR,"“Brincar é trabalho de criança.”",2.5)+bal(90,610,720,170,FRA,CR,"“O melhor brinquedo é gente que brinca junto.”",-2)
    b+=svg(p("M0 880C240 820 420 930 640 880S960 840 1080 880V1350H0Z",TQ)+heart(900,720,9,CR,12,"pul"))+f'<div class="tx" style="top:950px;text-align:left"><h1 style="color:{CR};font-size:108px">Para guardar <i>desta semana</i></h1><div class="s" style="color:{CR};margin-top:18px">Três frases para levar com você. Arraste →</div></div>'
    return f'<div id="s{i}" class="scn" style="background:{SOL}">{m}{b}<svg class="grain" width="1080" height="1350"><rect width="1080" height="1350" filter="url(#noise)"/></svg>{seal(MA)}{foot(CR,"1/5")}</div>'
piece("fr_dom_c01",1350,0,[dict(html=domcapa)],y27=True)
card("fr_dom_c02","2/5",A("pipa",(PT,CR,SOL,MA),"“O tédio é o começo <i>da invenção.</i>”",raio=TQ,fs=88),True)
card("fr_dom_c03","3/5",A("toys",(CO,CR,PT,CR),"“Brincar é trabalho <i>de criança.</i>”",raio="#F0693F",fs=88),True)
card("fr_dom_c04","4/5",A("hug",(BE,CR,SOL,MA),"“O melhor brinquedo é gente <i>que brinca junto.</i>”","A Kitty, especialista no assunto",raio="#C43A63",fs=80,nc=TQ),True)
fecho("fr_dom_c05","5/5","Uma semana para <i>brincar mais</i>","casa-6.jpg","Mande para quem vai brincar com você nestas férias.",(SOL,TQ,CO,FRA,SOL),K,True)
story("fr_seg_story",SOL,"#FFCF62","fr_seg_c01","Tema da semana","Ver o post",MA,(PT,CR),y27=True)
story("fr_segr_story",TQ,"#35B3B1","fr_segr_capa","Reels novo","Assistir",reel=True,y27=True)
story("fr_qua_story",PT,TQ,"fr_qua_capa","Reels novo","Assistir",reel=True,y27=True)
story("fr_qui_story",RO,"#F06A8E","fr_qui_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
story("fr_sex_story",TQ,"#35B3B1","fr_sex_c01","Post novo no feed","Ver o post",y27=True)
story("fr_dom_story",SOL,"#FFCF62","fr_dom_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
'''
CORPO['18']=r'''# ---------- SEGUNDA 18/1, 12h30 ----------
piece("sp_seg_c01",1350,0,[dict(html=capa("segc",CO,"20792616","arco",f"São Paulo e a {hl('pressa no corpo',SOL)}","Tema da semana",seed=41,pg="1/6"))],y27=True)
card("sp_seg_c02","2/6",A("cidade",(SOL,CR,PT,CR),"A cidade corre. <i>O corpo acompanha.</i>","Coração acelerado, ombro tenso, sono curto: a pressa mora no corpo.",raio="#FFCF62",sc=MA),True)
card("sp_seg_c03","3/6",F("17832444",(TQ,TQ,SOL,MA),"Ansiedade <i>é um sinal.</i>","Ela avisa que algo pede atenção. O problema é quando ela não desliga.",fio=SOL,pos="40% 40%"),True)
card("sp_seg_c04","4/6",A("respira",(PT,CR,CO,CR),"Pausas <i>possíveis.</i>","Um minuto de respiração no ônibus, no metrô, no semáforo.",raio=TQ),True)
card("sp_seg_c05","5/6",A("caderno",(BE,CR,SOL,MA),"Nesta <i>semana</i>","O que é ansiedade, a crise de pânico, pausas no trânsito e a Kitty passeando por Sampa… sem pressa. QUASE!",k="Nesta semana",raio="#C43A63",fs=88),True)
fecho("sp_seg_c06","6/6","Menos pressa, <i>mais você</i>","casa-4.jpg","Mande para quem vive correndo pela cidade.",(CO,TQ,SOL,FRA,CO),K,True)
# ---------- SEGUNDA 18/1, 19h30 · Reels ----------
SEGR=capa("segr",SOL,"4457915","capsula",f"Respira. {hl('Você está no trânsito.',FRA)}","Reels",cta="",H=1920,seed=43,ct=MA,fs=92)
piece("sp_segr_capa",1920,0,[dict(html=SEGR)],y27=True)
piece("sp_segr",1920,24,[dict(html=SEGR),A("cidade",(TQ,CR,PT,CR),"Buzina, metrô, <i>celular…</i>",raio="#35B3B1",fs=96),
 A("respira",(PT,"#12757A",SOL,MA),"Inspira contando até 4. <i>Solta contando até 6.</i>","Repita três vezes.",fs=84),
 F("17832444",(CO,CO,SOL,MA),"O corpo <i>agradece.</i>",fio=SOL,pos="40% 40%"),
 A("semente",(SOL,CR,FRA,CR),"Onde você <i>respira em Sampa?</i>","Conte nos comentários.",raio="#FFCF62",sc=MA,fs=90),
 W.fim(BE,CO,"casa-6.jpg","Um lugar para <i>desacelerar</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="seg",y27=True)
# ---------- TERÇA 19/1, 12h30 ----------
piece("sp_ter_c01",1350,0,[dict(html=capa("terc",PT,"17832444","blob",f"Pausas que cabem {hl('no trânsito',CO)}","Para salvar",seed=45,pg="1/7"))],y27=True)
card("sp_ter_c02","2/7",A("respira",(TQ,CR,SOL,MA),"Respiração <i>quadrada.</i>","Inspira em 4, segura em 4, solta em 4, espera em 4. Repita algumas vezes.",n=1,raio="#35B3B1"),True)
card("sp_ter_c03","3/7",A("music",(SOL,CR,CO,CR),"Uma música <i>que acalma.</i>","No fone, no carro, no metrô.",n=2,raio="#FFCF62",sc=MA),True)
card("sp_ter_c04","4/7",A("espelho",(CO,"",PT,CR),"Ombros <i>para baixo.</i>","Repare onde a tensão mora e solte devagar.",n=3),True)
card("sp_ter_c05","5/7",A("cidade",(PT,CR,SOL,MA),"Olhe <i>pela janela.</i>","Uma árvore, o céu, uma fachada bonita da cidade.",n=4,raio=TQ),True)
card("sp_ter_c06","6/7",A("calendario",(BE,CR,SOL,MA),"Saia cinco minutos <i>antes.</i>","A pressa diminui quando sobra um pouco de tempo.",n=5,raio="#C43A63",fs=88),True)
fecho("sp_ter_c07","7/7","A pausa <i>cabe no caminho</i>","casa-3.jpg","Mande para quem passa horas no trânsito.",(PT,TQ,SOL,CO,FRA),K,True)
# ---------- QUARTA 20/1, 19h30 · Reels ----------
QUA=capa("qua",BE,"4457915","arco",f"Ansiedade: {hl('quando vira transtorno?',SOL)}","Reels",cta="",H=1920,seed=47,fs=90)
piece("sp_qua_capa",1920,0,[dict(html=QUA)],y27=True)
piece("sp_qua",1920,24,[dict(html=QUA),A("respira",(TQ,CR,SOL,MA),"Toda pessoa <i>sente ansiedade.</i>",raio="#35B3B1",fs=96),
 A("lua",(PT,"",FRA,CR),"Vira transtorno quando <i>não desliga.</i>","Semanas de preocupação, insônia e tensão.",fs=90),
 A("espelho",(CO,"",PT,CR),"A crise de pânico <i>assusta.</i>","Coração disparado, falta de ar, medo de morrer. Ela passa, e tem tratamento.",fs=88),
 A("hug",(SOL,CR,FRA,CR),"A psicoterapia <i>ajuda.</i>","Na KN, presencial ou online.",raio="#FFCF62",sc=MA,nc=TQ),
 W.fim(TQ,"#35B3B1","casa-3.jpg","Um lugar para <i>respirar</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="qua",y27=True)
# ---------- QUINTA 21/1, 19h30 ----------
piece("sp_qui_c01",1350,0,[dict(html=capa("quic",RO,"8436428","blob",f"Ansiedade: {hl('sinais no corpo',SOL)}","Para guardar",seed=49,pg="1/7",ct=MA,fs=86))],y27=True)
card("sp_qui_c02","2/7",A("respira",(PT,CR,CO,CR),"Coração <i>acelerado.</i>","Sem esforço físico, do nada, ou só de pensar no que vem pela frente.",n=1,raio=TQ),True)
card("sp_qui_c03","3/7",A("espelho",(CO,"",PT,CR),"Ombros e mandíbula <i>tensos.</i>","Dor no pescoço, dente rangendo à noite.",n=2),True)
card("sp_qui_c04","4/7",A("lua",(PT,"",FRA,CR),"Sono <i>picado.</i>","Demora para dormir ou acorda pensando nos problemas.",n=3),True)
card("sp_qui_c05","5/7",A("caderno",(SOL,CR,FRA,CR),"Estômago <i>embrulhado.</i>","Aperto, enjoo ou intestino solto em dias de tensão.",n=4,raio="#FFCF62",sc=MA),True)
card("sp_qui_c06","6/7",A("hug",(BE,CR,SOL,MA),"Quando não passa, <i>converse com alguém.</i>","Psicoterapia na KN, presencial ou online. Sintomas físicos também merecem avaliação médica.",k="Na KN",raio="#C43A63",nc=TQ,fs=84),True)
fecho("sp_qui_c07","7/7","Ansiedade <i>tem cuidado</i>","casa-5.jpg","Mande para quem anda com o coração acelerado.",(RO,TQ,SOL,CO,FRA),K,True)
# ---------- SEXTA 22/1, 12h30 ----------
piece("sp_sex_c01",1350,0,[dict(html=capa("sexc",TQ,"7982172","capsula",f"A cidade também é {hl('lugar de brincar',CO)}","Para salvar",seed=51,pg="1/6",fs=84))],y27=True)
card("sp_sex_c02","2/6",A("semente",(SOL,CR,PT,CR),"Um parque, <i>uma bola.</i>","Correr na grama faz bem para a criança e para quem vai junto.",n=1,raio="#FFCF62",sc=MA),True)
card("sp_sex_c03","3/6",A("cidade",(CO,CR,SOL,MA),"Um museu <i>de manhã.</i>","Pouca gente, criança descansada e muita coisa para perguntar.",n=2,raio="#F0693F"),True)
card("sp_sex_c04","4/6",A("houses",(PT,CR,SOL,MA),"A praça <i>do bairro.</i>","Perto de casa, sem trânsito, com outras crianças.",n=3,raio=TQ),True)
card("sp_sex_c05","5/6",A("basket",(BE,CR,SOL,MA),"A feira <i>de domingo.</i>","Cores, cheiros e um pastel dividido.",n=4,raio="#C43A63"),True)
fecho("sp_sex_c06","6/6","São Paulo <i>para viver junto</i>","casa-8.jpg","Mande para quem vai passear com você.",(TQ,CO,SOL,FRA,TQ),K,True)
# ---------- SÁBADO 23/1 ----------
piece("sp_sab_story1",1920,6,[A("respira",(BE,"#C43A63",SOL,MA),"Onde você <i>respira em São Paulo?</i>","Responda por mensagem. Eu leio todas, com carinho.",k="Pergunta da semana",fs=84)],y27=True)
piece("sp_sab_story2",1920,6,[W.fim(TQ,"#35B3B1","casa-3.jpg","Psicoterapia <i>na KN</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=88)],y27=True)
# ---------- DOMINGO 24/1, 19h30 ----------
def bal(x,y,w,h,f,ct,t,rot):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{f};color:{ct};border-radius:44px;transform:rotate({rot}deg);display:flex;align-items:center;justify-content:center;text-align:center;font:italic 600 44px/1.12 FR;padding:0 34px;box-shadow:8px 10px 0 rgba(78,45,12,.18)">{t}</div>'
def domcapa(i):
    m=EX.mesh(TQ,[(15,15,"#35B3B1",50),(85,15,SOL,45),(50,60,"#7FD0CF",40),(80,90,PT,45)])
    b=svg(EX.memphis(53,[SOL,CR,CO,RO],18,100,860,(60,140,1020,820)))+bal(70,150,700,170,CO,CR,"“A pressa mora no corpo.”",-3)+bal(320,380,690,170,SOL,MA,"“Pausa também é cuidado.”",2.5)+bal(90,610,720,170,FRA,CR,"“A pausa cabe no caminho.”",-2)
    b+=svg(p("M0 880C240 820 420 930 640 880S960 840 1080 880V1350H0Z",PT)+heart(900,720,9,CR,12,"pul"))+f'<div class="tx" style="top:950px;text-align:left"><h1 style="color:{CR};font-size:108px">Para guardar <i>desta semana</i></h1><div class="s" style="color:{CR};margin-top:18px">Três frases para levar com você. Arraste →</div></div>'
    return f'<div id="s{i}" class="scn" style="background:{TQ}">{m}{b}<svg class="grain" width="1080" height="1350"><rect width="1080" height="1350" filter="url(#noise)"/></svg>{seal(CR)}{foot(CR,"1/5")}</div>'
piece("sp_dom_c01",1350,0,[dict(html=domcapa)],y27=True)
card("sp_dom_c02","2/5",A("cidade",(CO,CR,SOL,MA),"“A pressa mora <i>no corpo.</i>”",raio="#F0693F",fs=88),True)
card("sp_dom_c03","3/5",A("respira",(SOL,CR,PT,CR),"“Pausa também <i>é cuidado.</i>”","A Kitty, deitada na grama",raio="#FFCF62",fs=88,sc=MA),True)
card("sp_dom_c04","4/5",A("semente",(BE,CR,SOL,MA),"“A pausa cabe <i>no caminho.</i>”",raio="#C43A63",fs=88),True)
fecho("sp_dom_c05","5/5","Uma semana <i>com menos pressa</i>","casa-6.jpg","Mande para quem precisa desacelerar.",(TQ,SOL,CO,FRA,TQ),K,True)
story("sp_seg_story",CO,"#F0693F","sp_seg_c01","Tema da semana","Ver o post",y27=True)
story("sp_segr_story",SOL,"#FFCF62","sp_segr_capa","Reels novo","Assistir",MA,(PT,CR),True,y27=True)
story("sp_qua_story",PT,TQ,"sp_qua_capa","Reels novo","Assistir",reel=True,y27=True)
story("sp_qui_story",RO,"#F06A8E","sp_qui_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
story("sp_sex_story",TQ,"#35B3B1","sp_sex_c01","Post novo no feed","Ver o post",y27=True)
story("sp_dom_story",TQ,"#35B3B1","sp_dom_c01","Post novo no feed","Ver o post",y27=True)
'''
CORPO['25']=r'''# ---------- SEGUNDA 25/1, 12h30 · especial São Paulo ----------
piece("va_sp_c01",1350,0,[dict(html=capa("spc",SOL,"20792616","capsula",f"Parabéns, {hl('São Paulo!',FRA)}","25 de janeiro",seed=61,pg="1/5",ct=MA,fs=96))],y27=True)
card("va_sp_c02","2/5",A("cidade",(TQ,CR,SOL,MA),"473 anos <i>de histórias.</i>","Fundada em 25 de janeiro de 1554, a cidade cresceu com gente do Brasil e do mundo inteiro.",raio="#35B3B1"),True)
card("va_sp_c03","3/5",A("houses",(CO,CR,PT,CR),"Da Mooca <i>para a cidade.</i>","A KN Casa de Integração® cuida de pessoas aqui, na Zona Leste, e online.",raio="#F0693F"),True)
card("va_sp_c04","4/5",A("pipa",(PT,CR,SOL,MA),"Uma cidade para <i>viver com calma.</i>","Com tempo para o parque, a praça, a feira e as pessoas que a gente ama.",raio=TQ),True)
fecho("va_sp_c05","5/5","Feliz aniversário, <i>São Paulo</i>","casa-1.jpg","Mande para quem ama São Paulo com você.",(SOL,TQ,CO,FRA,SOL),K,True)
# ---------- SEGUNDA 25/1, 19h30 · Reels ----------
SEGR=capa("segr",CO,"3877563","capsula",f"Mochila pronta. {hl('E o coração?',SOL)}","Reels",cta="",H=1920,seed=63,fs=96)
piece("va_segr_capa",1920,0,[dict(html=SEGR)],y27=True)
piece("va_segr",1920,24,[dict(html=SEGR),A("mochila",(TQ,CR,SOL,MA),"A volta às aulas mexe <i>com a casa toda.</i>",raio="#35B3B1",fs=90),
 F("8260484",(SOL,SOL,PT,CR),"Frio na barriga <i>é normal.</i>",fio=CO,pos="50% 50%"),
 A("hug",(PT,"#12757A",SOL,MA),"Despedida curta, <i>promessa cumprida.</i>","Eu volto para te buscar.",fs=90,nc=SOL),
 F("8457441",(CO,CO,SOL,MA),"Como foi o seu <i>primeiro dia de aula?</i>","Conte nos comentários.",fio=SOL,pos="50% 30%"),
 W.fim(BE,CO,"casa-6.jpg","Um lugar para <i>crescer com cuidado</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="seg",y27=True)
# ---------- TERÇA 26/1, 12h30 ----------
piece("va_ter_c01",1350,0,[dict(html=capa("terc",TQ,"8260484","blob",f"Escola nova: {hl('como preparar',CO)}","Para salvar",seed=65,pg="1/7"))],y27=True)
card("va_ter_c02","2/7",A("houses",(SOL,CR,CO,CR),"Visite a escola <i>antes.</i>","Conhecer o caminho, a sala e a professora diminui o medo do desconhecido.",n=1,raio="#FFCF62",sc=MA),True)
card("va_ter_c03","3/7",A("calendario",(CO,CR,PT,CR),"Fale da rotina <i>com antecedência.</i>","Quem leva, quem busca, que horas é o lanche.",n=2,raio="#F0693F",fs=88),True)
card("va_ter_c04","4/7",A("lua",(PT,"",FRA,CR),"Volte ao horário de sono <i>uma semana antes.</i>","Dormir cedo nas férias de novo ajuda o corpo a acordar para a escola.",n=3,fs=84),True)
card("va_ter_c05","5/7",A("hug",(BE,CR,SOL,MA),"Despedida <i>curta e carinhosa.</i>","Sair escondido aumenta a angústia. Diga tchau e quando volta.",n=4,raio="#C43A63",nc=TQ),True)
card("va_ter_c06","6/7",F("8466011",(TQ,TQ,SOL,MA),"Escute o que ela conta <i>(e o que não conta).</i>","Às vezes o medo aparece na hora do banho ou antes de dormir.",n=5,fio=SOL,pos="50% 40%"),True)
fecho("va_ter_c07","7/7","Um começo <i>com segurança</i>","casa-3.jpg","Mande para quem tem criança começando em escola nova.",(TQ,CO,SOL,FRA,TQ),K,True)
# ---------- QUARTA 27/1, 19h30 · Reels ----------
QUA=capa("qua",PT,"8457430","arco",f"E se ninguém {hl('falar comigo?',CO)}","Reels",cta="",H=1920,seed=67,fs=96)
piece("va_qua_capa",1920,0,[dict(html=QUA)],y27=True)
piece("va_qua",1920,24,[dict(html=QUA),F("34340803",(SOL,SOL,PT,CR),"Na adolescência, <i>o grupo é tudo.</i>",fio=CO,pos="50% 40%"),
 A("espelho",(CO,"",PT,CR),"O medo de não ser aceito <i>pesa.</i>",fs=92),
 A("caderno",(TQ,CR,SOL,MA),"Escute sem <i>diminuir o medo.</i>","“Isso é bobagem” fecha a conversa.",raio="#35B3B1",fs=90),
 A("hug",(BE,CR,SOL,MA),"Quando o medo isola, <i>vale ajuda.</i>","Psicoterapia para adolescentes na KN.",raio="#C43A63",nc=TQ,fs=90),
 W.fim(TQ,"#35B3B1","casa-3.jpg","Um lugar para <i>ser quem se é</i>","KN Casa de Integração® · Mooca/SP e online","Para agendar, link na bio")],tm=[0,4.2,8.2,13,17,20.6],mus="qua",y27=True)
# ---------- QUINTA 28/1, 19h30 ----------
piece("va_qui_c01",1350,0,[dict(html=capa("quic",RO,"8457441","blob",f"Bullying: {hl('sinais e o que fazer',SOL)}","Para guardar",seed=69,pg="1/7",ct=MA,fs=86))],y27=True)
card("va_qui_c02","2/7",A("lua",(PT,"",FRA,CR),"Não quer <i>ir à escola.</i>","Dor de barriga ou de cabeça justo nas manhãs de aula.",n=1),True)
card("va_qui_c03","3/7",A("espelho",(CO,"",PT,CR),"Material e roupas <i>estragados.</i>","Ou perdidos com frequência, sem explicação.",n=2),True)
card("va_qui_c04","4/7",A("houses",(SOL,CR,FRA,CR),"Isolamento.","Deixa de falar dos colegas e do recreio.",n=3,raio="#FFCF62",sc=MA),True)
card("va_qui_c05","5/7",A("caderno",(TQ,CR,CO,CR),"Acolha <i>e registre.</i>","Acredite no que ela conta, anote o que acontece e procure a escola.",n=4,raio="#35B3B1"),True)
card("va_qui_c06","6/7",A("hug",(BE,CR,SOL,MA),"Cuidado para quem sofre <i>e para quem pratica.</i>","Na KN: psicoterapia de crianças e adolescentes e orientação a pais.",k="Na KN",raio="#C43A63",nc=TQ,fs=82),True)
fecho("va_qui_c07","7/7","Ninguém precisa <i>passar por isso sozinho</i>","casa-5.jpg","Mande para quem cuida de crianças e adolescentes.",(RO,TQ,SOL,CO,FRA),K,True)
# ---------- SEXTA 29/1, 12h30 ----------
piece("va_sex_c01",1350,0,[dict(html=capa("sexc",SOL,"4172977","capsula",f"A mochila {hl('arrumada na véspera',CO)}","Para salvar",seed=71,pg="1/6",ct=MA,fs=86))],y27=True)
card("va_sex_c02","2/6",A("mochila",(TQ,CR,SOL,MA),"Mochila pronta <i>na noite anterior.</i>","Sem correria de manhã, ninguém esquece o caderno.",n=1,raio="#35B3B1",fs=88),True)
card("va_sex_c03","3/6",A("cups",(CO,CR,PT,CR),"Lanche <i>combinado.</i>","Escolher junto o que vai na lancheira.",n=2,raio="#F0693F"),True)
card("va_sex_c04","4/6",A("caderno",(PT,CR,SOL,MA),"Uma conversa <i>curta.</i>","O que vai ter amanhã? Do que você tem vontade? Do que tem medo?",n=3,raio=TQ),True)
card("va_sex_c05","5/6",A("lua",(BE,"",SOL,MA),"Dormir <i>no horário.</i>","Criança descansada enfrenta o dia novo com mais calma.",n=4),True)
fecho("va_sex_c06","6/6","Rotina também <i>é carinho</i>","casa-8.jpg","Mande para quem está organizando a volta às aulas.",(SOL,TQ,CO,FRA,SOL),K,True)
# ---------- SÁBADO 30/1 ----------
piece("va_sab_story1",1920,6,[A("mochila",(BE,"#C43A63",SOL,MA),"Como foi o seu <i>primeiro dia de aula?</i>","Responda por mensagem. Eu leio todas, com carinho.",k="Pergunta da semana",fs=84)],y27=True)
piece("va_sab_story2",1920,6,[W.fim(TQ,"#35B3B1","casa-3.jpg","Crianças e adolescentes <i>na KN</i>","KN Casa de Integração® · Mooca/SP e online","Reserve seu horário · link na bio",fs=84)],y27=True)
# ---------- DOMINGO 31/1, 19h30 ----------
def bal(x,y,w,h,f,ct,t,rot):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{f};color:{ct};border-radius:44px;transform:rotate({rot}deg);display:flex;align-items:center;justify-content:center;text-align:center;font:italic 600 44px/1.12 FR;padding:0 34px;box-shadow:8px 10px 0 rgba(78,45,12,.18)">{t}</div>'
def domcapa(i):
    m=EX.mesh(CO,[(15,15,"#F28A3C",50),(85,15,FRA,45),(50,60,"#FF7A59",40),(80,90,SOL,45)])
    b=svg(EX.memphis(73,[SOL,CR,TQ,RO],18,100,860,(60,140,1020,820)))+bal(70,150,700,170,PT,CR,"“Frio na barriga é normal.”",-3)+bal(320,380,690,170,SOL,MA,"“Eu volto para te buscar.”",2.5)+bal(90,610,720,170,FRA,CR,"“Ninguém precisa passar por isso sozinho.”",-2)
    b+=svg(p("M0 880C240 820 420 930 640 880S960 840 1080 880V1350H0Z",PT)+heart(900,720,9,CR,12,"pul"))+f'<div class="tx" style="top:950px;text-align:left"><h1 style="color:{CR};font-size:108px">Para guardar <i>desta semana</i></h1><div class="s" style="color:{CR};margin-top:18px">Três frases para levar com você. Arraste →</div></div>'
    return f'<div id="s{i}" class="scn" style="background:{CO}">{m}{b}<svg class="grain" width="1080" height="1350"><rect width="1080" height="1350" filter="url(#noise)"/></svg>{seal(CR)}{foot(CR,"1/5")}</div>'
piece("va_dom_c01",1350,0,[dict(html=domcapa)],y27=True)
card("va_dom_c02","2/5",A("mochila",(PT,CR,SOL,MA),"“Frio na barriga <i>é normal.</i>”",raio=TQ,fs=88),True)
card("va_dom_c03","3/5",A("hug",(SOL,CR,PT,CR),"“Eu volto para <i>te buscar.</i>”","A frase preferida da Kitty",raio="#FFCF62",fs=88,sc=MA,nc=TQ),True)
card("va_dom_c04","4/5",A("houses",(BE,CR,SOL,MA),"“Ninguém precisa passar <i>por isso sozinho.</i>”",raio="#C43A63",fs=80),True)
fecho("va_dom_c05","5/5","Um ano de escola <i>com cuidado</i>","casa-6.jpg","Mande para quem está voltando às aulas com você.",(CO,TQ,SOL,FRA,CO),K,True)
story("va_sp_story",SOL,"#FFCF62","va_sp_c01","Parabéns, São Paulo!","Ver o post",MA,(PT,CR),y27=True)
story("va_segr_story",CO,"#F0693F","va_segr_capa","Reels novo","Assistir",reel=True,y27=True)
story("va_qua_story",PT,TQ,"va_qua_capa","Reels novo","Assistir",reel=True,y27=True)
story("va_qui_story",RO,"#F06A8E","va_qui_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
story("va_sex_story",SOL,"#FFCF62","va_sex_c01","Post novo no feed","Ver o post",MA,(PT,CR),y27=True)
story("va_dom_story",CO,"#F0693F","va_dom_c01","Post novo no feed","Ver o post",y27=True)
'''
TIT={'11':'Semana 11 a 17/1/2027 · "Férias das crianças: brincar, tédio e telas"','18':'Semana 18 a 24/1/2027 · "Viver em São Paulo: pressa, trânsito e cansaço"','25':'Semana 25 a 31/1/2027 · "Volta às aulas: escola nova e adolescência"'}
for w,body in CORPO.items():
    h=head.replace('# Semana 4 a 10/1/2027 · "Começar o ano cuidando de si"','# '+TIT[w]).replace('arte_v4.js','arte_v5.js').replace('OUT=f"{S}/w04"',f'OUT=f"{{S}}/w{w}"')
    t=tail.replace('MUS={"seg":os.environ.get("MUS_SEG",f"{S}/mus/ja_seg.wav"),"qua":os.environ.get("MUS_QUA",f"{S}/mus/ja_qua.wav")}',f'MUS={{"seg":f"{{S}}/mus/w{w}_seg.wav","qua":f"{{S}}/mus/w{w}_qua.wav"}}').replace('build/html/w04_',f'build/html/w{w}_').replace('loudnorm=I=-14:TP=-1.5:LRA=9','loudnorm=I=-23:TP=-2:LRA=9')
    open(f'/tmp/kn_work/semana{w}.py','w').write(h+body+t);print(w,'ok')
