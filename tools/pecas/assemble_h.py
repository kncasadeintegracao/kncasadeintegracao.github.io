# Quadro de aprovação — semana 14 a 20/12/2026 refeita de quarta a domingo, com mais esperança e alegria
import os, json, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import assemble_g as G
from assemble_g import cap, PX, EU, KN, SIGN, CAP_INV as _old_inv

S = os.environ.get("KN_WORK", "/tmp/kn_work")
OUT = S + "/out_h"
SITE = S + "/site_h"

F = dict(G.F)
F.update({
 "5764889": "family-get-together-during-christmas",
 "7364172": "joyful-ethnic-grandmother-with-grandchildren-having-fun-while-cooking-in-kitchen",
 "6517998": "family-singing-carols-at-christmas-eve-dinner",
 "4814866": "a-man-and-a-girl-laughing-while-sitting-on-the-couch",
 "8307775": "a-young-girl-and-grandmother-cooking-together",
 "5791661": "a-group-of-people-toasting-drinks",
})
px = lambda id: PX(id, F[id])
TAGS = "#festasdefimdeano #familia #saudade #saudemental #psicologia #kncasadeintegracao"

CAP_QUA = cap("Na casa dos meus pais, eu reencontro um pedaço de mim.\n\nBasta abrir a porta para o cheiro da comida de sempre chegar antes do abraço. A família lembra quem a gente foi, conta de novo as mesmas histórias e ri delas como se fosse a primeira vez. Isso também é um presente: é ali que mora uma parte da nossa história.\n\nNeste fim de ano, experimente chegar com curiosidade, contar uma novidade sua e rir de novo das histórias de sempre. A família não precisa ser perfeita para ser lugar de alegria.\n\nA reflexão da semana, \"Voltar para casa no fim do ano\", com Donald Winnicott e Cecília Meireles, está no site (link na bio).\n\nO que faz você sorrir primeiro quando chega à casa da família? Conte aqui embaixo.", "#familia #festasdefimdeano #psicanalise #saudemental #kncasadeintegracao")
CAP_QUI = cap("Perguntas que aproximam na ceia. Arraste e salve.\n\n1. Para todo mundo: \"Qual foi a melhor coisa do seu ano?\"\n2. Para os mais velhos: \"Como era o Natal quando você era criança?\"\n3. Para as crianças: \"O que te deixou mais feliz este ano?\"\n4. Para quem chegou de longe: \"Me conta uma coisa que eu não sei sobre você.\"\n5. Para fechar a noite: \"O que você quer viver em 2027?\"\n\nUma boa pergunta muda o clima da mesa. Ela tira a conversa do lugar da cobrança e abre espaço para as histórias, as boas notícias e os sonhos de cada um. E, quando a gente escuta com interesse, cada pessoa da família se sente vista.\n\nNa KN, além da psicoterapia para crianças, adolescentes e adultos, atendemos famílias e fazemos orientação a pais.\n\nQual pergunta você vai fazer primeiro? Mande este post para quem vai dividir a mesa com você.", "#ceiadenatal #familia #festasdefimdeano #saudemental #kncasadeintegracao")
CAP_INV = _old_inv.replace(
    "A KN Casa de Integração® entra em recesso depois desta semana, e o cuidado continua. Arraste e veja como reservar o seu horário para janeiro.",
    "Um recesso para descansar, janeiro para recomeçar. Arraste e veja como reservar o seu horário para 2027.").replace(
    "1. Nesta semana acontecem os últimos atendimentos de 2026. Voltamos no dia 4 de janeiro.",
    "1. Nesta semana acontecem os últimos atendimentos de 2026, um ano de muitos encontros. A KN Casa de Integração® descansa e volta no dia 4 de janeiro.")
