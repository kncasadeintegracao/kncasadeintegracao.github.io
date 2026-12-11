# Quadro de aprovação — semana 14 a 20/12/2026 (festas de fim de ano, saudade e conflitos de família)
import os, json, subprocess
S = os.environ.get("KN_WORK", "/tmp/kn_work")
OUT = S + "/out_g"
SITE = S + "/site_g"

FOOT = ("Katheryne Solange Muniz Nazer – RT · Psicóloga · CRP 06/117.713\n"
        "KN Casa de Integração® · Mooca/SP e online\n"
        "Cuidar de pessoas. Formar profissionais. Transformar realidades.\n"
        "© 2026 KN Casa de Integração®. Todos os direitos reservados.")
AG = "Para agendar, fale com a KN pelo link da bio."
def cap(body, tags): return body + "\n\n" + AG + "\n\n" + FOOT + "\n\n" + tags

PX = lambda id, slug: f'Pexels, <a href="https://www.pexels.com/photo/{slug}-{id}/" target="_blank" rel="noopener">pexels.com/photo/{id}</a>'
EU = lambda o_que: f"criada pelo Claude ({o_que})"
KN = lambda o_que: f"foto da própria KN ({o_que})"
F = {
 "6185373": "family-sitting-at-the-table-having-dinner",
 "7545422": "person-holding-old-photos",
 "5775056": "family-having-a-christmas-dinner-together",
 "5847904": "people-sitting-at-the-table-enjoying-conversation",
 "16125359": "an-elderly-and-a-mature-woman-embracing-and-smiling",
 "8560740": "couple-quarreling-in-kitchen",
 "6208120": "table-setting-for-dinner-with-candles",
 "6669807": "a-sad-woman-sitting-alone",
 "10685169": "a-person-holding-clear-glass-jar-with-lighted-string-lights",
 "5765724": "mom-and-daughter-talking-to-each-other",
 "6218758": "person-in-red-sweater-holding-a-mug",
 "5486098": "women-sitting-at-a-table-and-drinking-coffee-together",
 "5779177": "top-view-of-table-set-up-for-christmas-dinner",
 "5469774": "table-setting-at-christmas-time",
 "19746811": "food-and-candles-on-a-christmas-dinner-table",
}
px = lambda id: PX(id, F[id])

TAGS = "#festasdefimdeano #familia #saudade #saudemental #psicologia #kncasadeintegracao"

