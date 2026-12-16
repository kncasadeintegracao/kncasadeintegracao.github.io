# Post especial do recesso (sexta 18/12/2026, 7h): legenda, quadro de aprovação e gravação no repositório
# Uso: KN_WORK=... REPO=... python3 assemble_rec.py [repo]
import os, json, subprocess, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble_g import cap, EU, KN
S = os.environ.get("KN_WORK", "/tmp/kn_work"); R = os.environ.get("REPO", "/home/claude/kncasadeintegracao.github.io")
OUT = S + "/out_rec"; SITE = S + "/site_rec"

CAP = cap("Aviso de recesso, com muito carinho. Arraste para ver.\n\nDe 19 de dezembro a 3 de janeiro, a KN Casa de Integração® entra em recesso. É tempo de descansar, estar com quem a gente ama e recarregar as energias para um 2027 cheio de encontros. Os atendimentos voltam no dia 4 de janeiro.\n\nE o cuidado não para:\n\n• No site, a Kika, nossa assistente virtual, tira dúvidas e recebe pedidos de agendamento durante todo o recesso.\n• Aqui no Instagram, os conteúdos continuam.\n• Você já pode marcar a sua sessão para janeiro, presencial na Mooca/SP ou online.\n• Os grupos de adultos e de idosos estão com inscrições abertas para janeiro.\n\nQuando voltarmos, venha conhecer a nossa casa, tomar um café com a gente e conhecer a Kitty, nossa cão de Atividade Assistida por Animais (AAA).\n\nO que você quer começar em janeiro? Conte aqui nos comentários e mande este post para quem merece começar 2027 se cuidando.",
          "#recesso #boasfestas #psicologia #mooca #saudemental #kncasadeintegracao")
COM = "Em janeiro, você quer vir para uma sessão, para um grupo ou para conhecer a Kitty? Uma palavra."
assert len(CAP) <= 2200

days = [dict(chip="Sexta 18/12 · 7h00", h="Post especial: recesso de fim de ano, o cuidado continua",
  kind="Carrossel com 7 cartões + story logo depois · automático, às 7h, fora da grade regular (as publicações de sexta das 12h30 continuam normalmente)",
  items=[dict(f="rec_c01.jpg", c="1 · capa do aviso"), dict(f="rec_c02.jpg", c="2 · Kika e Instagram"), dict(f="rec_c03.mp4", c="3 · animação"),
         dict(f="rec_c04.jpg", c="4 · grupos"), dict(f="rec_c05.jpg", c="5 · espaços"), dict(f="rec_c06.jpg", c="6 · Kitty"),
         dict(f="rec_c07.jpg", c="7 · encerramento"), dict(f="rec_story.jpg", st=1, c="Story")],
  cap=CAP, nocr=True,
  notes="<b>Primeiro comentário:</b> " + COM + "<br><b>Origem das imagens:</b> capa: " + EU("confete dourado e datas") + "; cartões 2 e 6: " + EU("cartão de texto; no 6, trilha de patinhas desenhada") + "; cartão 3: " + EU("linhas fluidas em movimento") + "; cartão 4: " + KN("sala de grupos") + "; cartão 5 e story: " + KN("recepção") + "; cartão 7: " + KN("sala de atendimento") + ".")]

