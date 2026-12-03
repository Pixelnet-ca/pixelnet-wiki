"""Generate original PixelNet diagrams for the NES expansion audio wiki guide (EN/FR).

Usage:  python scripts/expaudio_diagrams.py docs/assets/guides/nes-expansion-audio
Needs rsvg-convert (librsvg) and the brand fonts installed. Without rsvg-convert the
SVGs are kept so they can be rendered another way (e.g. a headless browser at 2x).
"""
import os, shutil, subprocess, sys

OUT = sys.argv[1]
NAVY, PANEL, RED, RED2, GREY, WHITE = "#0B1220", "#1A2A48", "#D52B1E", "#FF4A3D", "#A7B1C4", "#F8FAFC"
PCB, PCB_EDGE = "#2E6B4F", "#3F8F69"
SANS, BOLD, TITLE, MONO = "IBM Plex Sans", "IBM Plex Sans:600", "Sora:800", "IBM Plex Mono Medium"

T = {
    "en": {
        "f_title": "Where the extra sound travels",
        "f_cart": "Sound chip", "f_cart2": "in the cartridge",
        "f_cart3": "or a flash cart",
        "f_c54": "Cart pin 54", "f_exp": "Expansion port",
        "f_p9": "Pin 9", "f_p3": "Pin 3",
        "f_res": "47 kΩ",
        "f_mix": "Audio mix", "f_mix2": "in the NES",
        "f_out": "A/V out", "f_out2": "TV / speakers",
        "f_note": "The only part you add is the resistor between pins 9 and 3",
        "f_add": "You add this",
        "f_already": "Already wired inside the NES",
        "p_title": "Expansion port: the pins you need",
        "p_sub": "NES-001, bottom of the motherboard · numbering as in the NESdev pinout",
        "p_names": {1: "+5 V", 2: "Ground", 3: "Audio mix input", 9: "EXP6 (cart pin 54)"},
        "p_other": "04–08: other signals, don't touch",
        "p_res": "Resistor",
        "p_check": "Confirm with a multimeter: pin 2 beeps to ground, pin 1 reads 5 V when on",
        "p_warn": "Don't mix up pin 9 (EXP6) and pin 6 (EXP9)",
    },
    "fr": {
        "f_title": "Le chemin du son supplémentaire",
        "f_cart": "Puce sonore", "f_cart2": "de la cartouche",
        "f_cart3": "ou cartouche flash",
        "f_c54": "Broche 54", "f_exp": "Port d'expansion",
        "f_p9": "Broche 9", "f_p3": "Broche 3",
        "f_res": "47 kΩ",
        "f_mix": "Mélange audio", "f_mix2": "de la NES",
        "f_out": "Sortie A/V", "f_out2": "Télé / haut-parleurs",
        "f_note": "La seule pièce ajoutée : la résistance entre les broches 9 et 3",
        "f_add": "Vous ajoutez ceci",
        "f_already": "Déjà relié dans la NES",
        "p_title": "Port d'expansion : les broches utiles",
        "p_sub": "NES-001, dessous de la carte mère · numérotation du brochage NESdev",
        "p_names": {1: "+5 V", 2: "Masse", 3: "Entrée mélange audio", 9: "EXP6 (broche 54 cart.)"},
        "p_other": "04–08 : autres signaux, n'y touchez pas",
        "p_res": "Résistance",
        "p_check": "Vérifiez au multimètre : broche 2 = masse, broche 1 = 5 V console allumée",
        "p_warn": "Ne confondez pas la broche 9 (EXP6) et la broche 6 (EXP9)",
    },
}

def text(x, y, s, size=20, fill=WHITE, font=SANS, anchor="start"):
    s = s.replace("&", "&amp;")
    fam, _, wt = font.partition(":")
    w = f' font-weight="{wt}"' if wt else ""
    return f'<text x="{x}" y="{y}" font-family="{fam}"{w} font-size="{size}" fill="{fill}" text-anchor="{anchor}">{s}</text>'

def frame(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" rx="18" fill="{NAVY}"/>'
            f'<rect x="0" y="0" width="{w}" height="6" fill="{RED}"/>'
            + text(36, 58, title, 28, WHITE, TITLE) + body
            + text(w - 28, h - 18, "PIXELNET", 14, GREY, MONO, "end") + '</svg>')

def box(x, y, w, h, lines, hot=False):
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{NAVY if not hot else PANEL}" stroke="{RED2 if hot else GREY}" stroke-width="{3 if hot else 1.5}"/>'
    n = len(lines)
    for i, (s, size, col, font) in enumerate(lines):
        b += text(x + w / 2, y + h / 2 + (i - (n - 1) / 2) * (size + 8) + size * 0.35, s, size, col, font, "middle")
    return b

def arrow(x1, y1, x2, y2, col=GREY):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - 12 * math.cos(a), y2 - 12 * math.sin(a)
    px, py = 7 * math.sin(a), -7 * math.cos(a)
    return (f'<line x1="{x1}" y1="{y1}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{col}" stroke-width="3"/>'
            f'<path d="M{x2} {y2} L{hx+px:.1f} {hy+py:.1f} L{hx-px:.1f} {hy-py:.1f} Z" fill="{col}"/>')

