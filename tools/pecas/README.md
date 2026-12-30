# Peças do Instagram da KN Casa de Integração®

Scripts usados pelo Claude para produzir as peças semanais (feed 1080×1350, stories/Reels 1080×1920).

## Preparar o ambiente
```
export KN_WORK=/tmp/kn_work; mkdir -p $KN_WORK/fotos $KN_WORK/build/html $KN_WORK/fonts
cp tools/pecas/logo_*.png $KN_WORK/
cd $KN_WORK/fonts && npm pack -s @fontsource/cormorant-garamond@5.3.0 @fontsource/montserrat@5.3.0 \
  && for t in *.tgz; do tar xzf $t; mv package ${t%.tgz}; done
```
(Os scripts procuram as fontes em `fontsource-cormorant-garamond-5.3.0` e `fontsource-montserrat-5.3.0`; renomeie as pastas se a versão mudar.)
Fotos de bancos gratuitos (Pexels): baixar com
`curl -o $KN_WORK/fotos/ID.jpg "https://images.pexels.com/photos/ID/pexels-photo-ID.jpeg?auto=compress&cs=tinysrgb&w=1200"`.
Fotos da casa: `fotos/` deste repositório.

## Arquivos
- `content.py` / `content_b.py`: exemplos de conteúdo de uma semana (lista `pieces`, paletas, `REELS_SCENES`).
- `render.py`: gera as peças. `CONTENT=content_b OUTDIR=out_b python3 render.py [ids...]`.
  Modelos: framed, text, fullphoto, closing, storypost, ask, anim_anel, anim_seda, anim_reels.
- `assemble_b.py` + `page_src.html`: montam o quadro de aprovação (artefato) com peças, legendas e textos do site.
- `to_repo.py`: grava mídias em `midia/`, cria `posts/*/post.json` (status "aprovado") e o `index_novo.html` da semana.
- `aniv.py`: exemplo de carrossel especial (1 ano da KN).

## Regras combinadas (resumo)
ATENÇÃO: desde 30/12/2026 vale a grade "uma estrela por dia" de `posts/LEIAME.md`, que prevalece sobre os horários abaixo.
Horários: carrossel/post único 12h30 em dia útil (domingo 19h30); Reels 19h30; story 5 min depois; sábado só stories.
Selo discreto no topo (logo KN + "Katheryne Solange Muniz Nazer – RT" + credenciais), rodapé com @kncasadeintegracao e site.
Legendas terminam com assinatura, slogan e "© 2026 KN Casa de Integração®. Todos os direitos reservados."
Textos autorais, fontes citadas, sem plágio e sem cara de IA. Sem nomes de campanhas de mês colorido.
Publicar só depois de ela aprovar ("pode publicar").

## Tom de fim de ano (pedido da Dra. Katheryne em 16/12/2026)
Da quarta, 16/12, até a semana de 4 a 10/1/2027: tom de esperança, alegria e encontro, dentro de cada tema.
Nada de foco em dor, conflito ou defesa; quando houver frase sobre procurar ajuda, ela fica leve.
Temas propostos: 21–27/12 "Natal e presença: os encontros que aquecem"; 28/12–3/1 "Ano novo com sonhos possíveis"; 4–10/1 "Começar o ano cuidando de si".
Reels sempre com trilha de uso livre embutida (a de 16/12 foi composta pelo Claude: `music.py`, piano suave).

## Estilo claro e arte animada (19/12/2026; nas cores e nos modelos, SUBSTITUÍDO pelo VISUAL VIBRANTE, no fim deste arquivo)
Fotos de banco só com luz do dia e fundo claro, SEM filtro ou degradê escuro por cima. Mais ilustrações próprias, em movimento, na paleta da KN; stories também animados.
Modelo atual: `render_i.py` (modelos photo, art, story, closing, end), `arte.js` (ilustrações: tree, cups, houses, table, letter, people, basket, music, lights, toast, gift, hammock, toys, hug, noel, luz, pulso), `content_i.py` (semana 21 a 27/12) e `assemble_i.py` (quadro).
`FRAME=1 OUTDIR=prev python3 render_i.py` gera só quadros de conferência. Não usar mais os modelos fullphoto, closing e anim_reels do `render.py`, que escurecem a imagem.
Trilhas: `music.py` (piano suave) e `music_festa.py` (sinos e palmas, animada).

