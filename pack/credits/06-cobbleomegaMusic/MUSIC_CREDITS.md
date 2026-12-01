# MUSIC_CREDITS — trilha sonora do Cobblemon Legacy

**Status geral: NEEDS VERIFICATION.**
Nenhuma faixa deste pacote tem licença de redistribuição confirmada por escrito.

---

## O que precisa ser dito antes de qualquer coisa

As 59 faixas vieram de um resource pack de terceiros, de um mapa de Pokémon.
Os títulos internos não deixam muita dúvida sobre a origem: `twinleaftown`,
`spearpillar`, `dialga`, `deoxys`, `cyrus`, `e4battle`, `champbattle` são nomes
de lugares, personagens e temas de **Pokémon Diamond / Pearl / Platinum**, cuja
trilha é de **Nintendo / Game Freak / The Pokémon Company**, composta por
Junichi Masuda, Go Ichinose e Hitomi Sato.

Isso significa, sem rodeios:

- **Não temos licença** para redistribuir estas faixas. Não é o caso de "ainda
  não verificamos" — é bastante provável que a resposta seja não.
- O fato de outro resource pack já as distribuir **não cria direito nenhum**
  para nós. Ele também não tinha.
- O sistema (CobbleMusic) é nosso e não tem problema nenhum. O que está em
  questão é só o **conteúdo de áudio** que ele toca.

O sistema foi construído de forma que trocar a trilha seja trivial: o
mapeamento faixa → região vive em JSON, e os `.ogg` vivem num resource pack
separado. Trocar por música licenciada é substituir arquivos e reiniciar,
sem tocar em uma linha de Java.

## Caminhos possíveis, se isso virar um problema

1. **Música licenciada ou de domínio público** — existem trilhas
   royalty-free de qualidade para uso em servidor.
2. **Composição própria ou encomendada** — mais caro, e definitivo.
3. **Pack opcional entregue pelo jogador** — o servidor não distribui nada; o
   jogador que já tem o pack ouve a música. Reduz exposição, não a elimina.

Não sou advogado e isto não é orientação jurídica. Se o servidor for público,
tiver doação, loja ou qualquer receita, vale conversar com alguém que seja.

---

## Inventário

| Id interno | Arquivo | Origem provável | Autor | Licença | Redistribuição |
|---|---|---|---|---|---|
| twinleaftown | twinleaf.ogg | Pokémon D/P/Pt — Twinleaf Town | Nintendo / Game Freak | UNKNOWN | **NÃO AUTORIZADA** |
| spearpillar | spearpillar.ogg | Pokémon D/P/Pt — Spear Pillar | Nintendo / Game Freak | UNKNOWN | **NÃO AUTORIZADA** |
| dialga | dialga.ogg | Pokémon D/P/Pt — Dialga/Palkia battle | Nintendo / Game Freak | UNKNOWN | **NÃO AUTORIZADA** |
| deoxys | deoxys.ogg | Pokémon — Deoxys battle | Nintendo / Game Freak | UNKNOWN | **NÃO AUTORIZADA** |
| cyrus | cyrus.ogg | Pokémon D/P/Pt — Cyrus battle | Nintendo / Game Freak | UNKNOWN | **NÃO AUTORIZADA** |
| champbattle | champbattle.ogg | Pokémon — Champion battle | Nintendo / Game Freak | UNKNOWN | **NÃO AUTORIZADA** |
| champtalk | champtalk.ogg | Pokémon — Champion encounter | Nintendo / Game Freak | UNKNOWN | **NÃO AUTORIZADA** |
| e4battle | e4battle.ogg | Pokémon — Elite Four battle | Nintendo / Game Freak | UNKNOWN | **NÃO AUTORIZADA** |
| e4talk, e4s | e4talk.ogg, e4s.ogg | Pokémon — Elite Four | Nintendo / Game Freak | UNKNOWN | **NÃO AUTORIZADA** |
| legendary, trio | legendary.ogg, trio.ogg | Pokémon — legendary encounter | Nintendo / Game Freak | UNKNOWN | **NÃO AUTORIZADA** |
| center, mart, gym, lab, league, vroad | idem | Pokémon — temas de interior | Nintendo / Game Freak | UNKNOWN | **NÃO AUTORIZADA** |
| town2..town11, route1..route12, routes | idem | Pokémon — cidades e rotas | UNKNOWN (pode ser original do mapa) | UNKNOWN | NEEDS VERIFICATION |
| safari, islands, forest, bridge, cave1, cave2, frostridge, frostbyte, lighthouse, celestialpath, riftbendpath, hq, deephq, champcamp, schmegma, intro, itemget, tmget | idem | UNKNOWN — podem ser do autor do mapa | UNKNOWN | UNKNOWN | NEEDS VERIFICATION |

As linhas marcadas `UNKNOWN (pode ser original do mapa)` são as que **valem
investigar primeiro**: nomes como `riftbendpath`, `frostbyte`, `schmegma` e
`champcamp` não correspondem a nada dos jogos oficiais e podem muito bem ser
composições próprias do autor do mapa — que é alguém a quem dá para pedir
permissão.

## Como preencher isto direito

Para cada faixa: descubra o mapa/pack de origem, ache o autor, peça permissão
por escrito, e cole aqui o que ele respondeu com a data. Enquanto a linha disser
UNKNOWN, ela continua sendo UNKNOWN — não mude o status por otimismo.
