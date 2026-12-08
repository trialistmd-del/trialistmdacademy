"""Cover illustrations for the 39 library modules, in the Academy style (720 x 220, chocolate strokes,
ivory panels, orange / teal / lavender / gold / sage accents). Each volume gets a motif matched to its design.
Used by build_library.py; writes ../public/library/covers/<id>.svg."""
import math

CHOC, IVORY, ORANGE, TEAL, LAV, GOLD, SAGE, GREY, ROSE = '#493426', '#FFF8F5', '#E97832', '#286D70', '#7760D8', '#F3D17C', '#A8D6B9', '#8299A6', '#F4B5AD'
BG = {'onc': '#F9D9D4', 'non': '#E4DEFA', 'reg': '#CFE3E3'}


def panel(x, y, w, h, fill=IVORY, r=14):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'


def person(x, y, s=1.0, fill=GOLD):
    return (f'<circle cx="{x}" cy="{y - 18 * s:.1f}" r="{9 * s:.1f}" fill="{fill}"/>'
            f'<path d="M{x - 13 * s:.1f} {y + 14 * s:.1f} q0 -20 {13 * s:.1f} -22 q{13 * s:.1f} 2 {13 * s:.1f} 22 z" fill="{fill}"/>')


def arrow(x1, y1, x2, y2, color=ORANGE, w=4):
    a = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - 13 * math.cos(a - 0.5), y2 - 13 * math.sin(a - 0.5)
    hx2, hy2 = x2 - 13 * math.cos(a + 0.5), y2 - 13 * math.sin(a + 0.5)
    return (f'<path d="M{x1} {y1} L{x2:.1f} {y2:.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{hx1:.1f} {hy1:.1f} L{x2:.1f} {y2:.1f} L{hx2:.1f} {hy2:.1f}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def pill(x, y, c1=ORANGE, c2=IVORY, rot=0):
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x - 26}" y="{y - 11}" width="52" height="22" rx="11" fill="{c2}"/>'
            f'<path d="M{x} {y - 11} h-15 a11 11 0 0 0 0 22 h15 z" fill="{c1}"/></g>')


def km(x, y, w, h, gap=1.0):
    a = f'M{x} {y + 6} H{x + w * .18} V{y + h * .25} H{x + w * .38} V{y + h * .42} H{x + w * .6} V{y + h * .55} H{x + w}'
    b = f'M{x} {y + 6} H{x + w * .12} V{y + h * (.25 + .2 * gap)} H{x + w * .3} V{y + h * (.45 + .25 * gap)} H{x + w * .55} V{y + h * (.6 + .25 * gap)} H{x + w}'
    return (f'<path d="M{x} {y} V{y + h} H{x + w}" fill="none"/><path d="{a}" stroke="{TEAL}" stroke-width="3" fill="none"/>'
            f'<path d="{b}" stroke="{ORANGE}" stroke-width="3" fill="none"/>')


def dots(x, y, n, color, cols=3, step=18, r=6):
    return ''.join(f'<circle cx="{x + (i % cols) * step}" cy="{y + (i // cols) * step}" r="{r}" fill="{color}"/>' for i in range(n))


def gauge(x, y, r, frac, color=ORANGE):
    a = math.pi * (1 - frac)
    return (f'<path d="M{x - r} {y} A{r} {r} 0 0 1 {x + r} {y}" fill="{IVORY}"/>'
            f'<path d="M{x - r} {y} A{r} {r} 0 0 1 {x + r} {y}" fill="none" stroke-width="10" stroke="{SAGE}"/>'
            f'<path d="M{x} {y} L{x + (r - 14) * math.cos(a):.1f} {y - (r - 14) * math.sin(a):.1f}" stroke="{color}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y}" r="7" fill="{CHOC}"/>')


