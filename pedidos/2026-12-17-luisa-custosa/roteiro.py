"""Pedido: a Luísa, 6 anos, loira, muito custosa, deixando todo mundo doido, principalmente o tio João Pedro."""
import json
import math
from pathlib import Path

TINTA = "#2b3245"
LOIRO = "#f2c94c"
LOIRO2 = "#d9a92e"
PELE = "#f3c6a0"
VESTIDO = "#ef6f9a"
TIO_CAMISA = "#4fa37a"
TIO_CABELO = "#3b2a20"
AMAR = "#f0b73a"
VERM = "#e2554a"
AZUL = "#5aa9e6"
PAREDE = "#fbf3e6"
ESTILO = f'stroke="{TINTA}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'


def svg(corpo, vb="0 0 1000 900"):
    return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg"><g {ESTILO}>{corpo}</g></svg>'


def texto(x, y, t, tam=64, cor=VERM, extra="", fonte="Caveat", peso=600):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{fonte}" font-weight="{peso}" font-size="{tam}" '
            f'fill="{cor}" stroke="none" {extra}>{t}</text>')


def chao(y=820):
    return f'<path d="M0 {y} H1000" fill="none" stroke-width="7"/>'


def brilho(x, y, r=24, extra=""):
    return (f'<path d="M{x} {y - r} q{r * .25} {r * .75} {r} {r} q-{r * .75} {r * .25} -{r} {r} q-{r * .25} -{r * .75} -{r} -{r} '
            f'q{r * .75} -{r * .25} {r} -{r}z" fill="{AMAR}" stroke-width="4" {extra}/>')


def coracao(x, y, s=1.0, cor=VERM, extra=""):
    return (f'<g {extra}><g transform="translate({x} {y}) scale({s})"><path d="M0 60 c-90 -60 -110 -120 -60 -150 c30 -18 55 0 60 25 '
            f'c5 -25 30 -43 60 -25 c50 30 30 90 -60 150z" fill="{cor}" stroke-width="{6 / s:.1f}"/></g></g>')


