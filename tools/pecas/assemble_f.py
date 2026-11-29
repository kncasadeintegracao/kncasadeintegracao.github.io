# Quadro de aprovação — semana 30/11 a 6/12/2026 (fechar o ano sem se fechar), grade de 23/11/2026
import os, json, re, shutil, subprocess, html as H
S = os.environ.get("KN_WORK", "/tmp/kn_work")
OUT = S + "/out_f"
SITE = S + "/site_f"

FOOT = ("Katheryne Solange Muniz Nazer – RT · Psicóloga · CRP 06/117.713\n"
        "KN Casa de Integração® · Mooca/SP e online\n"
        "Cuidar de pessoas. Formar profissionais. Transformar realidades.\n"
        "© 2026 KN Casa de Integração®. Todos os direitos reservados.")
AG = "Para agendar, fale com a KN pelo link da bio."
def cap(body, tags): return body + "\n\n" + AG + "\n\n" + FOOT + "\n\n" + tags

PX = lambda id, autor, slug: f'Pexels, foto de {autor}, <a href="https://www.pexels.com/photo/{slug}-{id}/" target="_blank" rel="noopener">pexels.com/photo/{id}</a>'
EU = lambda o_que: f"criada pelo Claude ({o_que})"
KN = lambda o_que: f"foto da própria KN ({o_que})"
F = {  # fotos de banco usadas na semana
 "4383361": ("Jin H", "woman-looking-out-of-window"),
 "7319189": ("Angela Roma", "stationery-near-mug-and-plant"),
 "10069250": ("cottonbro studio", "woman-holding-a-cup-while-standing-beside-window-shutters"),
 "8534054": ("Kaboompics", "tired-woman-sleeping-on-a-sofa"),
 "373970": ("Burst", "man-and-woman-having-a-tea-conversation"),
 "8353689": ("Dmax Tran", "sunlight-shining-through-the-window-curtains"),
 "6263016": ("cottonbro studio", "man-standing-by-the-window-holding-a-cup-of-tea"),
 "796602": ("Ylanite Koppens", "three-white-ceramic-pots-with-green-leaf-plants-near-open-notebook-with-click-pen-on-top"),
 "19697889": ("Esra Nur Kalay", "hand-holding-tea-cup"),
 "5778898": ("Nicole Michalou", "family-having-a-christmas-dinner-together"),
 "19421460": ("Nuray", "candles-on-a-banquet-table"),
 "16648202": ("İrem Keloğlu", "tea-cup-in-woman-hand"),
}
px = lambda id: PX(id, F[id][0], F[id][1])

TAGS = "#fimdeano #saudemental #psicologia #autocuidado #psicoterapia #kncasadeintegracao"

