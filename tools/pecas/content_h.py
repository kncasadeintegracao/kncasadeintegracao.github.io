# Semana "Festas, saudade e família" — versão refeita com mais esperança e alegria (quarta 16/12 a domingo 20/12/2026)
# Pedido da Dra. Katheryne em 16/12: mesmo tema, tom de encontro, alegria e esperança.
import os
from content import S, P, CR, SAGE, TEAL_D, OCRE, ROSE, MIST, BEGE
C = os.environ.get("REPO", "/home/claude/kncasadeintegracao.github.io") + "/fotos/"

ITEMS = ["Psicoterapia de crianças, adolescentes e adultos", "Atendimento a famílias e orientação a pais", "Avaliação psicológica e neuropsicológica", "Escuta sem julgamento"]
FAM = ["Psicoterapia de crianças, adolescentes e adultos", "Atendimento a famílias e orientação a pais", "Escuta sem julgamento"]
SHARE = "<b style='color:#D9B86E'>Mande para quem vai dividir a mesa com você.</b>"
JAN = "Presencialmente na Mooca/SP e online. De volta em 4 de janeiro."
END = lambda t: f"<div class='t' style='font-size:80px'>{t}</div><div style=\"width:100%;height:520px;border-radius:30px;background:url('file://__PH__') 50% 50%/cover;box-shadow:0 30px 60px rgba(0,0,0,.3)\"></div><div class='s' style='font-size:36px;color:#D7E6E3'>KN Casa de Integração® · Mooca/SP e online<br><b style='color:#D9B86E'>Para agendar, link na bio</b></div>"
pieces = []