def luisa(cx, pes, s=1.0, rosto="arteira", bracos="baixo", extra="", objeto=""):
    """Luísa: cabeça grande, maria-chiquinha loira, vestido rosa. (cx, pes) = pés no chão."""
    r = 62 * s
    cy = pes - 290 * s
    chiquinhas = (f'<ellipse cx="{cx - r - 18 * s}" cy="{cy + 10 * s}" rx="{26 * s}" ry="{40 * s}" fill="{LOIRO}" data-balanca="10" data-origem="100% 20%"/>'
                  f'<ellipse cx="{cx + r + 18 * s}" cy="{cy + 10 * s}" rx="{26 * s}" ry="{40 * s}" fill="{LOIRO}" data-balanca="10" data-fase="1.5" data-origem="0% 20%"/>'
                  f'<circle cx="{cx - r + 2 * s}" cy="{cy - 14 * s}" r="{9 * s}" fill="{VESTIDO}"/><circle cx="{cx + r - 2 * s}" cy="{cy - 14 * s}" r="{9 * s}" fill="{VESTIDO}"/>')
    if rosto == "arteira":   # sobrancelha de quem está tramando + sorrisão
        olhos = (f'<path d="M{cx - 30 * s} {cy - 12 * s} l18 8 M{cx + 30 * s} {cy - 12 * s} l-18 8" fill="none"/>'
                 f'<circle cx="{cx - 20 * s}" cy="{cy + 6 * s}" r="6" fill="{TINTA}" stroke="none"/><circle cx="{cx + 20 * s}" cy="{cy + 6 * s}" r="6" fill="{TINTA}" stroke="none"/>')
        boca = f'<path d="M{cx - 24 * s} {cy + 26 * s} q24 26 48 0z" fill="#ffffff"/>'
    elif rosto == "rindo":
        olhos = f'<path d="M{cx - 30 * s} {cy + 4 * s} q10 -12 20 0 M{cx + 10 * s} {cy + 4 * s} q10 -12 20 0" fill="none"/>'
        boca = f'<path d="M{cx - 26 * s} {cy + 22 * s} q26 34 52 0z" fill="#c94a5a"/>'
    else:  # psiu
        olhos = (f'<circle cx="{cx - 20 * s}" cy="{cy + 4 * s}" r="6" fill="{TINTA}" stroke="none"/><circle cx="{cx + 20 * s}" cy="{cy + 4 * s}" r="6" fill="{TINTA}" stroke="none"/>'
                 f'<path d="M{cx + 8 * s} {cy - 14 * s} l20 -6" fill="none"/>')
        boca = f'<circle cx="{cx}" cy="{cy + 30 * s}" r="{7 * s}" fill="#c94a5a"/>'
    bochechas = (f'<circle cx="{cx - 38 * s}" cy="{cy + 22 * s}" r="{10 * s}" fill="#f7a8b8" stroke="none"/>'
                 f'<circle cx="{cx + 38 * s}" cy="{cy + 22 * s}" r="{10 * s}" fill="#f7a8b8" stroke="none"/>')
    topo = cy + r - 6 * s
    vestido = f'<path d="M{cx - 30 * s} {topo} h{60 * s} l{40 * s} {140 * s} h-{140 * s}z" fill="{VESTIDO}"/>'
    pernas = f'<path d="M{cx - 22 * s} {topo + 140 * s} v{pes - topo - 140 * s} M{cx + 22 * s} {topo + 140 * s} v{pes - topo - 140 * s}" stroke-width="{12 * s}" fill="none"/>'
    if bracos == "alto":
        br = f'<path d="M{cx - 30 * s} {topo + 20 * s} l-{55 * s} -{70 * s} M{cx + 30 * s} {topo + 20 * s} l{55 * s} -{70 * s}" stroke-width="{12 * s}" fill="none"/>'
    elif bracos == "psiu":
        br = (f'<path d="M{cx - 30 * s} {topo + 20 * s} l-{30 * s} {80 * s} M{cx + 30 * s} {topo + 20 * s} q{30 * s} {20 * s} -{24 * s} -{38 * s}" stroke-width="{12 * s}" fill="none"/>'
              f'<path d="M{cx + 2 * s} {cy + 46 * s} v-{36 * s}" stroke-width="{10 * s}" fill="none"/>')
    elif bracos == "segura":
        br = f'<path d="M{cx - 30 * s} {topo + 20 * s} l-{30 * s} {80 * s} M{cx + 30 * s} {topo + 20 * s} l{60 * s} {30 * s}" stroke-width="{12 * s}" fill="none"/>'
    else:
        br = f'<path d="M{cx - 30 * s} {topo + 20 * s} l-{30 * s} {80 * s} M{cx + 30 * s} {topo + 20 * s} l{30 * s} {80 * s}" stroke-width="{12 * s}" fill="none"/>'
    franja = f'<path d="M{cx - r} {cy - 2 * s} q{8 * s} -{70 * s} {r} -{64 * s} q{r - 8 * s} -{6 * s} {r} {64 * s} q-{20 * s} -{30 * s} -{50 * s} -{26 * s} q-{30 * s} {14 * s} -{40 * s} 0 q-{20 * s} {14 * s} -{34 * s} {26 * s}z" fill="{LOIRO}"/>'
    return (f'<g {extra}>{pernas}{vestido}{br}{objeto}{chiquinhas}<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PELE}"/>'
            f'{bochechas}{olhos}{boca}{franja}</g>')