CAP_SEG = cap("Fechar o ano sem se fechar. Arraste para ver.\n\nDezembro chegou, e com ele aquela vontade de fazer as contas do ano. Muita gente faz essas contas sozinha, num tom de tribunal, e chega sempre ao mesmo resultado: a lista do que faltou parece maior do que a do que foi possível. Depois, se recolhe. Recusa convites, deixa as mensagens para depois e decide que só vai pensar na vida em janeiro.\n\nFechar um ciclo é necessário: dar um lugar ao que aconteceu, reconhecer o que doeu, perceber o que mudou em nós. O cuidado é para que esse fechamento não vire clausura.\n\nNesta semana, vamos conversar sobre os sinais de que alguém está se fechando, sobre o que dizer a quem a gente ama e sobre perguntas mais gentis para o balanço do ano.\n\nE você: como está chegando a dezembro? Conte nos comentários, nem que seja com uma palavra só.", TAGS)
CAP_SEG_R = cap("Eu prometi que este ano ia ser diferente. E chegou dezembro.\n\nSe essa frase passou pela sua cabeça nos últimos dias, você não está sozinho. No fim do ano, é comum a gente se recolher: recusar convites, deixar as mensagens sem resposta, fazer o balanço só das falhas. O recolhimento parece descanso, mas muitas vezes é um jeito de não sentir o tamanho do ano.\n\nFechar o ano também pode ser contar o que você atravessou, agradecer a quem esteve perto e dividir o peso com alguém.\n\nMande este vídeo para alguém que anda sumido e de quem você sente falta.", "#fimdeano #dezembro #saudemental #psicologia #kncasadeintegracao")
CAP_TER = cap("5 sinais de que você está se fechando neste fim de ano. Arraste e veja.\n\n1. Todo convite parece um peso.\n2. As mensagens ficam sem resposta.\n3. O balanço do ano só tem falhas.\n4. O sono não descansa e a irritação aparece por pouco.\n5. Você pensa: \"em janeiro eu vejo isso\".\n\nRecolher-se um pouco faz parte do fim de um ciclo, e às vezes é exatamente o que o corpo pede. O sinal de alerta aparece quando o recolhimento vira isolamento e dura semanas, ou quando vem junto com uma tristeza que não passa.\n\nQual desses sinais você tem percebido em você ou em alguém perto? Salve este post e mande para quem precisa ler isso hoje.", TAGS)
CAP_QUA = cap("Fui fazer o balanço do ano e só listei o que deu errado.\n\nA gente costuma pesar muito mais o que faltou do que aquilo que foi possível. Por isso, nesta semana, proponho trocar as perguntas: o que eu sustentei? O que eu atravessei? O que eu aprendi sobre mim? Quem esteve comigo? O que eu quero levar, e o que posso deixar aqui?\n\nA reflexão da semana, \"Fechar o ano sem se fechar\", com Wilfred Bion e Guimarães Rosa, está no site (link na bio).\n\nQual dessas perguntas você vai responder primeiro? Conte aqui embaixo.", "#balancodoano #fimdeano #psicanalise #saudemental #kncasadeintegracao")
CAP_QUI = cap("Quando alguém que você ama se fecha no fim do ano, a primeira vontade é chamar para a festa e pedir que se anime. Quase sempre, isso afasta.\n\nO que costuma ajudar:\n1. Não cobrar alegria (\"anima, é fim de ano!\").\n2. Começar pela pessoa: \"Tenho sentido sua falta. Como você está?\"\n3. Fazer convites pequenos: um café, uma caminhada, meia hora.\n4. Respeitar o ritmo: chegar mais tarde, sair mais cedo, ligar no dia.\n5. Quando há tristeza que não passa e isolamento, procurar ajuda profissional.\n\nNa KN, além da psicoterapia para crianças, adolescentes e adultos, atendemos famílias e fazemos orientação a pais.\n\nMande este post para quem convive com alguém assim. E conte: qual dessas atitudes é a mais difícil para você?", "#fimdeano #familia #saudemental #psicologia #kncasadeintegracao")
CAP_INV = cap("Se este ano pesou, você não precisa esperar janeiro para conversar sobre ele. Arraste e veja como é dar o primeiro passo na KN Casa de Integração®.\n\n1. O primeiro contato é pelo link da bio. Escolhemos juntos o melhor horário, presencial na Mooca/SP ou online.\n2. A primeira conversa é um espaço para contar o que trouxe você até aqui, sem pressa e sem julgamento.\n3. A partir dela, pensamos juntos no caminho: psicoterapia para crianças, adolescentes e adultos, avaliação psicológica e neuropsicológica ou grupo, com a equipe multiprofissional da casa quando for indicado.\n4. Neste fim de ano, o grupo \"Final de ano: o que fizemos e o que faremos\" acontece às segundas e quartas, às 19h, na Mooca/SP. Venha em dupla.\n\nCom quem você viria em dupla? Marque essa pessoa aqui nos comentários.", "#psicoterapia #fimdeano #grupoterapeutico #mooca #saudemental #kncasadeintegracao")
CAP_SEX = cap("O que fica deste ano? Arraste e veja quatro perguntas para um balanço afetivo.\n\n1. Quem esteve perto de mim?\n2. O que eu atravessei e ninguém viu?\n3. O que eu quero levar comigo?\n4. O que eu posso deixar aqui?\n\nResponda com calma, no papel ou em voz alta, sozinho ou com alguém de confiança. Muitas vezes, o que mais marca o ano não cabe em nenhuma lista de metas. No site, o texto da semana, \"O que fica do ano\", com um poema da Adélia Prado (link na bio).\n\nQual dessas perguntas mexeu mais com você? Salve e mande para alguém que fez parte do seu ano.", "#balancodoano #fimdeano #adeliaprado #saudemental #kncasadeintegracao")
CAP_DOM = cap("Para guardar desta semana:\n\n\"Fechar o ano é dar um lugar ao que foi vivido, com o que deu e com o que não deu.\"\n\n\"Pergunte o que você sustentou antes de perguntar o que faltou.\"\n\n\"Ninguém precisa atravessar dezembro sozinho.\"\n\nA reflexão \"Fechar o ano sem se fechar\" e o texto \"O que fica do ano\" estão completos no site.\n\nQual dessas frases você precisava ler hoje? Mande para alguém que também precisa.", "#fimdeano #reflexao #saudemental #psicologia #kncasadeintegracao")