def forest(x, y, rows, margin_x=None):
    out = f'<path d="M{x + 100} {y - 8} V{y + len(rows) * 30 + 2}" stroke="{GREY}" stroke-dasharray="5 5"/>'
    if margin_x:
        out += f'<path d="M{x + margin_x} {y - 8} V{y + len(rows) * 30 + 2}" stroke="{ORANGE}" stroke-width="3"/>'
    for i, (lo, mid, hi, c) in enumerate(rows):
        yy = y + i * 30 + 6
        out += f'<path d="M{x + lo} {yy} H{x + hi}" stroke="{CHOC}" stroke-width="3"/><rect x="{x + mid - 7}" y="{yy - 7}" width="14" height="14" fill="{c}"/>'
    return out


def stairs(x, y, n, w=44, h=22, fill=SAGE, top=ORANGE):
    out = ''
    for i in range(n):
        out += f'<rect x="{x + i * w}" y="{y - (i + 1) * h}" width="{w - 6}" height="{(i + 1) * h}" rx="6" fill="{top if i == n - 1 else fill}"/>'
    return out


# ---------- motifs ----------
def m_microdose(s):
    return (panel(60, 40, 180, 140) + f'<path d="M150 70 q-30 40 0 70 q30 -30 0 -70 z" fill="{ORANGE}"/>'
            + arrow(270, 110, 350, 110) + panel(380, 40, 280, 140)
            + ''.join(f'<circle cx="{520}" cy="110" r="{r}" fill="none" stroke="{TEAL}" stroke-width="3" opacity="{o}"/>' for r, o in ((18, 1), (36, .7), (54, .4)))
            + f'<circle cx="520" cy="110" r="8" fill="{LAV}"/>')


def m_escalation(s):
    return panel(60, 30, 600, 160) + stairs(110, 170, 6) + ''.join(dots(116 + i * 44, 52, 3, TEAL if i < 5 else ORANGE, cols=3, step=11, r=4) for i in range(6)) \
        + f'<path d="M110 72 H372" stroke="{GREY}" stroke-dasharray="5 5"/>' + person(560, 118, 1.3, GOLD) + person(610, 118, 1.3, ROSE) + person(585, 160, 1.3, LAV)


def m_model(s):
    pts = ' '.join(f'{90 + i * 24:.0f},{170 - 130 / (1 + math.exp(-(i - 10) / 2.4)):.0f}' for i in range(22))
    return (panel(60, 30, 600, 160) + f'<path d="M90 40 V170 H620" fill="none"/>'
            + f'<polyline points="{pts}" fill="none" stroke="{TEAL}" stroke-width="4"/>'
            + f'<path d="M90 118 H620" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 6"/>'
            + ''.join(f'<circle cx="{c}" cy="{v}" r="7" fill="{LAV}"/>' for c, v in ((186, 158), (258, 140), (330, 118), (354, 116))))


def m_expansion(s):
    out = panel(60, 30, 600, 160) + stairs(100, 160, 4, w=34, h=20)
    for i, c in enumerate((TEAL, LAV, GOLD, SAGE)):
        y = 58 + i * 34
        out += arrow(260, 110, 360, y, ORANGE, 3) + panel(370, y - 13, 260, 26, c, 13)
    return out


def m_simon(s):
    return (panel(60, 30, 600, 160) + dots(100, 70, 9, SAGE, cols=3) + arrow(170, 90, 240, 90)
            + f'<rect x="250" y="50" width="22" height="90" rx="6" fill="{ORANGE}"/>' + arrow(290, 90, 350, 90)
            + dots(370, 60, 15, TEAL, cols=5) + arrow(470, 90, 530, 90)
            + f'<circle cx="590" cy="90" r="36" fill="{GOLD}"/><path d="M572 90 l12 12 l24 -26" fill="none" stroke="{CHOC}" stroke-width="5"/>')


def m_basket(s):
    out = panel(60, 30, 600, 160)
    for i, c in enumerate((ROSE, LAV, SAGE, GOLD, TEAL)):
        x = 110 + i * 112
        out += f'<path d="M{x - 40} 110 h80 l-12 54 h-56 z" fill="{c}"/><path d="M{x - 30} 110 q30 -46 60 0" fill="none" stroke-width="3"/>'
        out += f'<circle cx="{x}" cy="138" r="9" fill="{ORANGE}"/>'
    return out


