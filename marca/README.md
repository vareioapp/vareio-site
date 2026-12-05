# Marca Vareio

Símbolo: um V que também é o "feito" de uma tarefa, subindo até um ponto de meta.
Letreiro "vareio" desenhado em traços (não depende de fonte).

| Cor | Hex | Uso |
|---|---|---|
| Marinho | `#1A2238` | Símbolo e letreiro em fundo claro; fundo do ícone |
| Ciano | `#00B8D9` | Ponto de meta em fundo claro |
| Claro | `#EEF0F6` | Símbolo e letreiro em fundo escuro |
| Ciano claro | `#2ED3F0` | Ponto de meta em fundo escuro |
| Fundo claro | `#F3F4F8` | Fundo sugerido |
| Fundo escuro | `#0C101C` | Fundo sugerido |

Arquivos: `vareio-logo-unido*` (**logo principal**: o V do símbolo é a primeira letra de "vareio"),
`vareio-logo-horizontal*` (símbolo ao lado da palavra, uso secundário), `vareio-logo-vertical*`, `vareio-simbolo*`,
`vareio-letreiro`, `vareio-icone*` (avatar e favicon), versões `-escuro` para fundo escuro e
`-mono-*` para uma cor só. PNGs em `png/` (fundo transparente, exceto os ícones).

Regras: manter em volta do logo uma margem livre igual à altura do ponto ao pé do V dividida
por dois; não trocar as cores, não inclinar, não separar o ponto do V.

Para regenerar os SVG: `python3 gerar_marca.py`.