SIGN = lambda dia: f"""<div class="sign">
        <div><b>Katheryne Solange Muniz Nazer (KN)</b> · Psicóloga · CRP 06/117.713 · Responsável Técnica · KN Casa de Integração®</div>
        <div>Mooca/SP, {dia} de dezembro de 2026</div>
        <div class="slogan">Cuidar de pessoas. Formar profissionais. Transformar realidades.</div>
        <div class="copyr">© 2026 KN Casa de Integração®. Todos os direitos reservados.</div>
      </div>"""

ARTS = f"""
    <article>
      <div class="eyebrow">Reflexão da semana · entra na quarta, 2/12, às 19h29, ligada ao Reels</div>
      <h2>Fechar o ano sem se fechar</h2>
      <div class="by">(Katheryne Nazer – dez/26)</div>
      <p>Dezembro chegou, e com ele uma espécie de contabilidade que ninguém pediu para fazer. No consultório, escuto muito isso nestas semanas: pessoas que fazem as contas do ano e chegam sempre ao mesmo resultado, com a lista do que faltou maior do que a do que foi possível. Algumas, depois dessa conta, se recolhem. Recusam convites, deixam as mensagens para depois e decidem que só vão voltar a pensar na vida em janeiro.</p>
      <p>Fechar um ciclo é necessário. Precisamos dar um lugar ao que aconteceu, reconhecer as perdas e perceber o que mudou em nós. O risco aparece quando o fechamento vira clausura: a pessoa encerra o ano e, junto com ele, fecha-se para os outros e para a própria experiência.</p>
      <p>O psicanalista inglês Wilfred Bion escreveu, em <em>O aprender com a experiência</em>, de 1962, sobre a diferença entre aprender com aquilo que vivemos e fugir daquilo que vivemos. Para ele, o pensar nasce de um trabalho com a frustração. Quando conseguimos tolerar um pouco o que não saiu como esperávamos, a experiência pode virar pensamento, e o pensamento pode virar aprendizado. Quando a frustração parece insuportável, a tendência é livrar-se dela de qualquer jeito, e a experiência passa por nós sem deixar nada. Bion mostrou também que essa capacidade não se constrói sozinha: desde o começo da vida, precisamos de alguém que receba o que sentimos e nos ajude a dar forma a isso.</p>
      <p>Penso nele quando vejo alguém se trancar em dezembro. O recolhimento, às vezes, é uma forma de não sentir o tamanho do ano. Mas aquilo que não é pensado com alguém costuma voltar, em janeiro ou depois, como cansaço, irritação ou tristeza.</p>
      <p>Guimarães Rosa, em <em>Grande sertão: veredas</em>, de 1956, deu a Riobaldo uma frase que eu gosto de levar para o fim do ano: "O correr da vida embrulha tudo, a vida é assim: esquenta e esfria, aperta e daí afrouxa, sossega e depois desinquieta. O que ela quer da gente é coragem." A coragem de que ele fala tem pouco de heroica. Às vezes, é aceitar o convite para o café, responder à mensagem de quem perguntou por você ou contar a alguém que o ano foi difícil.</p>
      <p>Por isso, a proposta desta semana é fazer o balanço com companhia e com perguntas mais gentis. O que eu sustentei? O que eu atravessei? Quem esteve perto de mim? O que eu quero levar, e o que posso deixar aqui?</p>
      <p>Se você sentir que essa conversa pede um espaço só seu, a KN Casa de Integração® está de portas abertas, presencialmente na Mooca/SP e online. E, se preferir conversar em grupo, o "Final de ano: o que fizemos e o que faremos" acontece às segundas e quartas, às 19h, para vir em dupla.</p>
      <div class="refs">
        <div class="eyebrow" style="margin-bottom:6px">Referências</div>
        <p>Bion, W. R. (1991). <em>O aprender com a experiência</em>. Rio de Janeiro: Imago. (Obra original de 1962)</p>
        <p>Rosa, J. G. (2019). <em>Grande sertão: veredas</em>. São Paulo: Companhia das Letras. (Obra original de 1956)</p>
      </div>
      {SIGN(2)}
    </article>

    <article>
      <div class="eyebrow">Texto autoral · entra na sexta, 4/12, às 12h29, ligado ao carrossel do balanço afetivo</div>
      <h2>O que fica do ano</h2>
      <div class="by">(Katheryne Nazer – dez/26)</div>
      <p>Nesta época, quase todo mundo faz algum tipo de balanço: metas, números, viagens, cursos concluídos ou abandonados. É natural. Mas, quando escuto as pessoas falarem do ano que passou, percebo que aquilo que mais marca raramente está nessas listas. O que fica é uma conversa difícil que enfim aconteceu, o abraço de alguém num dia ruim, um medo que foi atravessado, uma pessoa que partiu e deixou saudade.</p>
      <p>Adélia Prado tem um poema curto, "Ensinamento", do livro <em>Bagagem</em>, de 1976, que eu acho perfeito para dezembro. Ela conta que a mãe achava estudo a coisa mais fina do mundo, e responde: "Não é. / A coisa mais fina do mundo é o sentimento." Em seguida, lembra uma noite comum em que a mãe, vendo o pai trabalhar até tarde, deixou pão e café prontos para ele. É nesse gesto miúdo, quase invisível, que o sentimento aparece.</p>
      <p>Proponho, então, um balanço afetivo, com quatro perguntas. Quem esteve perto de mim? O que eu atravessei e ninguém viu? O que eu quero levar comigo? O que eu posso deixar aqui? Responda no papel ou em voz alta, sozinho ou com alguém de confiança, e repare se aparece alguma coisa que você não estava contando.</p>
      <p>Se as respostas trouxerem mais peso do que alívio, isso também é uma informação importante, e você não precisa esperar janeiro para cuidar dela. A KN Casa de Integração® atende presencialmente na Mooca/SP e online.</p>
      <div class="refs">
        <div class="eyebrow" style="margin-bottom:6px">Referências</div>
        <p>Prado, A. (1976). <em>Bagagem</em>. Rio de Janeiro: Imago.</p>
      </div>
      {SIGN(4)}
    </article>"""

