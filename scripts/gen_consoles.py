"""Generate docs/consoles/** (EN + FR) from scripts/consoles_data.py.

Usage:  python scripts/gen_consoles.py
Also rewrites the "Consoles" block of the nav in mkdocs.yml.
"""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from consoles_data import BRANDS, CATS, NAME_FR, MODEL_FR, MAKERS
from ratings_data import R as RATINGS, RATING_LABELS, DIFF_LABELS, SOURCES  # noqa: E402

OUT = ROOT / "docs" / "consoles"
# Guides that aren't about one mod, so no console page links to them.
GENERAL_GUIDES = {"index.md", "scalers.md", "power-supplies.md"}

L = {
    "en": dict(
        models="Models", model="Model", note="Note", console="Console", years="Years",
        pn="PixelNet installs it", pn_req="PixelNet installs it (on request)", kit="PixelNet cap kit", shop_t="See it in the shop", shop_c="{name} mods, repairs and kits in the PixelNet shop", guide="Guide", ni="No install", by="by", buy="Buy", community="Community", install="Install",
        how_t="How the ratings work",
        how=("**Community rating** (1 to 5 stars) sums up what modders say in forums, on Reddit and in reviews: how well the mod works, how reliable it is and whether it's worth it. "
             "**Install difficulty** (0 to 4) says how hard it is to install yourself and what skills you need. "
             "These are a guide based on public opinion, not lab tests. Mods change with new versions: if you see something out of date, write to us."),
        sources_t="Main sources", diff_t="Difficulty levels", rate_t="Rating levels",
        makers="Mod makers", makers_b="Mods marked with a maker's name are designed by them. Buy from the maker directly: you support the people who make these mods.",
        intro="Pick a brand, then a console, to see every mod available for it, grouped by type.",
        legend=("**Legend:** :material-wrench: **PixelNet installs it** (shop product, or on request: write to us) · "
                ":material-book-open-variant: **Guide** on this wiki · "
                ":material-power-plug: **No install** (cart, adapter or software) · "
                ":material-cart: **Buy** from the official source"),
        consoles_in="Consoles", mods_n="{n} mods",
        help_t="Want a mod installed?",
        help=("PixelNet installs mods and repairs consoles on request, even for mods not listed in the shop. "
              "Write to [support@pixelnet.ca](mailto:support@pixelnet.ca) or visit [pixelnet.ca](https://pixelnet.ca)."),
        start="Not sure where to start?",
        start_b="For most consoles: **recap** first if it's old, then **video** (RGB or HDMI), then **games & storage**.",
    ),
    "fr": dict(
        models="Modèles", model="Modèle", note="Note", console="Console", years="Années",
        pn="Installé par PixelNet", pn_req="Installé par PixelNet (sur demande)", kit="Kit de condensateurs PixelNet", shop_t="Voir dans la boutique", shop_c="Mods, réparations et kits {name} dans la boutique PixelNet", guide="Guide", ni="Sans installation", by="par", buy="Acheter", community="Communauté", install="Installation",
        how_t="Comment fonctionnent les notes",
        how=("La **note de la communauté** (1 à 5 étoiles) résume ce que disent les moddeurs sur les forums, Reddit et dans les critiques : si le mod fonctionne bien, s'il est fiable et s'il en vaut la peine. "
             "La **difficulté d'installation** (0 à 4) indique à quel point c'est dur à installer soi-même et les compétences requises. "
             "C'est un guide basé sur l'opinion publique, pas des tests en labo. Les mods changent avec les nouvelles versions : si quelque chose n'est plus à jour, écris-nous."),
        sources_t="Sources principales", diff_t="Niveaux de difficulté", rate_t="Niveaux de note",
        makers="Concepteurs de mods", makers_b="Les mods marqués du nom d'un concepteur sont conçus par lui. Achète directement chez le concepteur : tu soutiens ceux qui créent ces mods.",
        intro="Choisis une marque, puis une console, pour voir tous les mods offerts, classés par type.",
        legend=("**Légende :** :material-wrench: **Installé par PixelNet** (produit en boutique, ou sur demande : écris-nous) · "
                ":material-book-open-variant: **Guide** sur ce wiki · "
                ":material-power-plug: **Sans installation** (cartouche, adaptateur ou logiciel) · "
                ":material-cart: **Acheter** à la source officielle"),
        consoles_in="Consoles", mods_n="{n} mods",
        help_t="Tu veux faire installer un mod ?",
        help=("PixelNet installe des mods et répare des consoles sur demande, même pour des mods absents de la boutique. "
              "Écris à [support@pixelnet.ca](mailto:support@pixelnet.ca) ou visite [pixelnet.ca](https://pixelnet.ca)."),
        start="Tu ne sais pas par où commencer ?",
        start_b="Pour la plupart des consoles : d'abord un **recap** si elle est vieille, ensuite la **vidéo** (RGB ou HDMI), puis **jeux et stockage**.",
    ),
}


