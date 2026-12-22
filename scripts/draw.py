#!/usr/bin/env python3
"""Draw every image of the profile README (teal theme).

python scripts/draw.py            static images -> assets/
python scripts/draw.py --live DIR datasheet.svg and activity.svg with live GitHub numbers -> DIR
"""
import base64
import datetime
import json
import os
import sys
import urllib.request
from html import escape

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ASSETS = os.path.join(ROOT, 'assets')
USER = 'fahim-islam15'

# palette: teal and cyan on deep navy, under the violet banner
BG, PANEL, LINE, TEAL = '#07161f', '#0d2733', '#1d5463', '#1a9aa8'
AQUA, SOFT, MUTED, WHITE = '#3fe0d0', '#c4f1ee', '#8fb3bb', '#f2fffd'
SANS = "'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"


def text(x, y, s, size=14, fill=SOFT, anchor='start', weight=400, font=SANS, extra=''):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" font-family="{font}" {extra}>{escape(str(s))}</text>')


def mono(x, y, s, size=13, fill=AQUA, anchor='start', weight=400, extra=''):
    return text(x, y, s, size, fill, anchor, weight, MONO, extra)


def frame(w, h, body, dashed=False):
    """Panel with a blueprint grid."""
    dash = 'stroke-dasharray="9 7"' if dashed else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0c3140"/>'
            f'<stop offset=".55" stop-color="{BG}"/><stop offset="1" stop-color="#0a2a38"/></linearGradient>'
            f'<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">'
            f'<path d="M24 0H0V24" fill="none" stroke="{AQUA}" stroke-opacity=".07"/></pattern>'
            f'<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/>'
            f'<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            f'<clipPath id="box"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16"/></clipPath></defs>'
            f'<g clip-path="url(#box)"><rect width="{w}" height="{h}" fill="url(#bg)"/>'
            f'<rect width="{w}" height="{h}" fill="url(#grid)"/>{body}</g>'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="none" stroke="{LINE}" stroke-width="2" {dash}/></svg>\n')