CAP_SEG = cap("Festas, saudade e família. Arraste para ver.\n\nDezembro junta à mesa quem a gente ama. E, junto, chegam as histórias que cada um carrega: a saudade de quem já não está, as perguntas que incomodam, as mágoas que pareciam guardadas até alguém tocar nelas de novo.\n\nIsso não quer dizer que a sua família vai mal. Encontros intensos mexem com o que há de mais antigo em nós, e o cansaço acumulado do ano deixa tudo mais à flor da pele.\n\nNesta semana, vamos conversar sobre as situações que esquentam a mesa, sobre respostas possíveis para as perguntas difíceis e sobre como dar lugar à saudade nas festas. No site, o texto \"A saudade do que foi bom\" já está no ar (link na bio).\n\nE você: o que mais pesa nas festas da sua família? Conte nos comentários, nem que seja com uma palavra.", TAGS)
CAP_SEG_R = cap("Todo ano eu prometo que não vou discutir na ceia.\n\nE todo ano alguém pergunta \"e o namorado?\", \"e o emprego?\" ou \"você engordou?\". A mesa esquenta porque cada um chega com o cansaço do ano, os papéis antigos voltam rápido e a saudade de quem falta pesa mais nesta época.\n\nAlgumas escolhas ajudam: decidir antes o que você não vai discutir, sair para tomar um ar quando apertar e ficar perto de quem te faz bem. Dá para estar com a família sem se perder de si.\n\nMande este vídeo para a pessoa que vai sentar ao seu lado na ceia.", "#ceiadenatal #familia #festasdefimdeano #saudemental #kncasadeintegracao")
CAP_TER = cap("5 situações que esquentam a mesa de fim de ano. Arraste e veja.\n\n1. Perguntas sobre a vida dos outros: namoro, filhos, emprego, salário.\n2. Comentários sobre o corpo.\n3. Política e futebol.\n4. Comparações entre irmãos e primos.\n5. Mágoas antigas que voltam à mesa.\n\nVale responder pouco, mudar de assunto e escolher em que conversa entrar. As comparações merecem um cuidado especial quando envolvem crianças e adolescentes, porque costumam ferir mais do que parecem. E as mágoas antigas pedem outro momento, com tempo e sem plateia.\n\nQual dessas situações é a mais comum na sua família? Salve este post e mande para quem vai à mesma ceia que você.", TAGS)
CAP_QUA = cap("Na casa dos meus pais, eu volto a ter 15 anos.\n\nSe você já sentiu isso, sabe do que estou falando: basta entrar na casa da família para o apelido antigo incomodar de novo, a briga de sempre voltar igual e a gente reagir como reagia na adolescência. A família lembra quem a gente foi, e nem sempre enxerga quem a gente é hoje.\n\nAjuda lembrar que você pode ser outra pessoa ali, que nem toda provocação pede resposta e que uma pausa vale mais do que a última palavra.\n\nA reflexão da semana, \"Voltar para casa no fim do ano\", com Donald Winnicott e Cecília Meireles, está no site (link na bio).\n\nCom que idade você se sente quando volta para a casa da família? Conte aqui embaixo.", "#familia #festasdefimdeano #psicanalise #saudemental #kncasadeintegracao")
CAP_QUI = cap("O que responder quando a pergunta incomoda. Arraste e salve para a ceia.\n\n1. \"E o namorado?\" → \"Quando tiver novidade, você vai ser o primeiro a saber.\"\n2. \"Você engordou, hein?\" → \"Prefiro não falar do meu corpo hoje.\"\n3. Na discussão política → \"Hoje eu quero só estar com vocês.\"\n4. Quando apertar → \"Vou pegar um ar e já volto.\"\n5. Quando a mágoa é antiga → \"Isso é importante para mim. Podemos conversar com calma depois?\"\n\nRespostas curtas protegem você sem ofender ninguém. E algumas conversas pedem outro dia e outro lugar.\n\nNa KN, além da psicoterapia para crianças, adolescentes e adultos, atendemos famílias e fazemos orientação a pais.\n\nQual dessas frases você vai usar primeiro? Mande este post para quem vai precisar dele na ceia.", "#ceiadenatal #familia #festasdefimdeano #saudemental #kncasadeintegracao")
CAP_INV = cap("A KN Casa de Integração® entra em recesso depois desta semana, e o cuidado continua. Arraste e veja como reservar o seu horário para janeiro.\n\n1. Nesta semana acontecem os últimos atendimentos de 2026. Voltamos no dia 4 de janeiro.\n2. Você já pode reservar o seu horário de janeiro pelo link da bio, presencial na Mooca/SP ou online.\n3. A primeira conversa é um espaço para contar o que trouxe você até aqui, sem pressa e sem julgamento. A partir dela, pensamos juntos o melhor caminho.\n4. Os caminhos possíveis incluem psicoterapia para crianças, adolescentes e adultos, atendimento a famílias, orientação a pais e avaliação psicológica e neuropsicológica, com a equipe multiprofissional da casa quando for indicado.\n\nO que você quer cuidar em você em 2027? Se quiser, conte aqui nos comentários.", "#psicoterapia #janeiro #mooca #saudemental #kncasadeintegracao")
CAP_SEX = cap("Quando falta alguém à mesa, as festas mudam de cor. Arraste e veja quatro gestos para dar lugar à saudade.\n\n1. Falar o nome de quem faz falta.\n2. Preparar a receita que era dela ou dele.\n3. Permitir a tristeza no meio da festa.\n4. Escolher o quanto você quer participar.\n\nSaudade e alegria podem ocupar a mesma noite. Quando a dor da perda continua muito intensa por muito tempo, ou impede a vida de seguir, vale procurar ajuda. No site, o texto \"A saudade do que foi bom\" (link na bio).\n\nDe quem você vai sentir falta nestas festas? Se quiser, escreva o nome aqui nos comentários.", "#saudade #luto #festasdefimdeano #saudemental #kncasadeintegracao")
CAP_DOM = cap("Para guardar desta semana:\n\n\"Quem falta à mesa também está presente.\"\n\n\"Nem toda provocação pede resposta.\"\n\n\"Dá para estar com a família sem se perder de si.\"\n\nA reflexão \"Voltar para casa no fim do ano\" e o texto \"A saudade do que foi bom\" estão completos no site. A KN volta do recesso no dia 4 de janeiro, e os horários já podem ser reservados.\n\nQual dessas frases você precisava ler hoje? Mande para alguém que também precisa.", "#festasdefimdeano #familia #saudade #reflexao #kncasadeintegracao")

