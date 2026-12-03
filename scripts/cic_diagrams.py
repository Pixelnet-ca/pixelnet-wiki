"""Generate original PixelNet diagrams for the NES region-free (CIC) wiki guide (EN/FR).

Usage:  python scripts/cic_diagrams.py docs/assets/guides/nes-region-free
Needs rsvg-convert (librsvg) and the brand fonts installed. Without rsvg-convert the
SVGs are kept so they can be rendered another way (e.g. a headless browser at 2x).
"""
import os, shutil, subprocess, sys

OUT = sys.argv[1]
NAVY, PANEL, RED, RED2, GREY, WHITE = "#0B1220", "#1A2A48", "#D52B1E", "#FF4A3D", "#A7B1C4", "#F8FAFC"
PCB, PCB_EDGE = "#2E6B4F", "#3F8F69"
SANS, BOLD, TITLE, MONO = "IBM Plex Sans", "IBM Plex Sans SemiBold", "Sora ExtraBold", "IBM Plex Mono Medium"

T = {
    "en": {
        "p_title": "Find pin 4 on the lockout chip",
        "p_top": "Top view, notch on the left",
        "p_notch": "Notch / dot",
        "p_pin1": "Pin 1",
        "p_cut": "Cut or lift this pin",
        "p_count": "Pins 1 to 8 run left to right along the bottom row",
        "s_title": "Cutting pin 4: side view",
        "s_before": "Before", "s_after": "After",
        "s_pad": "Pad", "s_board": "Motherboard",
        "s_note1": "Cut close to the board,",
        "s_note2": "then bend the leg up",
        "s_gap": "Gap: no contact",
    },
    "fr": {
        "p_title": "Trouver la broche 4 de la puce de verrouillage",
        "p_top": "Vue de dessus, encoche à gauche",
        "p_notch": "Encoche / point",
        "p_pin1": "Broche 1",
        "p_cut": "Couper ou soulever cette broche",
        "p_count": "Les broches 1 à 8 vont de gauche à droite sur la rangée du bas",
        "s_title": "Couper la broche 4 : vue de côté",
        "s_before": "Avant", "s_after": "Après",
        "s_pad": "Pastille", "s_board": "Carte mère",
        "s_note1": "Coupez près de la carte,",
        "s_note2": "puis relevez la patte",
        "s_gap": "Espace : aucun contact",
    },
}

def text(x, y, s, size=20, fill=WHITE, font=SANS, anchor="start"):
    s = s.replace("&", "&amp;")
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{s}</text>'

def frame(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" rx="18" fill="{NAVY}"/>'
            f'<rect x="0" y="0" width="{w}" height="6" fill="{RED}"/>'
            + text(36, 58, title, 28, WHITE, TITLE) + body
            + text(w - 28, h - 18, "PIXELNET", 14, GREY, MONO, "end") + '</svg>')

def pinout(t):
    b = f'<rect x="40" y="88" width="820" height="410" rx="14" fill="{PANEL}"/>'
    b += text(64, 126, t["p_top"], 18, GREY)
    # board + chip body
    cx, cy, cw, ch = 210, 200, 480, 150
    b += f'<rect x="{cx-60}" y="{cy-70}" width="{cw+120}" height="{ch+140}" rx="10" fill="{PCB}" stroke="{PCB_EDGE}" stroke-width="2"/>'
    step = cw / 8
    for i in range(8):
        x = cx + step * (i + 0.5) - 11
        hot = i == 3
        col = RED2 if hot else GREY
        # bottom row: pins 1..8 left to right; top row: 16..9 left to right
        b += f'<rect x="{x:.1f}" y="{cy+ch}" width="22" height="26" rx="2" fill="{col}"/>'
        b += f'<rect x="{x:.1f}" y="{cy-26}" width="22" height="26" rx="2" fill="{GREY}"/>'
        b += text(x + 11, cy + ch + 50, str(i + 1), 17, RED2 if hot else WHITE, MONO, "middle")
        b += text(x + 11, cy - 36, str(16 - i), 15, GREY, MONO, "middle")
    b += f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="6" fill="#111"/>'
    b += f'<path d="M{cx} {cy+ch/2-22} A 22 22 0 0 1 {cx} {cy+ch/2+22}" fill="{PANEL}"/>'
    b += f'<circle cx="{cx+28}" cy="{cy+ch-26}" r="8" fill="#333"/>'
    b += text(cx + cw / 2, cy + ch / 2 - 4, "3193A", 30, WHITE, MONO, "middle")
    b += text(cx + cw / 2, cy + ch / 2 + 28, "CIC · 10NES", 17, GREY, MONO, "middle")
    # labels
    b += f'<line x1="{cx+14}" y1="{cy+ch/2}" x2="96" y2="{cy+ch/2}" stroke="{WHITE}" stroke-width="2"/>'
    b += text(96, cy + ch / 2 - 10, t["p_notch"], 15, WHITE, BOLD, "middle")
    p4x = cx + step * 3.5
    b += f'<rect x="{p4x-30}" y="{cy+ch-6}" width="60" height="70" rx="8" fill="none" stroke="{RED2}" stroke-width="3" stroke-dasharray="7 5"/>'
    b += f'<line x1="{p4x+30}" y1="{cy+ch+40}" x2="{p4x+150}" y2="{cy+ch+88}" stroke="{RED2}" stroke-width="2.5"/>'
    b += text(p4x + 156, cy + ch + 94, t["p_cut"], 19, RED2, BOLD)
    b += text(450, 476, t["p_count"], 16, GREY, SANS, "middle")
    return frame(900, 540, t["p_title"], b)