assert CAP_INV != _old_inv and "Um recesso para descansar" in CAP_INV and "muitos encontros" in CAP_INV
CAP_SEX = cap("A saudade também pode ser celebração. Arraste e veja quatro gestos para lembrar com carinho de quem a gente ama.\n\n1. Contar uma história engraçada dela ou dele.\n2. Preparar a receita que era dela ou dele.\n3. Brindar ao que ficou de bom.\n4. Passar adiante o que aprendemos com quem amamos.\n\nQuem amamos continua presente no jeito de rir, nos costumes da casa e no tempero da comida. Lembrar com alegria é uma forma bonita de amor, e saudade e festa podem, sim, ocupar a mesma noite. Se a falta de alguém estiver pesando demais, vale procurar ajuda: ninguém precisa atravessar isso sozinho. No site, o texto \"A saudade do que foi bom\" (link na bio).\n\nQue receita, música ou mania de alguém querido você vai levar para a mesa? Conte aqui.", "#saudade #memoria #festasdefimdeano #saudemental #kncasadeintegracao")
CAP_DOM = cap("Para guardar desta semana:\n\n\"Família também é lugar de riso.\"\n\n\"O que é bom merece ser lembrado.\"\n\n\"Cada encontro pode ser um recomeço.\"\n\nA reflexão \"Voltar para casa no fim do ano\" e o texto \"A saudade do que foi bom\" estão completos no site. A KN volta do recesso no dia 4 de janeiro, e os horários já podem ser reservados.\n\nQual dessas frases você quer levar para a sua ceia? Mande para alguém que você quer abraçar nestas festas.", "#festasdefimdeano #familia #alegria #reflexao #kncasadeintegracao")

COM = {
 "qua": "Quando você chega à casa da família, o que vem primeiro: o cheiro, o abraço ou as histórias? Uma palavra.",
 "qui": "Qual pergunta você vai fazer primeiro? Responda só com o número.",
 "inv": "Em 2027, você quer cuidar mais da cabeça, do corpo ou das relações? Uma palavra.",
 "sex": "Que receita, música ou mania de alguém querido vai estar na sua mesa? Conte em poucas palavras.",
 "dom": "Qual frase ficou com você? Responda com o número do cartão.",
}

REFLEXAO_H2 = "Voltar para casa no fim do ano"
REFLEXAO = f"""
    <article>
      <div class="eyebrow">Reflexão da semana · nova versão · entra no site junto com o Reels de quarta</div>
      <h2>{REFLEXAO_H2}</h2>
      <div class="by">(Katheryne Nazer – dez/26)</div>
      <p>Nas últimas semanas do ano, escuto no consultório muitas histórias de volta para casa. Gente que atravessa a cidade, ou o país, para chegar à mesa da família. E, junto com o cansaço da estrada, quase sempre aparece um sorriso: "Quando eu entro na casa da minha mãe, o cheiro da comida chega antes do abraço".</p>
      <p>A casa da família guarda uma parte de nós. Lá estão os apelidos de infância, as histórias que todo mundo sabe de cor e, mesmo assim, conta de novo, e as receitas que atravessam gerações. A família lembra quem a gente foi. Às vezes isso incomoda, é verdade, mas também é um presente: poucos lugares no mundo conhecem a nossa história desde o começo.</p>
      <p>O pediatra e psicanalista inglês Donald Winnicott, em um dos capítulos de <em>O brincar e a realidade</em>, escreveu sobre o papel de espelho da mãe e da família. Para ele, o bebê se descobre no rosto de quem cuida: ao olhar para a mãe, encontra a si mesmo no olhar dela. Mais tarde, a família inteira passa a cumprir essa função. Winnicott também nos deixou a ideia da mãe "suficientemente boa", que não precisa ser perfeita para cuidar bem. Penso que o mesmo vale para as famílias. Nenhuma é perfeita, e nenhuma precisa ser. Uma família suficientemente boa é aquela em que dá para discordar, rir, fazer as pazes e continuar à mesa.</p>
      <p>Cecília Meireles, na crônica "A arte de ser feliz", fala das pequenas felicidades que aparecem diante de cada janela e termina dizendo que "é preciso aprender a olhar, para poder vê-las assim". As festas em família pedem esse aprendizado. A risada do tio que conta a mesma piada, a criança que corre pela casa, a mesa cheia, a receita da avó que alguém resolveu repetir. Quando a gente aprende a olhar, a alegria aparece nos detalhes.</p>
      <p>Deixo algumas sugestões para esta volta para casa. Chegue com curiosidade, como quem visita um lugar querido. Pergunte aos mais velhos como eram as festas de antigamente. Conte uma novidade sua, para que a família conheça também quem você é hoje. E guarde um momento para agradecer: a quem cozinhou, a quem veio de longe, a quem segurou a mão de alguém neste ano.</p>
      <p>Também vale olhar para os mais novos. Crianças e adolescentes guardam por muito tempo o clima das festas, e uma mesa com riso, conversa e acolhimento vira lembrança boa para a vida inteira.</p>
      <p>Se a volta para casa trouxer questões que pedem mais cuidado, a KN Casa de Integração® está por perto: atendemos presencialmente na Mooca/SP e online, e já é possível reservar horários para janeiro, quando voltamos do recesso, no dia 4. Desejo a você um reencontro cheio de alegria.</p>
      <div class="refs">
        <div class="eyebrow" style="margin-bottom:6px">Referências</div>
        <p>Meireles, C. A arte de ser feliz. In <em>Escolha o seu sonho</em>. (Obra original de 1964)</p>
        <p>Winnicott, D. W. (2019). <em>O brincar e a realidade</em>. São Paulo: Ubu. (Obra original de 1971)</p>
      </div>
      {SIGN(16)}
    </article>"""