def flow(t):
    b = f'<rect x="40" y="88" width="820" height="420" rx="14" fill="{PANEL}"/>'
    # row 1: cartridge -> cart pin 54 -> expansion pin 9
    y1, h = 130, 110
    b += box(70, y1, 220, h, [(t["f_cart"], 20, WHITE, BOLD), (t["f_cart2"], 20, WHITE, BOLD), (t["f_cart3"], 14, GREY, MONO)])
    b += box(340, y1, 220, h, [(t["f_c54"], 20, WHITE, BOLD), ("EXP6", 16, GREY, MONO)])
    b += box(610, y1, 220, h, [(t["f_exp"], 18, WHITE, BOLD), (t["f_p9"] + " · EXP6", 16, GREY, MONO)])
    b += arrow(290, y1 + h / 2, 338, y1 + h / 2)
    b += arrow(560, y1 + h / 2, 608, y1 + h / 2)
    # row 2 (right to left): resistor -> pin 3 -> audio mix -> A/V out
    y2 = 320
    b += arrow(720, y1 + h, 720, y2 - 2, RED2)
    # resistor symbol box
    b += box(610, y2, 220, h, [(t["f_res"], 24, RED2, BOLD), (t["f_p9"] + " → " + t["f_p3"], 15, WHITE, MONO)], hot=True)
    b += box(340, y2, 220, h, [(t["f_mix"], 20, WHITE, BOLD), (t["f_mix2"], 20, WHITE, BOLD), (t["f_p3"], 14, GREY, MONO)])
    b += box(70, y2, 220, h, [(t["f_out"], 20, WHITE, BOLD), (t["f_out2"], 15, GREY, SANS)])
    b += arrow(610, y2 + h / 2, 562, y2 + h / 2, RED2)
    b += arrow(340, y2 + h / 2, 292, y2 + h / 2)
    b += text(740, y2 - 26, t["f_add"], 15, RED2, BOLD, "start")
    b += text(450, 488, t["f_note"], 16, GREY, SANS, "middle")
    return frame(900, 550, t["f_title"], b)

def port(t):
    b = f'<rect x="40" y="88" width="820" height="550" rx="14" fill="{PANEL}"/>'
    b += text(64, 124, t["p_sub"], 16, GREY)
    # column of pins 1..9 as card-edge fingers
    px, py0, step = 300, 150, 44
    b += f'<rect x="{px-30}" y="{py0-14}" width="110" height="{step*9+20}" rx="8" fill="{PCB}" stroke="{PCB_EDGE}" stroke-width="2"/>'
    for i in range(1, 10):
        y = py0 + (i - 1) * step
        hot = i in (3, 9)
        named = i in t["p_names"]
        col = RED2 if hot else ("#E3C26B" if named else "#B79A52")
        b += f'<rect x="{px}" y="{y}" width="64" height="30" rx="3" fill="{col}"/>'
        b += text(px - 14, y + 21, f"{i:02d}", 16, RED2 if hot else WHITE, MONO, "end")
        if named:
            b += text(px + 90, y + 21, t["p_names"][i], 17, RED2 if hot else WHITE, BOLD if hot else SANS)
    b += text(px + 90, py0 + 4 * step + 21, t["p_other"], 15, GREY, SANS)
    # resistor link between pin 3 and pin 9 on the right side
    y3, y9 = py0 + 2 * step + 15, py0 + 8 * step + 15
    rx = 110
    b += f'<path d="M{px-40} {y3} L{rx} {y3} L{rx} {y3+90}" fill="none" stroke="{RED2}" stroke-width="3"/>'
    b += f'<path d="M{px-40} {y9} L{rx} {y9} L{rx} {y9-90}" fill="none" stroke="{RED2}" stroke-width="3"/>'
    # zig-zag resistor
    zs, ze = y3 + 90, y9 - 90
    seg = (ze - zs) / 8
    d = f"M{rx} {zs}"
    for k in range(8):
        d += f" L{rx + (16 if k % 2 == 0 else -16)} {zs + seg * (k + 0.5):.1f}"
    d += f" L{rx} {ze}"
    b += f'<path d="{d}" fill="none" stroke="{RED2}" stroke-width="3" stroke-linejoin="round"/>'
    b += text(rx + 26, (zs + ze) / 2 - 4, t["p_res"], 15, RED2, BOLD)
    b += text(rx + 26, (zs + ze) / 2 + 18, "47 kΩ", 20, RED2, BOLD)
    b += f'<circle cx="{px-40}" cy="{y3}" r="5" fill="{RED2}"/><circle cx="{px-40}" cy="{y9}" r="5" fill="{RED2}"/>'
    b += text(450, 580, t["p_check"], 15, GREY, SANS, "middle")
    b += text(450, 606, t["p_warn"], 15, WHITE, BOLD, "middle")
    return frame(900, 680, t["p_title"], b)

os.makedirs(OUT, exist_ok=True)
rsvg = shutil.which("rsvg-convert")
for lang, t in T.items():
    for name, fn in [("path", flow), ("port", port)]:
        svg = os.path.join(OUT, f"expaudio-{name}-{lang}.svg")
        open(svg, "w").write(fn(t))
        if rsvg:
            subprocess.run([rsvg, "-z", "2", "-o", svg[:-4] + ".png", svg], check=True)
            os.remove(svg)
        print(svg[:-4] + (".png" if rsvg else ".svg"))