def tio(cx, pes, s=1.0, rosto="chocado", bracos="baixo", extra="", bigode=False):
    """Tio João Pedro: cabelo escuro, camiseta verde."""
    r = 52 * s
    cy = pes - 380 * s
    if rosto == "chocado":
        olhos = (f'<circle cx="{cx - 18 * s}" cy="{cy - 2 * s}" r="{11 * s}" fill="#fff"/><circle cx="{cx + 18 * s}" cy="{cy - 2 * s}" r="{11 * s}" fill="#fff"/>'
                 f'<circle cx="{cx - 18 * s}" cy="{cy - 2 * s}" r="4" fill="{TINTA}" stroke="none"/><circle cx="{cx + 18 * s}" cy="{cy - 2 * s}" r="4" fill="{TINTA}" stroke="none"/>')
        boca = f'<ellipse cx="{cx}" cy="{cy + 30 * s}" rx="{11 * s}" ry="{14 * s}" fill="#7a2f2f"/>'
    elif rosto == "cansado":
        olhos = f'<path d="M{cx - 28 * s} {cy} h18 M{cx + 10 * s} {cy} h18" fill="none"/>'
        boca = f'<path d="M{cx - 14 * s} {cy + 28 * s} q14 -8 28 0" fill="none"/>'
    else:  # feliz
        olhos = f'<path d="M{cx - 28 * s} {cy} q9 -10 18 0 M{cx + 10 * s} {cy} q9 -10 18 0" fill="none"/>'
        boca = f'<path d="M{cx - 18 * s} {cy + 22 * s} q18 18 36 0z" fill="#ffffff"/>'
    bg = ""
    if bigode:
        bg = (f'<path d="M{cx - 40 * s} {cy + 26 * s} q20 -24 40 -6 q20 -18 40 6 q-20 -6 -40 4 q-20 -10 -40 -4z" fill="none" stroke="#3a6fd8" stroke-width="{9 * s}" '
              f'data-entra="desenha" data-t="0.3" data-d="0.6"/>'
              f'<circle cx="{cx - 18 * s}" cy="{cy - 2 * s}" r="{22 * s}" fill="none" stroke="#3a6fd8" stroke-width="{7 * s}" data-entra="desenha" data-t="0.8" data-d="0.4"/>'
              f'<circle cx="{cx + 18 * s}" cy="{cy - 2 * s}" r="{22 * s}" fill="none" stroke="#3a6fd8" stroke-width="{7 * s}" data-entra="desenha" data-t="1.0" data-d="0.4"/>')
    topo = cy + r - 6 * s
    br = (f'<path d="M{cx - 50 * s} {topo + 30 * s} l-{60 * s} -{80 * s} M{cx + 50 * s} {topo + 30 * s} l{60 * s} -{80 * s}" stroke-width="{15 * s}" fill="none"/>'
          if bracos == "alto" else
          f'<path d="M{cx - 50 * s} {topo + 30 * s} l-{26 * s} {120 * s} M{cx + 50 * s} {topo + 30 * s} l{26 * s} {120 * s}" stroke-width="{15 * s}" fill="none"/>')
    return (f'<g {extra}><path d="M{cx - 26 * s} {topo + 190 * s} V{pes} M{cx + 26 * s} {topo + 190 * s} V{pes}" stroke-width="{16 * s}" fill="none"/>'
            f'<path d="M{cx - 60 * s} {topo + 195 * s} q-8 -170 {60 * s} -180 q{68 * s} 10 {60 * s} 180z" fill="{TIO_CAMISA}"/>{br}'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PELE}"/>{olhos}{boca}{bg}'
            f'<path d="M{cx - r} {cy - 6 * s} q{6 * s} -{58 * s} {r} -{54 * s} q{r} -{4 * s} {r} {54 * s} q-{30 * s} -{26 * s} -{r} -{20 * s} q-{24 * s} {4 * s} -{r} {20 * s}z" fill="{TIO_CABELO}"/></g>')


def relogio(cx, cy, r, hora, extra=""):
    ang = math.radians(hora * 30 - 90)
    return (f'<g {extra}><circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff"/>'
            f'<path d="M{cx} {cy} l{r * .5 * math.cos(ang):.0f} {r * .5 * math.sin(ang):.0f}" stroke-width="9" fill="none"/>'
            f'<path d="M{cx} {cy} v-{r * .72:.0f}" stroke-width="5" fill="none"/>'
            f'<path d="M{cx - r * .7:.0f} {cy - r * .75:.0f} l-18 -18 M{cx + r * .7:.0f} {cy - r * .75:.0f} l18 -18" stroke-width="12" fill="none"/></g>')


