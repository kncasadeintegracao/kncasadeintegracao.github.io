# Quadro de aprovação — semana 7 a 13/12/2026 (dezembro cansado), grade de 23/11 e horários de 2/12/2026
import os, json, re, shutil, subprocess, html as H
S = os.environ.get("KN_WORK", "/tmp/kn_work")
OUT = S + "/out_d"
SITE = S + "/site_d"

FOOT = ("Katheryne Solange Muniz Nazer – RT · Psicóloga · CRP 06/117.713\n"
        "KN Casa de Integração® · Mooca/SP e online\n"
        "Cuidar de pessoas. Formar profissionais. Transformar realidades.\n"
        "© 2026 KN Casa de Integração®. Todos os direitos reservados.")
AG = "Para agendar, fale com a KN pelo link da bio."
def cap(body, tags): return body + "\n\n" + AG + "\n\n" + FOOT + "\n\n" + tags

LINK = lambda id: f'<a href="https://www.pexels.com/photo/{id}/" target="_blank" rel="noopener">pexels.com/photo/{id}</a>'
AUT = {"3807738": "Andrea Piacquadio", "3807730": "Andrea Piacquadio", "3755755": "Andrea Piacquadio", "3184183": "fauxels"}
def px(id):
    a = AUT.get(id)
    return f"Pexels, foto de {a}, {LINK(id)}" if a else f"Pexels, foto nº {id} (autor indicado na página), {LINK(id)}"
EU = lambda o_que: f"criada pelo Claude ({o_que})"
KN = lambda o_que: f"foto da própria KN ({o_que})"

TAGS = "#dezembro #fimdeano #saudemental #psicologia #autocuidado #kncasadeintegracao"