def m_umbrella(s):
    out = panel(60, 30, 600, 160) + f'<path d="M180 110 Q180 40 300 40 Q420 40 420 110 Q390 92 360 110 Q330 92 300 110 Q270 92 240 110 Q210 92 180 110 z" fill="{TEAL}"/>'
    out += f'<path d="M300 110 V168 q0 12 -12 12" fill="none" stroke-width="4"/>'
    for i, c in enumerate((ROSE, LAV, GOLD, SAGE)):
        out += arrow(440, 100, 520, 52 + i * 34, ORANGE, 3) + f'<circle cx="560" cy="{52 + i * 34}" r="14" fill="{c}"/>' + pill(612, 52 + i * 34, c)
    return out


def m_platform(s):
    out = panel(60, 30, 600, 160) + f'<path d="M90 110 H630" stroke="{CHOC}" stroke-width="5"/>'
    for i, (x, c, up) in enumerate(((150, TEAL, 1), (250, LAV, -1), (350, GOLD, 1), (450, SAGE, -1), (550, ROSE, 1))):
        y = 110 - up * 50
        out += f'<path d="M{x} 110 V{y}" stroke="{c}" stroke-width="6"/><circle cx="{x}" cy="{y}" r="16" fill="{c}"/>'
        if i in (1, 3):
            out += f'<path d="M{x - 10} {y - 10} l20 20 M{x + 10} {y - 10} l-20 20" stroke="{CHOC}" stroke-width="4"/>'
    return out


def m_seamless(s):
    return (panel(60, 30, 600, 160) + panel(90, 70, 180, 80, SAGE) + panel(290, 50, 330, 120, TEAL)
            + f'<path d="M270 110 H300" stroke="{ORANGE}" stroke-width="6"/>' + arrow(110, 110, 600, 110, ORANGE, 5)
            + dots(120, 86, 6, IVORY, cols=3, step=16, r=5) + dots(330, 70, 24, IVORY, cols=8, step=18, r=5))


def m_rct(s):
    return (panel(60, 30, 260, 160) + person(110, 118, 1.4, GOLD) + f'<path d="M140 110 C190 110 190 60 240 60 M140 110 C190 110 190 160 240 160" fill="none" stroke-width="3"/>'
            + f'<circle cx="262" cy="60" r="16" fill="{TEAL}"/><circle cx="262" cy="160" r="16" fill="{ORANGE}"/>'
            + panel(350, 30, 310, 160) + km(375, 50, 260, 120))


def m_mams(s):
    out = panel(60, 30, 600, 160) + f'<circle cx="110" cy="110" r="24" fill="{GOLD}"/>'
    for i, (c, stop) in enumerate(((TEAL, 640), (LAV, 330), (SAGE, 640), (ROSE, 460))):
        y = 52 + i * 39
        out += f'<path d="M134 110 C180 110 180 {y} 220 {y} H{stop}" fill="none" stroke="{c}" stroke-width="6"/>'
        if stop < 600:
            out += f'<path d="M{stop - 9} {y - 9} l18 18 M{stop + 9} {y - 9} l-18 18" stroke="{CHOC}" stroke-width="4"/>'
    out += ''.join(f'<path d="M{x} 40 V180" stroke="{GREY}" stroke-dasharray="5 5"/>' for x in (330, 460))
    return out


def m_ni(s):
    return panel(60, 30, 600, 160) + forest(200, 66, [(60, 110, 160, TEAL), (40, 95, 150, LAV), (70, 130, 230, ROSE)], margin_x=190) \
        + f'<path d="M90 180 H660" fill="none"/>' + pill(130, 110, ORANGE, IVORY, -20) + pill(600, 110, TEAL, IVORY, 20)