# ---------------------------------------------------------------- cenas
def cena1():
    """Apresentação: a Luísa com uma auréola torta (de anjinho... só que não)."""
    aureola = (f'<g data-entra="cai" data-t="0.6" data-d="0.6"><ellipse cx="520" cy="300" rx="80" ry="20" fill="none" stroke="{AMAR}" stroke-width="12" '
               f'transform="rotate(-14 520 300)" data-balanca="8"/></g>')
    brilhos = "".join(brilho(x, y, r, f'data-entra="pop" data-t="{t}" data-pulsa="0.1"') for x, y, r, t in [(300, 330, 30, 0.9), (720, 380, 24, 1.1), (680, 640, 20, 1.3)])
    return svg(chao(820) + luisa(500, 820, 1.35, "arteira", "baixo", 'data-entra="pop" data-t="0" data-d="0.6"') + aureola + brilhos
               + texto(500, 230, "anjinho? só que não", 70, VERM, 'data-entra="pop" data-t="1.4"'), vb="180 160 640 680")


def cena2():
    """Seis da manhã: em cima da cama, batendo panela."""
    cama = (f'<rect x="250" y="640" width="500" height="90" rx="20" fill="#9fc8ef"/><rect x="250" y="600" width="130" height="60" rx="20" fill="#ffffff"/>'
            f'<path d="M240 590 v230 M760 650 v170" stroke-width="12" fill="none"/>')
    panela = (f'<g data-balanca="16" data-origem="0% 50%"><ellipse cx="640" cy="330" rx="62" ry="40" fill="#b9c2cc"/><path d="M700 330 h60" stroke-width="12" fill="none"/></g>'
              f'<path d="M420 300 l-60 -40" stroke-width="10" fill="none" data-balanca="20" data-origem="100% 100%"/>')
    som = "".join(texto(x, y, "BLÉM!", 64, VERM, f'data-entra="pop" data-t="{t}" data-som="ding"', "Fredoka", 700)
                  for x, y, t in [(780, 260, 0.3), (330, 220, 0.8), (800, 430, 1.3)])
    return svg(chao(820) + cama + relogio(200, 300, 70, 6, 'data-entra="pop" data-t="0" data-balanca="10"')
               + texto(200, 430, "6h", 64, TINTA, 'data-entra="pop" data-t="0.2"', "Fredoka", 700)
               + luisa(510, 640, 1.0, "rindo", "alto", 'data-pulsa="0.03"') + panela + som, vb="100 150 820 690")


def cena3():
    """A parede da sala virou um arco-íris."""
    parede = f'<rect x="80" y="150" width="840" height="560" fill="{PAREDE}" stroke="none"/>'
    cores = [VERM, "#f39c4a", AMAR, "#7bc96f", AZUL, "#9b7ee0"]
    arco = "".join(f'<path d="M{220 + 30 * k} 600 A{260 - 30 * k} {260 - 30 * k} 0 0 1 {740 - 30 * k} 600" fill="none" stroke="{c}" stroke-width="26" '
                   f'data-entra="desenha" data-t="{0.2 + 0.18 * k:.2f}" data-d="0.5"/>' for k, c in enumerate(cores))
    giz = f'<rect x="760" y="560" width="70" height="20" rx="8" fill="{VERM}" transform="rotate(-30 795 570)"/>'
    return svg(parede + arco + chao(820) + luisa(830, 820, .9, "arteira", "segura", 'data-entra="dir" data-t="0" data-d="0.4"', giz)
               + texto(470, 250, "obra de arte!", 70, VERM, 'data-entra="pop" data-t="1.5"'), vb="60 140 900 700")


