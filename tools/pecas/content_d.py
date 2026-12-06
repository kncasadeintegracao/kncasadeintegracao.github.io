# Semana "Dezembro cansado: excesso de compromissos, confraternizações e esgotamento" — segunda 7/12 a domingo 13/12/2026
from content import S, P, CR, SAGE, TEAL_D, OCRE, ROSE, MIST, BEGE
C = "/home/claude/kncasadeintegracao.github.io/fotos/"

ITEMS = ["Psicoterapia de crianças, adolescentes e adultos", "Avaliação psicológica e neuropsicológica", "Atendimento a famílias e orientação a pais", "Escuta sem julgamento"]
SHARE = "<b style='color:#D9B86E'>Mande para quem precisa ler isso hoje.</b>"
END = lambda t, ph: ("<div class='t' style='font-size:78px'>" + t + "</div>"
      "<div style=\"width:100%;height:500px;border-radius:30px;background:url('file://__PH__') 50% 50%/cover;box-shadow:0 30px 60px rgba(0,0,0,.3)\"></div>"
      "<div class='s' style='font-size:38px;color:#fff'><b style='color:#D9B86E'>Mande para alguém que está com a agenda assim.</b></div>"
      "<div class='s' style='font-size:32px;color:#D7E6E3'>KN Casa de Integração® · Mooca/SP e online<br>Para agendar, link na bio</div>")
pieces = []