SIGN = lambda dia: f"""<div class="sign">
        <div><b>Katheryne Solange Muniz Nazer (KN)</b> · Psicóloga · CRP 06/117.713 · Responsável Técnica · KN Casa de Integração®</div>
        <div>Mooca/SP, {dia} de dezembro de 2026</div>
        <div class="slogan">Cuidar de pessoas. Formar profissionais. Transformar realidades.</div>
        <div class="copyr">© 2026 KN Casa de Integração®. Todos os direitos reservados.</div>
      </div>"""

ARTS = f"""
    <article>
      <div class="eyebrow">Reflexão da semana · entra na quarta, 16/12, às 19h29, ligada ao Reels</div>
      <h2>Voltar para casa no fim do ano</h2>
      <div class="by">(Katheryne Nazer – dez/26)</div>
      <p>Nas últimas semanas do ano, escuto no consultório uma frase que se repete com pequenas variações: "Basta eu entrar na casa da minha mãe para virar adolescente de novo". A pessoa chega adulta, com trabalho, filhos, contas e opiniões formadas, e em poucos minutos à mesa se vê respondendo como respondia aos quinze anos, com a mesma irritação e as mesmas defesas.</p>
      <p>Isso acontece porque a família guarda uma versão antiga de nós. Os apelidos, os papéis ("o responsável", "a difícil", "o caçula") e até as brigas seguem um roteiro que todos conhecem de cor. Nas festas, com a casa cheia, o cansaço do ano e a saudade de quem falta, esse roteiro volta com força.</p>
      <p>Cecília Meireles tem um poema, "Retrato", do livro <em>Viagem</em>, de 1939, que termina com uma pergunta que eu levo para essas conversas: "Em que espelho ficou perdida / a minha face?". Muitas vezes, o desconforto das festas em família vem daí: o espelho da família ainda devolve um rosto que já não é o nosso, e a gente se pega brigando com a imagem.</p>
      <p>O pediatra e psicanalista inglês Donald Winnicott, em um texto de 1969 reunido em <em>O brincar e a realidade</em>, escreveu sobre a importância de o outro sobreviver aos nossos ataques. Quando a criança descarrega a raiva sobre quem ama e essa pessoa continua ali, sem revidar e sem ir embora, a criança descobre que o outro é real e que o vínculo aguenta. Penso que algo parecido vale para as famílias adultas. Uma família saudável também tem conflitos. O que a protege é a capacidade de sobreviver a eles: discordar, se irritar e, ainda assim, continuar à mesa.</p>
      <p>Na prática, isso pede algumas escolhas antes da ceia. Combinar com você mesmo quais assuntos não vai discutir naquela noite. Lembrar que nem toda provocação pede resposta. Fazer pausas, sair para tomar um ar, encurtar a visita se for preciso. E guardar as conversas importantes para outro dia, com tempo e sem plateia.</p>
      <p>Também vale olhar para os mais novos. Crianças e adolescentes sentem o clima da casa antes de entender as palavras, e uma briga entre adultos na ceia costuma ficar na memória deles por muito tempo. Cuidar do tom da festa é cuidar deles também.</p>
      <p>Se as festas em família trazem mais angústia do que encontro, ou se uma mágoa antiga ocupa espaço demais, essa é uma conversa que merece cuidado. Nesta semana, a KN Casa de Integração® ainda atende presencialmente na Mooca/SP e online, e já é possível reservar horários para janeiro, quando voltamos do recesso, no dia 4.</p>
      <div class="refs">
        <div class="eyebrow" style="margin-bottom:6px">Referências</div>
        <p>Meireles, C. (2001). <em>Poesia completa</em> (A. C. Secchin, Org.). Rio de Janeiro: Nova Fronteira. (<em>Viagem</em>, obra original de 1939)</p>
        <p>Winnicott, D. W. (2019). <em>O brincar e a realidade</em>. São Paulo: Ubu. (Obra original de 1971)</p>
      </div>
      {SIGN(16)}
    </article>

    <article>
      <div class="eyebrow">Texto autoral · já aprovado por você em 11/12 · entra na segunda, 14/12, às 12h29, ligado ao seu vídeo</div>
      <h2>A saudade do que foi bom</h2>
      <div class="by">(Katheryne Nazer – dez/26)</div>
      <p>Gravei um vídeo na penúltima sexta-feira do ano, e a primeira frase que me veio foi: “Já estou com saudade”. Ainda faltava uma semana de atendimentos, mas eu já sentia falta. Não de algo perdido, e sim de um ano que foi, em muitos sentidos, incrível.</p>
      <p>Costumamos tratar a saudade como dor, algo a ser superado. Mas nem toda saudade é ferida. Há uma saudade que é memória afetiva: ela aparece quando algo nos tocou de verdade, quando um encontro, uma conversa ou uma conquista deixou marca. Sentir falta do que foi bom é, de certo modo, a prova de que vivemos coisas que valeram a pena.</p>
      <p>Freud, no ensaio “Luto e melancolia”, de 1917, descreve o trabalho do luto como um processo lento: reconhecer, pouco a pouco, que algo passou, para que o afeto antes ligado a ele fique livre para novos laços. O fim do ano também pede um pequeno trabalho de luto. O ano termina, e com ele terminam fases, rotinas e, às vezes, relações. Quando reconhecemos o que passou sem negar o que sentimos, a lembrança deixa de prender e passa a sustentar.</p>
      <p>Por isso, guardar o que foi bom não nos prende ao passado: nos dá chão para o que vem. Quem sabe o que foi precioso neste ano tem mais clareza sobre o que quer cultivar no próximo, sejam os vínculos, a coragem ou o tempo com quem importa.</p>
      <p>Nas festas, essa saudade costuma ficar mais intensa. A mesa de Natal lembra quem não está, as músicas trazem outros dezembros, e alguns encontros de família reabrem conversas antigas. Tudo isso pode conviver com a alegria. Não é preciso escolher entre sentir falta e celebrar.</p>
      <p>Deixo uma proposta simples para esta semana: escreva três coisas deste ano das quais você já sente saudade e uma que você quer levar para 2027. Se quiser, conte para alguém que fez parte delas.</p>
      <p>Se a saudade deste fim de ano estiver mais pesada do que doce, ou vier acompanhada de uma tristeza que não passa, essa é uma conversa que merece cuidado. Nesta semana, a KN Casa de Integração® ainda atende presencialmente na Mooca/SP e online; depois, entra em recesso e retoma os atendimentos no dia 4 de janeiro.</p>
      <div class="refs">
        <div class="eyebrow" style="margin-bottom:6px">Referências</div>
        <p>Freud, S. (2010). Luto e melancolia. In <em>Obras completas, vol. 12</em> (P. C. de Souza, Trad.). São Paulo: Companhia das Letras. (Obra original de 1917)</p>
      </div>
      {SIGN(14)}
    </article>"""

