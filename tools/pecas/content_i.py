# Semana "Natal e presença: os encontros que aquecem" — segunda 21/12 a domingo 27/12/2026
import os
S = os.environ.get("KN_WORK", "/tmp/kn_work"); P = S + "/fotos/"
C = os.environ.get("REPO", "/home/claude/kncasadeintegracao.github.io") + "/fotos/"
CR = "© 2026 KN Casa de Integração®. Todos os direitos reservados."
def pal(bg, soft, fg="#1F5558", ac="#8A6424", sub="#3F5F5C"): return dict(bg=bg, soft=soft, fg=fg, ac=ac, sub=sub)
SAGE = pal("#D8E8E1", "#EAF2EE"); MIST = pal("#CFE3E4", "#E4F0F0", ac="#38767A"); OCRE = pal("#F3E0B8", "#FAF0DA", sub="#5B4632")
ROSE = pal("#F3D9CF", "#FAEBE5", ac="#A8574B", sub="#5B4A47"); BEGE = pal("#EAD8C4", "#F7EDE1", ac="#6B4423", sub="#5B4632")
ITEMS = ["Psicoterapia de crianças, adolescentes e adultos", "Atendimento a famílias e orientação a pais", "Avaliação psicológica e neuropsicológica", "Escuta sem julgamento"]
KIKA = "Em recesso até 3/1, com a Kika no site para dúvidas e agendamentos. De volta em 4 de janeiro."
pieces = []
def add(id, tpl, p, **k): pieces.append(dict(id=id, size=k.pop("size", "feed"), tpl=tpl, pal=p, **k))
def ph(id, p, f, **k): add(id, "photo", p, photo=P + f + ".jpg", **k)
def art(id, p, a, anim=True, **k): add(id, "art", p, art=a, **({"dur": 6} if anim else {}), **k)
def close(id, pg, t, casa, share): add(id, "closing", SAGE, t=t, items=ITEMS, photo=C + casa, s=KIKA, share=share, page=pg)
def story(id, p, photo, k, t, cta, **kw): add(id, "story", p, size="story", dur=6, photo=photo if "/" in photo else P + photo + ".jpg", k=k, t=t, cta=cta, **kw)
def reels(id, scenes):
    out = []
    for a, b, tpl, p, kw in scenes:
        kw = dict(kw); f = kw.pop("photo", None); out.append(dict(a=a, b=b, tpl=tpl, pal=p, size="story", **kw, **({"photo": f if "/" in f else P + f + ".jpg"} if f else {})))
    pieces.append(dict(id=id, size="story", tpl="reels", pal=SAGE, dur=24, music=True, scenes=out))

# SEGUNDA 21/12
ph("seg_c01", SAGE, "5860105", page="1/6", k="Tema da semana", t="Natal é <i>encontro</i>", s="Ideias simples para chegar perto de quem a gente ama.", cta="Arraste →", fs=96)
art("seg_c02", MIST, "tree", page="2/6", t="Cada pessoa que chega <i>acende uma luz.</i>", s="A casa muda quando a gente abre a porta para alguém.")
ph("seg_c03", BEGE, "3875141", page="3/6", pos="50% 60%", t="Estar junto começa <i>em coisas pequenas.</i>", s="Um café no tapete da sala, uma receita a quatro mãos, uma conversa sem pressa.")
art("seg_c04", OCRE, "people", page="4/6", t="Família é também <i>quem a gente escolhe.</i>", s="A vizinha, a amiga de longa data, o padrinho que virou irmão.")
art("seg_c05", ROSE, "houses", page="5/6", k="Nesta semana", t="Um Natal que cabe <i>na vida real.</i>", s="Convites para se aproximar, gestos para a ceia e a alegria das crianças.", fs=76)
close("seg_c06", "6/6", "Um Natal com gente querida por perto", "casa-3.jpg", "Mande para quem você quer ver neste Natal.")
story("seg_story", SAGE, "5860105", "Tema da semana", "Natal é <i>encontro</i>", "Ver o post", pos="62% 50%")
ph("seg_reels_capa", ROSE, "6210153", size="story", pos="38% 50%", k="Para responder nos comentários", t="Qual foi o melhor presente <i>que você já ganhou?</i>")
reels("seg_reels", [
 (0, 4.2, "photo", ROSE, dict(photo="6210153", pos="38% 50%", k="Uma pergunta para você", t="Qual foi o melhor presente <i>que você já ganhou?</i>")),
 (4.2, 8.2, "art", MIST, dict(art="gift", t="Talvez ele nem tenha vindo <i>em uma caixa.</i>")),
 (8.2, 13, "photo", SAGE, dict(photo="8317710", t="Pode ter sido…", lst=["um colo de avó", "uma história repetida mil vezes", "uma risada de todo mundo junto"])),
 (13, 17, "art", OCRE, dict(art="people", t="Quem estava com você <i>faz parte do presente.</i>")),
 (17, 20.6, "photo", BEGE, dict(photo="9789298", pos="50% 25%", t="Neste Natal, <i>chegue perto.</i>", s="Ligue, visite, convide, abrace.")),
 (20.6, 24, "end", SAGE, dict(photo=C + "casa-6.jpg", t="Um lugar para cuidar <i>dos seus encontros</i>"))])