if __name__ == "__main__":
    A = lambda dt, dd: f"<dt>{dt}</dt><dd>{dd}</dd>"
    HEADER = """<div class="eyebrow">KN Casa de Integração® · Post especial</div>
    <h1>Recesso de fim de ano, com o cuidado por perto</h1>
    <p>Carrossel especial para sexta-feira, 18 de dezembro, às 7h, independente das publicações regulares. A capa traz o aviso do recesso, de 19/12 a 3/1, com a volta no dia 4 de janeiro; os cartões seguintes convidam a marcar sessão, entrar nos grupos, conhecer a casa e a Kitty, e lembram que a Kika e o Instagram seguem funcionando. Arraste a faixa para ver o carrossel inteiro.</p>
    <dl class="agenda">""" + A("Sex 18/12 · 7h00", "Carrossel especial do recesso + story") + A("Sex 18/12 · 12h30", "Carrossel “A saudade também pode ser celebração” + story, como já aprovado") + """</dl>
  </header>
  <div class="rule-box"><b>Kitty:</b> como não encontrei uma foto boa da Kitty entre as fotos da KN (as que tenho são da recuperação da cirurgia), o cartão 6 ganhou uma trilha de patinhas desenhada. Se a senhora me mandar uma foto bonita dela, eu troco antes de sexta.</div>
  <div class="rule-box"><b>Grupos:</b> descritos de forma geral (adultos e idosos, duas vezes por semana, até 10 pessoas), com “inscrições abertas para janeiro”.</div>"""
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "page_src.html")).read()
    src = src.replace("<title>Semana Fechar o Ano</title>", '<title>Recesso de fim de ano</title>\n<meta name="claude:search" content="Quadro de aprovação de um carrossel especial de Instagram com aviso de recesso de fim de ano: cartões, story e legenda numa faixa que desliza para o lado, com anotações de origem das imagens.">')
    i = src.index('<div class="eyebrow">KN Casa de Integração® · Programação para aprovação</div>'); j = src.index('<div id="days" class="wrap"></div>')
    src = src[:i] + HEADER + "\n\n  " + src[j:]
    old_cred = src[src.index('<p class="credits">'):src.index('</p>', src.index('<p class="credits">')) + 4]
    src = src.replace(old_cred, '<p class="credits">Fotos da própria KN. Cartões, confete, patinhas e linhas fluidas criados pelo Claude. Arquivos finais sem metadados. Estas anotações aparecem só neste quadro.</p>')
    # sem textos de site neste quadro: remove a seção de artigos, se existir
    a = src.index('<section class="day">\n    <div class="dayhead"><span class="chip">Site'); b = src.index("</section>", a) + len("</section>")
    src = src[:a] + src[b:]
    md = SITE + "/midia"; os.makedirs(md, exist_ok=True)
    from PIL import Image
    media = {}
    for it in days[0]["items"]:
        f = it["f"]; media[f] = "midia/" + f
        if f.endswith(".jpg"):
            im = Image.open(f"{OUT}/{f}").convert("RGB"); Image.frombytes("RGB", im.size, im.tobytes()).save(f"{md}/{f}", "JPEG", quality=92, optimize=True)
        else:
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{OUT}/{f}", "-map_metadata", "-1", "-c", "copy", "-bsf:v", "filter_units=remove_types=6", "-fflags", "+bitexact", "-movflags", "+faststart", f"{md}/{f}"], check=True)
    src = src.replace("__MEDIA__", json.dumps(media)).replace("__DAYS__", json.dumps(days, ensure_ascii=False))
    open(SITE + "/index.html", "w").write(src)
    print("quadro ok", len(CAP))
    if "repo" in sys.argv:
        MD = "midia/2026-12-recesso"; os.makedirs(f"{R}/{MD}", exist_ok=True)
        for f in media: subprocess.run(["cp", f"{md}/{f}", f"{R}/{MD}/{f}"], check=True)
        STATUS = os.environ.get("STATUS", "aprovado")
        posts = [("2026-12-18-0700-carrossel-recesso-especial", dict(tipo="carrossel", agendar_para="2026-12-18T07:00:00-03:00",
                    imagens=[f"{MD}/{it['f']}" for it in days[0]["items"] if not it.get("st")], legenda=CAP, site_marcador="rec-esp", primeiro_comentario=COM)),
                 ("2026-12-18-0700-story-recesso-especial", dict(tipo="story", agendar_para="2026-12-18T07:00:00-03:00", midia=f"{MD}/rec_story.jpg"))]
        for folder, p in posts:
            os.makedirs(f"{R}/posts/{folder}", exist_ok=True); p["status"] = STATUS
            json.dump(p, open(f"{R}/posts/{folder}/post.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        # item na série do site (aparece quando o post sai), no index que entra quarta às 19h29 e no atual
        li = '<li hidden data-agendado="serie-rec-esp"><b>18/12 · Recesso de fim de ano: o cuidado continua</b><br>A KN descansa de 19/12 a 3/1 e volta no dia 4 de janeiro. A Kika, no site, segue com dúvidas e agendamentos. <!--IG:rec-esp--></li>'
        for ip in (f"{R}/posts/2026-12-16-1929-site-semana/index_novo.html", f"{R}/index.html"):
            h = open(ip, encoding="utf-8").read()
            if "serie-rec-esp" in h or 'data-agendado="serie-fg-sex"' not in h: continue
            h = re.sub(r'(<li hidden data-agendado="serie-fg-sex">.*?</li>)', lambda m: m.group(1) + li, h, count=1, flags=re.S)
            open(ip, "w", encoding="utf-8").write(h); print("site:", ip)
        print("repo ok", STATUS)