# SEGUNDA 7/12 · carrossel de abertura 12h30 + story logo depois
pieces += [
 dict(id="seg_c01", size="feed", tpl="framed", pal=SAGE, photo=P+"3807738.jpg", pos="50% 35%", page="1/6",
      k="Tema da semana", t="Dezembro <i>cansado</i>",
      s="Mal começou o mês e a agenda já parece maior do que a gente.", cta="Arraste →"),
 dict(id="seg_c02", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="2/6",
      t="Fechamento no trabalho, apresentação na escola, <i>amigo secreto, confraternização.</i>",
      s="Tudo cai nas mesmas três semanas."),
 dict(id="seg_c03", size="feed", tpl="text", pal=OCRE, page="3/6",
      k="O que acontece", t="O corpo chega a dezembro <i>com o ano inteiro nas costas.</i>",
      s="E, justo agora, a agenda pede mais presença, mais disposição e mais alegria."),
 dict(id="seg_c04", size="feed", tpl="framed", pal=ROSE, photo=P+"3171837.jpg", pos="50% 45%", page="4/6",
      k="O risco", t="Ir a tudo <i>e não estar em nada.</i>",
      s="Chegar à festa já pensando na próxima obrigação."),
 dict(id="seg_c05", size="feed", tpl="text", pal=BEGE, page="5/6",
      k="Nesta semana", t="Um dezembro com menos obrigação <i>e mais escolha.</i>",
      s="Como dizer não sem culpa, pausas que cabem na rotina e os sinais de que o cansaço passou do ponto."),
 dict(id="seg_c06", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-3.jpg", page="6/6",
      t="Para atravessar dezembro com mais fôlego", items=ITEMS, s="Presencialmente na Mooca/SP e online.", share=SHARE),
 dict(id="seg_story", size="story", tpl="storypost", pal=SAGE, photo=P+"3807738.jpg",
      k="Tema da semana", t="Dezembro <i>cansado</i>", cta="Ver o post"),
]
# SEGUNDA 7/12 · Reels de abertura 19h30 + story logo depois (16,5 s, gancho em primeira pessoa)
REELS_SEG = [
 (0, 3.8, "photo", P+"5938368_v.jpg", "<div class='k' style='color:#D9B86E'>7 de dezembro</div><div class='t' style='font-size:100px'>Dezembro mal começou <i>e eu já estou contando os dias para janeiro.</i></div>"),
 (3.8, 7.8, "photo", P+"7282818_v.jpg", "<div class='k' style='color:#D9B86E'>Só nesta semana</div><div class='lst'><div>Fechamento no trabalho</div><div>Apresentação na escola</div><div>Amigo secreto</div><div>Duas confraternizações</div></div>"),
 (7.8, 11.4, "seda", None, "<div class='t' style='font-size:92px'>Cansaço assim <i>não se resolve com mais força de vontade.</i></div><div class='s' style='font-size:40px;color:#D7E6E3'>Se resolve com escolha.</div>"),
 (11.4, 30, "end", C+"casa-6.jpg", END("Escolha o que fica <i>na sua agenda</i>", None)),
]
pieces += [
 dict(id="seg_reels_capa", size="story", tpl="fullphoto", pal=TEAL_D, photo=P+"5938368.jpg", pos="22% 50%",
      k="Dezembro cansado", t="Mal começou <i>e eu já estou contando os dias.</i>", s="Assista até o fim."),
 dict(id="seg_reels", size="story", tpl="anim_reels", pal=TEAL_D, dur=16.5, scenes=REELS_SEG),
 dict(id="seg_story2", size="story", tpl="storypost", pal=MIST, photo=P+"5938368.jpg",
      k="Reels novo", t="Contando os dias <i>para janeiro?</i>", cta="Assistir"),
]
# TERÇA 8/12 · carrossel 12h30
pieces += [
 dict(id="ter_c01", size="feed", tpl="framed", pal=OCRE, photo=P+"5717411.jpg", pos="50% 50%", page="1/7",
      k="Antes de dizer sim", t="5 perguntas para fazer <i>à sua agenda de dezembro</i>",
      s="Para ler, salvar e usar no próximo convite.", cta="Arraste →"),
 dict(id="ter_c02", size="feed", tpl="text", pal=BEGE, page="2/7", num="1",
      k="Pergunta 1", t="Eu quero ir <i>ou acho que devo ir?</i>", s="As duas respostas valem. Só ajuda saber qual delas está decidindo."),
 dict(id="ter_c03", size="feed", tpl="text", pal=SAGE, page="3/7", num="2",
      k="Pergunta 2", t="Quem vai sentir <i>a minha falta?</i>", s="Algumas presenças importam muito. Outras ninguém vai notar."),
 dict(id="ter_c04", size="feed", tpl="framed", pal=ROSE, photo=P+"3394310.jpg", pos="50% 40%", page="4/7", num="3",
      k="Pergunta 3", t="Dá para ir <i>de um jeito mais leve?</i>", s="Chegar depois, sair mais cedo, ir só ao almoço e não à festa."),
 dict(id="ter_c05", size="feed", tpl="text", pal=OCRE, page="5/7", num="4",
      k="Pergunta 4", t="O que eu deixo de fazer <i>se disser sim?</i>", s="Todo sim ocupa o lugar de alguma coisa: o sono, a família, um tempo seu."),
 dict(id="ter_c06", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="6/7", num="5",
      k="Pergunta 5", t="Como eu quero <i>chegar ao dia 25?</i>", s="Inteiro ou em pedaços. A agenda de hoje já está respondendo."),
 dict(id="ter_c07", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-8.jpg", page="7/7",
      t="Se a agenda está pesando mais do que deveria", items=ITEMS, s="Presencialmente na Mooca/SP e online.", share=SHARE),
]
# QUARTA 9/12 · reflexão no site 19h29; Reels 19h30 + story logo depois
REELS_QUA = [
 (0, 3.8, "photo", P+"3184183_v.jpg", "<div class='k' style='color:#D9B86E'>Dezembro</div><div class='t' style='font-size:100px'>Eu disse sim para todos os convites. <i>E não aproveitei nenhum.</i></div>"),
 (3.8, 7.8, "photo", P+"3807730_v.jpg", "<div class='k' style='color:#D9B86E'>Quando o cansaço passou do ponto</div><div class='lst'><div>Acordo já cansada</div><div>Tudo me irrita</div><div>Nada me dá prazer</div></div>"),
 (7.8, 11.4, "seda", None, "<div class='t' style='font-size:90px'>Isso tem nome <i>e tem cuidado.</i></div><div class='s' style='font-size:40px;color:#D7E6E3'>Ninguém precisa esperar janeiro para pedir ajuda.</div>"),
 (11.4, 30, "end", C+"casa-1.jpg", END("Um lugar para <i>descansar a cabeça</i>", None)),
]
pieces += [
 dict(id="qua_reels_capa", size="story", tpl="fullphoto", pal=TEAL_D, photo=P+"3184183.jpg", pos="50% 50%",
      k="Dezembro cansado", t="Eu disse sim para tudo <i>e não aproveitei nada.</i>", s="Assista até o fim."),
 dict(id="qua_reels", size="story", tpl="anim_reels", pal=TEAL_D, dur=16.5, scenes=REELS_QUA),
 dict(id="qua_story", size="story", tpl="storypost", pal=BEGE, photo=P+"3184183.jpg",
      k="Reels novo", t="Sim para tudo, <i>presença em nada</i>", cta="Assistir"),
]
# QUINTA 10/12 · carrossel 12h30 (sinais de alerta)
pieces += [
 dict(id="qui_c01", size="feed", tpl="framed", pal=SAGE, photo=P+"3755755.jpg", pos="50% 35%", page="1/7",
      k="Cansaço ou esgotamento?", t="Quando o cansaço de fim de ano <i>pede cuidado</i>",
      s="Quatro sinais para observar em você ou em alguém perto.", cta="Arraste →"),
 dict(id="qui_c02", size="feed", tpl="text", pal=ROSE, page="2/7", num="1",
      k="Sinal 1", t="O descanso <i>não descansa mais.</i>", s="Você dorme, tira o fim de semana, e segunda já começa exausto."),
 dict(id="qui_c03", size="feed", tpl="text", pal=BEGE, page="3/7", num="2",
      k="Sinal 2", t="Tudo virou <i>obrigação.</i>", s="Até o que antes dava prazer: o encontro com amigos, a ceia, os presentes."),
 dict(id="qui_c04", size="feed", tpl="framed", pal=OCRE, photo=P+"1303081.jpg", pos="70% 50%", page="4/7", num="3",
      k="Sinal 3", t="A irritação aparece <i>por qualquer coisa.</i>", s="E depois vem a culpa por ter sido duro com quem não merecia."),
 dict(id="qui_c05", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="5/7", num="4",
      k="Sinal 4", t="O corpo começa <i>a falar.</i>", s="Dor de cabeça, estômago, tensão no pescoço, sono picado."),
 dict(id="qui_c06", size="feed", tpl="text", pal=SAGE, page="6/7",
      k="Quando procurar ajuda", t="Se esses sinais duram semanas, <i>vale conversar com um profissional.</i>",
      s="Esgotamento fala de um limite, e limite precisa ser escutado."),
 dict(id="qui_c07", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-1.jpg", page="7/7",
      t="Cuidar do cansaço antes que ele decida por você", items=ITEMS, s="Presencialmente na Mooca/SP e online.", share=SHARE),
]
# QUINTA 10/12 · carrossel de aprofundamento com convite 19h30 + story logo depois
pieces += [
 dict(id="inv_c01", size="feed", tpl="fullphoto", pal=TEAL_D, photo=P+"4050291.jpg", pos="50% 45%", page="1/7",
      k="Para usar ainda hoje", t="Como dizer não a um convite <i>sem culpa</i>",
      s="Frases prontas para dezembro. Salve e mande para quem precisa."),
 dict(id="inv_c02", size="feed", tpl="text", pal=BEGE, page="2/7", num="1",
      k="Agradeça e recuse", t="“Obrigada por lembrar de mim. <i>Desta vez não vou conseguir.</i>”",
      s="Não é preciso inventar desculpa. Uma recusa gentil basta."),
 dict(id="inv_c03", size="feed", tpl="text", pal=SAGE, page="3/7", num="2",
      k="Ofereça o possível", t="“Não consigo ir à festa, <i>mas adoraria um café em janeiro.</i>”",
      s="O não ao evento pode vir junto com um sim à pessoa."),
 dict(id="inv_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/7", num="3",
      k="Vá pela metade", t="“Passo para dar um abraço, <i>mas saio cedo.</i>”",
      s="Avisar antes tira o peso de ter que se explicar na saída."),
 dict(id="inv_c05", size="feed", tpl="text", pal=ROSE, page="5/7", num="4",
      k="Para quem insiste", t="“Entendo que você queria. <i>Mesmo assim, a minha resposta é não.</i>”",
      s="Repetir com calma costuma funcionar melhor do que justificar mais."),
 dict(id="inv_c06", size="feed", tpl="text", pal=OCRE, page="6/7",
      k="Se dizer não é muito difícil", t="Talvez valha olhar para isso <i>com alguém.</i>",
      s="A culpa de recusar costuma ter história. Na psicoterapia, há espaço para entender de onde ela vem."),
 dict(id="inv_c07", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-6.jpg", page="7/7",
      t="Um lugar para cuidar de você, inclusive em dezembro", items=ITEMS, s="Presencialmente na Mooca/SP e online.", share=SHARE),
 dict(id="inv_story", size="story", tpl="storypost", pal=SAGE, photo=P+"4050291.jpg",
      k="Post novo no feed", t="Como dizer não <i>sem culpa</i>", cta="Ver o post"),
]
# SEXTA 11/12 · texto no site 12h29; carrossel 12h30 + story logo depois
pieces += [
 dict(id="sex_c01", size="feed", tpl="framed", pal=SAGE, photo=P+"7034418.jpg", pos="50% 35%", page="1/6",
      k="Pausas possíveis", t="Descansos que cabem <i>em dezembro</i>",
      s="Quatro pausas curtas para os dias mais cheios do ano.", cta="Arraste →"),
 dict(id="sex_c02", size="feed", tpl="text", pal=BEGE, page="2/6", num="1",
      k="Entre um compromisso e outro", t="Dez minutos <i>sem tela.</i>", s="Um café olhando pela janela vale mais do que rolar o celular no intervalo."),
 dict(id="sex_c03", size="feed", tpl="text", pal=OCRE, page="3/6", num="2",
      k="Na agenda", t="Um dia da semana <i>sem nenhum evento.</i>", s="Marque como se fosse compromisso. Porque é."),
 dict(id="sex_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/6", num="3",
      k="Na volta para casa", t="Chegar <i>antes de chegar.</i>", s="Alguns minutos no carro ou no portão, respirando, antes de entrar na próxima função."),
 dict(id="sex_c05", size="feed", tpl="text", pal=ROSE, page="5/6", num="4",
      k="Na hora de dormir", t="Uma noite inteira <i>protegida.</i>", s="Sem mensagens de trabalho depois de um horário combinado com você mesmo."),
 dict(id="sex_c06", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-8.jpg", page="6/6",
      t="Um lugar para cuidar do que você sente", items=ITEMS, s="Presencialmente na Mooca/SP e online.",
      share="<b style='color:#D9B86E'>Leia no site o texto da semana: “O cansaço de quem pode tudo”.</b>"),
 dict(id="sex_story", size="story", tpl="storypost", pal=SAGE, photo=P+"7034418.jpg",
      k="Post novo no feed", t="Descansos que cabem <i>em dezembro</i>", cta="Ver o post"),
]
# SÁBADO 12/12 · dois stories do robô
pieces += [
 dict(id="sab_story1", size="story", tpl="ask", pal=SAGE, photo=P+"1708601.jpg",
      k="Pergunta da semana", t="Que compromisso você tiraria <i>da sua agenda de dezembro?</i>",
      s="Responda por mensagem. Eu leio todas, com carinho e sem julgamento."),
 dict(id="sab_story2", size="story", tpl="storypost", pal=TEAL_D, photo=C+"casa-6.jpg",
      k="KN Casa de Integração®", t="Para agendar, <i>fale com a KN</i>", cta="Link na bio"),
]
# DOMINGO 13/12 · "Para guardar desta semana" 19h30 + story logo depois
pieces += [
 dict(id="dom_c01", size="feed", tpl="fullphoto", pal=TEAL_D, photo=P+"5938368.jpg", pos="30% 50%", page="1/5",
      k="Dezembro cansado", t="Para guardar <i>desta semana</i>",
      s="Três frases para levar para os dias mais cheios do mês."),
 dict(id="dom_c02", size="feed", tpl="text", pal=BEGE, page="2/5",
      t="“Ir a tudo pode ser <i>uma forma de não estar em nada.</i>”"),
 dict(id="dom_c03", size="feed", tpl="text", pal=SAGE, page="3/5",
      t="“Todo sim ocupa o lugar <i>de alguma outra coisa.</i>”"),
 dict(id="dom_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/5",
      t="“Cansaço que não passa com descanso <i>merece ser escutado.</i>”"),
 dict(id="dom_c05", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-3.jpg", page="5/5",
      t="Para atravessar dezembro com mais fôlego", items=ITEMS, s="Presencialmente na Mooca/SP e online.", share=SHARE),
 dict(id="dom_story", size="story", tpl="storypost", pal=SAGE, photo=P+"5938368.jpg",
      k="Post novo no feed", t="Para guardar <i>desta semana</i>", cta="Ver o post"),
]