def side(t):
    b = ""
    for i, (lab, cut) in enumerate([(t["s_before"], False), (t["s_after"], True)]):
        x = 40 + i * 430
        b += f'<rect x="{x}" y="88" width="400" height="330" rx="14" fill="{PANEL}" stroke="{RED if cut else PANEL}" stroke-width="2"/>'
        b += text(x + 24, 128, lab, 24, RED2 if cut else WHITE, BOLD)
        bx, by = x + 40, 300                     # board top edge
        b += f'<rect x="{bx}" y="{by}" width="320" height="30" rx="4" fill="{PCB}" stroke="{PCB_EDGE}" stroke-width="2"/>'
        b += text(bx + 14, by + 52, t["s_board"], 15, GREY, SANS)
        b += f'<rect x="{bx+70}" y="{by-90}" width="180" height="50" rx="5" fill="#111"/>'   # chip body
        lx = bx + 160
        b += f'<rect x="{lx-22}" y="{by-6}" width="44" height="7" rx="2" fill="#C9CED8"/>'  # pad + solder
        b += text(lx - 30, by - 4, t["s_pad"], 14, GREY, SANS, "end")
        if not cut:
            b += f'<path d="M{lx-7} {by-40} L{lx-7} {by-22} L{lx-3} {by-14} L{lx-3} {by+38} L{lx+3} {by+38} L{lx+3} {by-14} L{lx+7} {by-22} L{lx+7} {by-40} Z" fill="{GREY}"/>'
        else:
            b += f'<rect x="{lx-3}" y="{by-8}" width="6" height="46" fill="{GREY}"/>'          # stub left in the hole
            b += (f'<path d="M{lx-7} {by-40} L{lx-7} {by-30} Q{lx-7} {by-22} {lx+2} {by-24} '
                  f'L{lx+46} {by-36} L{lx+44} {by-44} L{lx+4} {by-33} Q{lx+7} {by-32} {lx+7} {by-36} L{lx+7} {by-40} Z" fill="{RED2}"/>')
            b += f'<line x1="{lx-14}" y1="{by-14}" x2="{lx+30}" y2="{by-14}" stroke="{WHITE}" stroke-width="1.5" stroke-dasharray="4 4"/>'
            b += text(lx + 36, by - 9, t["s_gap"], 14, WHITE, SANS)
            b += text(x + 200, 170, t["s_note1"], 17, WHITE, BOLD, "middle")
            b += text(x + 200, 194, t["s_note2"], 17, WHITE, BOLD, "middle")
    return frame(900, 460, t["s_title"], b)

os.makedirs(OUT, exist_ok=True)
rsvg = shutil.which("rsvg-convert")
for lang, t in T.items():
    for name, fn in [("pinout", pinout), ("cut", side)]:
        svg = os.path.join(OUT, f"cic-{name}-{lang}.svg")
        open(svg, "w").write(fn(t))
        if rsvg:
            subprocess.run([rsvg, "-z", "2", "-o", svg[:-4] + ".png", svg], check=True)
            os.remove(svg)
        print(svg[:-4] + (".png" if rsvg else ".svg"))
