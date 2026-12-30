# Posts do Instagram da KN

Cada pasta tem um `post.json` com `tipo` (reels, carrossel ou imagem), os arquivos, a `legenda` e o `status`.
Só é publicado o que estiver com `"status": "aprovado"`, depois que a Katheryne aprova.
A chave do Instagram fica no segredo `IG_TOKEN` do GitHub (nunca neste repositório).

## Limpeza e buscadores (28/12/2026)
- `tools/limpeza.py` apaga de `midia/`, todo dia às 4h23, o que foi publicado há mais de 7 dias e não é usado por mais nada. O GitHub Pages aceita até 1 GB.
- `tools/cabecalho.py` põe no `index.html` o título, a descrição e a ficha da clínica. O robô já faz isso ao trocar a página; quem alterar o `index.html` diretamente deve rodar `python3 tools/cabecalho.py` antes de publicar.
- As pastas `posts/` e `tools/` não são publicadas no site (`_config.yml`); `midia/` precisa continuar pública para o Instagram.

## Regra da quinta (pedido da Dra. Katheryne em 30/12/2026; prevalece sobre grades anteriores)
- Quinta-feira é só da Kitty: Reels da Kitty, "Kathy interpreta" e os stories da Kitty. Nenhum outro carrossel, Reels ou story nesse dia.
- Uma publicação não pode ofuscar a outra: não pôr duas peças de destaque no mesmo dia.
- `"status": "reserva"` ou `"suspenso"`: o robô não publica; esperar a nova data aprovada por ela.
