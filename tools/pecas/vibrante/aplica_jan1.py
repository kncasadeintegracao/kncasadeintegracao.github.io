import json,glob,shutil,sys,os
sys.path.insert(0,'/home/claude/scripts');from legendas_jan1 import L,FIM
J='/tmp/kn_work/jan1/';M='midia/2027-01-cuidado/'
def post(k):
    p=glob.glob(f'posts/{k}*/post.json');p=[x for x in p if 'story' not in x and 'site' not in x];assert len(p)==1,(k,p);j=json.load(open(p[0]));assert j['status']=='aprovado';return p[0],j
def grava(p,j):json.dump(j,open(p,'w'),ensure_ascii=False,indent=2)
IM={'2027-01-04-1230':['ja_seg_c01.mp4','ja_seg_c02.mp4','ja_seg_c03.mp4','ja_seg_c04.mp4','ja_seg_c05.jpg'],'2027-01-05-1230':[f'ja_ter_c0{i}.mp4' for i in range(1,6)]+['ja_ter_c06.jpg'],'2027-01-07-1930':[f'ja_qui_c0{i}.mp4' for i in range(1,7)]+['ja_qui_c07.jpg'],'2027-01-08-1230':['ja_sex_c01.jpg']+[f'ja_sex_c0{i}.mp4' for i in range(2,6)]+['ja_sex_c06.jpg'],'2027-01-10-1930':['ja_dom_c01.mp4','ja_dom_c02.mp4','ja_dom_c03.mp4','ja_dom_c04.jpg','ja_dom_c05.jpg']}
os.makedirs(M,exist_ok=True)
for k,(a,f,t) in L.items():
    p,j=post(k);j['legenda']=a+FIM.format(r='',f=f,t=t);assert len(j['legenda'])<2200
    if k in IM:
        j['imagens']=[M+x for x in IM[k]]
        for x in IM[k]:shutil.copy(J+x,M)
    grava(p,j)
for r in('ja_segr','ja_qua'):shutil.copy(J+r+'_som.mp4',M+r+'.mp4');shutil.copy(J+r+'_capa.jpg',M)
for s in('seg_story','segr_story','qua_story','qui_story','sex_story','sab_story1','sab_story2','dom_story'):shutil.copy(J+f'ja_{s}.mp4',M)
# Kitty e Kathy
H='midia/kitty-habla/';os.makedirs(H,exist_ok=True)
for d,n in(('2027-01-07','n7'),('2026-12-31','n31')):
    for i in range(1,9):shutil.copy(f'/tmp/kk/{n}/c0{i}.jpg',f'{H}{d}-kathy-interpreta-c0{i}.jpg')