CAP_SEG = cap("Dezembro cansado. Arraste para ver.\n\nO mês mal começou e a agenda já parece maior do que a gente: fechamento no trabalho, apresentação na escola, amigo secreto, confraternização da firma, a ceia que alguém precisa organizar. Tudo cai nas mesmas três semanas, justamente quando o corpo chega com o ano inteiro nas costas.\n\nO risco de dezembro é ir a tudo e não estar em nada. Chegar à festa já pensando na próxima obrigação, sorrir na foto e voltar para casa mais cansado do que saiu.\n\nNesta semana, vamos conversar sobre isso por aqui: como escolher o que fica na agenda, como dizer não sem culpa, pausas que cabem na rotina e os sinais de que o cansaço passou do ponto.\n\nQuantos compromissos você tem nesta semana? Responda só com o número aqui nos comentários.", TAGS)
CAP_SEG_R = cap("Dezembro mal começou e eu já estou contando os dias para janeiro.\n\nSe essa frase também é sua, você não está sozinho. Em dezembro, o cansaço acumulado do ano encontra a agenda mais cheia do ano, e a gente tenta dar conta de tudo na base da força de vontade. Só que esse cansaço costuma pedir outra coisa: escolha. Escolher o que fica, o que pode ficar pela metade e o que pode esperar até janeiro.\n\nMande este vídeo para alguém que está com a agenda assim. E me conta nos comentários: o que mais pesa no seu dezembro, o trabalho, a família ou as festas?", "#dezembro #cansaco #saudemental #psicologia #kncasadeintegracao")
CAP_TER = cap("5 perguntas para fazer à sua agenda de dezembro antes de dizer sim. Arraste e veja.\n\n1. Eu quero ir ou acho que devo ir?\n2. Quem vai sentir a minha falta?\n3. Dá para ir de um jeito mais leve?\n4. O que eu deixo de fazer se disser sim?\n5. Como eu quero chegar ao dia 25?\n\nNenhuma resposta é certa ou errada. Às vezes a gente vai porque quer, às vezes vai porque aquela pessoa importa, e está tudo bem. O que pesa é dizer sim no automático, para tudo, e descobrir no dia 24 que não sobrou nada para você.\n\nQual dessas perguntas você mais esquece de fazer? Responda com o número. E salve este post para o próximo convite.", TAGS)
CAP_QUA = cap("Eu disse sim para todos os convites de dezembro. E não aproveitei nenhum.\n\nAcordar já cansado, se irritar por pouco, perder o prazer até no que antes era bom: quando o cansaço chega a esse ponto, ele já não passa com uma noite bem dormida. Em 1974, o psicanalista Herbert Freudenberger descreveu esse esgotamento em pessoas muito dedicadas, que davam mais do que tinham, e o chamou de burnout. Nem todo cansaço de fim de ano é isso, mas todo cansaço que não passa merece ser escutado.\n\nNa reflexão da semana, \"Dezembro cansado\", escrevo mais sobre isso, com Freudenberger e um poema de Mario Quintana. Está no site, pelo link da bio.\n\nO seu cansaço passa quando você descansa? Responda com sim ou não. E mande este vídeo para alguém que precisa ouvir isso hoje.", "#burnout #dezembro #psicanalise #saudemental #kncasadeintegracao")
CAP_QUI = cap("Cansaço de fim de ano ou esgotamento? Arraste e veja quatro sinais para observar em você ou em alguém perto.\n\n1. O descanso não descansa mais.\n2. Tudo virou obrigação, até o que antes dava prazer.\n3. A irritação aparece por qualquer coisa, e depois vem a culpa.\n4. O corpo começa a falar: dor de cabeça, estômago, tensão, sono picado.\n\nEm dezembro, quase todo mundo se cansa. O sinal de alerta aparece quando esses sinais duram semanas e não melhoram com folga, fim de semana ou férias. Nesse caso, vale conversar com um profissional. Esgotamento fala de um limite, e limite precisa ser escutado.\n\nQual desses sinais você tem notado? Responda com o número. Salve e mande para quem precisa ler isso hoje.", "#burnout #esgotamento #saudemental #psicologia #kncasadeintegracao")
CAP_INV = cap("Como dizer não a um convite sem culpa. Frases prontas para dezembro: arraste, salve e use ainda hoje.\n\n1. \"Obrigada por lembrar de mim. Desta vez não vou conseguir.\"\n2. \"Não consigo ir à festa, mas adoraria um café em janeiro.\"\n3. \"Passo para dar um abraço, mas saio cedo.\"\n4. \"Entendo que você queria. Mesmo assim, a minha resposta é não.\"\n\nRecusar com gentileza não precisa de desculpa inventada. E, quando dizer não é sempre muito difícil, a culpa costuma ter uma história. Na psicoterapia, há espaço para entender de onde ela vem e para experimentar outros jeitos de se colocar. A KN Casa de Integração® atende crianças, adolescentes e adultos, presencialmente na Mooca/SP e online.\n\nQual dessas frases você vai usar primeiro? Responda com o número e mande para alguém que diz sim para tudo.", "#dizernao #dezembro #saudemental #psicoterapia #kncasadeintegracao")
CAP_SEX = cap("Descansos que cabem em dezembro. Arraste e veja quatro pausas curtas para os dias mais cheios do ano.\n\n1. Dez minutos sem tela entre um compromisso e outro.\n2. Um dia da semana sem nenhum evento, marcado na agenda como compromisso.\n3. Chegar antes de chegar: alguns minutos no carro ou no portão, respirando, antes de entrar na próxima função.\n4. Uma noite inteira protegida das mensagens de trabalho.\n\nNenhuma delas resolve o ano. Todas lembram que o tempo também é seu.\n\nNo site, o texto da semana, \"O cansaço de quem pode tudo\", conversa com o filósofo Byung-Chul Han sobre a exaustão de quem se cobra o tempo todo. O link está na bio.\n\nQual dessas pausas cabe na sua semana? Responda com o número e mande para quem está precisando de uma.", TAGS)
CAP_DOM = cap("Para guardar desta semana:\n\n\"Ir a tudo pode ser uma forma de não estar em nada.\"\n\n\"Todo sim ocupa o lugar de alguma outra coisa.\"\n\n\"Cansaço que não passa com descanso merece ser escutado.\"\n\nDezembro ainda tem duas semanas e meia. Que dê para escolher um pouco mais e se cobrar um pouco menos.\n\nQual dessas frases você quer levar para os próximos dias? Salve e mande para quem precisa ler isso hoje.", TAGS)

SIGN = lambda dia: f"""<div class="sign">
        <div><b>Katheryne Solange Muniz Nazer (KN)</b> · Psicóloga · CRP 06/117.713 · Responsável Técnica · KN Casa de Integração®</div>
        <div>Mooca/SP, {dia} de dezembro de 2026</div>
        <div class="slogan">Cuidar de pessoas. Formar profissionais. Transformar realidades.</div>
        <div class="copyr">© 2026 KN Casa de Integração®. Todos os direitos reservados.</div>
      </div>"""