# ── PixelNet shop links (pixelnet.ca) ─────────────────────────────────
# Keep in step with the live store: only ACTIVE products and published collections.
SHOP = "https://pixelnet.ca"
# (console slug, mod name) -> product handle. These mods also get the "PixelNet installs it" tag.
STORE_PRODUCTS = {
    ("nes", "Lava RGB 2.0"): "lava-rgb-nes",
    ("nes", "NESRGB"): "nesrgb-nes",
    ("nes", "Nin10-Drawer"): "nin10-drawer-nes",
    ("snes", "CleanRGB + EdgeBuster (RetroSix)"): "cleanrgb-edgebuster-retrosix-super-nintendo",
    ("genesis", "Triple Bypass (3BP)"): "triple-bypass-3bp-genesis",
    ("genesis", "Recap"): "recap-genesis",
    ("master-system", "Recap"): "recap-master-system",
    ("game-gear", "Recap (essential)"): "recap-game-gear",
    ("dreamcast", "GDEMU"): "gdemu-dreamcast",
    ("playstation", "XStation"): "xstation-playstation",
    ("2600", "Recap"): "recap-atari-2600",
}
# console slug -> DIY cap kit handle (linked on the console's recap entry)
STORE_KITS = {
    "nes": "cap-kit-nes", "snes": "cap-kit-super-nintendo", "n64": "cap-kit-nintendo-64",
    "game-boy": "cap-kit-game-boy", "game-boy-color": "cap-kit-game-boy-color", "game-boy-advance": "cap-kit-game-boy-advance",
    "master-system": "cap-kit-master-system", "genesis": "cap-kit-genesis", "saturn": "cap-kit-sega-saturn",
    "dreamcast": "cap-kit-dreamcast", "game-gear": "cap-kit-game-gear", "playstation": "cap-kit-playstation",
    "playstation-2": "cap-kit-playstation-2", "2600": "cap-kit-atari-2600",
}
# console slug -> shop collection handle
STORE_COLLECTIONS = {
    "nes": "nes", "snes": "super-nintendo", "n64": "nintendo-64", "gamecube": "gamecube", "wii": "wii",
    "game-boy": "game-boy", "game-boy-color": "game-boy-color", "game-boy-advance": "game-boy-advance",
    "master-system": "master-system", "genesis": "genesis-mega-drive", "saturn": "sega-saturn",
    "dreamcast": "dreamcast", "game-gear": "game-gear", "playstation": "playstation",
    "playstation-2": "playstation-2", "psp": "psp", "2600": "atari-2600", "5200": "atari-5200",
    "7800": "atari-7800", "lynx": "atari-lynx", "jaguar": "atari-jaguar", "turbografx-16": "turbografx-16",
    "neo-geo": "neo-geo-aes", "neo-geo-pocket-color": "neo-geo-pocket-color", "xbox": "xbox",
    "3do": "3do", "colecovision": "colecovision", "intellivision": "intellivision", "vectrex": "vectrex",
}


def shop_url(kind, handle, lang):
    return f"{SHOP}{'/fr' if lang == 'fr' else ''}/{kind}/{handle}"


def sfx(lang):
    return ".fr.md" if lang == "fr" else ".md"