def photo(name):
    with open(os.path.join(ASSETS, 'src', name), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()


def chips(x, y, items, size=13):
    out = ''
    for s in items:
        w = len(s) * size * 0.62 + 18
        out += (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{size + 13}" rx="6" fill="{PANEL}" stroke="{LINE}"/>'
                + mono(x + w / 2, y + size + 4, s, size, SOFT, 'middle'))
        x += w + 8
    return out


def pill(right, y, s):
    w = len(s) * 8 + 36
    return (f'<rect x="{right - w}" y="{y}" width="{w}" height="28" rx="14" fill="{BG}" fill-opacity=".9" stroke="{TEAL}"/>'
            f'<circle cx="{right - w + 16}" cy="{y + 14}" r="4" fill="{AQUA}">'
            f'<animate attributeName="opacity" values="1;.25;1" dur="1.8s" repeatCount="indefinite"/></circle>'
            + mono(right - w + 27, y + 18.5, s, 13, WHITE))


# ---------------------------------------------------------------- cards
def card(tag, status, title, lines, tags, img=None, art=''):
    pic = (f'<image href="{photo(img)}" x="430" y="0" width="370" height="450" preserveAspectRatio="xMidYMid slice" mask="url(#fade)"/>'
           if img else art)
    b = (f'<defs><linearGradient id="fg"><stop offset="0" stop-color="#000"/><stop offset=".5" stop-color="#fff"/></linearGradient>'
         f'<mask id="fade"><rect x="430" y="0" width="370" height="450" fill="url(#fg)"/></mask></defs>{pic}')
    b += mono(36, 56, tag, 15, AQUA, weight=700)
    for i, t in enumerate(title):
        b += text(36, 104 + 36 * i, t, 29, WHITE, weight=700)
    y = 104 + 36 * len(title) + 6
    for i, t in enumerate(lines):
        b += text(36, y + 25 * i, t, 17.5, MUTED)
    return frame(800, 450, b + chips(36, 392, tags) + pill(778, 22, status))


def horizon():
    ladder = ''.join(f'<path d="M{-w} {y}H{w}" stroke="{WHITE}" stroke-width="2"/>'
                     for y, w in ((-60, 34), (-30, 20), (30, 20), (60, 34)))
    return (f'<g transform="translate(622 238)"><defs><clipPath id="lcd"><circle r="146"/></clipPath></defs>'
            f'<circle r="158" fill="#030b11" stroke="{LINE}" stroke-width="6"/><g clip-path="url(#lcd)"><g>'
            f'<animateTransform attributeName="transform" type="rotate" values="-14;12;-14" dur="9s" repeatCount="indefinite" '
            f'calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"/>'
            f'<rect x="-260" y="-300" width="520" height="312" fill="{TEAL}"/><rect x="-260" y="12" width="520" height="300" fill="#0f3a48"/>'
            f'<path d="M-260 12H260" stroke="{WHITE}" stroke-width="3"/><g transform="translate(0 12)">{ladder}</g></g>'
            f'<rect x="-146" y="-70" width="44" height="140" fill="{BG}" fill-opacity=".75"/><rect x="102" y="-70" width="44" height="140" fill="{BG}" fill-opacity=".75"/>'
            + mono(-120, 6, '120', 17, WHITE, 'middle') + mono(121, 6, '350', 17, WHITE, 'middle')
            + f'</g><path d="M-62 0H-24L-12 14M62 0H24L12 14" fill="none" stroke="{SOFT}" stroke-width="5"/><circle r="4" fill="{SOFT}"/></g>')


CARDS = {
    'card-ppg': card('ANALOG IC · SKY130', 'layout done', ['PPG Heartbeat', 'Sensor IC'],
                     ['Transistor-level analog front end:', 'LED driver, 40 dB LNA, gain stage', 'and beat comparator. Simulated',
                      'at 72 BPM, laid out with a full', 'pad ring. 0 DRC errors, LVS match.'],
                     ['xschem', 'ngspice', 'Magic'], 'ppg.jpg'),
    'card-alu': card('TINY TAPEOUT · SKY 26D', 'tapeout submitted', ['32-bit ALU', 'on Silicon'],
                     ['Eight operations behind a byte-wide', 'interface in a single 1x1 tile,', '50 MHz clock target.', 'Built with Juhaer Mahtab Siam.'],
                     ['Verilog', 'SKY130', 'Tiny Tapeout'], 'alu.jpg'),
    'card-grc': card('ASIC · RTL TO GDSII', 'hardened', ['Golomb-Rice', 'Encoder'],
                     ['Entropy-coding stage of a lossless', 'audio codec, with any 16-bit', 'divisor. Explicit FSM + datapath,', '100 MHz target.'],
                     ['SystemVerilog', 'LibreLane', 'SKY130'], 'grc.jpg'),
    'card-vga': card('ASIC · RTL TO GDSII', 'hardened', ['VGA Controller', '800x600 @ 60 Hz'],
                     ['VESA timing generator built from', 'a 17-state Moore FSM and a', 'comparator-driven datapath.', '40 MHz pixel clock.'],
                     ['SystemVerilog', 'FSM + DP', 'SKY130'], 'vga.jpg'),
    'card-mul': card('FPGA + ASIC', 'hardened', ['3x3 Unsigned', 'Multiplier'],
                     ['One small design through both the', 'FPGA and the ASIC flow. Checked', 'against all 64 input pairs.'],
                     ['Verilog', 'FPGA', 'SKY130'], 'mul.jpg'),
    'card-tinycpu': card('EMBEDDED · ESP32-C3', 'open source', ['tinycpu'],
                         ['An 8-bit accumulator CPU running', 'in slow motion on a round LCD,', 'drawn seven different ways and',
                          'mirrored in the browser over WiFi.', 'The program is editable live.'],
                         ['C++', 'ESP32-C3', 'GC9A01'], 'tinycpu.jpg'),
    'card-pfd': card('EMBEDDED · AVIONICS', 'open source', ['Primary Flight', 'Display'],
                     ['Artificial horizon with speed,', 'altitude and heading tapes on a', '1.28 inch round LCD, flown from', 'a cockpit page on your phone.'],
                     ['C++', 'ESP32-C3', 'WebUI'], art=horizon()),
    'card-leaf': card('EDGE AI · ESP32-S3', 'open source', ['Leaf Disease', 'Monitor'],
                      ['Finds diseased leaves two ways:', 'YOLOv8s on a laptop GPU, or an', 'int8 TinyML model running on the', 'camera board itself.'],
                      ['YOLOv8', 'TinyML', 'FastAPI'], 'leaf.jpg'),
}


# ---------------------------------------------------------------- design flow: a pipeline of flip-flops
def design_flow():
    stages = [('SPEC', ['ASM charts', 'MATLAB', 'block diagram']),
              ('RTL', ['SystemVerilog', 'FSM + datapath', 'testbenches']),
              ('FPGA', ['TangNano9K', 'synthesis', 'on-board test']),
              ('SILICON', ['LibreLane', 'SKY130', 'GDSII']),
              ('ANALOG', ['xschem', 'ngspice', 'Magic, netgen']),
              ('EMBEDDED', ['ESP32', 'KiCad', 'TinyML'])]
    b = mono(32, 38, '// one clock, six stages: from a chart on paper to hardware', 15, MUTED)
    step, x0, y0, w, h = 192, 46, 66, 148, 176
    b += f'<path d="M0 104H1200" stroke="{LINE}" stroke-width="3"/>'
    b += (f'<path d="M0 104H1200" stroke="{AQUA}" stroke-width="3" stroke-dasharray="70 1130" filter="url(#glow)">'
          f'<animate attributeName="stroke-dashoffset" from="70" to="-1130" dur="5s" repeatCount="indefinite"/></path>')
    b += f'<path d="M0 282H1200" stroke="{LINE}" stroke-width="2"/>'
    for i, (name, items) in enumerate(stages):
        x = x0 + i * step
        t = (x + w / 2 + 35) / 1200
        b += f'<path d="M{x - 14} 282V218H{x}" fill="none" stroke="{LINE}" stroke-width="2"/><circle cx="{x - 14}" cy="282" r="4" fill="{TEAL}"/>'
        b += (f'<rect x="{x}" y="{y0}" width="{w}" height="{h}" rx="4" fill="{PANEL}" stroke="{SOFT}" stroke-width="2">'
              f'<animate attributeName="stroke" values="{TEAL};{TEAL};{WHITE};{TEAL};{TEAL}" '
              f'keyTimes="0;{t - .05:.3f};{t:.3f};{min(t + .06, .999):.3f};1" dur="5s" repeatCount="indefinite"/></rect>')
        b += mono(x + 9, 109, 'D', 15, MUTED) + mono(x + w - 18, 109, 'Q', 15, MUTED)
        b += f'<path d="M{x} 209l13 9l-13 9" fill="none" stroke="{SOFT}" stroke-width="2"/>'
        b += mono(x + w / 2, 110, name, 17, AQUA, 'middle', 700)
        for j, s in enumerate(items):
            b += text(x + w / 2, 146 + 25 * j, s, 16, WHITE if j == 0 else MUTED, 'middle')
    b += mono(32, 306, 'CLK', 13, MUTED)
    clk = 'M70 306' + 'v-10h16v10h16' * 34
    b += f'<path d="{clk}" fill="none" stroke="{TEAL}" stroke-width="1.6"/>'
    return frame(1200, 324, b)


def milestones():
    items = [('TOP 25', 'PolarFire FPGA Design Contest', 'Microchip x DigiKey · Track 2 · Team HLS · 2026'),
             ('TAPEOUT', '32-bit ALU on Tiny Tapeout', 'submitted to the SKY 26D shuttle · 2026'),
             ('5 LAYOUTS', 'Taken to GDSII on SKY130', 'four digital blocks and one analog IC')]
    b = mono(32, 40, '// contests, tapeouts and layouts', 15, MUTED)
    for i, (big, t, s) in enumerate(items):
        x = 32 + i * 384
        b += (f'<rect x="{x}" y="62" width="368" height="118" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
              f'<rect x="{x}" y="80" width="4" height="82" fill="{AQUA}"/>'
              + mono(x + 24, 102, big, 27, AQUA, weight=700, extra='filter="url(#glow)"')
              + text(x + 24, 133, t, 18, WHITE, weight=600) + text(x + 24, 158, s, 14, MUTED))
    return frame(1200, 208, b)


def now_building():
    todo = [('Schematics and simulation', 1), ('Layout, DRC and pad ring', 1), ('Netgen LVS', 0),
            ('KLayout sign-off, density and antenna', 0), ('Post-layout simulation with parasitics', 0)]
    b = mono(36, 50, 'U0 · NOW BUILDING', 16, AQUA, weight=700)
    b += text(36, 96, 'PPG Heartbeat Sensor, towards tapeout', 33, WHITE, weight=700)
    b += text(36, 134, 'A complete analog chip. The schematics and layout are done;', 18.5, MUTED)
    b += text(36, 160, 'next come the checks between a clean layout and a fab.', 18.5, MUTED)
    b += chips(36, 186, ['xschem', 'ngspice', 'Magic', 'netgen', 'KLayout', 'SKY130'], 14)
    beat = 'h70l10 -8l10 8h16l8 10l14 -52l14 62l10 -20h22l16 -14l16 14h24'
    line = 'M36 276' + beat * 3
    b += f'<path d="{line}" fill="none" stroke="{TEAL}" stroke-width="2" stroke-linejoin="round"/>'
    b += (f'<path d="{line}" fill="none" stroke="{WHITE}" stroke-width="3" stroke-linejoin="round" filter="url(#glow)" stroke-dasharray="110 1400">'
          f'<animate attributeName="stroke-dashoffset" from="110" to="-1400" dur="4s" repeatCount="indefinite"/></path>')
    for i, (s, done) in enumerate(todo):
        y = 84 + 42 * i
        b += (f'<rect x="800" y="{y - 16}" width="20" height="20" rx="5" fill="{AQUA if done else "none"}" stroke="{AQUA if done else TEAL}" stroke-width="2"/>'
              + (f'<path d="M805 {y - 6}l4 5l7 -9" fill="none" stroke="{BG}" stroke-width="2.6"/>' if done else '')
              + text(834, y, s, 17, WHITE if done else MUTED))
    return frame(1200, 312, b, dashed=True)


def footer():
    """The original footer wave, in the teal theme."""
    a = 'M0 60 C200 20 400 100 600 60 S1000 20 1200 60 S1500 90 1600 50'
    c = 'M0 50 C200 90 400 20 600 60 S1000 100 1200 50 S1500 30 1600 70'
    wave = lambda end: (f'<animate attributeName="d" dur="8s" repeatCount="indefinite" values="{a}{end};{c}{end};{a}{end}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="160" viewBox="0 0 1600 160"><defs>'
            f'<pattern id="g" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="{AQUA}" stroke-opacity=".12"/></pattern>'
            f'<linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#137685"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
            f'<linearGradient id="s"><stop offset="0" stop-color="{AQUA}" stop-opacity="0"/><stop offset="1" stop-color="{WHITE}"/></linearGradient>'
            f'<clipPath id="c"><path d="{a} V160 H0 Z">{wave(" V160 H0 Z")}</path></clipPath></defs>'
            f'<g clip-path="url(#c)"><rect width="1600" height="160" fill="url(#w)"/><rect width="1600" height="160" fill="url(#g)"/>'
            f'<path d="M100 120H400V100H520M900 130H1100V110H1300" fill="none" stroke="{SOFT}" stroke-opacity=".5" stroke-width="1.5"/>'
            f'<circle cx="524" cy="100" r="4" fill="none" stroke="{SOFT}"/><circle cx="1304" cy="110" r="4" fill="none" stroke="{SOFT}"/>'
            + mono(110, 145, 'VDD - GND', 13, SOFT) + mono(1320, 145, 'REV A', 13, SOFT)
            + f'<rect x="-100" width="100" height="160" fill="url(#s)" opacity=".5"><animate attributeName="x" values="-100;1600" dur="5s" repeatCount="indefinite"/></rect></g>'
            f'<path d="{a}" fill="none" stroke="{AQUA}" stroke-width="2.5">{wave("")}</path></svg>\n')


def badge(k, v):
    a, b = len(k) * 6.6 + 14, len(v) * 6.6 + 14
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{a + b:.0f}" height="20"><rect width="{a:.1f}" height="20" fill="{PANEL}"/>'
            f'<rect x="{a:.1f}" width="{b:.1f}" height="20" fill="{TEAL}"/>'
            + ''.join(f'<text x="{x:.1f}" y="14" font-size="11" fill="#fff" text-anchor="middle" textLength="{w - 14:.1f}" '
                      f'font-family="Verdana,DejaVu Sans,sans-serif">{t}</text>' for x, w, t in ((a / 2, a, k), (a + b / 2, b, v)))
            + '</svg>\n')