# QUARTA 16/12 · reflexão no site 19h29; Reels 19h30 + story
REELS_QUA = [
 (0, 4.2, "photo", P+"5764889.jpg", "<div class='k' style='color:#D9B86E'>Voltar para casa</div><div class='t' style='font-size:100px'>Na casa dos meus pais, <i>eu reencontro um pedaço de mim.</i></div>"),
 (4.2, 8.4, "seda", None, "<div class='t' style='font-size:92px'>A família lembra quem a gente foi.</div><div class='t' style='font-size:92px;color:#D9B86E'><i>E isso também é um presente.</i></div>"),
 (8.4, 12.8, "photo", P+"7364172.jpg", "<div class='k' style='color:#D9B86E'>O que a casa guarda</div><div class='lst'><div>O cheiro da comida de sempre</div><div>As histórias repetidas, e as risadas</div><div>O abraço de quem viu você crescer</div></div>"),
 (12.8, 17.2, "photo", P+"6517998.jpg", "<div class='k' style='color:#D9B86E'>Neste fim de ano</div><div class='lst'><div>Chegue com curiosidade</div><div>Conte uma novidade sua</div><div>Ria de novo das mesmas histórias</div></div>"),
 (17.2, 20.4, "seda", None, "<div class='t' style='font-size:96px'>A família não precisa ser perfeita <i>para ser lugar de alegria.</i></div>"),
 (20.4, 23.5, "end", C+"casa-1.jpg", END("Um lugar para cuidar <i>da sua história</i>")),
]
pieces += [
 dict(id="qua_reels_capa", size="story", tpl="fullphoto", pal=TEAL_D, photo=P+"5764889.jpg", pos="50% 40%",
      k="Voltar para casa", t="Na casa dos meus pais, <i>eu reencontro um pedaço de mim.</i>", s="Assista até o fim."),
 dict(id="qua_reels", size="story", tpl="anim_reels", pal=TEAL_D, dur=23.5, scenes=REELS_QUA),
 dict(id="qua_story", size="story", tpl="storypost", pal=BEGE, photo=P+"5764889.jpg",
      k="Reels novo", t="Na casa dos meus pais, <i>eu reencontro um pedaço de mim</i>", cta="Assistir"),
]
# QUINTA 17/12 · carrossel 12h30
pieces += [
 dict(id="qui_c01", size="feed", tpl="framed", pal=SAGE, photo=P+"5765724.jpg", pos="50% 45%", page="1/7",
      k="Para salvar", t="Perguntas que <i>aproximam na ceia</i>",
      s="Para trocar o “e o namorado?” por conversas que fazem bem.", cta="Arraste →"),
 dict(id="qui_c02", size="feed", tpl="text", pal=ROSE, page="2/7", num="1",
      k="Para todo mundo", t="“Qual foi a melhor coisa <i>do seu ano?</i>”",
      s="Abre espaço para as boas notícias, que às vezes ficam esquecidas."),
 dict(id="qui_c03", size="feed", tpl="text", pal=BEGE, page="3/7", num="2",
      k="Para os mais velhos", t="“Como era o Natal <i>quando você era criança?</i>”",
      s="As histórias dos avós encantam todas as idades."),
 dict(id="qui_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/7", num="3",
      k="Para as crianças", t="“O que te deixou <i>mais feliz este ano?</i>”",
      s="Criança gosta de ser ouvida com atenção e sem pressa."),
 dict(id="qui_c05", size="feed", tpl="framed", pal=OCRE, photo=P+"4814866.jpg", pos="50% 50%", page="5/7", num="4",
      k="Para quem chegou de longe", t="“Me conta uma coisa <i>que eu não sei sobre você.</i>”",
      s="Toda família tem muito mais para descobrir do que parece."),
 dict(id="qui_c06", size="feed", tpl="text", pal=SAGE, page="6/7", num="5",
      k="Para fechar a noite", t="“O que você quer viver <i>em 2027?</i>”",
      s="Sonhar junto aproxima."),
 dict(id="qui_c07", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-1.jpg", page="7/7",
      t="Família também é lugar de conversa boa", items=FAM, s="Presencialmente na Mooca/SP e online.", share=SHARE),
]
# QUINTA 17/12 · carrossel com convite para a KN 19h30 + story
pieces += [
 dict(id="inv_c01", size="feed", tpl="fullphoto", pal=TEAL_D, photo=P+"5486098.jpg", pos="50% 40%", page="1/6",
      k="Antes do recesso", t="Um recesso para descansar. <i>Janeiro para recomeçar.</i>",
      s="Como reservar o seu horário para 2027."),
 dict(id="inv_c02", size="feed", tpl="text", pal=BEGE, page="2/6", num="1",
      k="Nesta semana", t="Os últimos atendimentos <i>de 2026.</i>",
      s="Um ano de muitos encontros. A KN descansa e volta no dia 4 de janeiro."),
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
      t="Comece 2027 com um espaço só seu", items=ITEMS, s=JAN, share="<b style='color:#D9B86E'>Mande para quem quer começar o ano se cuidando.</b>"),
 dict(id="inv_story", size="story", tpl="storypost", pal=SAGE, photo=P+"5486098.jpg",
      k="Post novo no feed", t="Janeiro para <i>recomeçar</i>", cta="Ver o post"),
]
# SEXTA 18/12 · carrossel 12h30 + story
pieces += [
 dict(id="sex_c01", size="feed", tpl="framed", pal=SAGE, photo=P+"8307775.jpg", pos="50% 40%", page="1/6",
      k="Saudade nas festas", t="A saudade também <i>pode ser celebração</i>",
      s="Quatro gestos para lembrar com carinho de quem a gente ama.", cta="Arraste →"),
 dict(id="sex_c02", size="feed", tpl="text", pal=BEGE, page="2/6", num="1",
      k="Gesto 1", t="Contar uma história <i>engraçada dela ou dele.</i>", s="O riso também é um jeito de lembrar."),
 dict(id="sex_c03", size="feed", tpl="text", pal=OCRE, page="3/6", num="2",
      k="Gesto 2", t="Preparar a receita <i>que era dela ou dele.</i>", s="A memória mora nos cheiros e nos sabores, e segue viva quando a receita passa adiante."),
 dict(id="sex_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/6", num="3",
      k="Gesto 3", t="Brindar <i>ao que ficou de bom.</i>", s="Um brinde a quem nos ensinou a fazer festa."),
 dict(id="sex_c05", size="feed", tpl="text", pal=ROSE, page="5/6", num="4",
      k="Gesto 4", t="Passar adiante <i>o que aprendemos com quem amamos.</i>", s="Um jeito de rir, um costume, uma música. Assim, quem amamos continua com a gente."),
 dict(id="sex_c06", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-8.jpg", page="6/6",
      t="Um lugar para cuidar das suas memórias", items=ITEMS, s=JAN,
      share="<b style='color:#D9B86E'>Leia no site o texto “A saudade do que foi bom”.</b>"),
 dict(id="sex_story", size="story", tpl="storypost", pal=SAGE, photo=P+"8307775.jpg",
      k="Post novo no feed", t="A saudade também <i>pode ser celebração</i>", cta="Ver o post"),
]
# SÁBADO 19/12 · dois stories do robô
pieces += [
 dict(id="sab_story1", size="story", tpl="ask", pal=SAGE, photo=P+"5469774.jpg",
      k="Pergunta da semana", t="Qual é a sua lembrança <i>mais feliz de fim de ano?</i>",
      s="Responda por mensagem. Eu leio todas, com carinho."),
 dict(id="sab_story2", size="story", tpl="storypost", pal=TEAL_D, photo=C+"casa-6.jpg",
      k="KN Casa de Integração®", t="2027 começa com cuidado. <i>Agende com a KN</i>", cta="Link na bio"),
]
# DOMINGO 20/12 · "Para guardar desta semana" 19h30 + story
pieces += [
 dict(id="dom_c01", size="feed", tpl="fullphoto", pal=TEAL_D, photo=P+"5791661.jpg", pos="50% 45%", page="1/5",
      k="Festas, saudade e família", t="Para guardar <i>desta semana</i>",
      s="Três frases para levar às festas."),
 dict(id="dom_c02", size="feed", tpl="text", pal=BEGE, page="2/5",
      t="“Família também é <i>lugar de riso.</i>”"),
 dict(id="dom_c03", size="feed", tpl="text", pal=SAGE, page="3/5",
      t="“O que é bom <i>merece ser lembrado.</i>”"),
 dict(id="dom_c04", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="4/5",
      t="“Cada encontro pode ser <i>um recomeço.</i>”"),
 dict(id="dom_c05", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-3.jpg", page="5/5",
      t="Boas festas, com alegria e esperança", items=ITEMS, s=JAN, share="<b style='color:#D9B86E'>Mande para quem você quer abraçar nestas festas.</b>"),
 dict(id="dom_story", size="story", tpl="storypost", pal=SAGE, photo=P+"5791661.jpg",
      k="Post novo no feed", t="Para guardar <i>desta semana</i>", cta="Ver o post"),
]