def m_registry(s):
    out = panel(60, 30, 600, 160)
    for i in range(3):
        x = 120 + i * 70
        out += f'<path d="M{x - 26} 70 v70 a26 9 0 0 0 52 0 v-70" fill="{TEAL if i == 1 else SAGE}"/><ellipse cx="{x}" cy="70" rx="26" ry="9" fill="{IVORY}"/>'
    out += arrow(320, 110, 390, 110) + ''.join(person(430 + (i % 4) * 56, 90 + (i // 4) * 56, 0.9, (GOLD, ROSE, LAV, SAGE)[i % 4]) for i in range(8))
    return out


def m_fih(s):
    return panel(60, 30, 380, 160) + stairs(90, 170, 5, w=52, h=24, fill=LAV) + person(520, 120, 1.5, GOLD) + person(600, 120, 1.5, SAGE) \
        + f'<circle cx="520" cy="54" r="16" fill="{ORANGE}"/><path d="M520 46 v10 M520 62 v1" stroke="{IVORY}" stroke-width="4" stroke-linecap="round"/>'


def m_ecg(s):
    beat = 'l20 0 l8 -14 l8 14 l12 0 l6 -60 l8 90 l6 -30 l20 0 q16 -34 32 0 l30 0'
    return (panel(60, 30, 600, 160) + f'<path d="M80 120 {beat} {beat} {beat}" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linejoin="round"/>'
            + f'<path d="M136 150 H262" stroke="{ORANGE}" stroke-width="4"/><path d="M136 142 v16 M262 142 v16" stroke="{ORANGE}" stroke-width="4"/>')


def m_ddi(s):
    return (panel(60, 30, 280, 160) + f'<path d="M150 60 q-50 10 -40 60 q10 40 40 40 q20 -30 0 -55 q15 -30 0 -45 z" fill="{ROSE}"/>'
            + f'<path d="M210 70 q60 -20 90 20 q10 40 -40 60 q-60 0 -50 -80 z" fill="{GOLD}"/>' + panel(370, 30, 290, 160)
            + pill(450, 80, ORANGE) + pill(450, 140, TEAL) + f'<path d="M500 80 C560 80 560 140 600 140" fill="none" stroke="{LAV}" stroke-width="4" stroke-dasharray="6 6"/>')


def m_poc(s):
    out = panel(60, 30, 260, 160) + ''.join(f'<circle cx="190" cy="110" r="{r}" fill="{c}"/>' for r, c in ((60, ROSE), (40, IVORY), (20, ORANGE)))
    out += panel(350, 30, 310, 160) + f'<path d="M370 160 H640" fill="none"/>'
    out += f'<rect x="420" y="70" width="60" height="90" rx="8" fill="{GREY}"/><rect x="530" y="120" width="60" height="40" rx="8" fill="{TEAL}"/>'
    return out


def m_doseresp(s):
    pts = ' '.join(f'{90 + d * 5.2:.0f},{170 - 120 * d / (18 + d):.0f}' for d in range(0, 101, 4))
    return (panel(60, 30, 600, 160) + f'<path d="M90 40 V170 H630" fill="none"/>' + f'<polyline points="{pts}" fill="none" stroke="{TEAL}" stroke-width="4"/>'
            + ''.join(f'<circle cx="{90 + d * 5.2:.0f}" cy="{170 - 120 * d / (18 + d):.0f}" r="8" fill="{c}"/>' for d, c in ((8, GOLD), (24, LAV), (48, ROSE), (96, ORANGE))))


def m_adaptive(s):
    return (panel(60, 30, 600, 160) + f'<path d="M100 110 H230" stroke="{CHOC}" stroke-width="5"/>'
            + f'<path d="M270 70 l40 40 l-40 40 l-40 -40 z" fill="{GOLD}"/>'
            + arrow(312, 110, 420, 60, TEAL, 4) + arrow(312, 110, 420, 160, ORANGE, 4)
            + panel(430, 42, 200, 36, SAGE, 18) + panel(430, 142, 200, 36, ROSE, 18)
            + f'<path d="M262 104 l8 8 l14 -16" fill="none" stroke="{CHOC}" stroke-width="4"/>')


def m_pivotal(s):
    out = panel(60, 30, 280, 160) + panel(380, 30, 280, 160)
    for x0 in (90, 410):
        out += f'<path d="M{x0} 170 H{x0 + 220}" fill="none"/><rect x="{x0 + 30}" y="70" width="60" height="100" rx="6" fill="{TEAL}"/><rect x="{x0 + 130}" y="140" width="60" height="30" rx="6" fill="{GREY}"/>'
    return out


def m_cvot(s):
    return (panel(60, 30, 260, 160) + f'<path d="M190 168 C110 120 100 70 140 58 C165 52 185 68 190 82 C195 68 215 52 240 58 C280 70 270 120 190 168 z" fill="{ROSE}"/>'
            + f'<path d="M120 110 h30 l10 -20 l14 40 l10 -20 h40" fill="none" stroke="{CHOC}" stroke-width="3"/>'
            + panel(350, 30, 310, 160) + forest(390, 60, [(40, 96, 150, TEAL), (60, 86, 120, LAV), (70, 104, 140, GOLD), (50, 90, 130, SAGE)], margin_x=160))


def m_phase3b(s):
    return panel(60, 30, 600, 160) + pill(220, 110, TEAL, IVORY, -30) + pill(500, 110, ORANGE, IVORY, 30) \
        + f'<circle cx="360" cy="110" r="34" fill="{GOLD}"/><path d="M344 110 h32 M360 94 v32" stroke="{CHOC}" stroke-width="5" opacity="0"/>' \
        + f'<text x="360" y="118" text-anchor="middle" font-size="24" font-weight="700" fill="{CHOC}" font-family="inherit">vs</text>'


def m_rare(s):
    return (panel(60, 30, 600, 160) + ''.join(person(110 + i * 46, 126, 0.9, GREY) for i in range(5)) + person(370, 126, 1.2, ORANGE)
            + f'<circle cx="370" cy="102" r="50" fill="none" stroke="{TEAL}" stroke-width="6"/><path d="M406 138 l50 40" stroke="{TEAL}" stroke-width="10" stroke-linecap="round"/>'
            + ''.join(person(500 + i * 46, 126, 0.9, GREY) for i in range(3)))


def m_paeds(s):
    return panel(60, 30, 600, 160) + person(200, 130, 1.8, LAV) + person(280, 148, 1.0, GOLD) + person(340, 150, 0.8, SAGE) \
        + panel(420, 60, 200, 100, SAGE) + f'<path d="M440 140 C500 140 520 80 600 80" fill="none" stroke="{TEAL}" stroke-width="4"/>'


def m_approval(s):
    return (panel(60, 30, 600, 160) + panel(150, 46, 150, 130, IVORY) + f'<path d="M170 80 h110 M170 104 h110 M170 128 h80" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>'
            + f'<circle cx="280" cy="150" r="28" fill="{TEAL}"/><path d="M266 150 l10 10 l18 -20" fill="none" stroke="{IVORY}" stroke-width="5"/>'
            + arrow(340, 110, 430, 110) + ''.join(f'<circle cx="{480 + (i % 3) * 50}" cy="{80 + (i // 3) * 60}" r="18" fill="{c}"/>' for i, c in enumerate((ROSE, LAV, GOLD, SAGE, ORANGE, GREY))))


def m_pv(s):
    return (panel(60, 30, 600, 160) + f'<path d="M90 150 H630" stroke="{CHOC}" stroke-width="4"/>'
            + ''.join(f'<circle cx="{x}" cy="150" r="8" fill="{c}"/>' for x, c in ((140, TEAL), (260, TEAL), (380, ORANGE), (500, TEAL), (600, ORANGE)))
            + f'<path d="M380 60 q-36 0 -36 40 v18 l-10 12 h92 l-10 -12 v-18 q0 -40 -36 -40 z" fill="{GOLD}"/><circle cx="380" cy="138" r="7" fill="{CHOC}"/>')


def m_topical(s):
    out = panel(60, 30, 600, 160)
    for i, c in enumerate((ROSE, '#F7C9BE', GOLD)):
        out += f'<path d="M90 {80 + i * 30} C200 {70 + i * 30} 300 {90 + i * 30} 420 {80 + i * 30} V{110 + i * 30} H90 z" fill="{c}"/>'
    out += f'<path d="M470 60 h120 l20 20 v40 l-20 20 h-120 z" fill="{SAGE}"/><rect x="610" y="88" width="30" height="24" rx="4" fill="{TEAL}"/>'
    out += ''.join(f'<circle cx="{150 + i * 60}" cy="74" r="6" fill="{IVORY}"/>' for i in range(4))
    return out


def m_scales(s):
    return (panel(60, 30, 600, 160) + f'<path d="M360 50 V170 M300 170 h120" stroke="{CHOC}" stroke-width="5"/><path d="M220 70 H500" stroke="{CHOC}" stroke-width="5"/>'
            + f'<path d="M220 70 l-40 60 h80 z" fill="{SAGE}"/><path d="M500 70 l-40 60 h80 z" fill="{ROSE}"/>'
            + f'<circle cx="220" cy="118" r="10" fill="{TEAL}"/><circle cx="500" cy="118" r="10" fill="{ORANGE}"/>')


def m_clock(s):
    return (panel(60, 30, 600, 160) + f'<circle cx="190" cy="110" r="62" fill="{IVORY}" stroke-width="4"/><path d="M190 110 V68 M190 110 L222 128" stroke="{CHOC}" stroke-width="5" stroke-linecap="round"/>'
            + ''.join(f'<rect x="{300 + i * 48}" y="{60 + (i % 2) * 6}" width="38" height="{100 - (i % 2) * 6}" rx="6" fill="{c}"/>' for i, c in enumerate((TEAL, TEAL, TEAL, TEAL, ORANGE, ORANGE, SAGE))))


def m_meetings(s):
    return (panel(60, 30, 280, 160) + panel(90, 60, 220, 110, IVORY) + f'<rect x="90" y="60" width="220" height="26" rx="10" fill="{ORANGE}"/>'
            + ''.join(f'<rect x="{104 + (i % 6) * 34}" y="{96 + (i // 6) * 22}" width="24" height="14" rx="3" fill="{TEAL if i == 9 else SAGE}"/>' for i in range(18))
            + panel(370, 30, 290, 160) + f'<path d="M400 60 h160 a14 14 0 0 1 14 14 v40 a14 14 0 0 1 -14 14 h-110 l-30 22 v-22 h-20 a14 14 0 0 1 -14 -14 v-40 a14 14 0 0 1 14 -14 z" fill="{LAV}"/>'
            + f'<path d="M500 150 h120 a12 12 0 0 1 12 12 v6 h-144 v-6 a12 12 0 0 1 12 -12 z" fill="{GOLD}"/>')


def m_agencies(s):
    out = panel(60, 30, 600, 160) + f'<circle cx="360" cy="110" r="54" fill="{SAGE}"/><path d="M306 110 h108 M360 56 v108" stroke="{IVORY}" stroke-width="3"/>'
    for i, c in enumerate((TEAL, ORANGE, LAV, GOLD, ROSE, TEAL, ORANGE, LAV)):
        a = i * math.pi / 4
        x, y = 360 + 120 * math.cos(a) * 1.9, 110 + 58 * math.sin(a)
        out += f'<path d="M360 110 L{x:.0f} {y:.0f}" stroke="{GREY}" stroke-dasharray="4 5"/><circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="{c}"/>'
    return out


def m_regional(s):
    out = panel(60, 30, 600, 160)
    for x, y, r, c in ((150, 110, 44, SAGE), (300, 90, 30, ROSE), (430, 120, 52, GOLD), (560, 80, 26, LAV), (590, 150, 20, TEAL)):
        out += f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.4:.0f}" ry="{r}" fill="{c}"/>'
    out += ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{ORANGE}"/>' for x, y in ((150, 100), (300, 86), (440, 116), (560, 78), (590, 150)))
    out += f'<path d="M150 100 Q230 40 300 86 Q370 60 440 116 Q500 60 560 78" fill="none" stroke="{CHOC}" stroke-width="3" stroke-dasharray="6 6"/>'
    return out


def m_dose(s):
    return panel(60, 30, 600, 160) + gauge(230, 160, 100, 0.85, ORANGE) + gauge(500, 160, 100, 0.45, TEAL)


def m_aa(s, color=ROSE):
    out = panel(60, 30, 600, 160) + f'<path d="M100 150 H620" stroke="{CHOC}" stroke-width="4"/>'
    out += f'<circle cx="150" cy="150" r="14" fill="{GOLD}"/><circle cx="330" cy="150" r="14" fill="{TEAL}"/>'
    out += f'<path d="M330 150 C400 60 480 60 520 80" fill="none" stroke="{SAGE}" stroke-width="5"/><circle cx="530" cy="84" r="16" fill="{SAGE}"/>'
    out += f'<path d="M330 150 C400 220 470 200 520 170" fill="none" stroke="{color}" stroke-width="5"/><circle cx="530" cy="166" r="16" fill="{color}"/>'
    out += f'<path d="M521 157 l18 18 M539 157 l-18 18" stroke="{CHOC}" stroke-width="4"/><path d="M522 84 l6 6 l12 -12" fill="none" stroke="{CHOC}" stroke-width="4"/>'
    return out


def m_ladder(s):
    out = panel(60, 30, 600, 160) + f'<path d="M140 180 V40 M260 180 V40" stroke="{CHOC}" stroke-width="6"/>'
    out += ''.join(f'<path d="M140 {160 - i * 34} H260" stroke="{CHOC}" stroke-width="5"/>' for i in range(4))
    out += f'<circle cx="200" cy="58" r="12" fill="{ORANGE}"/>' + panel(330, 60, 280, 100) + km(350, 72, 240, 78, 0.8)
    return out


def m_twotrials(s):
    return m_pivotal(s) + f'<circle cx="360" cy="110" r="20" fill="{GOLD}"/><path d="M350 110 l8 8 l14 -16" fill="none" stroke="{CHOC}" stroke-width="4"/>'


MOTIF = {
    'onc-01': m_microdose, 'onc-02': m_escalation, 'onc-03': m_model, 'onc-04': m_expansion, 'onc-05': m_simon, 'onc-06': m_basket,
    'onc-07': m_umbrella, 'onc-08': m_platform, 'onc-09': m_seamless, 'onc-10': m_rct, 'onc-11': m_mams, 'onc-12': m_ni, 'onc-13': m_registry,
    'non-01': m_microdose, 'non-02': m_fih, 'non-03': m_ecg, 'non-04': m_ddi, 'non-05': m_poc, 'non-06': m_doseresp, 'non-07': m_adaptive,
    'non-08': m_platform, 'non-09': m_pivotal, 'non-10': m_cvot, 'non-11': m_phase3b, 'non-12': m_rare, 'non-13': m_paeds, 'non-14': m_approval,
    'non-15': m_pv, 'non-16': m_topical,
    'reg-01': m_scales, 'reg-02': m_clock, 'reg-03': m_meetings, 'reg-04': m_agencies, 'reg-05': m_regional, 'reg-06': m_dose,
    'reg-07': lambda s: m_aa(s, ROSE), 'reg-08': lambda s: m_aa(s, LAV), 'reg-09': m_ladder, 'reg-10': m_twotrials,
}


def cover_svg(mod_id, title):
    series = mod_id[:3]
    body = MOTIF[mod_id](series)
    safe = title.replace('&', '&amp;').replace('<', '&lt;')
    return (f'<svg viewBox="0 0 720 220" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Illustration for {safe}">'
            f'<rect width="720" height="220" rx="24" fill="{BG[series]}"/><g stroke="{CHOC}" stroke-width="2">{body}</g></svg>')
