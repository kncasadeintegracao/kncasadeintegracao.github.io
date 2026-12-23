# Modelo "A Kitty fala" (foto aprovada pela Dra. Katheryne em 19/12/2026)
Usar toda vez que a Kitty precisar dizer alguma coisa: foto parada, balão de gibi, voz da Kitty, legenda, etiqueta "Kitty*" e asterisco. Muda a foto, o balão e o texto; o resto fica igual.
`python3 tools/kitty/kitty.py falas.txt --saida Kitty_tema --voz travessa --foto foto.jpg --balao "Ouça o que eu|estou pensando…"` (uma fala curta por linha; `--so-foto` gera só a capa).
Fontes do selo: preparar como em `tools/pecas/README.md` e rodar com `KITTY_FONTES=$KN_WORK/fonts`.
- Voz escolhida por ela: a 1 (`travessa`, padrão), com mais pausas. Marcas no texto: mudar de linha = pausa; reticências = pausa média; `/` = pausa curta; `//` = pausa longa. As barras não aparecem na legenda.
- Asterisco: "*Kitty faz parte da KN Casa de Integração® e é cão de Atividade Assistida por Animais (AAA)." Nunca "cão de serviço".
- Pronúncia: Kitty = "QUÍ-tchi" (força no "qui"); Kathy = "CÁ-tchi". Kitty sempre no feminino.
- Foto da Kitty com fundo claro ou iluminado, de frente, com a cabeça no terço de cima; conferir se balão, etiqueta e legenda não cobrem o rosto.
- Texto escrito ou aprovado pela Dra. Katheryne, até 800 caracteres. Nada vai ao ar sem o "pode publicar".
- Quadro semanal (pedido da Dra. Katheryne em 19/12/2026): a cada fala mudam o fundo, a temática e a etiqueta de tema (`--tema "Natal e|Ano Novo"`), para a pessoa saber do que a Kitty vai falar. Balão, voz, asterisco e marca d'água são sempre os mesmos.
- Ritmo pedido pela Dra. Katheryne (19/12/2026): fala mais devagar e pausada; texto de até uns 450 caracteres, para caber em 60 s (limite do story). Usar `--ritmo .86 --pausas .95` e conferir antes com `--so-audio`.
- VOZ ATUAL (19/12/2026): a Dra. Katheryne reprovou a voz do `kitty.py` (soava artificial) e escolheu a voz A, do `voz_menina.py`: menina de uns 12 anos, clara, pausada, sapeca. Sem "au au". Usar sempre esta; `kitty.py` fica só para o visual, e `monta_reels.py` junta tudo. Reels pode passar de 60 s; o story é dividido em duas partes, cortando numa pausa.
- SKINS: `skins/` guarda o recorte da Kitty (máscara, feita com o modelo isnet-general-use do rembg), a foto com cenário novo e o roteiro que a monta (`skin_ano_novo.py`). Para outra skin, trocar o cenário e os acessórios em SVG; nunca mudar a pose nem a expressão dela. Novas fotos enviadas pela Dra. Katheryne: recortar do mesmo jeito.
- Recortes (fotos enviadas em 19/12/2026, só a Kitty, sem o fundo): sorriso_laco, lingua_fora, seria (AFF e perguntas), perfil_feliz (férias e passeio; usada em skin_ferias.py), risada, preguica (descanso), aff (olhar de lado). Limpar restos de guia e banco do carro ao montar.
- Recortes novos (19/12/2026, já clareados): culpada (olhar de lado, de quem aprontou; ótima para "Eu não fiz NADA… QUASE!"), pidona, olhar_doce (pede petisco), santinha (cara de santa). Corpo inteiro, vistos de cima: usar largura de 380 a 460 no carrossel.

## PERSONALIDADE DA KITTY (Dra. Katheryne, 19/12/2026; vale para todo texto dela)
Irônica, brincalhona, esperta, engraçada e bagunceira. Nunca é boazinha de verdade: quando diz que se comporta, que fica quietinha ou que não mexeu em nada, o "QUASE!" quer dizer NUNCA. Cada texto precisa de pelo menos dois ou três desses momentos, marcados com pausa antes, MAIÚSCULAS e um "AFF…" ou "DEMOROU…" depois: ela afirma com cara de santa, pausa, e se entrega. Por baixo da bagunça está o afeto: ela gosta da presença, da interação; o presente dela é estar junto.
Ordem fixa: 1) a Kitty habla; 2) a Kathy interpreta, sempre depois, a partir de uma frase irônica da própria Kitty em destaque, mostrando o que há de carinho na bagunça. Nunca interpretar ao pé da letra (erro de 19/12: ler "quietinha… QUASE!" como se ela fosse calma).