## REELS SEMANAL DA KITTY (pedido da Dra. Katheryne em 19/12/2026; vale toda semana e entra na grade)
Toda semana tem um Reels da Kitty falando, além do Reels da Dra. Katheryne (quando ela mandar vídeo; nunca cobrar). Entra no quadro de aprovação de domingo como as outras peças e só vai ao ar depois do "pode publicar".
- Formato fixo: foto parada da Kitty, balão "Ouça o que eu estou pensando…", etiqueta com o tema da semana, etiqueta "Kitty*", asterisco da AAA, marca d'água e legenda na tela. Tudo em `tools/kitty/LEIAME.md`.
- Imagem: alternar as fotos e os recortes de `tools/kitty/skins/recortes/` (e as novas que ela mandar), com cenário claro e ilustrado do tema da semana.
- Texto: escrito por você, dentro do tema da semana, até 800 caracteres, no tom do `falas_2026-12_natal_ano_novo.txt`: adolescente sapeca, frases curtas, ganchos, "AFF…", "DEMOROU…", provoca os "humanos" com carinho. Abre com "Au, au, au! Tá… vou HABLAR!" e fecha com "Por mais carinhos… e petiscos! / Em troca: puladas e LAMBEIJOS! / Barriga à disposição. Que mais? / Tá? Sempre isso! / Au, au, au! / Pateado: Kitty!".
- Voz: sempre a voz A. Receita: `voz_base.py` + `voz_sonhos_2027.py` (frases novas, cada uma transcrita e regravada até sair clara; as frases fixas saem prontas de `frases_prontas.flac` e `frases_prontas.json`, que são o `v1_b.wav` e o `v1.json` dos roteiros) e `monta_sonhos.py` / `sonhos.sh` (vídeo). Modelos para baixar: ver o começo de `voz_menina.py`.
- Publicação: Reels + o mesmo vídeo nos stories, em partes de até 60 s cortadas numa pausa + campo Kitty "habla" no Início do site (a fala nova vai para cima e a anterior vira miniatura). Modelo: posts/2026-12-19-1715-*.
- Horário: sábado, 10h30 (proposto à Dra. Katheryne; seguir o que ela decidir). Exceção: na semana de 28/12 a 3/1, a fala é "Sonhos para 2027", na quinta, 31/12, às 12h30, no lugar do carrossel das 12h30; não criar outra fala nem outra peça nesse horário.

## INÍCIO DO SITE: sempre dois cartões novos por semana (cobrança da Dra. Katheryne em 19/12/2026; prevalece sobre qualquer instrução de manter texto antigo em destaque)
1. "Reflexão da semana" (troca na quarta, com o index_novo). 2. "Texto autoral da semana" (o de sexta). Nenhum texto fica preso no Início: ao entrar o novo, o anterior vai para "Reflexões anteriores", em ordem de data. "Pausa para a esperança" já foi para lá.
Como fazer no index_novo: o cartão do texto autoral novo entra com ` hidden data-agendado="texto-XXX"` (o mesmo marcador do artigo; a ação "revelar" de sexta mostra os dois), e logo depois dele vem o cartão da semana anterior com a classe `rf-velho`, que some sozinho quando o novo aparece. Conferir no navegador os três momentos: agora, quarta e sexta.

## KITTY: "A KATHY INTERPRETA" (pedido da Dra. Katheryne em 19/12/2026)
UMA ÚNICA POSTAGEM (regra de 19/12/2026): no Instagram, a fala da Kitty e a interpretação da Kathy saem sempre no mesmo post, nunca em dois. Como fazer: tools/kitty/LEIAME.md, "NO INSTAGRAM: UMA ÚNICA POSTAGEM".
Toda fala da Kitty leva, na legenda do Instagram e no campo Kitty "habla" do site (embaixo do vídeo), a parte "A KATHY INTERPRETA": a leitura da Dra. Katheryne sobre o que a Kitty disse, na voz dela, curta, com um conceito da psicologia ou da psicanálise em linguagem simples e a fonte citada.
PEÇA INTEIRA OU NADA (cobrança da Dra. Katheryne em 19/12/2026): vídeo, legenda com "A KATHY INTERPRETA" e cartão "Kathy interpreta" no site saem juntos, todos aprovados antes. Se faltar uma parte, avisar ANTES de publicar, nunca depois. Depois de publicar no site, mandar a imagem de como ficou.
Visual no site (pedido dela em 19/12/2026): dois cartões dependentes, na mesma conversa: o da Kitty (claro) e, ligado a ele por patinha + coração (`ki-liga`), o da Kathy (`ki`, rosado, com a foto dela, uma frase da Kitty em destaque e "Com carinho, Kathy"). O texto é psicológico, amoroso, fofinho e autoral. A cada fala nova, os dois cartões trocam juntos.