story("seg_story2", ROSE, "6210153", "Reels novo", "Qual foi o seu <i>melhor presente?</i>", "Assistir", pos="38% 50%")
# TERÇA 22/12
ph("ter_c01", OCRE, "4471227", page="1/7", pos="60% 40%", k="Para salvar e fazer hoje", t="5 convites para <i>chegar mais perto</i>", s="Escolha um e comece ainda hoje.", cta="Arraste →")
art("ter_c02", MIST, "houses", page="2/7", num="1", t="Ligar para quem <i>mora longe.</i>", s="De voz mesmo. Ouvir a risada da pessoa muda o dia dos dois.")
art("ter_c03", BEGE, "cups", page="3/7", num="2", t="Chamar a vizinha <i>para um café.</i>", s="Quinze minutos e um bolinho já fazem um encontro.")
art("ter_c04", SAGE, "table", page="4/7", num="3", t="Colocar mais um <i>prato à mesa.</i>", s="Pergunte aos amigos com quem eles vão passar o Natal. Sempre tem alguém que adoraria um convite.", fs=78)
art("ter_c05", ROSE, "letter", page="5/7", num="4", t="Escrever um bilhete <i>à mão.</i>", s="Três linhas bastam: uma lembrança, o que você admira na pessoa e um obrigado.")
ph("ter_c06", MIST, "7131927", page="6/7", num="5", pos="50% 34%", t="Dar um abraço <i>demorado.</i>", s="Daqueles em que ninguém olha o relógio.")
close("ter_c07", "7/7", "Chegar perto faz bem para os dois lados", "casa-8.jpg", "Mande para quem merece um desses convites.")
# QUARTA 23/12
ph("qua_reels_capa", SAGE, "8841224", size="story", pos="72% 50%", k="Antevéspera de Natal", t="Neste Natal, eu quero <i>estar à mesa de verdade.</i>")
reels("qua_reels", [
 (0, 4.2, "photo", SAGE, dict(photo="8841224", pos="72% 50%", t="Neste Natal, eu quero <i>estar à mesa de verdade.</i>")),
 (4.2, 8.2, "art", OCRE, dict(art="basket", t="O celular descansa <i>no cestinho.</i>", s="E a conversa acorda.")),
 (8.2, 13, "photo", BEGE, dict(photo="5888391", pos="45% 50%", t="Dá tempo de…", lst=["cozinhar sem pressa", "ouvir a história até o fim", "rir da mesma piada de sempre"])),
 (13, 17, "art", ROSE, dict(art="toast", t="Um brinde a quem veio <i>e a quem está chegando.</i>")),
 (17, 20.6, "photo", MIST, dict(photo="5793919", pos="52% 50%", t="Presença é olhar <i>para quem está ali.</i>")),
 (20.6, 24, "end", SAGE, dict(photo=C + "casa-3.jpg", t="Um lugar para ser <i>escutado com calma</i>"))])
