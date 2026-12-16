# Post especial: aviso de recesso (19/12/2026 a 3/1/2027), sexta 18/12 às 7h, fora da grade regular
import os
from content import S, P, CR, SAGE, TEAL_D, OCRE, ROSE, MIST, BEGE
C = os.environ.get("REPO", "/home/claude/kncasadeintegracao.github.io") + "/fotos/"

ITEMS = ["Psicoterapia de crianças, adolescentes e adultos", "Grupos de adultos e de idosos", "Avaliação psicológica e neuropsicológica", "Escuta sem julgamento"]
pieces = [
 dict(id="rec_c01", size="feed", tpl="festa", pal=TEAL_D, page="1/7",
      k="Recesso de fim de ano", d1="19/12", d2="3/1",
      t="A KN Casa de Integração® descansa <i>e volta no dia 4 de janeiro.</i>",
      s="E o cuidado não para. Veja como seguir com a gente.", cta="Arraste →"),
 dict(id="rec_c02", size="feed", tpl="text", pal=SAGE, page="2/7", num="1",
      k="Durante o recesso", t="A Kika e o Instagram <i>seguem com você.</i>",
      s="No site, a Kika, nossa assistente virtual, tira dúvidas e recebe pedidos de agendamento a qualquer hora. E, aqui no Instagram, os conteúdos continuam."),
 dict(id="rec_c03", size="feed", tpl="anim_seda", pal=MIST, dur=6, page="3/7", num="2",
      k="Para janeiro", t="Marque já <i>a sua sessão.</i>",
      s="Garanta o seu horário para a volta, presencial na Mooca/SP ou online."),
 dict(id="rec_c04", size="feed", tpl="framed", pal=ROSE, photo=C+"casa-5.jpg", pos="50% 55%", page="4/7", num="3",
      k="Grupos", t="Venha fazer parte <i>dos nossos grupos.</i>",
      s="Grupos de adultos e de idosos, duas vezes por semana, com no máximo 10 pessoas. Inscrições abertas para janeiro."),
 dict(id="rec_c05", size="feed", tpl="framed", pal=OCRE, photo=C+"casa-3.jpg", pos="50% 60%", page="5/7", num="4",
      k="Nossa casa", t="Venha conhecer <i>os nossos espaços.</i>",
      s="Salas acolhedoras, jardim e quintal, com a porta sempre aberta e um café esperando por você."),
 dict(id="rec_c06", size="feed", tpl="paws", pal=BEGE, page="6/7", num="5",
      k="Kitty", t="E venha conhecer <i>a Kitty!</i>",
      s="Nossa cão de Atividade Assistida por Animais (AAA), integrante querida da KN, espera você com o rabo abanando."),
 dict(id="rec_c07", size="feed", tpl="closing", pal=TEAL_D, photo=C+"casa-6.jpg", page="7/7",
      t="Até já, com alegria e cuidado", items=ITEMS, s="Recesso de 19/12 a 3/1. De volta em 4 de janeiro.",
      share="<b style='color:#D9B86E'>Dúvidas e agendamentos com a Kika, no site, durante todo o recesso.</b>"),
 dict(id="rec_story", size="story", tpl="storypost", pal=TEAL_D, photo=C+"casa-3.jpg",
      k="Aviso de recesso", t="De 19/12 a 3/1. <i>Voltamos dia 4!</i>", cta="Ver o post"),
]