days = [
 dict(chip="Segunda 14/12 · 12h30", h="Carrossel de abertura: festas, saudade e família",
  kind="Carrossel com 6 cartões + story logo depois · automático. O texto “A saudade do que foi bom” entra no site às 12h29.",
  items=[dict(f="seg_c01.jpg", c="1 · foto de banco"), dict(f="seg_c02.mp4", c="2 · animação"), dict(f="seg_c03.jpg", c="3"),
         dict(f="seg_c04.jpg", c="4 · foto de banco"), dict(f="seg_c05.jpg", c="5"), dict(f="seg_c06.jpg", c="6 · sala da KN"), dict(f="seg_story.jpg", st=1, c="Story")],
  cap=CAP_SEG, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("6185373") + "; cartão 4: " + px("7545422") + "; cartão 2: " + EU("linhas fluidas em movimento com o texto") + "; cartões 3 e 5: " + EU("cartões de texto nas cores da KN") + "; cartão 6: " + KN("sala de atendimento") + "."),
 dict(chip="Segunda 14/12 · 19h30", h="Reels de abertura: todo ano eu prometo que não vou discutir na ceia",
  kind="Reels de 23 segundos, sem você, com gancho em primeira pessoa e texto na tela + story logo depois · automático",
  items=[dict(f="seg_reels_capa.jpg", st=1, c="Capa do Reels"), dict(f="seg_reels.mp4", st=1, c="Reels"), dict(f="seg_story2.jpg", st=1, c="Story")],
  cap=CAP_SEG_R, nocr=True,
  notes="<b>Origem das imagens:</b> capa, cena 1 e story: " + px("5775056") + "; cena 3: " + px("5847904") + "; cena 4: " + px("16125359") + "; cenas 2 e 5: " + EU("linhas fluidas em movimento com o texto") + "; cena final: " + KN("recepção") + "."),
 dict(chip="Terça 15/12 · 12h30", h="Carrossel: 5 situações que esquentam a mesa de fim de ano",
  kind="Carrossel com 7 cartões, feito para salvar e encaminhar · automático",
  items=[dict(f="ter_c01.jpg", c="1 · foto de banco"), dict(f="ter_c02.jpg", c="2"), dict(f="ter_c03.jpg", c="3"), dict(f="ter_c04.jpg", c="4 · foto de banco"),
         dict(f="ter_c05.jpg", c="5"), dict(f="ter_c06.mp4", c="6 · animação"), dict(f="ter_c07.jpg", c="7 · sala da KN")],
  cap=CAP_TER, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1: " + px("5847904") + "; cartão 4: " + px("8560740") + "; cartões 2, 3 e 5: " + EU("cartões de texto numerados") + "; cartão 6: " + EU("linhas fluidas em movimento") + "; cartão 7: " + KN("sala de atendimento") + "."),
 dict(chip="Quarta 16/12 · 19h30", h="Reels: na casa dos meus pais, eu volto a ter 15 anos",
  kind="Reels de 23 segundos + story logo depois · automático. A reflexão da semana entra no site às 19h29, e “Dezembro cansado” passa para “Reflexões anteriores”.",
  items=[dict(f="qua_reels_capa.jpg", st=1, c="Capa do Reels"), dict(f="qua_reels.mp4", st=1, c="Reels"), dict(f="qua_story.jpg", st=1, c="Story")],
  cap=CAP_QUA, nocr=True,
  notes="<b>Origem das imagens:</b> capa, cena 1 e story: " + px("6208120") + "; cena 3: " + px("6669807") + "; cena 4: " + px("10685169") + "; cenas 2 e 5: " + EU("linhas fluidas em movimento com o texto") + "; cena final: " + KN("fachada") + "."),
 dict(chip="Quinta 17/12 · 12h30", h="Carrossel: o que responder quando a pergunta incomoda",
  kind="Carrossel com 7 cartões, prático, para salvar e usar na ceia · automático",
  items=[dict(f="qui_c01.jpg", c="1 · foto de banco"), dict(f="qui_c02.jpg", c="2"), dict(f="qui_c03.jpg", c="3"), dict(f="qui_c04.mp4", c="4 · animação"),
         dict(f="qui_c05.jpg", c="5 · foto de banco"), dict(f="qui_c06.jpg", c="6"), dict(f="qui_c07.jpg", c="7 · fachada da KN")],
  cap=CAP_QUI, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1: " + px("5765724") + "; cartão 5: " + px("6218758") + "; cartões 2, 3 e 6: " + EU("cartões de texto numerados") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 7: " + KN("fachada") + "."),
 dict(chip="Quinta 17/12 · 19h30", h="Carrossel com convite: a KN entra em recesso, o cuidado continua",
  kind="Carrossel com 6 cartões, com o recesso e a reserva de horários para janeiro + story logo depois · automático",
  items=[dict(f="inv_c01.jpg", c="1 · foto de banco"), dict(f="inv_c02.jpg", c="2"), dict(f="inv_c03.jpg", c="3"), dict(f="inv_c04.mp4", c="4 · animação"),
         dict(f="inv_c05.jpg", c="5"), dict(f="inv_c06.jpg", c="6 · recepção da KN"), dict(f="inv_story.jpg", st=1, c="Story")],
  cap=CAP_INV, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("5486098") + "; cartões 2, 3 e 5: " + EU("cartões de texto numerados") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 6: " + KN("recepção") + "."),
 dict(chip="Sexta 18/12 · 12h30", h="Carrossel: quando falta alguém à mesa",
  kind="Carrossel com 6 cartões + story logo depois · automático. Nesta semana o texto autoral saiu na segunda, por isso não há texto novo no site na sexta.",
  items=[dict(f="sex_c01.jpg", c="1 · foto de banco"), dict(f="sex_c02.jpg", c="2"), dict(f="sex_c03.jpg", c="3"), dict(f="sex_c04.mp4", c="4 · animação"),
         dict(f="sex_c05.jpg", c="5"), dict(f="sex_c06.jpg", c="6 · sala da KN"), dict(f="sex_story.jpg", st=1, c="Story")],
  cap=CAP_SEX, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("5779177") + "; cartões 2, 3 e 5: " + EU("cartões de texto numerados") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 6: " + KN("sala de atendimento") + "."),
 dict(chip="Sábado 19/12", h="Dois stories, publicados pelo robô",
  kind="10h30, pergunta da semana em arte; 17h00, lembrete para agendar janeiro · automático. Sem caixinha e sem enquete: a pessoa responde por mensagem.",
  items=[dict(f="sab_story1.jpg", st=1, c="10h30 · pergunta da semana"), dict(f="sab_story2.jpg", st=1, c="17h00 · lembrete")],
  notes="<b>Origem das imagens:</b> 10h30: " + px("5469774") + " (desfocada); 17h00: " + KN("recepção") + "."),
 dict(chip="Domingo 20/12 · 19h30", h="Carrossel: para guardar desta semana",
  kind="Carrossel com 5 cartões, com as frases centrais do tema, + story logo depois · automático",
  items=[dict(f="dom_c01.jpg", c="1 · foto de banco"), dict(f="dom_c02.jpg", c="2"), dict(f="dom_c03.jpg", c="3"), dict(f="dom_c04.mp4", c="4 · animação"),
         dict(f="dom_c05.jpg", c="5 · sala da KN"), dict(f="dom_story.jpg", st=1, c="Story")],
  cap=CAP_DOM, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("19746811") + "; cartões 2 e 3: " + EU("cartões com as frases") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 5: " + KN("sala de atendimento") + "."),
]
for d in days:
    assert len(d.get("cap", "")) <= 2200, (d["chip"], len(d["cap"]))

if __name__ == "__main__":
    A = lambda dt, dd: f"<dt>{dt}</dt><dd>{dd}</dd>"
    HEADER = """<div class="eyebrow">KN Casa de Integração® · Programação para aprovação</div>
    <h1>Festas, saudade e família</h1>
    <p>Semana de segunda, 14, a domingo, 20 de dezembro de 2026, a última de atendimentos antes do recesso. Tudo sai automaticamente pelo robô depois do seu “pode publicar”: nenhuma peça depende de vídeo seu. Os vídeos tocam aqui na página; arraste cada faixa para o lado para ver o carrossel inteiro.</p>
    <dl class="agenda">""" + "".join([
      A("Seg 14/12 · 12h29", "Texto autoral no site: “A saudade do que foi bom” · já aprovado"),
      A("Seg 14/12 · 12h30", "Carrossel de abertura: festas, saudade e família + story · automático"),
      A("Seg 14/12 · 19h30", "Reels de abertura: todo ano eu prometo que não vou discutir na ceia + story · automático"),
      A("Ter 15/12 · 12h30", "Carrossel: 5 situações que esquentam a mesa de fim de ano · automático"),
      A("Qua 16/12 · 19h29", "Reflexão da semana no site: “Voltar para casa no fim do ano” · automático"),
      A("Qua 16/12 · 19h30", "Reels: na casa dos meus pais, eu volto a ter 15 anos + story · automático"),
      A("Qui 17/12 · 12h30", "Carrossel: o que responder quando a pergunta incomoda · automático"),
      A("Qui 17/12 · 19h30", "Carrossel: a KN entra em recesso, o cuidado continua + story · automático"),
      A("Sex 18/12 · 12h30", "Carrossel: quando falta alguém à mesa + story · automático"),
      A("Sáb 19/12 · 10h30", "Story: pergunta da semana · automático"),
      A("Sáb 19/12 · 17h00", "Story: lembrete para agendar janeiro · automático"),
      A("Dom 20/12 · 19h30", "Carrossel: para guardar desta semana + story · automático"),
    ]) + """</dl>
  </header>

  <div class="rule-box"><b>Recesso:</b> como esta é a última semana de atendimentos, os cartões finais e as legendas avisam que a KN volta no dia 4 de janeiro e que os horários de janeiro já podem ser reservados pelo link da bio. O convite de quinta à noite trata só disso.</div>
  <div class="rule-box"><b>Seu vídeo de 11/12:</b> o Reels já está no ar e o texto “A saudade do que foi bom”, que nasceu dele, abre a semana no site na segunda. Por isso a sexta fica sem texto novo no site.</div>
  <div class="rule-box"><b>Regras mantidas:</b> nenhuma imagem solta (só carrosséis e Reels); toda legenda termina com uma pergunta ou um convite para encaminhar e com “Para agendar, fale com a KN pelo link da bio.”; Reels com gancho em primeira pessoa e texto na tela; último cartão de cada carrossel convidando a mandar para alguém. O relatório semanal completo sai no domingo, e eu ajusto o que ele indicar.</div>
  <div class="rule-box"><b>Autores da semana:</b> na reflexão, Donald Winnicott (psicanálise inglesa) e Cecília Meireles; no texto de segunda, Freud. Conferi as reflexões anteriores do site: Winnicott e Cecília ainda não tinham sido usados.</div>"""

    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "page_src.html")).read()
    src = src.replace("<title>Semana Fechar o Ano</title>", "<title>Semana Festas e Família</title>")
    i = src.index('<div class="eyebrow">KN Casa de Integração® · Programação para aprovação</div>')
    j = src.index('<div id="days" class="wrap"></div>')
    src = src[:i] + HEADER + "\n\n  " + src[j:]
    src = src.replace("A reflexão entra hoje, ligada ao post de abertura. O segundo texto entra na quarta, ligado ao Reels. Cada um aparece no site só depois que o post correspondente for ao ar.",
                      "O texto “A saudade do que foi bom” entra na segunda, às 12h29. A reflexão entra na quarta, às 19h29, ligada ao Reels, e “Dezembro cansado” passa para “Reflexões anteriores”.")
    old_cred = src[src.index('<p class="credits">'):src.index('</p>', src.index('<p class="credits">')) + 4]
    src = src.replace(old_cred, '<p class="credits">Fotos de banco: Pexels (licença gratuita), sem marcas nem personagens; link em cada dia. Fotos da própria KN só nos cartões finais. Cartões, telas animadas e linhas fluidas criados pelo Claude. Todos os arquivos finais saem sem metadados. Estas anotações de origem aparecem só neste quadro, nunca nas publicações.</p>')
    md = SITE + "/midia"; os.makedirs(md, exist_ok=True)
    from PIL import Image
    media = {}
    for d in days:
        for it in d["items"]:
            f = it["f"]; media[f] = "midia/" + f
            if f.endswith(".jpg"):
                im = Image.open(f"{OUT}/{f}").convert("RGB")
                Image.frombytes("RGB", im.size, im.tobytes()).save(f"{md}/{f}", "JPEG", quality=92, optimize=True)
            else:
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{OUT}/{f}", "-map_metadata", "-1", "-map_chapters", "-1",
                                "-c", "copy", "-bsf:v", "filter_units=remove_types=6", "-fflags", "+bitexact", "-flags:v", "+bitexact", "-movflags", "+faststart", f"{md}/{f}"], check=True)
    src = src.replace("__ARTICLES__", ARTS).replace("__MEDIA__", json.dumps(media)).replace("__DAYS__", json.dumps(days, ensure_ascii=False))
    open(SITE + "/index.html", "w").write(src)
    print("ok", len(src), {d["chip"]: len(d.get("cap", "")) for d in days})