story("qua_story", BEGE, "8841224", "Reels novo", "Estar à mesa <i>de verdade</i>", "Assistir", pos="72% 50%")
# QUINTA 24/12
ph("qui_c01", BEGE, "6073721", page="1/7", pos="50% 62%", k="É hoje!", t="Cinco gestos que <i>aquecem a ceia</i>", s="Simples, para fazer ainda nesta noite.", cta="Arraste →")
art("qui_c02", OCRE, "basket", page="2/7", num="1", t="Um cestinho <i>para os celulares.</i>", s="Antes, uma foto com todo mundo. Depois, eles descansam até a sobremesa.")
art("qui_c03", ROSE, "music", page="3/7", num="2", t="Uma música que todos <i>saibam cantar.</i>", s="Vale desafinar. O mais velho da casa escolhe a primeira.")
art("qui_c04", MIST, "lights", page="4/7", num="3", t="Uma alegria do ano <i>contada por cada um.</i>", s="Pequena ou grande. Quem escuta bate palmas.")
ph("qui_c05", SAGE, "20459070", page="5/7", num="4", pos="50% 45%", t="Uma tarefa <i>para cada criança.</i>", s="Dobrar os guardanapos, enfeitar os biscoitos, avisar que a sobremesa chegou.")
art("qui_c06", BEGE, "toast", page="6/7", num="5", t="Um brinde <i>a quem cozinhou.</i>", s="De pé, com palmas e com pedido de receita.")
close("qui_c07", "7/7", "Uma linda noite para você e para os seus", "casa-1.jpg", "Mande para quem vai estar na mesma ceia.")
ph("inv_c01", MIST, "6209510", page="1/6", pos="60% 45%", k="Para mães, pais e avós", t="O que as crianças <i>guardam do Natal</i>", s="Muitas vezes, a melhor lembrança não tem preço.", cta="Arraste →")
art("inv_c02", OCRE, "toys", page="2/6", num="1", t="O tempo <i>de brincar junto.</i>", s="Sentar no chão e entrar na brincadeira é um presente e tanto.")
ph("inv_c03", ROSE, "6210210", page="3/6", num="2", pos="62% 50%", t="O orgulho <i>de ter ajudado.</i>", s="O biscoito torto que elas fizeram é o mais bonito da mesa.")
art("inv_c04", SAGE, "hammock", page="4/6", num="3", t="O descanso entre <i>uma festa e outra.</i>", s="Sono, colo e um pouco de sossego deixam a alegria durar mais.")
art("inv_c05", BEGE, "hug", page="5/6", num="4", t="A certeza de que <i>são queridas.</i>", s="Se quiser conversar sobre os seus filhos, a KN faz orientação a pais e atende crianças e adolescentes.", fs=76)
close("inv_c06", "6/6", "Em janeiro, a gente se encontra", "casa-5.jpg", "Mande para quem tem criança por perto neste Natal.")
story("inv_story", MIST, "6209510", "Post novo no feed", "O que as crianças <i>guardam do Natal</i>", "Ver o post", pos="60% 45%", fs=84)
# SEXTA 25/12, 00h10 · Reels especial (pedido da Dra. Katheryne em 19/12)
NOITE = dict(art="retrato", photo=P + "kathy_capa.jpg", k="Meia-noite e dez", t="Agora é oficial: <i>é Natal!</i>", s="Um beijo da Kathy", fs=118)
add("noi_reels_capa", "art", ROSE, size="story", **NOITE)
pieces.append(dict(id="noi_reels", size="story", tpl="reels", pal=SAGE, dur=34, music="music_festa.py", scenes=[dict(size="story", **x) for x in [
 dict(a=0, b=4, tpl="art", pal=ROSE, **NOITE),
 dict(a=4, b=8, tpl="art", pal=MIST, art="lights", t="Lá fora, <i>as luzes se acenderam.</i>"),
 dict(a=8, b=12, tpl="art", pal=OCRE, art="luz", t="E, aqui dentro <i>da gente, também.</i>"),
 dict(a=12, b=16, tpl="photo", pal=BEGE, photo=P + "32058716_clara.jpg", pos="50% 78%", t="Um abraço diz tudo <i>sem usar palavras.</i>"),
 dict(a=16, b=22, tpl="art", pal=SAGE, art="pulso", t="De um coração <i>para o outro:</i>", lst=["que bom que você veio", "eu senti a sua falta", "conte comigo"], fs=76),
 dict(a=22, b=26, tpl="photo", pal=ROSE, photo=P + "5859798.jpg", pos="78% 50%", t="Hoje, abrace <i>um pouco mais.</i>", s="E demore um pouco para soltar."),
 dict(a=26, b=30, tpl="art", pal=OCRE, art="people", t="Que essa luz fique acesa <i>o ano inteiro.</i>"),
 dict(a=30, b=34, tpl="end", pal=SAGE, photo=C + "katheryne-2.jpg", retrato=True, pos="50% 50%", t="Feliz Natal, <i>com afeto!</i>", s="Somos a KN Casa de Integração®<br>Saúde e educação na Mooca/SP e online", cta="Venha conhecer a gente · link na bio")]]))