N = lambda d: d  # notas
days = [
 dict(chip="Segunda 30/11 · 12h30", h="Carrossel de abertura: fechar o ano sem se fechar",
  kind="Carrossel com 6 cartões + story às 12h35 · automático",
  items=[dict(f="seg_c01.jpg", c="1 · foto de banco"), dict(f="seg_c02.mp4", c="2 · animação"), dict(f="seg_c03.jpg", c="3"),
         dict(f="seg_c04.jpg", c="4 · foto de banco"), dict(f="seg_c05.jpg", c="5"), dict(f="seg_c06.jpg", c="6 · sala da KN"), dict(f="seg_story.jpg", st=1, c="Story 12h35")],
  cap=CAP_SEG, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("4383361") + "; cartão 4: " + px("7319189") + "; cartão 2: " + EU("linhas fluidas em movimento com o texto") + "; cartões 3 e 5: " + EU("cartões de texto nas cores da KN") + "; cartão 6: " + KN("sala de atendimento") + "."),
 dict(chip="Segunda 30/11 · 19h30", h="Reels de abertura: eu prometi que este ano ia ser diferente",
  kind="Reels de 23 segundos, sem você, com gancho em primeira pessoa e legendas na tela + story às 19h35 · automático",
  items=[dict(f="seg_reels_capa.jpg", st=1, c="Capa do Reels"), dict(f="seg_reels.mp4", st=1, c="Reels"), dict(f="seg_story2.jpg", st=1, c="Story 19h35")],
  cap=CAP_SEG_R, nocr=True,
  notes="<b>Origem das imagens:</b> capa, cena 1 e story: " + px("10069250") + "; cena 3: " + px("8534054") + "; cena 4: " + px("373970") + "; cenas 2 e 5: " + EU("linhas fluidas em movimento com o texto") + "; cena final: " + KN("recepção") + "."),
 dict(chip="Terça 1/12 · 12h30", h="Carrossel: 5 sinais de que você está se fechando",
  kind="Carrossel com 7 cartões, feito para salvar e encaminhar · automático",
  items=[dict(f="ter_c01.jpg", c="1 · foto de banco"), dict(f="ter_c02.jpg", c="2"), dict(f="ter_c03.jpg", c="3"), dict(f="ter_c04.jpg", c="4 · foto de banco"),
         dict(f="ter_c05.jpg", c="5"), dict(f="ter_c06.mp4", c="6 · animação"), dict(f="ter_c07.jpg", c="7 · recepção da KN")],
  cap=CAP_TER, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1: " + px("8353689") + "; cartão 4: " + px("6263016") + "; cartões 2, 3 e 5: " + EU("cartões de texto numerados") + "; cartão 6: " + EU("linhas fluidas em movimento") + "; cartão 7: " + KN("recepção") + "."),
 dict(chip="Quarta 2/12 · 19h30", h="Reels: fui fazer o balanço do ano e só listei o que deu errado",
  kind="Reels de 23 segundos + story às 19h35 · automático. A reflexão da semana entra no site às 19h29, e a da semana anterior passa para “Reflexões anteriores”.",
  items=[dict(f="qua_reels_capa.jpg", st=1, c="Capa do Reels"), dict(f="qua_reels.mp4", st=1, c="Reels"), dict(f="qua_story.jpg", st=1, c="Story 19h35")],
  cap=CAP_QUA, nocr=True,
  notes="<b>Gancho humano:</b> abre com uma situação em primeira pessoa. <b>Origem das imagens:</b> capa, cena 1 e story: " + px("796602") + "; cena 3: " + px("19697889") + "; cena 4: " + px("5778898") + "; cenas 2 e 5: " + EU("linhas fluidas em movimento com o texto") + "; cena final: " + KN("fachada") + "."),
 dict(chip="Quinta 3/12 · 12h30", h="Carrossel: quando alguém que você ama se fecha no fim do ano",
  kind="Carrossel com 7 cartões, prático, para salvar e encaminhar · automático",
  items=[dict(f="qui_c01.jpg", c="1 · foto de banco"), dict(f="qui_c02.jpg", c="2"), dict(f="qui_c03.jpg", c="3"), dict(f="qui_c04.mp4", c="4 · animação"),
         dict(f="qui_c05.jpg", c="5 · foto de banco"), dict(f="qui_c06.jpg", c="6"), dict(f="qui_c07.jpg", c="7 · fachada da KN")],
  cap=CAP_QUI, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1: " + px("373970") + "; cartão 5: " + px("19421460") + "; cartões 2, 3 e 6: " + EU("cartões de texto numerados") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 7: " + KN("fachada") + "."),
 dict(chip="Quinta 3/12 · 19h30", h="Carrossel de aprofundamento: como é dar o primeiro passo na KN",
  kind="Carrossel com 6 cartões, com convite para a KN e para o grupo de fim de ano + story às 19h35 · automático",
  items=[dict(f="inv_c01.jpg", c="1 · foto de banco"), dict(f="inv_c02.jpg", c="2"), dict(f="inv_c03.jpg", c="3"), dict(f="inv_c04.mp4", c="4 · animação"),
         dict(f="inv_c05.jpg", c="5"), dict(f="inv_c06.jpg", c="6 · recepção da KN"), dict(f="inv_story.jpg", st=1, c="Story 19h35")],
  cap=CAP_INV, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("19697889") + "; cartões 2, 3 e 5: " + EU("cartões de texto numerados") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 6: " + KN("recepção") + "."),
 dict(chip="Sexta 4/12 · 12h30", h="Carrossel: o que fica deste ano? (balanço afetivo)",
  kind="Carrossel com 6 cartões + story às 12h35 · automático. O texto “O que fica do ano” entra no site às 12h29.",
  items=[dict(f="sex_c01.jpg", c="1 · foto de banco"), dict(f="sex_c02.jpg", c="2"), dict(f="sex_c03.jpg", c="3"), dict(f="sex_c04.mp4", c="4 · animação"),
         dict(f="sex_c05.jpg", c="5"), dict(f="sex_c06.jpg", c="6 · recepção da KN"), dict(f="sex_story.jpg", st=1, c="Story 12h35")],
  cap=CAP_SEX, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("16648202") + "; cartões 2, 3 e 5: " + EU("cartões de texto numerados") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 6: " + KN("recepção") + "."),
 dict(chip="Sábado 5/12", h="Dois stories, publicados pelo robô",
  kind="10h30, pergunta da semana em arte; 17h00, lembrete para agendar · automático. Sem caixinha e sem enquete: a pessoa responde por mensagem.",
  items=[dict(f="sab_story1.jpg", st=1, c="10h30 · pergunta da semana"), dict(f="sab_story2.jpg", st=1, c="17h00 · lembrete")],
  notes="<b>Origem das imagens:</b> 10h30: " + px("4383361") + " (desfocada); 17h00: " + KN("recepção") + "."),
 dict(chip="Domingo 6/12 · 19h30", h="Carrossel: para guardar desta semana",
  kind="Carrossel com 5 cartões, com as frases centrais do tema, + story às 19h35 · automático",
  items=[dict(f="dom_c01.jpg", c="1 · foto de banco"), dict(f="dom_c02.jpg", c="2"), dict(f="dom_c03.jpg", c="3"), dict(f="dom_c04.mp4", c="4 · animação"),
         dict(f="dom_c05.jpg", c="5 · sala da KN"), dict(f="dom_story.jpg", st=1, c="Story 19h35")],
  cap=CAP_DOM, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("6263016") + "; cartões 2 e 3: " + EU("cartões com as frases") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 5: " + KN("sala de atendimento") + "."),
]
for d in days:
    assert len(d.get("cap", "")) <= 2200, (d["chip"], len(d["cap"]))

if __name__ == "__main__":
    A = lambda dt, dd: f"<dt>{dt}</dt><dd>{dd}</dd>"
    HEADER = """<div class="eyebrow">KN Casa de Integração® · Programação para aprovação</div>
    <h1>Fechar o ano sem se fechar</h1>
    <p>Semana de segunda, 30 de novembro, a domingo, 6 de dezembro de 2026. Tudo sai automaticamente pelo robô depois do seu “pode publicar”: nenhuma peça depende de vídeo seu. Os vídeos tocam aqui na página; arraste cada faixa para o lado para ver o carrossel inteiro.</p>
    <dl class="agenda">""" + "".join([
      A("Seg 30/11 · 12h30", "Carrossel de abertura: fechar o ano sem se fechar · automático"),
      A("Seg 30/11 · 12h35", "Story do carrossel · automático"),
      A("Seg 30/11 · 19h30", "Reels de abertura: eu prometi que este ano ia ser diferente · automático"),
      A("Seg 30/11 · 19h35", "Story do Reels · automático"),
      A("Ter 1/12 · 12h30", "Carrossel: 5 sinais de que você está se fechando · automático"),
      A("Qua 2/12 · 19h29", "Reflexão da semana no site: “Fechar o ano sem se fechar” · automático"),
      A("Qua 2/12 · 19h30", "Reels: fui fazer o balanço do ano e só listei o que deu errado · automático"),
      A("Qua 2/12 · 19h35", "Story do Reels · automático"),
      A("Qui 3/12 · 12h30", "Carrossel: quando alguém que você ama se fecha no fim do ano · automático"),
      A("Qui 3/12 · 19h30", "Carrossel de aprofundamento: como é dar o primeiro passo na KN · automático"),
      A("Qui 3/12 · 19h35", "Story do carrossel · automático"),
      A("Sex 4/12 · 12h29", "Texto autoral no site: “O que fica do ano” · automático"),
      A("Sex 4/12 · 12h30", "Carrossel: o que fica deste ano? · automático"),
      A("Sex 4/12 · 12h35", "Story do carrossel · automático"),
      A("Sáb 5/12 · 10h30", "Story: pergunta da semana · automático"),
      A("Sáb 5/12 · 17h00", "Story: lembrete para agendar · automático"),
      A("Dom 6/12 · 19h30", "Carrossel: para guardar desta semana · automático"),
      A("Dom 6/12 · 19h35", "Story do carrossel · automático"),
    ]) + """</dl>
  </header>

  <div class="rule-box"><b>Pendência sua, rápida:</b> o relatório ainda mostra 0 toques em contato. Em Editar perfil → Opções de contato, ative o botão de WhatsApp e ponha “Agende sua avaliação ↓” na primeira linha da bio.</div>
  <div class="rule-box"><b>O que apliquei do relatório semanal:</b> nenhum post sem legenda nem de madrugada; nenhuma imagem solta (só carrosséis e Reels); toda legenda termina com uma pergunta ou um convite para encaminhar e com “Para agendar, fale com a KN pelo link da bio.”; Reels com gancho em primeira pessoa e texto na tela; último cartão de cada carrossel convidando a mandar para alguém.</div>
  <div class="rule-box"><b>Autores da semana:</b> na reflexão, Wilfred Bion (psicanálise inglesa) e Guimarães Rosa; no texto de sexta, Adélia Prado. Conferi as reflexões anteriores do site: nenhum desses autores nem dessas obras foi usado antes.</div>"""

    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "page_src.html")).read()
    src = src.replace("<title>Semana Fechar o Ano</title>", "<title>Semana Fechar sem se Fechar</title>")
    i = src.index('<div class="eyebrow">KN Casa de Integração® · Programação para aprovação</div>')
    j = src.index('<div id="days" class="wrap"></div>')
    src = src[:i] + HEADER + "\n\n  " + src[j:]
    src = src.replace("A reflexão entra hoje, ligada ao post de abertura. O segundo texto entra na quarta, ligado ao Reels. Cada um aparece no site só depois que o post correspondente for ao ar.",
                      "A reflexão entra na quarta, às 19h29, ligada ao Reels, e “Ou isto ou aquilo” e “Black Friday com calma” passam para “Reflexões anteriores”. O texto autoral entra na sexta, às 12h29, ligado ao carrossel do balanço afetivo. Cada um aparece no site só quando o post correspondente vai ao ar.")
    old_cred = src[src.index('<p class="credits">'):src.index('</p>', src.index('<p class="credits">')) + 4]
    src = src.replace(old_cred, '<p class="credits">Fotos de banco: Pexels (licença gratuita), sem marcas nem personagens; autor e link em cada dia. Fotos da própria KN só nos cartões finais. Cartões, telas animadas e linhas fluidas criados pelo Claude. Todos os arquivos finais saem sem metadados. Estas anotações de origem aparecem só neste quadro, nunca nas publicações.</p>')
    # mídias limpas (sem metadados)
    md = SITE + "/midia"; os.makedirs(md, exist_ok=True)
    from PIL import Image
    media = {}
    for d in days:
        for it in d["items"]:
            f = it["f"]; media[f] = "midia/" + f
            if f.endswith(".jpg"):
                im = Image.open(f"{OUT}/{f}").convert("RGB"); Image.new("RGB", im.size).paste(im)
                clean = Image.frombytes("RGB", im.size, im.tobytes()); clean.save(f"{md}/{f}", "JPEG", quality=92, optimize=True)
            else:
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{OUT}/{f}", "-map_metadata", "-1", "-map_chapters", "-1",
                                "-c", "copy", "-bsf:v", "filter_units=remove_types=6", "-fflags", "+bitexact", "-flags:v", "+bitexact", "-movflags", "+faststart", f"{md}/{f}"], check=True)
    src = src.replace("__ARTICLES__", ARTS).replace("__MEDIA__", json.dumps(media)).replace("__DAYS__", json.dumps(days, ensure_ascii=False))
    open(SITE + "/index.html", "w").write(src)
    print("ok", len(src), {d["chip"]: len(d.get("cap", "")) for d in days})