CORES DO SITE (aprovadas em 19/12/2026): bloco `<style id="tons-vibrantes">` antes do </body>; manter em todo index novo.

## VISUAL VIBRANTE (pedido e aprovado pela Dra. Katheryne em 21/12/2026; vale daqui para a frente, no lugar dos fundos verde-água claros)
Ela achou as peças monocromáticas ("quase o mesmo tom de verdinho"). Modelo: `vibrante/vivo.py` (cores no topo do arquivo; recortes de fotos na mesma pasta).
- Base: petróleo, turquesa, bege e marrom da KN. Alternar com amarelo-sol, coral, laranja, framboesa e rosa. Duas capas seguidas na grade nunca com a mesma cor principal.
- Variar a montagem: foto inteira, recorte com contorno sobre cor, desenho próprio, frase em balões. Título grande em Fraunces 900 + itálico 600.
- Fotos de bancos gratuitos já com cor viva e alegria, sem filtro escuro. Desenhos próprios ricos e em movimento.
- Selo do nome sempre no topo; nas capas de Reels ele fica em y=276, para aparecer na grade (recorte 3:4). Conferir a grade inteira antes de mostrar.
- Kitty mantém o visual próprio dela.
- `vibrante/semana.py`: semana inteira (cartões, Reels, stories) com `arte_v.js` (os desenhos de arte.js em cores vivas). Em $KN_WORK: `arte_v.js`, fontes (mais @fontsource/fraunces@5.2.9 e baloo-2) e fotos com os recortes `_cut.png` (feitos com `cut.py`, rembg). `FRAME=1` gera só quadros. A semana de 21 a 27/12 nesse visual foi aprovada por ela em 21/12; quadro de referência: artefato "Cores novas da KN".

## TRILHAS DOS REELS: BANDA ANIMADA (pedido e aprovado pela Dra. Katheryne em 22/12/2026; vale daqui para a frente)
Ela achou as trilhas antigas "xoxas, tristinhas" e o som sintetizado "robótico". Padrão novo: `music_banda.py` (composição original do Claude tocada com instrumentos gravados do banco GeneralUser GS, de S. Christian Collins; licença v2.0 permite uso comercial).
- Banco: `curl -L -o $KN_WORK/mus/sf/gu.sf2 https://raw.githubusercontent.com/mrbumpy409/GeneralUser-GS/main/GeneralUser-GS.sf2` e `pip install --break-system-packages --no-deps tinysoundfont`. Caminho em $KN_SF2.
- Uso: `python3 music_banda.py saida.wav duracao [festa]` e depois `ffmpeg ... -af loudnorm=I=-14:TP=-1.5:LRA=9`.
- Sempre animada, tom maior, 118 a 128 bpm, com bateria, baixo, violão, piano e melodia (flauta, metais, glockenspiel, cordas). Mude o arranjo a cada semana (tom, andamento, melodia, instrumentos em P), para não repetir a mesma música. "festa" = guizos, só em datas festivas.
- Não usar mais music.py (piano lento) nem music_festa.py. O Reels da Kitty continua só com a voz dela.
- MÚSICAS ESCOLHIDAS POR ELA (pedido de 22/12/2026, vale toda semana): no quadro e na mensagem de domingo, liste cada Reels da semana com dia, horário, tema e o clima de música sugerido. Ela procura e manda os arquivos (mp3) no próprio domingo. Confira a licença (Pixabay Music: uso comercial liberado, sem crédito; outras fontes, conferir uma a uma) e encaixe com ffmpeg (fade de entrada e saída, loudnorm I=-14). Se ela não mandar, use music_banda.py. Feitos assim em 22/12: Reels de 25/12, 00h10, com "Santa Claus Music" (Starostin, Pixabay 277512).
- MÚSICAS MANDADAS ANTES DE DOMINGO: ficam em posts/_musicas/AAAA-MM-DD/ (segunda da semana). Antes de listar as músicas no domingo, olhe essa pasta: use as que já estiverem lá, diga na mensagem que já estão encaixadas e peça só as que faltarem. A lista da semana de 28/12 a 3/1 já foi mandada a ela em 22/12 (artefato "Músicas da semana – 28/12 a 3/1").
- CORES DO SITE: proposta `vibrante/site_cores_alegres.css` (22/12/2026), aprovada pela Dra. Katheryne em 22/12/2026 (teste 3: boas-vindas em verde e ocre, botões clicáveis sempre dourados). Entra como último <style> antes do </body> do index.html e de todo index_novo.

