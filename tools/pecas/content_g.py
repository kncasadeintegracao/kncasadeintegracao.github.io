# Semana "Festas de fim de ano, saudade e conflitos de família" — segunda 14/12 a domingo 20/12/2026
import os
from content import S, P, CR, SAGE, TEAL_D, OCRE, ROSE, MIST, BEGE
C = os.environ.get("REPO", "/home/claude/kncasadeintegracao.github.io") + "/fotos/"

ITEMS = ["Psicoterapia de crianças, adolescentes e adultos", "Atendimento a famílias e orientação a pais", "Avaliação psicológica e neuropsicológica", "Escuta sem julgamento"]
FAM = ["Psicoterapia de crianças, adolescentes e adultos", "Atendimento a famílias e orientação a pais", "Escuta sem julgamento"]
SHARE = "<b style='color:#D9B86E'>Mande para quem precisa ler isso hoje.</b>"
JAN = "Presencialmente na Mooca/SP e online. De volta em 4 de janeiro."
END = lambda t: f"<div class='t' style='font-size:80px'>{t}</div><div style=\"width:100%;height:520px;border-radius:30px;background:url('file://__PH__') 50% 50%/cover;box-shadow:0 30px 60px rgba(0,0,0,.3)\"></div><div class='s' style='font-size:36px;color:#D7E6E3'>KN Casa de Integração® · Mooca/SP e online<br><b style='color:#D9B86E'>Para agendar, link na bio</b></div>"
pieces = []