def cena4():
    """O controle da TV dentro da geladeira."""
    geladeira = (f'<rect x="200" y="170" width="300" height="650" rx="24" fill="#ffffff"/>'
                 f'<path d="M200 400 H500" fill="none"/>'
                 f'<g data-entra="fade" data-t="0.1"><path d="M500 180 l150 -30 v640 l-150 30z" fill="#eef3f7"/></g>'
                 f'<rect x="225" y="430" width="250" height="360" fill="#dff1fb" stroke="none"/><path d="M225 560 H475 M225 680 H475" stroke-width="5" fill="none"/>'
                 f'<rect x="240" y="490" width="60" height="70" rx="10" fill="#f6c84a"/><rect x="400" y="600" width="50" height="80" rx="8" fill="#7bc96f"/>')
    controle = (f'<g data-entra="pop" data-t="0.6" data-som="pop"><rect x="300" y="600" width="70" height="140" rx="14" fill="#2b2b33" transform="rotate(-12 335 670)"/>'
                f'<circle cx="330" cy="625" r="10" fill="{VERM}" stroke="none"/></g>')
    gelo = "".join(f'<path d="M{330 + 30 * k} 590 l-10 -18 m10 18 l12 -16" fill="none" stroke="{AZUL}" stroke-width="5" data-entra="pop" data-t="{0.9 + 0.1 * k:.1f}"/>' for k in range(3))
    return svg(chao(820) + geladeira + controle + gelo + luisa(760, 820, .95, "psiu", "psiu", 'data-entra="dir" data-t="0.2" data-d="0.4"')
               + texto(760, 330, "shhh!", 84, VERM, 'data-entra="pop" data-t="1.2"'), vb="160 120 780 740")


def cena5():
    """O tio João Pedro dormindo no sofá; a Luísa chegando na ponta dos pés com uma canetinha."""
    sofa = (f'<rect x="120" y="560" width="620" height="170" rx="40" fill="#c98f6a"/><rect x="100" y="500" width="90" height="230" rx="30" fill="#b67b57"/>'
            f'<rect x="690" y="500" width="90" height="230" rx="30" fill="#b67b57"/><path d="M160 730 v60 M700 730 v60" stroke-width="12" fill="none"/>')
    tio_dormindo = (f'<g><path d="M260 540 h380 q30 0 30 30 v10 h-410z" fill="{TIO_CAMISA}"/><path d="M640 560 h60 M640 575 h60" stroke-width="14" fill="none"/>'
                    f'<circle cx="220" cy="520" r="52" fill="{PELE}"/><path d="M200 518 h22 M232 518 h22" fill="none"/>'
                    f'<path d="M170 512 q4 -54 50 -52 q46 -2 52 40 q-26 -20 -52 -16 q-26 -2 -50 28z" fill="{TIO_CABELO}"/>'
                    f'<path d="M212 548 q10 6 20 0" fill="none"/></g>')
    zzz = "".join(texto(260 + 40 * k, 430 - 40 * k, "z", 60 + 12 * k, TINTA, f'data-entra="fade" data-t="{0.2 + 0.3 * k:.1f}" data-mover="20,-40"', "Fredoka", 700) for k in range(3))
    caneta = f'<rect x="845" y="360" width="22" height="110" rx="6" fill="#3a6fd8" transform="rotate(30 856 415)"/>'
    return svg(chao(820) + sofa + tio_dormindo + zzz
               + luisa(880, 820, .85, "arteira", "segura", 'data-entra="dir" data-t="0.4" data-d="1.0" data-mover="-40,0"', caneta)
               + texto(560, 330, "tio João Pedro", 66, VERM, 'data-entra="pop" data-t="0.8"'), vb="80 260 920 580")


def cena6():
    """O tio acorda com bigode e óculos de canetinha; a Luísa foge rindo."""
    return svg(chao(840) + tio(380, 840, 1.25, "chocado", "alto", 'data-entra="pop" data-t="0"', bigode=True)
               + luisa(800, 840, .8, "rindo", "alto", 'data-entra="fade" data-t="0.8" data-mover="140,0"')
               + texto(810, 400, "hihihi", 66, VERM, 'data-entra="pop" data-t="1.1"')
               + texto(380, 200, "BIGODE!", 80, "#3a6fd8", 'data-entra="pop" data-t="0.9" data-som="impacto"', "Fredoka", 700), vb="140 140 860 720")