- KITTY + KATHY INTERPRETA (22/12/2026): todo Reels da Kitty vem seguido, no mesmo horário, do carrossel "Kathy interpreta" (ver tools/kitty/LEIAME.md, "REGRA NOVA"). Foto da Kathy: fotos/katheryne-2.jpg.

## VISUAL ORGÂNICO E PUBLICITÁRIO (pedido e aprovado pela Dra. Katheryne em 23/12/2026; vale para TODAS as publicações daqui para a frente)
Ela quer que eu atue como agência de publicidade e artista: fundos não só chapados, com fluidez e movimento. Modelos: `vibrante/experimental.py` (Reels de 23/12, referência) e `vibrante/organico.py` + `render_org.py` (camada aplicada a qualquer peça).
- Fundos: alternar cor sólida com degradês de várias cores que se movem devagar (mesh), textura granulada leve, pontilhados e figuras geométricas flutuando (círculos, triângulos, ondinhas, cruzinhas, meia-lua), sempre nas margens, nunca sobre o texto.
- Desenhos com traço de caneta tremido (filtro rough) e rabiscos que se desenham na tela (círculos em volta de fotos, setas, sublinhados).
- Palavra-chave do título com pincelada de marca-texto que se pinta na hora, ou sublinhado à mão.
- Fotos criativas de bancos gratuitos: vista de cima, mãos, cores fortes; recortes em formas orgânicas (blob), arcos e cápsulas; às vezes em duotone nas cores da KN.
- Etiquetas inclinadas como adesivos, com sombra deslocada.
- Variar a combinação a cada peça: nem tudo em degradê, nem tudo chapado.

## SOM DOS REELS: NATUREZA (pedido da Dra. Katheryne em 23/12/2026; substitui as trilhas de banda até ela pedir outra coisa)
Ela achou as trilhas de music_banda.py "chatas" e pediu sons de natureza, singelos. Use tools/pecas/ambiente.py (mar, brilhos = mar com brilhos, chuva, passaros, riacho, sinos), variando de um Reels para o outro, e troque o áudio com média de volume perto de -22 dB (ffmpeg volumedetect + volume, depois alimiter). Primeiros usos: 23/12 mar; 28/12 pássaros; 30/12 chuva leve; 1/1 mar com brilhos (escolha dela); 4/1 riacho; 6/1 sinos. O Reels da Kitty segue só com a voz dela.