def bname(b, lang):
    return b.get("name_fr", b["name"]) if lang == "fr" else b["name"]


def n_mods(c):
    return sum(len(v) for v in c["mods"].values())


def console_page(b, c, lang):
    t = L[lang]
    o = [f"# {c['name']}", "", f"*{c['years']}* · {c[lang]}", ""]
    o += [f"| {t['model']} | {t['note']} |", "|---|---|"]
    o += [f"| **{m[0] if lang == 'en' else MODEL_FR.get(m[0], m[0])}** | {m[1] if lang == 'en' else m[2]} |" for m in c["models"]]
    o += ["", t["legend"], ""]
    for key, en, fr in CATS:
        mods = c["mods"].get(key)
        if not mods:
            continue
        o += [f"## {en if lang == 'en' else fr}", ""]
        for m in mods:
            tags = []
            prod = STORE_PRODUCTS.get((c["slug"], m["n"]))
            if prod:
                tags.append(f"[:material-wrench: **{t['pn']}**]({shop_url('products', prod, lang)})")
            elif not m.get("ni") and not m.get("nopn"):
                # PixelNet installs almost any mod on request: link to the contact page.
                tags.append(f"[:material-wrench: **{t['pn_req']}**]({shop_url('pages', 'contact', lang)})")
            kit = STORE_KITS.get(c["slug"])
            if kit and m["n"].startswith("Recap"):
                tags.append(f"[:material-cart: {t['kit']}]({shop_url('products', kit, lang)})")
            if m.get("guide"):
                tags.append(f"[:material-book-open-variant: {t['guide']}](../../{m['guide']})")
            if m.get("by"):
                mk = MAKERS[m["by"]]
                tags.append(f":material-account-hard-hat: {t['by']} [{mk['name']}]({mk['url']}){{ target=_blank }}")
            buy = m.get("buy")
            if buy is None and m.get("by"):
                buy = MAKERS[m["by"]]["shop"]
            if buy:
                tags.append(f"[:material-cart: {t['buy']}]({buy}){{ target=_blank }}")
            if m.get("ni"):
                tags.append(f":material-power-plug: {t['ni']}")
            name = NAME_FR.get(m["n"], m["n"]) if lang == "fr" else m["n"]
            o += [f"### {name}", "", m[lang], ""]
            rt = RATINGS.get((c["slug"], m["n"]))
            if rt:
                r, d, wen, wfr = rt
                rl = RATING_LABELS[r][0 if lang == "en" else 1]
                dl = DIFF_LABELS[d]
                stars = "★" * r + "☆" * (5 - r)
                bar = "■" * d + "□" * (4 - d)
                o += [f'<div class="pn-rate" markdown>',
                      f'<span class="pn-k">{t["community"]}</span> <span class="pn-stars pn-r{r}">{stars}</span> **{rl}** · {wen if lang == "en" else wfr}',
                      "",
                      f'<span class="pn-k">{t["install"]}</span> <span class="pn-bar pn-d{d}">{bar}</span> **{dl[0] if lang == "en" else dl[1]}** · {dl[2] if lang == "en" else dl[3]}',
                      "</div>", ""]
            if tags:
                o += [" · ".join(tags), ""]
    o += [f'!!! tip "{t["help_t"]}"', f"    {t['help']}"]
    coll = STORE_COLLECTIONS.get(c["slug"])
    if coll:
        o += ["", f"    [:material-store: {t['shop_c'].format(name=c['name'])}]({shop_url('collections', coll, lang)})"]
    o += [""]
    return "\n".join(o)


def brand_page(b, lang):
    t = L[lang]
    o = [f"# {bname(b, lang)}", "", b[lang], "",
         f"| {t['console']} | {t['years']} | |", "|---|---|---|"]
    for c in b["consoles"]:
        o.append(f"| [**{c['name']}**]({c['slug']}.md) | {c['years']} | {c[lang]} |")
    o += ["", f'!!! tip "{t["help_t"]}"', f"    {t['help']}", ""]
    return "\n".join(o)


