# Semana "Fechar o ano sem se fechar" — segunda 30/11 a domingo 6/12/2026
from content import S, P, CR, SAGE, TEAL_D, OCRE, ROSE, MIST, BEGE
C = "/home/claude/kncasadeintegracao.github.io/fotos/"

ITEMS = ["Psicoterapia de crianças, adolescentes e adultos", "Grupo de fim de ano: venha em dupla", "Avaliação psicológica e neuropsicológica", "Escuta sem julgamento"]
SHARE = "<b style='color:#D9B86E'>Mande para quem precisa ler isso hoje.</b>"
pieces = []

# SEGUNDA 30/11 · carrossel de abertura 12h30 + story 12h35
pieces += [
 dict(id="seg_c01", size="feed", tpl="framed", pal=SAGE, photo=P+"4383361.jpg", pos="50% 40%", page="1/6",
      k="Tema da semana", t="Fechar o ano <i>sem se fechar</i>",
      s="Dezembro chegou. Dá para encerrar o ciclo sem se trancar dentro dele.", cta="Arraste →"),
 dict(id="seg_c02", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="2/6",
      t="No fim do ano, muita gente <i>se recolhe.</i>",
      s="Some das conversas, recusa convites e faz as contas só do que faltou."),
 dict(id="seg_c03", size="feed", tpl="text", pal=OCRE, page="3/6",
      k="Fechar o ano", t="É olhar para o que foi vivido <i>e dar um lugar a isso.</i>",
      s="O que deu certo, o que ficou pela metade e o que doeu."),
 dict(id="seg_c04", size="feed", tpl="framed", pal=ROSE, photo=P+"7319189.jpg", pos="50% 50%", page="4/6",
      k="Se fechar", t="É fazer o balanço <i>sozinho e sem perdão.</i>",
      s="Como um tribunal em que a gente é réu e juiz ao mesmo tempo."),
 dict(id="seg_c05", size="feed", tpl="text", pal=BEGE, page="5/6",
      k="Nesta semana", t="Um fim de ano com mais companhia <i>e menos cobrança.</i>",
      s="Sinais de alerta, conversas possíveis e perguntas mais gentis para o seu balanço."),
 dict(id="seg_c06", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-3.jpg", page="6/6",
      t="Para não atravessar dezembro sozinho", items=ITEMS, s="Presencialmente na Mooca/SP e online.", share=SHARE),
 dict(id="seg_story", size="story", tpl="storypost", pal=SAGE, photo=P+"4383361.jpg",
      k="Tema da semana", t="Fechar o ano <i>sem se fechar</i>", cta="Ver o post"),
]
# SEGUNDA 30/11 · Reels de abertura 19h30 + story 19h35
REELS_SEG = [
 (0, 4.2, "photo", P+"10069250.jpg", "<div class='k' style='color:#D9B86E'>Dezembro chegou</div><div class='t' style='font-size:100px'>Eu prometi que este ano ia ser diferente. <i>E chegou dezembro.</i></div>"),
 (4.2, 8.4, "seda", None, "<div class='t' style='font-size:94px'>A lista do que faltou <i>parece sempre maior.</i></div><div class='s' style='font-size:42px;color:#D7E6E3'>E a vontade é sumir até janeiro.</div>"),
 (8.4, 12.8, "photo", P+"8534054.jpg", "<div class='k' style='color:#D9B86E'>Quando a gente se fecha</div><div class='lst'><div>Recusa todos os convites</div><div>Deixa as mensagens sem resposta</div><div>Faz o balanço só das falhas</div></div>"),
 (12.8, 17.2, "photo", P+"373970.jpg", "<div class='k' style='color:#D9B86E'>Fechar o ano também pode ser</div><div class='lst'><div>Contar o que você atravessou</div><div>Agradecer a quem esteve perto</div><div>Dividir o peso com alguém</div></div>"),
 (17.2, 20.4, "seda", None, "<div class='t' style='font-size:100px'>Ninguém precisa fechar o ano <i>sozinho.</i></div>"),
 (20.4, 23.5, "end", C+"casa-6.jpg", "<div class='t' style='font-size:80px'>Um lugar para conversar <i>sobre o seu ano</i></div><div style=\"width:100%;height:520px;border-radius:30px;background:url('file://__PH__') 50% 50%/cover;box-shadow:0 30px 60px rgba(0,0,0,.3)\"></div><div class='s' style='font-size:36px;color:#D7E6E3'>KN Casa de Integração® · Mooca/SP e online<br><b style='color:#D9B86E'>Para agendar, link na bio</b></div>"),
]
pieces += [
 dict(id="seg_reels_capa", size="story", tpl="fullphoto", pal=TEAL_D, photo=P+"10069250.jpg", pos="50% 35%",
      k="Dezembro chegou", t="Eu prometi que este ano <i>ia ser diferente.</i>", s="Assista até o fim."),
 dict(id="seg_reels", size="story", tpl="anim_reels", pal=TEAL_D, dur=23.5, scenes=REELS_SEG),
 dict(id="seg_story2", size="story", tpl="storypost", pal=MIST, photo=P+"10069250.jpg",
      k="Reels novo", t="Eu prometi que este ano <i>ia ser diferente</i>", cta="Assistir"),
]
# TERÇA 1/12 · carrossel 12h30
pieces += [
 dict(id="ter_c01", size="feed", tpl="framed", pal=OCRE, photo=P+"8353689.jpg", pos="50% 45%", page="1/7",
      k="Fim de ano", t="5 sinais de que você <i>está se fechando</i>",
      s="Para ler, salvar e mandar para quem precisa.", cta="Arraste →"),
 dict(id="ter_c02", size="feed", tpl="text", pal=BEGE, page="2/7", num="1",
      k="Sinal 1", t="Todo convite <i>parece um peso.</i>", s="Você inventa desculpas até para quem gosta de ver."),
 dict(id="ter_c03", size="feed", tpl="text", pal=SAGE, page="3/7", num="2",
      k="Sinal 2", t="As mensagens <i>ficam sem resposta.</i>", s="Você lê, pensa em responder depois, e o depois não chega."),
 dict(id="ter_c04", size="feed", tpl="framed", pal=ROSE, photo=P+"6263016.jpg", pos="50% 30%", page="4/7", num="3",
      k="Sinal 3", t="O balanço do ano <i>só tem falhas.</i>", s="O que você conseguiu nem entra na conta."),
 dict(id="ter_c05", size="feed", tpl="text", pal=OCRE, page="5/7", num="4",
      k="Sinal 4", t="O sono não descansa <i>e a irritação aparece por pouco.</i>", s="O cansaço vira o jeito de estar no mundo."),
 dict(id="ter_c06", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="6/7", num="5",
      k="Sinal 5", t="Você pensa: <i>“em janeiro eu vejo isso”.</i>", s="E o cuidado consigo vai ficando para depois."),
 dict(id="ter_c07", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-8.jpg", page="7/7",
      t="Se você se reconheceu, não precisa esperar janeiro", items=ITEMS, s="Presencialmente na Mooca/SP e online.", share=SHARE),
]
# QUARTA 2/12 · reflexão no site 19h29; Reels 19h30 + story 19h35
REELS_QUA = [
 (0, 4.2, "photo", P+"796602.jpg", "<div class='k' style='color:#D9B86E'>Balanço do ano</div><div class='t' style='font-size:100px'>Fui fazer o balanço do ano e <i>só listei o que deu errado.</i></div>"),
 (4.2, 8.4, "seda", None, "<div class='t' style='font-size:90px'>A gente pesa muito mais o que faltou</div><div class='t' style='font-size:90px;color:#D9B86E'><i>do que aquilo que foi possível.</i></div>"),
 (8.4, 12.8, "photo", P+"19697889.jpg", "<div class='k' style='color:#D9B86E'>Troque as perguntas</div><div class='lst'><div>O que eu sustentei?</div><div>O que eu atravessei?</div><div>O que eu aprendi sobre mim?</div></div>"),
 (12.8, 17.2, "photo", P+"5778898.jpg", "<div class='k' style='color:#D9B86E'>E também</div><div class='lst'><div>Quem esteve comigo?</div><div>O que eu quero levar?</div><div>O que eu posso deixar aqui?</div></div>"),
 (17.2, 20.4, "seda", None, "<div class='t' style='font-size:92px'>Um balanço pode ser feito <i>com carinho por quem atravessou o ano.</i></div>"),
 (20.4, 23.5, "end", C+"casa-1.jpg", "<div class='t' style='font-size:80px'>Um lugar para olhar <i>para o seu ano</i></div><div style=\"width:100%;height:520px;border-radius:30px;background:url('file://__PH__') 50% 50%/cover;box-shadow:0 30px 60px rgba(0,0,0,.3)\"></div><div class='s' style='font-size:36px;color:#D7E6E3'>KN Casa de Integração® · Mooca/SP e online<br><b style='color:#D9B86E'>Para agendar, link na bio</b></div>"),
]
pieces += [
 dict(id="qua_reels_capa", size="story", tpl="fullphoto", pal=TEAL_D, photo=P+"796602.jpg", pos="50% 50%",
      k="Balanço do ano", t="Fui fazer o balanço e <i>só listei o que deu errado.</i>", s="Assista até o fim."),
 dict(id="qua_reels", size="story", tpl="anim_reels", pal=TEAL_D, dur=23.5, scenes=REELS_QUA),
 dict(id="qua_story", size="story", tpl="storypost", pal=BEGE, photo=P+"796602.jpg",
      k="Reels novo", t="Um balanço do ano <i>sem tribunal</i>", cta="Assistir"),
]
# QUINTA 3/12 · carrossel 12h30
FAM = ["Psicoterapia de crianças, adolescentes e adultos", "Atendimento a famílias e orientação a pais", "Grupo de fim de ano: venha em dupla"]
pieces += [
 dict(id="qui_c01", size="feed", tpl="framed", pal=SAGE, photo=P+"373970.jpg", pos="50% 50%", page="1/7",
      k="Para quem convive", t="Quando alguém que você ama <i>se fecha no fim do ano</i>",
      s="O que costuma ajudar, e o que costuma afastar.", cta="Arraste →"),
 dict(id="qui_c02", size="feed", tpl="text", pal=ROSE, page="2/7", num="1",
      k="Evite", t="“Anima, <i>é fim de ano!</i>”",
      s="Cobrar alegria aumenta a solidão de quem não está conseguindo sentir."),
 dict(id="qui_c03", size="feed", tpl="text", pal=BEGE, page="3/7", num="2",
      k="Prefira", t="“Tenho sentido sua falta. <i>Como você está?</i>”",
      s="Uma pergunta simples abre mais espaço do que um conselho."),
 dict(id="qui_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/7", num="3",
      k="Faça um convite pequeno", t="Um café, uma caminhada, <i>meia hora.</i>",
      s="Encontros curtos pesam menos para quem está sem energia."),
 dict(id="qui_c05", size="feed", tpl="framed", pal=OCRE, photo=P+"19421460.jpg", pos="50% 40%", page="5/7", num="4",
      k="Respeite o ritmo", t="Nem toda festa <i>precisa ser inteira.</i>",
      s="Vale combinar o possível: chegar mais tarde, sair mais cedo, ligar no dia."),
 dict(id="qui_c06", size="feed", tpl="text", pal=SAGE, page="6/7", num="5",
      k="Quando procurar ajuda", t="Tristeza que não passa e isolamento <i>pedem cuidado profissional.</i>",
      s="A psicoterapia ajuda a atravessar esse período com apoio."),
 dict(id="qui_c07", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-1.jpg", page="7/7",
      t="Cuidar de quem a gente ama também é estar perto", items=FAM, s="Presencialmente na Mooca/SP e online.", share=SHARE),
]
# QUINTA 3/12 · carrossel de aprofundamento com convite 19h30 + story 19h35
pieces += [
 dict(id="inv_c01", size="feed", tpl="fullphoto", pal=TEAL_D, photo=P+"19697889.jpg", pos="50% 40%", page="1/6",
      k="Antes de o ano acabar", t="Como é dar o primeiro passo <i>na KN</i>",
      s="Para quem sente que este ano pesou e quer conversar."),
 dict(id="inv_c02", size="feed", tpl="text", pal=BEGE, page="2/6", num="1",
      k="O primeiro contato", t="Você fala com a KN <i>pelo link da bio.</i>",
      s="Escolhemos juntos o melhor horário, presencial na Mooca/SP ou online."),
 dict(id="inv_c03", size="feed", tpl="text", pal=SAGE, page="3/6", num="2",
      k="A primeira conversa", t="Um espaço para contar <i>o que trouxe você até aqui.</i>",
      s="Sem pressa e sem julgamento. A partir dela, pensamos juntos no melhor caminho."),
 dict(id="inv_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/6", num="3",
      k="Os caminhos possíveis", t="Psicoterapia, avaliação <i>ou grupo.</i>",
      s="Para crianças, adolescentes e adultos, com a equipe multiprofissional da casa quando for indicado."),
 dict(id="inv_c05", size="feed", tpl="text", pal=OCRE, page="5/6", num="4",
      k="Em grupo, neste fim de ano", t="“Final de ano: o que fizemos <i>e o que faremos”</i>",
      s="Segundas e quartas, às 19h, na Mooca/SP. Venha em dupla."),
 dict(id="inv_c06", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-6.jpg", page="6/6",
      t="Você não precisa fechar o ano sozinho", items=ITEMS, s="Presencialmente na Mooca/SP e online.", share=SHARE),
 dict(id="inv_story", size="story", tpl="storypost", pal=SAGE, photo=P+"19697889.jpg",
      k="Post novo no feed", t="Como dar o primeiro passo <i>na KN</i>", cta="Ver o post"),
]
# SEXTA 4/12 · texto no site 12h29; carrossel 12h30 + story 12h35
pieces += [
 dict(id="sex_c01", size="feed", tpl="framed", pal=SAGE, photo=P+"16648202.jpg", pos="50% 55%", page="1/6",
      k="Balanço afetivo", t="O que fica <i>deste ano?</i>",
      s="Quatro perguntas para responder com calma, no papel ou em voz alta.", cta="Arraste →"),
 dict(id="sex_c02", size="feed", tpl="text", pal=BEGE, page="2/6", num="1",
      k="Pergunta 1", t="Quem esteve <i>perto de mim?</i>", s="Pense em gestos pequenos: uma ligação, uma carona, uma escuta."),
 dict(id="sex_c03", size="feed", tpl="text", pal=OCRE, page="3/6", num="2",
      k="Pergunta 2", t="O que eu atravessei <i>e ninguém viu?</i>", s="Algumas conquistas do ano não cabem em nenhuma lista."),
 dict(id="sex_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/6", num="3",
      k="Pergunta 3", t="O que eu quero <i>levar comigo?</i>", s="Um hábito, uma amizade, um jeito novo de se tratar."),
 dict(id="sex_c05", size="feed", tpl="text", pal=ROSE, page="5/6", num="4",
      k="Pergunta 4", t="O que eu posso <i>deixar aqui?</i>", s="Uma culpa antiga, uma cobrança que já não serve."),
 dict(id="sex_c06", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-8.jpg", page="6/6",
      t="Um lugar para cuidar do que você sente", items=ITEMS, s="Presencialmente na Mooca/SP e online.",
      share="<b style='color:#D9B86E'>Leia no site o texto da semana: “O que fica do ano”.</b>"),
 dict(id="sex_story", size="story", tpl="storypost", pal=SAGE, photo=P+"16648202.jpg",
      k="Post novo no feed", t="O que fica <i>deste ano?</i>", cta="Ver o post"),
]
# SÁBADO 5/12 · dois stories do robô
pieces += [
 dict(id="sab_story1", size="story", tpl="ask", pal=SAGE, photo=P+"4383361.jpg",
      k="Pergunta da semana", t="O que você quer levar <i>deste ano para o próximo?</i>",
      s="Responda por mensagem. Eu leio todas, com carinho e sem julgamento."),
 dict(id="sab_story2", size="story", tpl="storypost", pal=TEAL_D, photo=C+"casa-6.jpg",
      k="KN Casa de Integração®", t="Para agendar, <i>fale com a KN</i>", cta="Link na bio"),
]
# DOMINGO 6/12 · "Para guardar desta semana" 19h30 + story 19h35
pieces += [
 dict(id="dom_c01", size="feed", tpl="fullphoto", pal=TEAL_D, photo=P+"6263016.jpg", pos="50% 30%", page="1/5",
      k="Fechar o ano sem se fechar", t="Para guardar <i>desta semana</i>",
      s="Três frases para voltar a elas ao longo de dezembro."),
 dict(id="dom_c02", size="feed", tpl="text", pal=BEGE, page="2/5",
      t="“Fechar o ano é dar um lugar ao que foi vivido, <i>com o que deu e com o que não deu.</i>”"),
 dict(id="dom_c03", size="feed", tpl="text", pal=SAGE, page="3/5",
      t="“Pergunte o que você sustentou <i>antes de perguntar o que faltou.</i>”"),
 dict(id="dom_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/5",
      t="“Ninguém precisa atravessar dezembro <i>sozinho.</i>”"),
 dict(id="dom_c05", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-3.jpg", page="5/5",
      t="Para não atravessar dezembro sozinho", items=ITEMS, s="Presencialmente na Mooca/SP e online.", share=SHARE),
 dict(id="dom_story", size="story", tpl="storypost", pal=SAGE, photo=P+"6263016.jpg",
      k="Post novo no feed", t="Para guardar <i>desta semana</i>", cta="Ver o post"),
]
