# CobbleOmega · Resource Pack do servidor

O pacote que o servidor manda para os jogadores (modelos, interface, Pokémon e as 82 músicas + vozes em `assets/cobbleomega`).

## Como mexer

1. Edite os arquivos dentro de `pack/` (músicas em `pack/assets/cobbleomega/sounds/`, lista de sons em `pack/assets/cobbleomega/sounds.json`).
2. Rode `python build.py`. Ele gera `dist/CobbleOmega-ResourcePack.zip` e mostra o **SHA-1**.
3. Publique o zip como arquivo de uma *Release* no GitHub (o arquivo passa de 100 MB, então não vai dentro do repositório).
4. Rode `python build.py --servidor <link da release>` para atualizar `resource-pack` e `resource-pack-sha1` do servidor (faz backup do `server.properties`).
5. Reinicie o servidor. Com `require-resource-pack=true`, todo mundo baixa o novo ao entrar.

O zip sai sempre igual para o mesmo conteúdo (data fixa nos arquivos), então o hash só muda quando algo muda de verdade.

## Músicas

- Eventos de som: `cobbleomega:<faixa>` (ex.: `cobbleomega:routes`), definidos em `pack/assets/cobbleomega/sounds.json`.
- O servidor (CobbleMusic) escolhe a faixa por região/contexto; o cliente (CobbleMusicClient) toca o evento recebido.
- Formato: `.ogg` (Vorbis), `"stream": true` para músicas longas.