# SEGUNDA 14/12 · carrossel de abertura 12h30 + story
pieces += [
 dict(id="seg_c01", size="feed", tpl="framed", pal=SAGE, photo=P+"6185373.jpg", pos="50% 45%", page="1/6",
      k="Tema da semana", t="Festas, saudade <i>e família</i>",
      s="A mesa de fim de ano junta afeto, lembranças e, às vezes, velhas tensões.", cta="Arraste →"),
 dict(id="seg_c02", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="2/6",
      t="Dezembro junta à mesa <i>quem a gente ama.</i>",
      s="E, junto, as histórias que cada um carrega."),
 dict(id="seg_c03", size="feed", tpl="text", pal=OCRE, page="3/6",
      k="Saudade", t="Quem falta à mesa <i>também está presente.</i>",
      s="Na lembrança, na receita de família, na cadeira que ninguém ocupa."),
 dict(id="seg_c04", size="feed", tpl="framed", pal=ROSE, photo=P+"7545422.jpg", pos="50% 50%", page="4/6",
      k="Conflitos", t="O parente que pergunta demais, <i>a mágoa que volta.</i>",
      s="A família reunida também reabre conversas antigas."),
 dict(id="seg_c05", size="feed", tpl="text", pal=BEGE, page="5/6",
      k="Nesta semana", t="Festas com mais presença <i>e menos tensão.</i>",
      s="Situações que esquentam a mesa, respostas possíveis e espaço para a saudade."),
 dict(id="seg_c06", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-3.jpg", page="6/6",
      t="Para viver as festas com mais leveza", items=ITEMS, s="Presencialmente na Mooca/SP e online.", share=SHARE),
 dict(id="seg_story", size="story", tpl="storypost", pal=SAGE, photo=P+"6185373.jpg",
      k="Tema da semana", t="Festas, saudade <i>e família</i>", cta="Ver o post"),
]
# SEGUNDA 14/12 · Reels de abertura 19h30 + story
REELS_SEG = [
 (0, 4.2, "photo", P+"5775056.jpg", "<div class='k' style='color:#D9B86E'>Fim de ano em família</div><div class='t' style='font-size:100px'>Todo ano eu prometo que <i>não vou discutir na ceia.</i></div>"),
 (4.2, 8.4, "seda", None, "<div class='t' style='font-size:94px'>E todo ano alguém pergunta: <i>“e o namorado?”</i></div><div class='s' style='font-size:42px;color:#D7E6E3'>Ou “e o emprego?”. Ou “você engordou?”.</div>"),
 (8.4, 12.8, "photo", P+"5847904.jpg", "<div class='k' style='color:#D9B86E'>Por que a mesa esquenta</div><div class='lst'><div>Cada um chega com o cansaço do ano</div><div>Os papéis antigos voltam rápido</div><div>A saudade de quem falta pesa</div></div>"),
 (12.8, 17.2, "photo", P+"16125359.jpg", "<div class='k' style='color:#D9B86E'>O que pode ajudar</div><div class='lst'><div>Escolher antes o que você não vai discutir</div><div>Sair para tomar um ar quando apertar</div><div>Ficar perto de quem te faz bem</div></div>"),
 (17.2, 20.4, "seda", None, "<div class='t' style='font-size:100px'>Dá para estar com a família <i>sem se perder de si.</i></div>"),
 (20.4, 23.5, "end", C+"casa-6.jpg", END("Um lugar para conversar <i>sobre a sua família</i>")),
]
pieces += [
 dict(id="seg_reels_capa", size="story", tpl="fullphoto", pal=TEAL_D, photo=P+"5775056.jpg", pos="50% 40%",
      k="Fim de ano em família", t="Todo ano eu prometo que <i>não vou discutir na ceia.</i>", s="Assista até o fim."),
 dict(id="seg_reels", size="story", tpl="anim_reels", pal=TEAL_D, dur=23.5, scenes=REELS_SEG),
 dict(id="seg_story2", size="story", tpl="storypost", pal=MIST, photo=P+"5775056.jpg",
      k="Reels novo", t="Prometi não discutir <i>na ceia</i>", cta="Assistir"),
]
# TERÇA 15/12 · carrossel 12h30
pieces += [
 dict(id="ter_c01", size="feed", tpl="framed", pal=OCRE, photo=P+"5847904.jpg", pos="50% 50%", page="1/7",
      k="Festas em família", t="5 situações que esquentam <i>a mesa de fim de ano</i>",
      s="E um jeito mais tranquilo de atravessar cada uma.", cta="Arraste →"),
 dict(id="ter_c02", size="feed", tpl="text", pal=BEGE, page="2/7", num="1",
      k="Situação 1", t="Perguntas sobre <i>a vida dos outros.</i>", s="Namoro, filhos, emprego, salário. Vale responder pouco e mudar de assunto."),
 dict(id="ter_c03", size="feed", tpl="text", pal=SAGE, page="3/7", num="2",
      k="Situação 2", t="Comentários <i>sobre o corpo.</i>", s="“Engordou”, “emagreceu”. Um “prefiro não falar disso” encerra o assunto."),
 dict(id="ter_c04", size="feed", tpl="framed", pal=ROSE, photo=P+"8560740.jpg", pos="50% 40%", page="4/7", num="3",
      k="Situação 3", t="Política <i>e futebol.</i>", s="Quando ninguém está disposto a ouvir, ninguém convence. Dá para escolher não entrar."),
 dict(id="ter_c05", size="feed", tpl="text", pal=OCRE, page="5/7", num="4",
      k="Situação 4", t="Comparações entre <i>irmãos e primos.</i>", s="Elas costumam ferir mais do que parecem, sobretudo as crianças e os adolescentes."),
 dict(id="ter_c06", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="6/7", num="5",
      k="Situação 5", t="Mágoas antigas <i>que voltam à mesa.</i>", s="A ceia raramente é o lugar para resolvê-las. Elas merecem uma conversa com tempo."),
 dict(id="ter_c07", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-8.jpg", page="7/7",
      t="Se a família pesa, você não precisa carregar isso sozinho", items=FAM, s="Presencialmente na Mooca/SP e online.", share=SHARE),
]
# QUARTA 16/12 · reflexão no site 19h29; Reels 19h30 + story
REELS_QUA = [
 (0, 4.2, "photo", P+"6208120.jpg", "<div class='k' style='color:#D9B86E'>Voltar para casa</div><div class='t' style='font-size:100px'>Na casa dos meus pais, <i>eu volto a ter 15 anos.</i></div>"),
 (4.2, 8.4, "seda", None, "<div class='t' style='font-size:90px'>A família lembra quem a gente foi.</div><div class='t' style='font-size:90px;color:#D9B86E'><i>Nem sempre enxerga quem a gente é.</i></div>"),
 (8.4, 12.8, "photo", P+"6669807.jpg", "<div class='k' style='color:#D9B86E'>Por isso</div><div class='lst'><div>O apelido antigo ainda incomoda</div><div>A briga de sempre volta igual</div><div>A gente reage como antes</div></div>"),
 (12.8, 17.2, "photo", P+"10685169.jpg", "<div class='k' style='color:#D9B86E'>Ajuda lembrar</div><div class='lst'><div>Você pode ser outra pessoa ali</div><div>Nem toda provocação pede resposta</div><div>Uma pausa vale mais que a última palavra</div></div>"),
 (17.2, 20.4, "seda", None, "<div class='t' style='font-size:92px'>Uma família que sobrevive aos conflitos <i>também é lugar de cuidado.</i></div>"),
 (20.4, 23.5, "end", C+"casa-1.jpg", END("Um lugar para pensar <i>a sua história</i>")),
]
pieces += [
 dict(id="qua_reels_capa", size="story", tpl="fullphoto", pal=TEAL_D, photo=P+"6208120.jpg", pos="50% 50%",
      k="Voltar para casa", t="Na casa dos meus pais, <i>eu volto a ter 15 anos.</i>", s="Assista até o fim."),
 dict(id="qua_reels", size="story", tpl="anim_reels", pal=TEAL_D, dur=23.5, scenes=REELS_QUA),
 dict(id="qua_story", size="story", tpl="storypost", pal=BEGE, photo=P+"6208120.jpg",
      k="Reels novo", t="Na casa dos meus pais, <i>eu volto a ter 15 anos</i>", cta="Assistir"),
]
# QUINTA 17/12 · carrossel 12h30
pieces += [
 dict(id="qui_c01", size="feed", tpl="framed", pal=SAGE, photo=P+"5765724.jpg", pos="50% 45%", page="1/7",
      k="Para salvar", t="O que responder quando <i>a pergunta incomoda</i>",
      s="Frases curtas e gentis para a mesa de fim de ano.", cta="Arraste →"),
 dict(id="qui_c02", size="feed", tpl="text", pal=ROSE, page="2/7", num="1",
      k="“E o namorado?”", t="“Quando tiver novidade, <i>você vai ser o primeiro a saber.</i>”",
      s="Leve, com humor, sem abrir a sua vida."),
 dict(id="qui_c03", size="feed", tpl="text", pal=BEGE, page="3/7", num="2",
      k="“Você engordou, hein?”", t="“Prefiro não falar <i>do meu corpo hoje.</i>”",
      s="Firme e educado. Não precisa explicar."),
 dict(id="qui_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/7", num="3",
      k="Na discussão política", t="“Hoje eu quero <i>só estar com vocês.</i>”",
      s="Sair da discussão é uma escolha, e não uma derrota."),
 dict(id="qui_c05", size="feed", tpl="framed", pal=OCRE, photo=P+"6218758.jpg", pos="50% 50%", page="5/7", num="4",
      k="Quando apertar", t="“Vou pegar um ar <i>e já volto.</i>”",
      s="Uma pausa curta evita a frase de que você se arrependeria depois."),
 dict(id="qui_c06", size="feed", tpl="text", pal=SAGE, page="6/7", num="5",
      k="Quando a mágoa é antiga", t="“Isso é importante para mim. <i>Podemos conversar com calma depois?</i>”",
      s="Algumas conversas pedem outro dia e outro lugar."),
 dict(id="qui_c07", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-1.jpg", page="7/7",
      t="Cuidar das relações também é cuidar de si", items=FAM, s="Presencialmente na Mooca/SP e online.", share=SHARE),
]
# QUINTA 17/12 · carrossel com convite para a KN 19h30 + story
pieces += [
 dict(id="inv_c01", size="feed", tpl="fullphoto", pal=TEAL_D, photo=P+"5486098.jpg", pos="50% 40%", page="1/6",
      k="Antes do recesso", t="A KN entra em recesso. <i>O cuidado continua.</i>",
      s="Como reservar o seu horário para janeiro."),
 dict(id="inv_c02", size="feed", tpl="text", pal=BEGE, page="2/6", num="1",
      k="Nesta semana", t="Os últimos atendimentos <i>de 2026.</i>",
      s="Depois desta semana, a KN entra em recesso e volta no dia 4 de janeiro."),
 dict(id="inv_c03", size="feed", tpl="text", pal=SAGE, page="3/6", num="2",
      k="Para janeiro", t="Você já pode reservar <i>o seu horário.</i>",
      s="Pelo link da bio, presencial na Mooca/SP ou online."),
 dict(id="inv_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/6", num="3",
      k="A primeira conversa", t="Um espaço para contar <i>o que trouxe você até aqui.</i>",
      s="Sem pressa e sem julgamento. A partir dela, pensamos juntos o melhor caminho."),
 dict(id="inv_c05", size="feed", tpl="text", pal=OCRE, page="5/6", num="4",
      k="Os caminhos possíveis", t="Psicoterapia, atendimento a famílias <i>e avaliação.</i>",
      s="Para crianças, adolescentes e adultos, com a equipe multiprofissional da casa quando for indicado."),
 dict(id="inv_c06", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-6.jpg", page="6/6",
      t="Comece 2027 com um espaço só seu", items=ITEMS, s=JAN, share=SHARE),
 dict(id="inv_story", size="story", tpl="storypost", pal=SAGE, photo=P+"5486098.jpg",
      k="Post novo no feed", t="Reserve seu horário <i>para janeiro</i>", cta="Ver o post"),
]
# SEXTA 18/12 · carrossel 12h30 + story
pieces += [
 dict(id="sex_c01", size="feed", tpl="framed", pal=SAGE, photo=P+"5779177.jpg", pos="50% 55%", page="1/6",
      k="Saudade nas festas", t="Quando falta alguém <i>à mesa</i>",
      s="Quatro gestos para dar lugar à saudade nas festas.", cta="Arraste →"),
 dict(id="sex_c02", size="feed", tpl="text", pal=BEGE, page="2/6", num="1",
      k="Gesto 1", t="Falar o nome <i>de quem faz falta.</i>", s="Lembrar juntos costuma aliviar mais do que evitar o assunto."),
 dict(id="sex_c03", size="feed", tpl="text", pal=OCRE, page="3/6", num="2",
      k="Gesto 2", t="Preparar a receita <i>que era dela ou dele.</i>", s="A memória também mora nos cheiros e nos sabores."),
 dict(id="sex_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/6", num="3",
      k="Gesto 3", t="Permitir a tristeza <i>no meio da festa.</i>", s="Alegria e saudade podem ocupar a mesma noite."),
 dict(id="sex_c05", size="feed", tpl="text", pal=ROSE, page="5/6", num="4",
      k="Gesto 4", t="Escolher o quanto <i>você quer participar.</i>", s="Em alguns anos, um encontro menor é o possível. E está tudo bem."),
 dict(id="sex_c06", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-8.jpg", page="6/6",
      t="Um lugar para cuidar da saudade", items=ITEMS, s=JAN,
      share="<b style='color:#D9B86E'>Leia no site o texto “A saudade do que foi bom”.</b>"),
 dict(id="sex_story", size="story", tpl="storypost", pal=SAGE, photo=P+"5779177.jpg",
      k="Post novo no feed", t="Quando falta alguém <i>à mesa</i>", cta="Ver o post"),
]
# SÁBADO 19/12 · dois stories do robô
pieces += [
 dict(id="sab_story1", size="story", tpl="ask", pal=SAGE, photo=P+"5469774.jpg",
      k="Pergunta da semana", t="Que lembrança de família <i>você leva para estas festas?</i>",
      s="Responda por mensagem. Eu leio todas, com carinho e sem julgamento."),
 dict(id="sab_story2", size="story", tpl="storypost", pal=TEAL_D, photo=C+"casa-6.jpg",
      k="KN Casa de Integração®", t="Para janeiro, <i>agende com a KN</i>", cta="Link na bio"),
]
# DOMINGO 20/12 · "Para guardar desta semana" 19h30 + story
pieces += [
 dict(id="dom_c01", size="feed", tpl="fullphoto", pal=TEAL_D, photo=P+"19746811.jpg", pos="50% 40%", page="1/5",
      k="Festas, saudade e família", t="Para guardar <i>desta semana</i>",
      s="Três frases para levar às festas."),
 dict(id="dom_c02", size="feed", tpl="text", pal=BEGE, page="2/5",
      t="“Quem falta à mesa <i>também está presente.</i>”"),
 dict(id="dom_c03", size="feed", tpl="text", pal=SAGE, page="3/5",
      t="“Nem toda provocação <i>pede resposta.</i>”"),
 dict(id="dom_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/5",
      t="“Dá para estar com a família <i>sem se perder de si.</i>”"),
 dict(id="dom_c05", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-3.jpg", page="5/5",
      t="Boas festas, com presença e cuidado", items=ITEMS, s=JAN, share=SHARE),
 dict(id="dom_story", size="story", tpl="storypost", pal=SAGE, photo=P+"19746811.jpg",
      k="Post novo no feed", t="Para guardar <i>desta semana</i>", cta="Ver o post"),
]