def cena8():
    """Fim do dia: o tio desmaiado no chão; a Luísa ligada no 220."""
    lua = f'<circle cx="840" cy="220" r="60" fill="#f6efc0" data-entra="baixo" data-t="0"/>'
    tio_chao = (f'<g data-entra="fade" data-t="0.1"><path d="M220 790 h300" stroke="{TIO_CAMISA}" stroke-width="70" fill="none"/>'
                f'<path d="M520 780 h120 M520 800 h120" stroke-width="16" fill="none"/>'
                f'<circle cx="170" cy="770" r="50" fill="{PELE}"/><path d="M150 768 h18 M178 768 h18" fill="none"/>'
                f'<path d="M122 760 q4 -50 48 -50 q44 0 48 40 q-24 -18 -48 -14 q-24 0 -48 24z" fill="{TIO_CABELO}"/></g>')
    zzz = "".join(texto(230 + 40 * k, 680 - 40 * k, "z", 56 + 12 * k, TINTA, f'data-entra="fade" data-t="{0.3 + 0.3 * k:.1f}" data-mover="20,-40"', "Fredoka", 700) for k in range(3))
    raio = (f'<path d="M820 360 l-60 120 h50 l-40 110 l110 -150 h-55 l40 -80z" fill="{AMAR}" data-entra="pop" data-t="0.8" data-pulsa="0.1" data-som="impacto"/>')
    return svg(chao(840) + lua + tio_chao + zzz + luisa(620, 840, 1.0, "arteira", "alto", 'data-entra="pop" data-t="0.4"') + raio
               + texto(700, 270, "pronta pra mais!", 66, VERM, 'data-entra="pop" data-t="1.2"'), vb="90 150 860 720")


def cena9():
    """No fim, a Luísa nos ombros do tio, com corações."""
    coracoes = "".join(coracao(x, y, .4, VERM, f'data-entra="pop" data-t="{t}" data-pulsa="0.08"') for x, y, t in [(250, 300, 0.6), (760, 260, 0.8), (720, 520, 1.0)])
    return svg(chao(860) + coracao(500, 560, 2.6, "#fbd3dc", 'data-entra="zoom" data-t="0" data-d="0.5" data-pulsa="0.03"')
               + tio(500, 860, 1.05, "feliz", "alto", 'data-entra="pop" data-t="0.1"')
               + luisa(500, 425, .7, "rindo", "alto", 'data-entra="cai" data-t="0.4" data-d="0.6"')
               + coracoes + texto(500, 120, "todo mundo ama a Luísa", 70, VERM, 'data-entra="pop" data-t="1.2"')
               + '<g data-som="impacto" data-t="0.1"></g>', vb="140 60 720 820")


CENAS = [
    {"fala": "Essa é a *Luísa*: seis anos, cabelinho loiro... e um plano de bagunça por dia.", "visual": {"tipo": "ilustracao", "svg": cena1()}, "pausa": 0.35},
    {"fala": "Às seis da manhã, ela já acordou a *casa inteira*.", "visual": {"tipo": "ilustracao", "svg": cena2()}},
    {"fala": "Depois, pintou a parede da sala de *arco-íris*.", "visual": {"tipo": "ilustracao", "svg": cena3()}},
    {"fala": "Escondeu o controle da TV dentro da *geladeira*.", "visual": {"tipo": "ilustracao", "svg": cena4()}},
    {"fala": "Mas a vítima favorita dela é o *tio João Pedro*.", "visual": {"tipo": "ilustracao", "svg": cena5()}},
    {"fala": "Ele cochilou no sofá... e acordou de *bigode* de canetinha.", "visual": {"tipo": "ilustracao", "svg": cena6()}, "pausa": 0.35},
    {"fala": "Tentou correr atrás dela. O fôlego durou dez *segundos*.", "visual": {"tipo": "numero", "valor": "10", "sufixo": "s"}},
    {"fala": "No fim do dia, a casa toda exausta. E ela? *Pronta* pra mais.", "visual": {"tipo": "ilustracao", "svg": cena8()}},
    {"fala": "Mas quem resiste? Todo mundo *ama* essa custosa.", "visual": {"tipo": "ilustracao", "svg": cena9()}},
]

roteiro = {"titulo": "Luísa, a custosa",
           "legenda_post": "Ela tem seis anos, um sorriso de anjo e um plano de bagunça por dia 😇😈 Força, tio João Pedro! #crianca #sobrinha #familia #humor #infancia",
           "cenas": CENAS}
Path(__file__).with_name("roteiro.json").write_text(json.dumps(roteiro, ensure_ascii=False), encoding="utf-8")
print("ok", len(CENAS), "cenas")