ARTS = f"""
    <article>
      <div class="eyebrow">Reflexão da semana · entra na quarta, 9/12, às 19h29, ligada ao Reels</div>
      <h2>Dezembro cansado</h2>
      <div class="by">(Katheryne Nazer – dez/26)</div>
      <p>Todo ano, a partir da primeira semana de dezembro, escuto no consultório a mesma frase, quase com as mesmas palavras: "só preciso chegar até o Natal". Ela vem de mães que equilibram a apresentação da escola com o fechamento do trabalho, de quem tem três confraternizações na mesma semana, de quem organiza a ceia da família inteira e ainda se sente em dívida com os amigos que não conseguiu ver o ano todo.</p>
      <p>O cansaço de dezembro tem uma particularidade. Ele chega acumulado, depois de onze meses, e encontra uma agenda que pede justamente o contrário do descanso: mais encontros, mais disposição, mais alegria. A gente se arrasta até a festa e, quando chega, já está pensando na próxima obrigação. Vai a tudo e não consegue estar em nada.</p>
      <p>Mario Quintana tem um poema, "Seiscentos e sessenta e seis", do livro <em>Esconderijos do tempo</em>, de 1980, que começa assim: "A vida é uns deveres que nós trouxemos para fazer em casa." Gosto desse verso porque ele tem a leveza de um caderno escolar e, ao mesmo tempo, o peso de quem percebe tarde que o tempo passou inteiro fazendo lição. Em dezembro, a lista de deveres cresce, e o tempo para viver o que está na lista diminui.</p>
      <p>Em 1974, o psicólogo e psicanalista Herbert Freudenberger publicou um artigo curto, "Staff burn-out", em que descrevia o que observava em profissionais e voluntários de clínicas gratuitas de Nova York, e também em si mesmo: pessoas muito dedicadas que, depois de meses dando mais do que tinham, passavam a sentir exaustão, irritação, distanciamento e a impressão de que nada do que faziam bastava. Ele chamou esse estado de <em>burn-out</em>, palavra que lembra algo que queimou até o fim. Hoje, a Organização Mundial da Saúde reconhece o burnout, na CID-11, como um fenômeno ligado ao trabalho.</p>
      <p>Nem todo cansaço de fim de ano é burnout, e é importante não transformar todo desconforto em diagnóstico. Mas a observação de Freudenberger ajuda a pensar dezembro: o esgotamento costuma atingir justamente quem se cobra presença em tudo e tem dificuldade de reconhecer o próprio limite. O descanso que não descansa, a irritação por pouco, a perda do prazer em coisas que antes eram boas e o corpo que começa a reclamar são sinais que pedem atenção, e não mais esforço.</p>
      <p>Por isso, a proposta desta semana é simples e difícil ao mesmo tempo: escolher. Perguntar, antes de cada sim, se eu quero ir ou se acho que devo ir, o que deixo de fazer quando aceito e como quero chegar ao dia 25. Dizer não a um convite pode ser um jeito de dizer sim a uma noite de sono ou a uma conversa sem pressa.</p>
      <p>Se você percebe que o cansaço já não passa com descanso, ou que a culpa de recusar pesa mais do que a vontade de ir, talvez valha olhar para isso com alguém. A KN Casa de Integração® atende presencialmente na Mooca/SP e online, com psicoterapia para crianças, adolescentes e adultos. Para agendar, é só falar com a gente pelo WhatsApp.</p>
      <div class="refs">
        <div class="eyebrow" style="margin-bottom:6px">Referências</div>
        <p>Freudenberger, H. J. (1974). Staff burn-out. <em>Journal of Social Issues, 30</em>(1), 159-165.</p>
        <p>Organização Mundial da Saúde. (2019). <em>CID-11: Classificação Internacional de Doenças, 11ª revisão</em> (QD85, Burnout). Genebra: OMS.</p>
        <p>Quintana, M. (1980). <em>Esconderijos do tempo</em>. Porto Alegre: L&amp;PM.</p>
      </div>
      {SIGN(9)}
    </article>

    <article>
      <div class="eyebrow">Texto autoral · entra na sexta, 11/12, às 12h29, ligado ao carrossel das pausas</div>
      <h2>O cansaço de quem pode tudo</h2>
      <div class="by">(Katheryne Nazer – dez/26)</div>
      <p>Em dezembro, é comum ouvir no consultório uma cobrança que ninguém fez em voz alta. Ninguém obrigou a pessoa a ir às quatro confraternizações, a encontrar o presente perfeito para o amigo secreto, a responder no mesmo dia todas as mensagens do grupo da família. Mesmo assim, ela sente que precisa.</p>
      <p>O filósofo Byung-Chul Han descreve bem esse movimento no livro <em>Sociedade do cansaço</em>, de 2010. Para ele, vivemos cada vez menos sob a lógica da proibição e cada vez mais sob a lógica do desempenho: em vez de alguém de fora dizer "você não pode", a gente mesmo repete "você pode, então deve". O resultado é uma exaustão curiosa, em que a pessoa se explora acreditando que está sendo livre. Han relaciona a esse modo de viver o aumento da depressão e do esgotamento no nosso tempo.</p>
      <p>Dezembro é o mês em que essa lógica fica mais visível. Há sempre mais um encontro possível, mais uma tarefa para fechar antes do recesso, mais uma forma de demonstrar carinho. E, como tudo parece possível, tudo começa a parecer obrigatório.</p>
      <p>Não tenho uma receita contra isso, e desconfio de quem tenha. Mas tenho visto que pequenas pausas ajudam a devolver a escolha para a pessoa: dez minutos sem tela entre um compromisso e outro, um dia da semana sem nenhum evento, alguns minutos no carro antes de entrar em casa, uma noite protegida das mensagens de trabalho. Nenhuma delas resolve o ano. Todas lembram que o tempo também é seu.</p>
      <p>Se você sente que já não consegue parar nem quando tem tempo, essa é uma conversa que merece cuidado. A KN Casa de Integração® atende presencialmente na Mooca/SP e online.</p>
      <div class="refs">
        <div class="eyebrow" style="margin-bottom:6px">Referências</div>
        <p>Han, B.-C. (2015). <em>Sociedade do cansaço</em> (E. P. Giachini, Trad.). Petrópolis: Vozes. (Obra original de 2010)</p>
      </div>
      {SIGN(11)}
    </article>"""