def index_page(lang):
    t = L[lang]
    o = ["# Consoles", "", t["intro"], "", t["legend"], ""]
    for b in BRANDS:
        o += [f"## [{bname(b, lang)}]({b['slug']}/index.md)", "", b[lang], ""]
        for c in b["consoles"]:
            o.append(f"- [{c['name']}]({b['slug']}/{c['slug']}.md) · *{t['mods_n'].format(n=n_mods(c))}*")
        o.append("")
    o += [f"## {t['how_t']}", "", t["how"], "", f"**{t['rate_t']}**", ""]
    for r in range(5, 0, -1):
        o.append(f"- <span class=\"pn-stars pn-r{r}\">{'★'*r}{'☆'*(5-r)}</span> {RATING_LABELS[r][0 if lang=='en' else 1]}")
    o += ["", f"**{t['diff_t']}**", ""]
    for d in range(5):
        dl = DIFF_LABELS[d]
        o.append(f"- <span class=\"pn-bar pn-d{d}\">{'■'*d}{'□'*(4-d)}</span> **{dl[0] if lang=='en' else dl[1]}** · {dl[2] if lang=='en' else dl[3]}")
    o += ["", f"**{t['sources_t']}:** " + " · ".join(f"[{n}]({u}){{ target=_blank }}" for n, u in SOURCES), ""]
    o += [f"## {t['makers']}", "", t["makers_b"], ""]
    for k, mk in MAKERS.items():
        n = sum(1 for b in BRANDS for c in b["consoles"] for v in c["mods"].values() for m in v if m.get("by") == k)
        where = mk['where'] if lang == 'en' else mk['ou']
        o.append(f"- [**{mk['name']}**]({mk['url']}){{ target=_blank }}{f' ({where})' if where else ''} · *{t['mods_n'].format(n=n)}* · [:material-cart: {t['buy']}]({mk['shop']}){{ target=_blank }}")
    o.append("")
    o += [f'!!! info "{t["start"]}"', f"    {t['start_b']}", ""]
    return "\n".join(o)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    for lang in ("en", "fr"):
        write(OUT / f"index{sfx(lang)}", index_page(lang))
        for b in BRANDS:
            write(OUT / b["slug"] / f"index{sfx(lang)}", brand_page(b, lang))
            for c in b["consoles"]:
                write(OUT / b["slug"] / f"{c['slug']}{sfx(lang)}", console_page(b, c, lang))

    # nav block
    nav = ["  - Consoles:", "      - consoles/index.md"]
    for b in BRANDS:
        nav.append(f"      - {b['name']}:")
        nav.append(f"          - consoles/{b['slug']}/index.md")
        for c in b["consoles"]:
            nav.append(f"          - \"{c['name']}\": consoles/{b['slug']}/{c['slug']}.md")
    yml = ROOT / "mkdocs.yml"
    s = yml.read_text(encoding="utf-8")
    s = re.sub(r"  - Consoles:\n(?:      .*\n)+", "\n".join(nav) + "\n", s)
    yml.write_text(s, encoding="utf-8")
    total = sum(n_mods(c) for b in BRANDS for c in b["consoles"])

    # Every guide must be linked from a mod (guide="guides/<file>.md"), or this rebuild would drop
    # any link added by hand to a console page. Warn about guides no mod points to.
    linked = {m["guide"] for b in BRANDS for c in b["consoles"] for ms in c["mods"].values() for m in ms if m.get("guide")}
    for g in sorted((ROOT / "docs" / "guides").glob("*.md")):
        rel = f"guides/{g.name}"
        if g.name in GENERAL_GUIDES or g.name.endswith(".fr.md") or rel in linked:
            continue
        print(f"WARNING: {rel} is not linked from any console page: add guide=\"{rel}\" to its mod in consoles_data.py")
    for rel in sorted(linked):
        if not (ROOT / "docs" / rel).exists():
            print(f"WARNING: guide={rel!r} in consoles_data.py points to a missing file")
    print(f"{len(BRANDS)} brands, {sum(len(b['consoles']) for b in BRANDS)} consoles, {total} mods")


if __name__ == "__main__":
    main()