# ---------------------------------------------------------------- live images
def datasheet(stats):
    b = f'<rect width="1200" height="62" fill="{PANEL}"/><path d="M0 62H1200" stroke="{LINE}" stroke-width="2"/>'
    b += mono(32, 39, 'FAHIM ISLAM', 18, AQUA, weight=700) + mono(178, 39, 'B.Sc. EEE · AIUB · Dhaka, BD', 14, MUTED)
    b += text(890, 40, 'D A T A S H E E T', 20, WHITE, 'middle', 700)
    b += f'<circle cx="1034" cy="34" r="5" fill="{AQUA}"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>'
    b += mono(1168, 39, stats['date'], 14, MUTED, 'end')

    # the PPG die in a package, skills on its pins
    cx, cy, r = 278, 286, 104
    sides = {'l': ['SystemVerilog', 'Verilog', 'C / C++', 'MATLAB', 'Python'],
             'r': ['LibreLane', 'KLayout', 'KiCad', 'LaTeX', 'Git'],
             't': ['xschem', 'ngspice', 'Magic', 'netgen'],
             'b': ['FPGA', 'ESP32', 'DSP', 'TinyML']}
    for side, names in sides.items():
        n = len(names)
        for i, s in enumerate(names):
            d = (i - (n - 1) / 2) * (38 if n == 5 else 44)
            if side in 'lr':
                k = -1 if side == 'l' else 1
                px = cx + k * r - (18 if k < 0 else 0)
                b += f'<rect x="{px}" y="{cy + d - 6}" width="18" height="12" fill="{AQUA}"/>'
                b += mono(cx + k * (r + 27), cy + d + 5, s, 14, SOFT, 'end' if k < 0 else 'start')
            else:
                k = -1 if side == 't' else 1
                b += f'<rect x="{cx + d - 6}" y="{cy + k * r - (18 if k < 0 else 0)}" width="12" height="18" fill="{AQUA}"/>'
                tx, ty = cx + d + (4 if k < 0 else 5), cy + k * (r + 26) + (0 if k < 0 else 6)
                b += mono(tx, ty, s, 14, SOFT, 'start' if k < 0 else 'end', extra=f'transform="rotate(-45 {tx} {ty})"')
    b += f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" rx="8" fill="#040e15" stroke="{SOFT}" stroke-width="2"/>'
    b += f'<image href="{photo("ppg.jpg")}" x="{cx - 88}" y="{cy - 74}" width="176" height="148"/>'
    b += f'<circle cx="{cx - r + 13}" cy="{cy - r + 13}" r="5" fill="none" stroke="{AQUA}" stroke-width="2"/>'
    b += mono(cx, cy + r - 9, 'my PPG chip, sky130', 12, MUTED, 'middle')

    b += mono(612, 104, 'CHARACTERISTICS', 13, MUTED, extra='letter-spacing="2"')
    rows = [('V_CORE', 'Focus', 'digital IC and FPGA design'), ('N_SI', 'Silicon', 'RTL to GDSII on SKY130'),
            ('A_V', 'Analog', 'transistor-level design, 5T OTA, PPG'), ('f_S', 'Signals', 'FMCW radar, LoRa, audio coding'),
            ('t_NEXT', 'Exploring', 'low-power design, capstone')]
    for i, (sym, k, v) in enumerate(rows):
        y = 138 + 36 * i
        b += mono(612, y, sym, 15, AQUA) + text(700, y, k, 16, MUTED) + text(796, y, v, 17, WHITE)
        b += f'<path d="M612 {y + 13}H1168" stroke="{LINE}" stroke-opacity=".7"/>'
    b += mono(612, 344, 'LIVE READINGS', 13, MUTED, extra='letter-spacing="2"')
    for i, (v, k) in enumerate([(stats['repos'], 'PUBLIC REPOS'), (stats['contrib'], 'CONTRIB · 1 YR'),
                                (stats['followers'], 'FOLLOWERS'), (5, 'SKY130 LAYOUTS')]):
        x = 612 + 141 * i
        b += (f'<rect x="{x}" y="362" width="133" height="98" rx="10" fill="{PANEL}" stroke="{LINE}"/>'
              + mono(x + 66.5, 413, v, 34, AQUA, 'middle', 700, 'filter="url(#glow)"') + mono(x + 66.5, 443, k, 11.5, MUTED, 'middle'))
    return frame(1200, 500, b)