# Domingo 20/12: capa e story refeitos no estilo claro
ph("ant_c01", SAGE, "4609048", page="1/5", pos="50% 55%", k="Festas, saudade e família", t="Para guardar <i>desta semana</i>", s="Três frases para levar às festas.", cta="Arraste →")
add("ant_story", "story", SAGE, size="story", photo=P + "4609048.jpg", pos="50% 50%", k="Post novo no feed", t="Para guardar <i>desta semana</i>", cta="Ver o post")
# SEXTA 25/12
art("sex_c01", SAGE, "tree", anim=False, page="1/5", t="Feliz <i>Natal!</i>", s="Com carinho, de toda a KN Casa de Integração®.", fs=130)
art("sex_c02", ROSE, "hug", page="2/5", t="Que hoje tenha <i>abraço demorado.</i>", s="E gente querida por perto, do jeito que for possível.")
ph("sex_c03", BEGE, "14501932", page="3/5", pos="50% 72%", t="Que tenha sossego <i>pela manhã.</i>", s="Com a casa acordando devagar e os presentes ainda espalhados.")
art("sex_c04", OCRE, "cups", page="4/5", t="Que sobre bolo <i>para o café de amanhã.</i>", s="E assunto para mais uma visita.")
close("sex_c05", "5/5", "Obrigada por estar com a gente", "casa-6.jpg", "Mande para alguém que fez parte do seu ano.")
add("sex_story", "art", SAGE, size="story", dur=6, art="tree", t="Feliz <i>Natal!</i>", s="Com carinho, de toda a KN Casa de Integração®.", fs=150)
# SÁBADO 26/12
add("sab_story1", "art", OCRE, size="story", dur=6, art="lights", k="Pergunta da semana", t="Qual foi o momento <i>mais gostoso do seu Natal?</i>", s="Responda por mensagem. Eu leio todas, com carinho.", fs=94)
story("sab_story2", MIST, C + "casa-3.jpg", "KN Casa de Integração®", "Janeiro já tem horários. <i>Reserve o seu</i>", "Link na bio", fs=84)
# DOMINGO 27/12
ph("dom_c01", SAGE, "8841219", page="1/5", pos="45% 45%", k="Natal e presença", t="Para guardar <i>desta semana</i>", s="Três frases para levar com você.", cta="Arraste →")
art("dom_c02", MIST, "tree", page="2/5", t="“Cada pessoa que chega <i>acende uma luz.</i>”")
art("dom_c03", OCRE, "people", page="3/5", t="“Família é também <i>quem a gente escolhe.</i>”")
art("dom_c04", ROSE, "cups", page="4/5", t="“Presença é olhar <i>para quem está ali.</i>”")
close("dom_c05", "5/5", "Que venha um ano cheio de encontros", "casa-8.jpg", "Mande para quem esteve com você neste Natal.")
story("dom_story", SAGE, "8841219", "Post novo no feed", "Para guardar <i>desta semana</i>", "Ver o post", pos="45% 45%")
