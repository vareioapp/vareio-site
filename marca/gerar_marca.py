#!/usr/bin/env python3
"""Gera os arquivos da marca Vareio (SVG). Rode: python3 gerar_marca.py
O letreiro é desenhado em traços (não depende de fonte instalada)."""
MARINHO, CIANO, CLARO, CIANO_ESC, FUNDO_ESC, FUNDO_CLARO = \
    "#1A2238", "#00B8D9", "#EEF0F6", "#2ED3F0", "#0C101C", "#F3F4F8"

def simbolo(traco, ponto):
    return (f'<path d="M13 20 L29 49 L49 17" fill="none" stroke="{traco}" stroke-width="9" '
            f'stroke-linecap="round" stroke-linejoin="round"/><circle cx="55" cy="9" r="5" fill="{ponto}"/>')

def letreiro(cor, pingo):
    # caixa: x 0..260, linha de base y=60, altura-x de 20 a 60
    return (f'<g fill="none" stroke="{cor}" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M5 20 L20 60 L35 20"/>'                       # v
            '<circle cx="71" cy="40" r="20"/><path d="M91 20 V60"/>'  # a
            '<path d="M111 60 V20 M111 38 Q111 20 129 20"/>'          # r
            '<path d="M143 40 H183 A20 20 0 1 0 178.3 52.9"/>'        # e
            '<path d="M203 22 V60"/>'                                 # i
            '<circle cx="241" cy="40" r="20"/>'                       # o
            f'</g><circle cx="203" cy="4" r="5.2" fill="{pingo}"/>')

def letreiro_unido(cor, ponto):
    """Letreiro em que o V é o próprio símbolo (V que conclui + ponto de meta)."""
    return (f'<g fill="none" stroke="{cor}" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M5 20 L27 60 L54.6 15.9"/>'                     # V do símbolo
            '<g transform="translate(16 0)">'
            '<circle cx="71" cy="40" r="20"/><path d="M91 20 V60"/>'
            '<path d="M111 60 V20 M111 38 Q111 20 129 20"/>'
            '<path d="M143 40 H183 A20 20 0 1 0 178.3 52.9"/>'
            '<path d="M203 22 V60"/>'
            '<circle cx="241" cy="40" r="20"/></g>'
            f'</g><circle cx="219" cy="4" r="5.2" fill="{cor}"/>'
            f'<circle cx="63.4" cy="4.6" r="6.4" fill="{ponto}"/>')

def svg(nome, w, h, corpo, fundo=None, raio=0):
    bg = f'<rect width="{w}" height="{h}" rx="{raio}" fill="{fundo}"/>' if fundo else ""
    open(nome, "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Vareio">{bg}{corpo}</svg>\n')
    print(nome)

def horizontal(traco, ponto, texto):
    return (f'<g transform="translate(8 8)">{simbolo(traco, ponto)}</g>'
            f'<g transform="translate(84 19) scale(0.72)">{letreiro(texto, texto)}</g>')

def vertical(traco, ponto, texto):
    return (f'<g transform="translate(58 8) scale(1.5)">{simbolo(traco, ponto)}</g>'
            f'<g transform="translate(16 124) scale(0.72)">{letreiro(texto, texto)}</g>')

for sufixo, traco, ponto, fundo in (("", MARINHO, CIANO, None), ("-escuro", CLARO, CIANO_ESC, None),
                                    ("-fundo-claro", MARINHO, CIANO, FUNDO_CLARO),
                                    ("-fundo-escuro", CLARO, CIANO_ESC, FUNDO_ESC)):
    svg(f"vareio-simbolo{sufixo}.svg", 64, 64, simbolo(traco, ponto), fundo)
    svg(f"vareio-logo-horizontal{sufixo}.svg", 288, 80, horizontal(traco, ponto, traco), fundo)
    svg(f"vareio-logo-vertical{sufixo}.svg", 220, 184, vertical(traco, ponto, traco), fundo)
svg("vareio-letreiro.svg", 270, 70, f'<g transform="translate(2 4)">{letreiro(MARINHO, CIANO)}</g>')
svg("vareio-simbolo-mono-preto.svg", 64, 64, simbolo("#000000", "#000000"))
svg("vareio-simbolo-mono-branco.svg", 64, 64, simbolo("#FFFFFF", "#FFFFFF"))
# ícone quadrado (avatar de rede social, favicon): símbolo centrado em fundo marinho
icone = f'<g transform="translate(85 112) scale(5)">{simbolo(CLARO, CIANO_ESC)}</g>'
svg("vareio-icone.svg", 512, 512, icone, MARINHO, 112)
svg("vareio-icone-quadrado.svg", 512, 512, icone, MARINHO, 0)
svg("vareio-logo-unido.svg", 290, 78, f'<g transform="translate(4 8)">{letreiro_unido(MARINHO, CIANO)}</g>')
svg("vareio-logo-unido-escuro.svg", 290, 78, f'<g transform="translate(4 8)">{letreiro_unido(CLARO, CIANO_ESC)}</g>')