def activity(stats):
    """Contribution calendar; a scan pulse snakes through it and reads out every day."""
    shades = ['#0e2c38', '#14606d', '#1a9aa8', '#3fe0d0', '#d6fffa']
    first = datetime.date.fromisoformat(stats['first'])
    lead = (first.weekday() + 1) % 7                    # the calendar starts on Sunday
    cells = [None] * lead + stats['levels']
    cells += [None] * (-len(cells) % 7)
    cols = len(cells) // 7
    s, x0, y0, dur = 1136 / cols, 32, 66, 30
    path = [(c, r if c % 2 == 0 else 6 - r) for c in range(cols) for r in range(7)]
    n = len(path)
    pos = lambda c, r: (x0 + c * s + (s - 3) / 2, y0 + r * s + (s - 3) / 2)
    b = mono(32, 40, f'// {stats["contrib"]} contributions in the last year', 15, MUTED)
    for k, (c, r) in enumerate(path):
        lv = cells[c * 7 + r]
        if lv is None:
            continue
        anim = ''
        if lv:
            t = .92 * k / n
            anim = (f'<animate attributeName="fill" values="{shades[lv]};{shades[lv]};{shades[0]};{shades[0]};{shades[lv]}" '
                    f'keyTimes="0;{t:.4f};{t + .004:.4f};.97;1" dur="{dur}s" repeatCount="indefinite"/>')
        b += (f'<rect x="{x0 + c * s:.1f}" y="{y0 + r * s:.1f}" width="{s - 3:.1f}" height="{s - 3:.1f}" rx="4" '
              f'fill="{shades[lv]}">{anim}</rect>')
    d = 'M' + 'L'.join('%.1f %.1f' % pos(c, r) for c, r in path)
    for i in range(6):
        w = (s - 2) * (1 - .11 * i)
        off = i * .92 / n * .85
        b += (f'<rect x="{-w / 2:.1f}" y="{-w / 2:.1f}" width="{w:.1f}" height="{w:.1f}" rx="5" fill="{WHITE if i == 0 else AQUA}" '
              f'opacity="{1 - .13 * i:.2f}"><animateMotion path="{d}" dur="{dur}s" repeatCount="indefinite" calcMode="linear" '
              f'keyPoints="0;0;1;1" keyTimes="0;{off + .0005:.4f};{.92 + off:.4f};1"/></rect>')
    return frame(1200, round(y0 + 7 * s + 26), b)