days = [
 dict(chip="Quarta 16/12 · 19h30", h="Reels: na casa dos meus pais, eu reencontro um pedaço de mim",
  kind="Reels de 23 segundos com trilha instrumental original + story logo depois · automático. A reflexão da semana, em nova versão, entra no site às 19h29.",
  items=[dict(f="qua_reels_capa.jpg", st=1, c="Capa do Reels"), dict(f="qua_reels.mp4", st=1, c="Reels"), dict(f="qua_story.jpg", st=1, c="Story")],
  cap=CAP_QUA, nocr=True,
  notes="<b>Antes:</b> “eu volto a ter 15 anos”, sobre brigas e papéis antigos. <b>Agora:</b> o reencontro, o que a casa guarda de bom e a alegria possível. <b>Origem das imagens:</b> capa, cena 1 e story: " + px("5764889") + "; cena 3: " + px("7364172") + "; cena 4: " + px("6517998") + "; cenas 2 e 5: " + EU("linhas fluidas em movimento com o texto") + "; cena final: " + KN("fachada") + ". Trilha: " + EU("piano suave composto para o vídeo, sem direitos de terceiros") + "."),
 dict(chip="Quinta 17/12 · 12h30", h="Carrossel: perguntas que aproximam na ceia",
  kind="Carrossel com 7 cartões, para salvar e usar na ceia · automático",
  items=[dict(f="qui_c01.jpg", c="1 · foto de banco"), dict(f="qui_c02.jpg", c="2"), dict(f="qui_c03.jpg", c="3"), dict(f="qui_c04.mp4", c="4 · animação"),
         dict(f="qui_c05.jpg", c="5 · foto de banco"), dict(f="qui_c06.jpg", c="6"), dict(f="qui_c07.jpg", c="7 · fachada da KN")],
  cap=CAP_QUI, nocr=True,
  notes="<b>Antes:</b> “o que responder quando a pergunta incomoda”. <b>Agora:</b> perguntas boas para fazer à família. <b>Origem das imagens:</b> cartão 1: " + px("5765724") + "; cartão 5: " + px("4814866") + "; cartões 2, 3 e 6: " + EU("cartões de texto numerados") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 7: " + KN("fachada") + "."),
 dict(chip="Quinta 17/12 · 19h30", h="Carrossel com convite: um recesso para descansar, janeiro para recomeçar",
  kind="Carrossel com 6 cartões + story logo depois · automático",
  items=[dict(f="inv_c01.jpg", c="1 · foto de banco"), dict(f="inv_c02.jpg", c="2"), dict(f="inv_c03.jpg", c="3"), dict(f="inv_c04.mp4", c="4 · animação"),
         dict(f="inv_c05.jpg", c="5"), dict(f="inv_c06.jpg", c="6 · recepção da KN"), dict(f="inv_story.jpg", st=1, c="Story")],
  cap=CAP_INV, nocr=True,
  notes="<b>Ajuste leve:</b> a capa, o cartão 2, o story e o começo da legenda ganharam tom de recomeço; o resto continua como a senhora aprovou. <b>Origem das imagens:</b> cartão 1 e story: " + px("5486098") + "; cartões 2, 3 e 5: " + EU("cartões de texto numerados") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 6: " + KN("recepção") + "."),
 dict(chip="Sexta 18/12 · 12h30", h="Carrossel: a saudade também pode ser celebração",
  kind="Carrossel com 6 cartões + story logo depois · automático",
  items=[dict(f="sex_c01.jpg", c="1 · foto de banco"), dict(f="sex_c02.jpg", c="2"), dict(f="sex_c03.jpg", c="3"), dict(f="sex_c04.mp4", c="4 · animação"),
         dict(f="sex_c05.jpg", c="5"), dict(f="sex_c06.jpg", c="6 · sala da KN"), dict(f="sex_story.jpg", st=1, c="Story")],
  cap=CAP_SEX, nocr=True,
  notes="<b>Antes:</b> “quando falta alguém à mesa”, com espaço para a tristeza. <b>Agora:</b> lembrar com alegria e passar adiante o que ficou de bom, mantendo uma frase delicada sobre procurar ajuda. <b>Origem das imagens:</b> cartão 1 e story: " + px("8307775") + "; cartões 2, 3 e 5: " + EU("cartões de texto numerados") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 6: " + KN("sala de atendimento") + "."),
 dict(chip="Sábado 19/12", h="Dois stories, publicados pelo robô",
  kind="10h30, pergunta da semana em arte; 17h00, lembrete para agendar janeiro · automático. A pessoa responde por mensagem.",
  items=[dict(f="sab_story1.jpg", st=1, c="10h30 · pergunta da semana"), dict(f="sab_story2.jpg", st=1, c="17h00 · lembrete")],
  notes="<b>Origem das imagens:</b> 10h30: " + px("5469774") + " (desfocada); 17h00: " + KN("recepção") + "."),
 dict(chip="Domingo 20/12 · 19h30", h="Carrossel: para guardar desta semana",
  kind="Carrossel com 5 cartões e três frases novas, cheias de esperança, + story logo depois · automático",
  items=[dict(f="dom_c01.jpg", c="1 · foto de banco"), dict(f="dom_c02.jpg", c="2"), dict(f="dom_c03.jpg", c="3"), dict(f="dom_c04.mp4", c="4 · animação"),
         dict(f="dom_c05.jpg", c="5 · sala da KN"), dict(f="dom_story.jpg", st=1, c="Story")],
  cap=CAP_DOM, nocr=True,
  notes="<b>Origem das imagens:</b> cartão 1 e story: " + px("5791661") + "; cartões 2 e 3: " + EU("cartões com as frases") + "; cartão 4: " + EU("linhas fluidas em movimento") + "; cartão 5: " + KN("sala de atendimento") + "."),
]
for d in days:
    assert len(d.get("cap", "")) <= 2200, (d["chip"], len(d["cap"]))

if __name__ == "__main__":
    A = lambda dt, dd: f"<dt>{dt}</dt><dd>{dd}</dd>"
    HEADER = """<div class="eyebrow">KN Casa de Integração® · Nova versão para aprovação</div>
    <h1>Festas, saudade e família, com mais alegria</h1>
    <p>O tema continua o mesmo; o olhar mudou. Segunda e terça já foram ao ar e ficam como estão. De quarta, 16, a domingo, 20 de dezembro, tudo foi refeito com mais esperança, encontro e alegria. As peças antigas estão fora da fila e não vão sair. Depois do seu “pode publicar”, as novas entram nos mesmos horários. Os vídeos tocam aqui na página; arraste cada faixa para o lado para ver o carrossel inteiro.</p>
    <dl class="agenda">""" + "".join([
      A("Qua 16/12 · 19h29", "Reflexão da semana no site, em nova versão: “Voltar para casa no fim do ano”"),
      A("Qua 16/12 · 19h30", "Reels: na casa dos meus pais, eu reencontro um pedaço de mim + story"),
      A("Qui 17/12 · 12h30", "Carrossel: perguntas que aproximam na ceia"),
      A("Qui 17/12 · 19h30", "Carrossel: um recesso para descansar, janeiro para recomeçar + story"),
      A("Sex 18/12 · 12h30", "Carrossel: a saudade também pode ser celebração + story"),
      A("Sáb 19/12 · 10h30", "Story: qual é a sua lembrança mais feliz de fim de ano?"),
      A("Sáb 19/12 · 17h00", "Story: 2027 começa com cuidado, agende com a KN"),
      A("Dom 20/12 · 19h30", "Carrossel: para guardar desta semana + story"),
    ]) + """</dl>
  </header>

  <div class="rule-box"><b>O que mudou no tom:</b> saem as defesas (o que responder, como aguentar a provocação, como lidar com a falta) e entram o reencontro, as conversas boas, a memória alegre de quem a gente ama e o recomeço. As frases sobre procurar ajuda continuam, mas leves.</div>
  <div class="rule-box"><b>Reels de quarta:</b> agora com trilha de piano suave, composta para o vídeo, sem direitos de terceiros. Se a senhora gravar um vídeo até sexta, ele entra no lugar de uma peça, como sempre.</div>
  <div class="rule-box"><b>Reflexão da semana:</b> continua com Donald Winnicott (o papel de espelho da família e a ideia do “suficientemente bom”) e Cecília Meireles, agora com a crônica “A arte de ser feliz”, no lugar do poema “Retrato”. Peço que a senhora confira a citação de Cecília na sua edição de <em>Escolha o seu sonho</em>.</div>"""

    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "page_src.html")).read()
    src = src.replace("<title>Semana Fechar o Ano</title>", "<title>Festas com mais alegria</title>")
    i = src.index('<div class="eyebrow">KN Casa de Integração® · Programação para aprovação</div>')
    j = src.index('<div id="days" class="wrap"></div>')
    src = src[:i] + HEADER + "\n\n  " + src[j:]
    src = src.replace("A reflexão entra hoje, ligada ao post de abertura. O segundo texto entra na quarta, ligado ao Reels. Cada um aparece no site só depois que o post correspondente for ao ar.",
                      "A reflexão entra na quarta, às 19h29, ligada ao Reels. O texto “A saudade do que foi bom” já está no site desde segunda.")
    old_cred = src[src.index('<p class="credits">'):src.index('</p>', src.index('<p class="credits">')) + 4]
    src = src.replace(old_cred, '<p class="credits">Fotos de banco: Pexels (licença gratuita), sem marcas nem personagens; link em cada dia. Fotos da própria KN só nos cartões finais. Cartões, telas animadas, linhas fluidas e trilha criados pelo Claude. Todos os arquivos finais saem sem metadados. Estas anotações aparecem só neste quadro, nunca nas publicações.</p>')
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
    src = src.replace("__ARTICLES__", REFLEXAO).replace("__MEDIA__", json.dumps(media)).replace("__DAYS__", json.dumps(days, ensure_ascii=False))
    open(SITE + "/index.html", "w").write(src)
    print("ok", len(src), {d["chip"]: len(d.get("cap", "")) for d in days})