## REGRA NOVA (Dra. Katheryne, 22/12/2026; substitui a "única postagem" abaixo): REELS DA KITTY + CARROSSEL "KATHY INTERPRETA" LOGO EM SEGUIDA
O carrossel "Kathy interpreta" de 19/12 teve 325 visualizações, contra 62 do Reels da Kitty. Por isso, TODA vez que sair um Reels da Kitty com a voz dela, sai logo em seguida (mesmo horário, pasta -2-carrossel-kathy-interpreta, depois do -1-reels) um carrossel misto no mesmo tema, com `kitty_e_kathy.py`: capa "Kathy interpreta / O que a Kitty quis dizer", telas da Kitty (frase dela em balão + recorte) alternando com telas da Kathy, e cartão final. Bem lúdico, com mote que chame a atenção.
- Foto da Kathy: sempre fotos/katheryne-2.jpg (a do gato atrás), em "foto_kathy". Grafia: sempre "Kitty" e "Kathy".
- Varie a cada vez: fundos (fundo_kitty, fundo_kathy), recortes e poses da Kitty, foto da capa (kitty_capa). Modelos: kitty_e_kathy_natal_ano_novo.json (19/12: verde e rosa) e kitty_e_kathy_sonhos_2027.json (31/12: amarelo e verde-água).
- Legenda: "KATHY INTERPRETA / O que a Kitty quis dizer…", a leitura da Kathy com a fonte, "O vídeo da Kitty está no post anterior. Ligue o som!", pergunta, fechamento padrão e asterisco da AAA.

## (ANTIGA) NO INSTAGRAM: UMA ÚNICA POSTAGEM (Dra. Katheryne, 19/12/2026)
A Kitty habla e a Kathy interpreta SEMPRE no mesmo post, nunca em dois. Dois formatos:
1) Reels (o semanal): a Kitty fala de uma vez, sem ser picotada; a Kathy entra UMA vez só, no meio, quando a Kitty a chama ("E o plano da minha mãe? Fala, mãe!"), por uns 11 s; depois a Kitty volta e fecha. `kitty_kathy_reels.py` + json como `kitty_kathy_sonhos_2027.json`.
   HISTÓRIA COMPLETA, sempre nesta ordem (correção da Dra. Katheryne, 19/12/2026): abertura fixa; o problema dos humanos; o plano da Kitty (com os QUASE/AFF); o da mãe dela (tela da Kathy); o de vocês (pergunta para quem assiste); fecho fixo. Nunca deixar uma pergunta da história sem resposta.
   ASSINATURA, SEMPRE A MESMA E SEMPRE POR ÚLTIMO: "Au, au, au! / Pateado: Kitty!", com o balão virando "Pateado: Kitty" e a patinha (ver monta_sonhos.py). Nada entra depois da assinatura.
   Pausas de .4 a .75 s; mais do que isso soa entrecortado.
   ANTES DE MANDAR: reler este arquivo e conferir história, assinatura, pausas e postagem única, para ela não ter de pedir de novo.
2) Carrossel misto (datas especiais): `kitty_e_kathy.py`, descrito no fim deste arquivo.
A legenda leva a fala da Kitty e, abaixo, "KATHY INTERPRETA" com o texto completo. No site, continuam os dois cartões (Kitty e Kathy), que trocam juntos e apontam para o mesmo post (os dois com o mesmo marcador IG). Só o vídeo de 19/12 ficou em dois posts, porque já estava no ar.

TROCA NO SITE: a fala nova entra em `<div class="kh-nova" hidden data-agendado="kitty-XXX">` antes de `kh-velha`; a ação "revelar" mostra a nova e a antiga some (a miniatura dela fica em "Falas anteriores"). ATENÇÃO: o index da semana de 28/12 (troca em 30/12) tem de manter o bloco `kitty-sonhos` ainda escondido, porque ele só é revelado em 31/12, às 12h29.

## Carrossel misto "Kitty & Kathy" (aprovado pela Dra. Katheryne em 19/12/2026)
A Kitty fala (tela verde, recorte dela) e a Kathy responde (tela rosa, foto redonda), alternando. Serve para datas especiais e é o visual preferido do "Kathy interpreta".
`python3 kitty_e_kathy.py conteudo.json pasta_saida`. Modelos: `kitty_e_kathy_feliz_natal.json` (25/12, 12h30) e `kitty_e_kathy_natal_ano_novo.json`.
Variar fotos e falas a cada peça. Recortes que terminam retos na lateral entram com largura 1080.

## FOTOS NOVAS DA KITTY (enviadas pela Dra. Katheryne em 23/12/2026, para variar nos posts)
Recortes já limpos em skins/recortes/ (fundo tirado, pelo levemente clareado): sorriso_gravata, sorriso_gravata2, risada_de_lado, olhar_doce_gravata, boca_aberta_de_lado (corpo inteiro, sentada, gravatinha vermelha de bolinhas e florzinha de strass na cabeça); cabisbaixa_flor e envergonhada_flor (cabeça baixa, cara de culpada: ótimas para "QUASE!"); olhando_pra_cima (de baixo para cima, cara de pidona); pidona_de_perto e lingua_pidona (bem de perto, olhão); rosto_lingua, rosto_lingua_laco, rosto_de_lado, rosto_perfil (só o rosto, no carro). Fotos inteiras (com fundo, para cartões de foto e bastidores) em skins/fotos_2026-12-23/: carro_laco, carro_lingua, carro_sol, carro_sol2, de_perto_lingua, de_perto_olhar, de_cima_peitoral. Usar e variar a cada semana; não repetir a mesma pose duas semanas seguidas.

## SOM DE FUNDO NA FALA DA KITTY (aprovado pela Dra. Katheryne em 23/12/2026)
A partir da fala de 7/1/2027, a voz da Kitty sai com um som de natureza bem baixinho ao fundo (passarinhos de tools/pecas/ambiente.py, a -16 dB, misturados com amix normalize=0), sempre com a voz dela em primeiro plano. Pode variar o som de fundo a cada semana (passarinhos, riacho, mar), sem nunca abafar a voz.