def fetch():
    q = ('{user(login:"%s"){followers{totalCount} repositories(ownerAffiliations:OWNER,privacy:PUBLIC){totalCount}'
         'contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionLevel}}}}}}' % USER)
    req = urllib.request.Request('https://api.github.com/graphql', json.dumps({'query': q}).encode(),
                                 {'Authorization': 'bearer ' + os.environ['GITHUB_TOKEN']})
    u = json.load(urllib.request.urlopen(req))['data']['user']
    cal = u['contributionsCollection']['contributionCalendar']
    days = [d for w in cal['weeks'] for d in w['contributionDays']]
    lv = ['NONE', 'FIRST_QUARTILE', 'SECOND_QUARTILE', 'THIRD_QUARTILE', 'FOURTH_QUARTILE']
    return {'repos': u['repositories']['totalCount'], 'followers': u['followers']['totalCount'],
            'contrib': cal['totalContributions'], 'first': days[0]['date'],
            'levels': [lv.index(d['contributionLevel']) for d in days], 'date': datetime.date.today().isoformat()}


def save(folder, files):
    os.makedirs(folder, exist_ok=True)
    for name, svg in files.items():
        with open(os.path.join(folder, name + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)


if __name__ == '__main__':
    if '--live' in sys.argv:
        stats = json.loads(os.environ['STATS']) if 'STATS' in os.environ else fetch()
        save(sys.argv[sys.argv.index('--live') + 1], {'datasheet': datasheet(stats), 'activity': activity(stats)})
    else:
        save(ASSETS, {**CARDS, 'design-flow': design_flow(), 'milestones': milestones(),
                      'now-building': now_building(), 'footer': footer(),
                      'badge-linkedin': badge('LinkedIn', 'Fahim Islam'), 'badge-portfolio': badge('portfolio', '3D VLSI tour'),
                      'badge-dhaka': badge('based in', 'Dhaka, Bangladesh')})