## TUDO PASSA PELA KIKA (padrão pedido pela Dra. Katheryne em 26/12/2026; vale para sempre, no site e no Instagram)
Ela quer controle de tudo: todo contato (agendar, valores, grupos, minicursos, sala de grupos, palestras, parcerias, currículo) passa pela Kika, que registra no e-mail kncasadeintegracao@gmail.com (FormSubmit, já ativado).
- Legendas: nunca escrever o WhatsApp 94977-2000 (Dayana) nem outro número. Fechar com "Para agendar, fale com a KN pelo link da bio." (o link da bio é https://kncasadeintegracao.com/?kika).
- Cartões e imagens: nunca imprimir número de telefone. Usar "Agende pelo link da bio, com a Kika" (ou "fale com a Kika pelo link da bio").
- Site (pedido da Dra. Katheryne em 28/12/2026): todos os números e links do site são os da Kika (55 11 91201-6881). O 2000 (secretaria) fica em dois lugares: na variável AGENDA do script, no fim do formulário de agendamento, e na linha "Secretaria" da aba Contato (ela pediu de volta em 28/12/2026). O script abre o formulário certo conforme o texto do link (agendar/marcar, sala de grupos, NR-1, Psicopedagogia).
- ATENÇÃO: os index_novo de 13/01, 20/01 e 27/01/2027 (status "aguardando") foram feitos sobre uma versão antiga do site, sem o formulário de agendamento da Kika, sem os quadros "Para empresas" (NR-1) e "Psicopedagogia" e ainda com o 2000. Refazer cada um a partir do index.html em vigor antes de mudar para "aprovado".
- Todo index_novo parte SEMPRE do index.html em vigor (ou do próximo aprovado), nunca de uma base antiga.
- Páginas por serviço: cada uma em pasta própria (/avaliacao-neuropsicologica/, /avaliacao-psicodiagnostica/, /psicoterapia/, /orientacao-profissional/, /psicopedagogia/, /nr1-riscos-psicossociais/, /supervisao-e-clinica-escola/ e /grupos-e-minicursos/ (botão na aba Aprender), de 28/12/2026), com botão "Saiba mais" no quadro da aba Atender e linha no sitemap.xml. Os index_novo precisam manter esses botões.
- Política de Privacidade: página /privacidade/ (aprovada em 28/12/2026), com link nos rodapés, nos dois formulários da Kika e embaixo da conversa. Se a Kika passar a pedir outro dado ou usar outro serviço, atualizar o texto. Pedidos sem atendimento iniciado: apagar em até 6 meses.
- Psicopedagogia: serviço ativo no site desde 28/12/2026, sem "Em breve" (pedido dela). A pós dela termina em 5/2/2027: até lá, não a chamar de psicopedagoga nem citar a especialização como concluída.
- Link direto para o formulário: https://kncasadeintegracao.com/?agendar (usado na saudação do WhatsApp da Kika, 91201-6881).

## NADA REPETIDO (cobrança da Dra. Katheryne em 28/12/2026; vale para TODAS as publicações)
- Cada desenho, foto, cena, frase e fala aparece UMA vez. Não reutilizar entre carrossel, Reels e story, nem de uma semana para outra. O caderninho (ARTS.caderno) saiu duas vezes em 28/12 e está proibido; o mesmo vale para passos, calendario, semente, sol, espelho, toast, hug, porta, cha, houses, hammock e lua, já usados.
- Antes de mostrar o quadro da semana: montar uma folha com todas as peças do mês e conferir, lado a lado, desenho por desenho e frase por frase.
- Textos inteligentes, bem-humorados e para cima. Sempre "crianças, adolescentes, adultos e idosos".
- Modelo de arte nova: `vibrante/arte_ter29.js` e `ter29.py` (carrossel de 29/12, aprovado por ela em 28/12).
- Sons: só nos Reels, da natureza, simples e de acordo com a hora (grilinhos nos posts da noite). Carrossel fica sem som.
- TEORIA EM TODA PEÇA, NA DOSAGEM DO MEIO (28/12/2026): cada cartão, cena e legenda tem fundamento de psicologia, psicanálise ou literatura, dito em linguagem leve, POR BAIXO do texto. NÃO citar o tempo inteiro: autores de literatura e psicanálise podem aparecer em alguns cartões (em 29/12 ela manteve João do Rio, Proust e Freud); pesquisas nunca são citadas na arte, só na legenda. A graça continua. "Senão seria folhetim", mas também não é aula. A reflexão da semana no site é texto elaborado, sem piada. Modelo aprovado de legenda: a de 29/12/2026.
- LISTA DE CONFERÊNCIA antes de mostrar a ela: 1) desenho, foto, frase e autor inéditos no mês; 2) fundamento teórico em cada cartão, sem excesso de citação, com fonte conferida; 3) graça e tom para cima; 4) idosos incluídos; 5) finais de legenda diferentes entre si; 6) texto que cabe e nada por cima de letra ou rosto; 7) som da natureza só no Reels; 8) selo, rodapé, assinatura e ©; 9) imagem e legenda mandadas JUNTAS, uma embaixo da outra.
- MEDIDA CERTA (28/12/2026, depois de ela ver o carrossel de 29/12): PELO MENOS DOIS fundamentos teóricos visíveis por carrossel e por Reels (autor de psicanálise, psicologia ou literatura, com a obra em letra pequena), aliados à graça; story também segue a linha. Pesquisas: só na legenda. A LEGENDA EXPLICA o conceito, não pode ser frase de efeito; referências no fim. Tudo coerente com a KN Casa de Integração®. O texto mais robusto é o do site. O carrossel de 29/12 é o modelo.
- CAPAS ALTERNADAS (28/12/2026): a primeira tela dos posts alterna foto criativa de banco gratuito e desenho próprio (e tipografia), sem dois inícios iguais em seguida. Antes de mostrar, montar a VISÃO GERAL DO FEED (grade de 3) e conferir cores e mistura. Desenhos que saíram das capas e estão livres: louca, sofa, cacto, lagarta, bolso.
