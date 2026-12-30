# Posts do Instagram da KN

Cada pasta tem um `post.json` com `tipo` (reels, carrossel ou imagem), os arquivos, a `legenda` e o `status`.
Só é publicado o que estiver com `"status": "aprovado"`, depois que a Katheryne aprova.
A chave do Instagram fica no segredo `IG_TOKEN` do GitHub (nunca neste repositório).

## Limpeza e buscadores (28/12/2026)
- `tools/limpeza.py` apaga de `midia/`, todo dia às 4h23, o que foi publicado há mais de 7 dias e não é usado por mais nada. O GitHub Pages aceita até 1 GB.
- `tools/cabecalho.py` põe no `index.html` o título, a descrição e a ficha da clínica. O robô já faz isso ao trocar a página; quem alterar o `index.html` diretamente deve rodar `python3 tools/cabecalho.py` antes de publicar.
- As pastas `posts/` e `tools/` não são publicadas no site (`_config.yml`); `midia/` precisa continuar pública para o Instagram.

## Grade "uma estrela por dia" (aprovada pela Dra. Katheryne em 30/12/2026; prevalece sobre qualquer grade anterior)
- Uma publicação não pode ofuscar a outra: uma só peça de destaque por dia.
- Segunda 12h30: carrossel que abre o tema. Terça 12h30: carrossel prático. Quarta 19h30: Reels (reflexão no site 19h29).
- Quinta 12h30: SÓ a Kitty (Reels da Kitty, "Kathy interpreta" e os stories da Kitty). Nada depois disso.
- Sexta 19h30, EM TESTE a partir de 8/1/2027 (antes 12h30): carrossel leve (texto dela no site 19h29). As pastas de janeiro mantêm "1230" no nome; vale o `agendar_para`. Comparar com as sextas de 12h30 no relatório do começo de fevereiro. Sábado 12h30: carrossel especial, só quando valer a pena, além dos stories de pergunta (10h30) e de agendamento (17h). Domingo 19h30: carrossel para guardar.
- Todo index_novo tem de levar o bloco inteiro da Kika igual ao do index.html atual (inclui `mail`, `ev`, `origem` e o atalho ?agendar). Em 30/12/2026, as versões de 13, 20 e 27/1 estavam sem essas funções e os botões não respondiam; já corrigido. Testar no navegador antes de agendar.
- Vídeo gravado por ela é a estrela do dia; a peça daquele dia vai para a reserva. Post especial de data também ocupa o lugar da peça do dia.
- Story de segunda, 19h30 (aprovado em 30/12/2026): "Boa noite, segunda-feira!", uma pergunta ou frase curta e bem-humorada sobre o tema da semana, com desenho próprio animado, dois autores conferidos, sem som, sem repetir desenho, frase nem autor do mês. Modelo: `tools/pecas/vibrante/stories_segunda.py`; mídias em `midia/2027-01-stories-segunda/`.
- Nada de story que só avisa "post novo". Ficam o de segunda, os da Kitty, os de sábado e os de datas especiais.
- `"status": "reserva"`: peça pronta e guardada; o robô não publica. Usar em fevereiro, com a aprovação dela, no tema em que couber. `"suspenso"`: não sai.