shutil.copy('/home/claude/out/kitty/Kitty_Reels_31-12.mp4',H+'2026-12-31-sonhos-gato.mp4');shutil.copy('/tmp/kk/st1_n.mp4',H+'2026-12-31-sonhos-gato-story1.mp4');shutil.copy('/tmp/kk/site_n.mp4',H+'2026-12-31-sonhos-site.mp4')
AST="*Kitty faz parte da KN Casa de Integração® e é cão de Atividade Assistida por Animais (AAA).\n\n"
def fim(ano,ref,tag):return "Para agendar, fale com a KN pelo link da bio.\n\n"+AST+(f"Referências: {ref}\n\n" if ref else "")+f"Katheryne Solange Muniz Nazer – RT · Psicóloga · CRP 06/117.713\nKN Casa de Integração® · Mooca/SP e online\nCuidar de pessoas. Formar profissionais. Transformar realidades.\n© {ano} KN Casa de Integração®. Todos os direitos reservados.\n\n{tag}"
A7=["A gente lembra do remédio do filho, do aniversário da amiga, do prazo do trabalho. E o nosso cuidado fica para depois, aquele depois que nunca chega.","A Kitty foge do banho, mas nunca foge do colo. E ela tem razão. O psicanalista Didier Anzieu criou a ideia de Eu-pele: antes das palavras, é pela pele, no toque e no abraço, que o bebê começa a se sentir inteiro e protegido. A gente cresce, mas continua a precisar de um bom abraço.","John Bowlby completa a história com a base segura: alguém a quem a gente volta para se sentir protegido e, daí, seguir pelo mundo. Pedir colo não é fraqueza. É saber voltar.","Autocuidado, então, não é uma lista perfeita. É reparar no que a gente precisa e deixar que alguém chegue perto."]
A31=["As metas da Kitty duram uns três segundos. As nossas, às vezes, chegam até fevereiro. E aí vem a culpa, essa visita que ninguém convidou.","Freud chamou de ideal do eu a imagem de quem a gente gostaria de ser. Ela nos põe em movimento, mas, quando fica alta demais, o sonho vira cobrança, e a gente desiste antes de começar.","A Kitty pula, leva bronca, deita, rola… e volta com a mesma alegria. O escritor Samuel Beckett tinha um conselho parecido: tentar de novo e errar melhor. Não é elogio ao fracasso. É licença para continuar sem precisar ser perfeito.","Que o seu sonho caiba na pata: um passo até a esquina, um telefonema, uma tarde de folga. E, se um dia não der, amanhã tem mais!"]
KI="\n\nKATHY INTERPRETA\nO que a Kitty quis dizer… 🐾\n\n";V="\n\nO vídeo da Kitty está no post anterior. Ligue o som!\n\nCom carinho, Kathy\n\n"
p,j=post('2027-01-07-1230-2');j['legenda']="Quem é a sua base segura? Marque aqui. 💛"+KI+"\n\n".join(A7)+V+fim(2027,"Anzieu, D. O Eu-pele (1985) · Bowlby, J. Uma base segura (1988).","#kathyinterpreta #kitty #autocuidado #psicanalise #kncasadeintegracao");grava(p,j)
p,j=post('2026-12-31-1230-2');j['legenda']="Qual é o seu sonho que cabe na pata? Uma palavra basta."+KI+"\n\n".join(A31)+V+fim(2026,"Freud, S. Introdução ao narcisismo (1914) · Beckett, S. Pra frente o pior (1983).","#kathyinterpreta #anonovo #sonhos #psicanalise #kncasadeintegracao");grava(p,j)
p,j=post('2026-12-31-1230-1');j['legenda']="Qual meta você já sabe que vai ser um QUASE? Conte para a Kitty! 🐾\n\nMeta de Ano Novo? Tá… a Kitty* vai HABLAR! 🐾\n\nVocês, humanos, fazem uma lista ENORME e, em fevereiro… cadê a lista? AFF! Ela tem um plano: não pular nas visitas… QUASE! Não roubar petisco… QUASE! DEMOROU… Ligue o som e ouça o que ela está pensando.\n\nE o que a Kathy acha disso? Ela interpreta no próximo post!\n\nPateado: Kitty 🐾\n\n"+fim(2026,"","#kitty #anonovo #caoterapeuta #psicologia #kncasadeintegracao");grava(p,j)
# site
P=lambda x:f'<p>{x}</p>'
i=lambda s,w:s.replace(w,f'<i>{w}</i>',1)
R=[("<p>Freud chamou de <i>ideal do eu</i> a imagem de quem a gente gostaria de ser. Ela nos põe em movimento. Mas, quando fica alta demais, o sonho vira cobrança, e a gente desiste antes de começar.</p>",P(i(A31[1],'ideal do eu'))),
("<p>A Kitty pula, leva bronca, deita, rola… e volta com a mesma alegria. É a sabedoria dessa bagunceira: errar sem drama e tentar de novo com carinho.</p>",P(A31[2])),
("<p>Que o seu sonho caiba na pata: um passo até a esquina, um telefonema, uma tarde de folga. E, se um dia não der, tudo bem. Amanhã tem mais.</p>",P(A31[3])),
("Freud, S. (2010). Introdução ao narcisismo. In <i>Obras completas, vol. 12</i> (P. C. de Souza, Trad.). São Paulo: Companhia das Letras. (Obra original de 1914)","Freud, S. (2010). Introdução ao narcisismo. In <i>Obras completas, vol. 12</i> (P. C. de Souza, Trad.). São Paulo: Companhia das Letras. (Obra original de 1914) · Beckett, S. (2012). Pra frente o pior. In <i>Companhia e outros textos</i> (A. H. Souza, Trad.). São Paulo: Globo. (Obra original de 1983)"),
("<p>A Kitty foge do banho, mas nunca foge do colo. Autocuidado não é uma lista perfeita: é reparar no que a gente precisa.</p>",P(i(A7[1],'Eu-pele'))),
("<p>O psicanalista John Bowlby falava da <i>base segura</i>: alguém a quem a gente volta para se sentir protegido e, daí, seguir pelo mundo. Pedir colo não é fraqueza. É saber voltar. E pedir ajuda também é se cuidar.</p>",P(i(A7[2],'base segura'))),
("<p>Em 2027, entre na sua própria lista.</p>",P(A7[3])),
("Bowlby, J. (1989). <i>Uma base segura","Anzieu, D. <i>O Eu-pele</i>. (Obra original de 1985) · Bowlby, J. (1989). <i>Uma base segura")]
S=[("4/1 · Começar o ano cuidando de si</b><br>A KN voltou: cuidar de si não é luxo, e pedir ajuda também é começo.","4/1 · A casa acordou. E você?</b><br>O cuidado de si, dos gregos à laranja de Machado de Assis."),("4/1 · Janeiro chegou e eu prometi cuidar de mim</b><br>Dormir melhor, dizer não sem culpa, conversar com alguém.","4/1 · Prometi cuidar de mim. E agora?</b><br>Aceitar-se para mudar, com Carl Rogers e Cecília Meireles."),("5/1 · Como é a primeira consulta na KN</b><br>O passo a passo, da Kika à conversa de acolhimento.","5/1 · Primeira consulta: o que acontece lá?</b><br>Sem prova oral: da Kika à escuta, com Rubem Alves e Bion."),("6/1 · Avaliação psicológica: para que serve?</b><br>Várias sessões, no seu ritmo, com uma devolutiva cuidadosa.","6/1 · “Quem é você?”, perguntou a Lagarta</b><br>Para que serve a avaliação psicológica, com Alice e Vygotsky."),("8/1 · Pequenos cuidados para cada dia</b><br>Pausa, sol, conversa sem tela e um “não” sem culpa.","8/1 · Cuidados que cabem no bolso</b><br>Uma nuvem, uma joaninha, dez minutos de porta fechada e boa companhia."),("10/1 · Para guardar desta semana</b><br>Três frases para levar com você.","10/1 · 3 perguntas para pescar no domingo</b><br>Viver as perguntas, com Rilke e Cora Coralina.")]
for f in ['index.html']+sorted(glob.glob('posts/*/index_novo.html')):
    if f<'posts/2026-12-3' and f!='index.html':continue
    t=open(f,encoding='utf-8',newline='').read();o=t;n=0
    for a,b in R+S:
        if a in t and b not in t:n+=t.count(a);t=t.replace(a,b)
    if t!=o:open(f,'w',encoding='utf-8',newline='').write(t);print(f,n)