days = [
 dict(chip="Segunda 7/12 · 12h30", h="Carrossel de abertura: dezembro cansado",
  kind="Carrossel com 6 cartões + story logo depois · automático",
  items=[dict(f="seg_c01.jpg", c="1 · foto de banco"), dict(f="seg_c02.mp4", c="2 · animação"), dict(f="seg_c03.jpg", c="3"),
         dict(f="seg_c04.jpg", c="4 · foto de banco"), dict(f="seg_c05.jpg", c="5"), dict(f="seg_c06.jpg", c="6 · sala da KN"), dict(f="seg_story.jpg", st=1, c="Story logo depois")],
  cap=CAP_SEG, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("3807738") + "; cartão 4: " + px("3171837") + "; cartão 2: " + EU("linhas fluidas em movimento com o texto") + "; cartões 3 e 5: " + EU("cartões de texto nas cores da KN") + "; cartão 6: " + KN("sala de atendimento") + "."),
 dict(chip="Segunda 7/12 · 19h30", h="Reels de abertura: dezembro mal começou e eu já estou contando os dias",
  kind="Reels de 16 segundos, sem você, com gancho em primeira pessoa, legendas na tela e pedido de envio no fim + story logo depois · automático",
  items=[dict(f="seg_reels_capa.jpg", st=1, c="Capa do Reels"), dict(f="seg_reels.mp4", st=1, c="Reels"), dict(f="seg_story2.jpg", st=1, c="Story logo depois")],
  cap=CAP_SEG_R, nocr=True,
  notes="<b>Origem das imagens:</b> capa, cena 1 e story: " + px("5938368") + "; cena 2: " + px("7282818") + "; cena 3: " + EU("linhas fluidas em movimento com o texto") + "; cena final: " + KN("recepção") + " com cartão " + EU("convite e pedido de envio") + "."),
 dict(chip="Terça 8/12 · 12h30", h="Carrossel: 5 perguntas para fazer à sua agenda de dezembro",
  kind="Carrossel com 7 cartões, prático, para salvar e encaminhar · automático",
  items=[dict(f="ter_c01.jpg", c="1 · foto de banco"), dict(f="ter_c02.jpg", c="2"), dict(f="ter_c03.jpg", c="3"), dict(f="ter_c04.jpg", c="4 · foto de banco"),
         dict(f="ter_c05.jpg", c="5"), dict(f="ter_c06.mp4", c="6 · animação"), dict(f="ter_c07.jpg", c="7 · recepção da KN")],
  cap=CAP_TER, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1: " + px("5717411") + "; cartão 4: " + px("3394310") + "; cartões 2, 3 e 5: " + EU("cartões de texto numerados") + "; cartão 6: " + EU("linhas fluidas em movimento") + "; cartão 7: " + KN("recepção") + "."),
 dict(chip="Quarta 9/12 · 19h30", h="Reels: eu disse sim para todos os convites e não aproveitei nenhum",
  kind="Reels de 16 segundos + story logo depois · automático. A reflexão da semana entra no site às 19h29, e “Fechar o ano sem se fechar” e “O que fica do ano” passam para “Reflexões anteriores”.",
  items=[dict(f="qua_reels_capa.jpg", st=1, c="Capa do Reels"), dict(f="qua_reels.mp4", st=1, c="Reels"), dict(f="qua_story.jpg", st=1, c="Story logo depois")],
  cap=CAP_QUA, nocr=True,
  notes="<b>Gancho humano:</b> abre com uma situação em primeira pessoa. <b>Origem das imagens:</b> capa, cena 1 e story: " + px("3184183") + "; cena 2: " + px("3807730") + "; cena 3: " + EU("linhas fluidas em movimento") + "; cena final: " + KN("sala de atendimento") + "."),
 dict(chip="Quinta 10/12 · 12h30", h="Carrossel: quando o cansaço de fim de ano pede cuidado",
  kind="Carrossel com 7 cartões, com sinais de alerta e quando procurar ajuda · automático",
  items=[dict(f="qui_c01.jpg", c="1 · foto de banco"), dict(f="qui_c02.jpg", c="2"), dict(f="qui_c03.jpg", c="3"), dict(f="qui_c04.jpg", c="4 · foto de banco"),
         dict(f="qui_c05.mp4", c="5 · animação"), dict(f="qui_c06.jpg", c="6"), dict(f="qui_c07.jpg", c="7 · sala da KN")],
  cap=CAP_QUI, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1: " + px("3755755") + "; cartão 4: " + px("1303081") + "; cartões 2, 3 e 6: " + EU("cartões de texto") + "; cartão 5: " + EU("linhas fluidas em movimento") + "; cartão 7: " + KN("sala de atendimento") + "."),
 dict(chip="Quinta 10/12 · 19h30", h="Carrossel de aprofundamento: como dizer não a um convite sem culpa",
  kind="Carrossel com 7 cartões, frases prontas para salvar e encaminhar, com convite para a psicoterapia na KN + story logo depois · automático",
  items=[dict(f="inv_c01.jpg", c="1 · foto de banco"), dict(f="inv_c02.jpg", c="2"), dict(f="inv_c03.jpg", c="3"), dict(f="inv_c04.mp4", c="4 · animação"),
         dict(f="inv_c05.jpg", c="5"), dict(f="inv_c06.jpg", c="6"), dict(f="inv_c07.jpg", c="7 · recepção da KN"), dict(f="inv_story.jpg", st=1, c="Story logo depois")],
  cap=CAP_INV, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("4050291") + "; cartões 2, 3, 5 e 6: " + EU("cartões de texto com as frases") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 7: " + KN("recepção") + "."),
 dict(chip="Sexta 11/12 · 12h30", h="Carrossel: descansos que cabem em dezembro",
  kind="Carrossel com 6 cartões + story logo depois · automático. O texto “O cansaço de quem pode tudo” entra no site às 12h29.",
  items=[dict(f="sex_c01.jpg", c="1 · foto de banco"), dict(f="sex_c02.jpg", c="2"), dict(f="sex_c03.jpg", c="3"), dict(f="sex_c04.mp4", c="4 · animação"),
         dict(f="sex_c05.jpg", c="5"), dict(f="sex_c06.jpg", c="6 · recepção da KN"), dict(f="sex_story.jpg", st=1, c="Story logo depois")],
  cap=CAP_SEX, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("7034418") + "; cartões 2, 3 e 5: " + EU("cartões de texto numerados") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 6: " + KN("recepção") + "."),
 dict(chip="Sábado 12/12", h="Dois stories, publicados pelo robô",
  kind="10h30, pergunta da semana em arte; 17h00, lembrete para agendar · automático. Sem caixinha e sem enquete: a pessoa responde por mensagem.",
  items=[dict(f="sab_story1.jpg", st=1, c="10h30 · pergunta da semana"), dict(f="sab_story2.jpg", st=1, c="17h00 · lembrete")],
  notes="<b>Origem das imagens:</b> 10h30: " + px("1708601") + " (desfocada); 17h00: " + KN("recepção") + "."),
 dict(chip="Domingo 13/12 · 19h30", h="Carrossel: para guardar desta semana",
  kind="Carrossel com 5 cartões, com as frases centrais do tema, + story logo depois · automático",
  items=[dict(f="dom_c01.jpg", c="1 · foto de banco"), dict(f="dom_c02.jpg", c="2"), dict(f="dom_c03.jpg", c="3"), dict(f="dom_c04.mp4", c="4 · animação"),
         dict(f="dom_c05.jpg", c="5 · sala da KN"), dict(f="dom_story.jpg", st=1, c="Story logo depois")],
  cap=CAP_DOM, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("5938368") + "; cartões 2 e 3: " + EU("cartões com as frases") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 5: " + KN("sala de atendimento") + "."),
]
for d in days:
    assert len(d.get("cap", "")) <= 2200, (d["chip"], len(d["cap"]))

if __name__ == "__main__":
    A = lambda dt, dd: f"<dt>{dt}</dt><dd>{dd}</dd>"
    REL = os.environ.get("REL_URL", "")
    HEADER = """<div class="eyebrow">KN Casa de Integração® · Programação para aprovação</div>
    <h1>Dezembro cansado</h1>
    <p>Semana de segunda, 7, a domingo, 13 de dezembro de 2026: excesso de compromissos, confraternizações e esgotamento. Tudo sai automaticamente pelo robô depois do seu “pode publicar”, e nenhuma peça depende de vídeo seu. Os vídeos tocam aqui na página; arraste cada carrossel para ver os cartões.</p>
    <dl class="agenda">""" + "".join([
      A("Seg 7/12 · 12h30", "Carrossel de abertura: dezembro cansado · automático"),
      A("Seg 7/12 · 12h30", "Story do carrossel, logo depois dele · automático"),
      A("Seg 7/12 · 19h30", "Reels de abertura: dezembro mal começou e eu já estou contando os dias · automático"),
      A("Seg 7/12 · 19h30", "Story do Reels, logo depois dele · automático"),
      A("Ter 8/12 · 12h30", "Carrossel: 5 perguntas para fazer à sua agenda de dezembro · automático"),
      A("Qua 9/12 · 19h29", "Reflexão da semana no site: “Dezembro cansado” · automático"),
      A("Qua 9/12 · 19h30", "Reels: eu disse sim para todos os convites e não aproveitei nenhum · automático"),
      A("Qua 9/12 · 19h30", "Story do Reels, logo depois dele · automático"),
      A("Qui 10/12 · 12h30", "Carrossel: quando o cansaço de fim de ano pede cuidado · automático"),
      A("Qui 10/12 · 19h30", "Carrossel de aprofundamento: como dizer não a um convite sem culpa, com convite para a KN · automático"),
      A("Qui 10/12 · 19h30", "Story do carrossel, logo depois dele · automático"),
      A("Sex 11/12 · 12h29", "Texto autoral no site: “O cansaço de quem pode tudo” · automático"),
      A("Sex 11/12 · 12h30", "Carrossel: descansos que cabem em dezembro · automático"),
      A("Sex 11/12 · 12h30", "Story do carrossel, logo depois dele · automático"),
      A("Sáb 12/12 · 10h30", "Story: pergunta da semana · automático"),
      A("Sáb 12/12 · 17h00", "Story: lembrete para agendar · automático"),
      A("Dom 13/12 · 19h30", "Carrossel: para guardar desta semana · automático"),
      A("Dom 13/12 · 19h30", "Story do carrossel, logo depois dele · automático"),
    ]) + """</dl>
  </header>

  <div class="rule-box"><b>Pendência sua, rápida:</b> o relatório ainda mostra 0 toques em contato. Em Editar perfil → Opções de contato, ative o botão de WhatsApp e ponha “Agende sua avaliação ↓” na primeira linha da bio.</div>
  <div class="rule-box"><b>O que apliquei do relatório semanal:</b> (1) os dois Reels sem você ficaram mais curtos, com 16 segundos, gancho em primeira pessoa no primeiro quadro e, no fim, o pedido na tela “Mande para alguém que está com a agenda assim”; (2) todas as legendas pedem uma resposta de uma palavra ou um número, porque na semana passada só os seus vídeos tiveram comentários; (3) o conteúdo mais prático e encaminhável da semana (frases para dizer não sem culpa) foi para quinta às 19h30, o horário em que o carrossel teve o dobro de alcance. Continuam valendo: nenhuma imagem solta, toda legenda com “Para agendar, fale com a KN pelo link da bio.” e o último cartão de cada carrossel convidando a mandar para alguém.</div>
  <div class="rule-box"><b>Autores da semana:</b> na reflexão, Herbert Freudenberger (psicanalista, criador do termo burnout) e Mario Quintana, com a referência da OMS para a CID-11; no texto de sexta, o filósofo Byung-Chul Han. Conferi todas as reflexões anteriores do site: nenhum desses autores nem dessas obras foi usado antes. “Pausa para a esperança” continua em destaque, com o cartão na página inicial.</div>"""

    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "page_src.html")).read()
    src = src.replace("<title>Semana Fechar o Ano</title>", "<title>Semana Dezembro Cansado</title>")
    i = src.index('<div class="eyebrow">KN Casa de Integração® · Programação para aprovação</div>')
    j = src.index('<div id="days" class="wrap"></div>')
    src = src[:i] + HEADER + "\n\n  " + src[j:]
    src = src.replace("A reflexão entra hoje, ligada ao post de abertura. O segundo texto entra na quarta, ligado ao Reels. Cada um aparece no site só depois que o post correspondente for ao ar.",
                      "A reflexão entra na quarta, às 19h29, ligada ao Reels, e “Fechar o ano sem se fechar” e “O que fica do ano” passam para “Reflexões anteriores”. O texto autoral entra na sexta, às 12h29, ligado ao carrossel das pausas. Cada um aparece no site só quando o post correspondente vai ao ar.")
    old_cred = src[src.index('<p class="credits">'):src.index('</p>', src.index('<p class="credits">')) + 4]
    src = src.replace(old_cred, '<p class="credits">Fotos de banco: Pexels (licença gratuita), sem marcas nem personagens; autor e link em cada dia. Fotos da própria KN só nos cartões finais. Cartões, telas animadas e linhas fluidas criados pelo Claude. Todos os arquivos finais saem sem metadados. Estas anotações de origem aparecem só neste quadro, nunca nas publicações.</p>')
    md = SITE + "/midia"; os.makedirs(md, exist_ok=True)
    from PIL import Image
    media = {}
    for d in days:
        for it in d["items"]:
            f = it["f"]; media[f] = "midia/" + f
            if f.endswith(".jpg"):
                im = Image.open(f"{OUT}/{f}").convert("RGB")
                clean = Image.frombytes("RGB", im.size, im.tobytes()); clean.save(f"{md}/{f}", "JPEG", quality=92, optimize=True)
            else:
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{OUT}/{f}", "-map_metadata", "-1", "-map_chapters", "-1",
                                "-c", "copy", "-bsf:v", "filter_units=remove_types=6", "-fflags", "+bitexact", "-flags:v", "+bitexact", "-movflags", "+faststart", f"{md}/{f}"], check=True)
    src = src.replace("__ARTICLES__", ARTS).replace("__MEDIA__", json.dumps(media)).replace("__DAYS__", json.dumps(days, ensure_ascii=False))
    open(SITE + "/index.html", "w").write(src)
    print("ok", len(src), {d["chip"]: len(d.get("cap", "")) for d in days})
