"""Compose the flat covers of the book from the author's figure and the AYOUNI logo: three fronts and three backs.

The setting is the house's (the Zayn book's tools/make_cover.py, COVER-02 and BACK-01 there): one column of type at the
left; the figure large, upright, cut by the right and bottom edges; the faces are the book's own (assets/fonts: EB Garamond,
Inter). Page 2194 x 2868, twice the logical 1097 x 1434. The author asked for three grounds to choose from (2026-11-29):
white, noir, and a colour, which is taken from the figure's own cloth.

The figure (assets/cover/source/aicha.webp, 1199 x 1312, on a ground of 254 254 254, the file the author supplied) is cut out
of its ground: the ground around it is made transparent, so that it stands on the cover's colour. Its painted pixels are
scaled and nothing else: never redrawn, regenerated or recoloured. Since 2 December 2026 the file is the one the author
supplied that day, redrawn by ChatGPT on his request to remove the strokes above the upper lip (FIGURE-02). The white cloth at its collar is part of the figure and
stays. The pixels of its outline that were mixed with the white ground are unmixed, so that no pale fringe shows on a dark
ground.

The backs are drawn on the same grounds, in the same faces and on the same column. The tagline of the title block opens
each; the description is made of the book's own sentences (src/structure.yaml, back_*), never new prose; then the author,
the imprint, the free reader's address with its QR code (decoded and checked), the shelf and the licence. A block that
would touch another stops the build.

    python tools/make_cover.py            the three fronts and the three backs, and cover.png / back.png in the ground
                                          that src/structure.yaml names (cover_ground: white, noir or colour)
"""
import hashlib
import io
import shutil
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "cover" / "source"
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets" / "cover"
FIGURE_SHA256 = "18dcb1df0d21baeea2f8cfd8b2ed8ffc4e699f799494e0276104343e959e486f"   # the file the author supplied (FIGURE-02); set by --pin
K = 2                                   # drawn at twice the logical 1097 x 1434
LW, LH = 1097, 1434
W, H = LW * K, LH * K

# The three grounds. Each names its inks: the title, the line under it, the body of the back, the quiet lines, the
# hairline, and whether the logo keeps its own colours (on white) or takes the title's ink.
GROUNDS = {
    "white": {"ground": (255, 255, 255), "title": (20, 20, 20), "accent": (168, 84, 12), "body": (58, 56, 52),
              "quiet": (110, 110, 106), "rule": (200, 198, 192), "logo": None, "qr_dark": (20, 20, 20), "qr_light": (255, 255, 255)},
    "noir": {"ground": (24, 26, 34), "title": (247, 241, 225), "accent": (240, 160, 40), "body": (206, 200, 188),
             "quiet": (170, 165, 160), "rule": (70, 72, 82), "logo": (247, 241, 225), "qr_dark": (24, 26, 34), "qr_light": (247, 241, 225)},
    "colour": {"ground": (19, 78, 94), "title": (250, 243, 226), "accent": (247, 190, 96), "body": (222, 228, 224),
               "quiet": (176, 200, 202), "rule": (64, 118, 132), "logo": (250, 243, 226), "qr_dark": (19, 78, 94), "qr_light": (250, 243, 226)},
}

LEFT = 84                               # logical px: the column of type
FIGURE_HEIGHT = 1000                    # logical px: the figure's height, cut by the foot of the page
FIGURE_RIGHT, FIGURE_TOP = 1257, 574    # logical px: where its right edge and its top stand (the right edge is off the page)
PLACES = "TUNIS · NIAMEY · PARIS · 2026"

_FACES = {"garamond": "EBGaramond-normal.woff2", "garamond-i": "EBGaramond-italic.woff2", "inter": "Inter-normal.woff2"}
_fonts = {}


def font(name, size):
    key = (name, size)
    if key not in _fonts:
        data = (FONTS / _FACES[name]).read_bytes()
        _fonts[key] = ImageFont.truetype(io.BytesIO(data), round(size * K), layout_engine=ImageFont.Layout.RAQM)
    return _fonts[key]


def _advances(text, fnt):
    """Each letter's advance, with the face's own kerning toward the next letter."""
    return [fnt.getlength(c + text[i + 1]) - fnt.getlength(text[i + 1]) if i + 1 < len(text) else fnt.getlength(c)
            for i, c in enumerate(text)]


def text_width(text, fnt, tracking=0.0):
    if not tracking:
        return fnt.getlength(text)
    return sum(_advances(text, fnt)) + tracking * fnt.size * (len(text) - 1)


def draw_text(d, x, y, text, fnt, fill, tracking=0.0):
    """One line at logical x, y (its top left); returns its box in page pixels."""
    x0 = x * K
    if not tracking:
        d.text((x0, y * K), text, font=fnt, fill=fill)
        return d.textbbox((x0, y * K), text, font=fnt)
    start = x0
    for c, adv in zip(text, _advances(text, fnt)):
        d.text((x0, y * K), c, font=fnt, fill=fill)
        x0 += adv + tracking * fnt.size
    top, bottom = d.textbbox((start, y * K), text, font=fnt)[1::2]
    return (round(start), top, round(x0), bottom)


def wrap(text, fnt, maxw):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if fnt.getlength(t) <= maxw * K or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = word
    return lines + [cur]


def figure_cutout():
    """The author's figure as RGBA at its source size, the ground around it transparent."""
    path = SRC / "aicha.webp"
    got = hashlib.sha256(path.read_bytes()).hexdigest()
    if got != FIGURE_SHA256:
        raise SystemExit(f"assets/cover/source/aicha.webp is not the file the author supplied (sha256 {got})")
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.int16)
    near = Image.fromarray(((a.min(axis=2) >= 240) * 255).astype(np.uint8), "L")
    work = near.copy()
    seeds = [(0, 0), (im.width - 1, 0), (0, im.height // 2), (im.width - 1, im.height // 2), (0, im.height - 1), (im.width - 1, im.height - 1)]
    for seed in seeds:
        if work.getpixel(seed) == 255:
            ImageDraw.floodfill(work, seed, 128)
    clear = np.asarray(work) == 128
    # the outline's pixels beside the cleared ground were mixed with it: unmix them
    grown = np.asarray(Image.fromarray((clear * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
    edge = grown & ~clear
    alpha = np.where(clear, 0.0, 1.0)
    alpha = np.where(edge, np.clip((250.0 - a.mean(axis=2)) / 190.0, 0.0, 1.0), alpha)
    rgb = a.astype(np.float32)
    unmixed = (rgb - 254.0 * (1.0 - alpha[..., None])) / np.maximum(alpha[..., None], 0.05)
    rgb = np.where(edge[..., None], np.clip(unmixed, 0, 255), rgb)
    rgb = np.where(clear[..., None], np.array([9.0, 1.0, 1.0]), rgb)        # scaling then bleeds the outline's ink, not white
    cut = Image.fromarray(np.dstack([rgb, alpha * 255.0]).astype(np.uint8), "RGBA")
    return cut.crop(cut.getbbox())


def figure_scaled(height):
    """The cut-out figure at a logical height, scaled with its transparency premultiplied, so that no fringe appears."""
    cut = figure_cutout()
    h = round(height * K)
    w = round(cut.width * h / cut.height)
    a = np.asarray(cut).astype(np.float32) / 255.0
    pre = np.dstack([a[..., :3] * a[..., 3:4], a[..., 3:4]])
    chans = [Image.fromarray((pre[..., i] * 255).astype(np.uint8), "L").resize((w, h), Image.LANCZOS) for i in range(4)]
    p = np.dstack([np.asarray(c).astype(np.float32) / 255.0 for c in chans])
    rgb = np.clip(p[..., :3] / np.maximum(p[..., 3:4], 1e-4), 0, 1)
    return Image.fromarray((np.dstack([rgb, p[..., 3:4]]) * 255).astype(np.uint8), "RGBA")


def logo(width, colour):
    """The AYOUNI logo at a logical width: in its own colours when `colour` is None, else in one ink."""
    im = Image.open(SRC / "ayouni-logo.png").convert("RGBA")
    im = im.crop(im.getbbox())
    im = im.resize((round(width * K), round(im.height * width * K / im.width)), Image.LANCZOS)
    if colour is None:
        return im
    mark = Image.new("RGBA", im.size, colour + (255,))
    mark.putalpha(im.split()[3])
    return mark


def make_front(st, name, figure):
    g = GROUNDS[name]
    cover = Image.new("RGBA", (W, H), g["ground"] + (255,))
    d = ImageDraw.Draw(cover)

    fx, fy = round(FIGURE_RIGHT * K - figure.width), FIGURE_TOP * K
    cover.alpha_composite(figure, (fx, fy))
    painted = Image.new("L", (W, H), 0)
    painted.paste(figure.split()[3], (fx, fy))

    cover.alpha_composite(logo(150, g["logo"]), (LEFT * K, 86 * K))
    boxes = [draw_text(d, LEFT - 4, 196, st["title"], font("garamond", 118), g["title"])]
    y = 352
    for line in wrap(st["subtitle"], font("garamond-i", 37), st.get("cover_subtitle_width", 560)):
        boxes.append(draw_text(d, LEFT, y, line, font("garamond-i", 37), g["accent"]))
        y += 47
    boxes.append(draw_text(d, LEFT, 1302, st["author"].upper(), font("inter", 26), g["title"], tracking=0.26))
    boxes.append(draw_text(d, LEFT, 1352, PLACES, font("inter", 14), g["quiet"], tracking=0.22))

    # no letter stands on the figure, and the title stays inside the page's margin
    margin = 12 * K
    for b in boxes:
        if b[2] > W - 60 * K:
            raise SystemExit(f"the cover: a line of type runs to {round(b[2] / K)} px, past the right margin")
        region = painted.crop((max(0, b[0] - margin), max(0, b[1] - margin), min(W, b[2] + margin), min(H, b[3] + margin)))
        if region.getbbox():
            raise SystemExit(f"the cover: a line of type at {tuple(round(v / K) for v in b)} px touches the figure")

    out = OUT / f"cover-{name}.png"
    cover.convert("RGB").save(out)
    print("wrote", out.name, cover.size, f"the figure {figure.width} x {figure.height} at ({fx}, {fy}), cut by the right and bottom edges;",
          f"{len(boxes)} lines of type, none on the figure")
    return out


BODY_SIZES = (27, 26, 25, 24, 23, 22)   # logical px: the description takes the largest that fits


def spaced_lines(d, x, y, text, fnt, fill, tracking, maxw):
    """Small capitals tracked, wrapped to maxw; returns the y under the last line."""
    words, line = text.split(), ""
    for w in words:
        t = (line + " " + w).strip()
        if text_width(t, fnt, tracking) <= maxw * K or not line:
            line = t
        else:
            draw_text(d, x, y, line, fnt, fill, tracking)
            y += round(fnt.size / K * 1.55)
            line = w
    draw_text(d, x, y, line, fnt, fill, tracking)
    return y + round(fnt.size / K * 1.55)


def rich(d, x, y, text, size, maxw, fill, bold_fill, lead=1.45, write=True):
    """A paragraph with **bold** runs, wrapped to maxw at logical size; the bold is the face thickened, as the reader does.
    Returns the y under it."""
    fnt = font("garamond", size)
    runs, bold = [], False
    for part in text.split("**"):
        runs += [(w, bold) for w in part.split()]
        bold = not bold
    space = fnt.getlength(" ")
    lines, cur, width = [], [], 0.0
    for w, b in runs:
        wl = fnt.getlength(w) + (2 if b else 0)
        if cur and width + space + wl > maxw * K:
            lines.append(cur)
            cur, width = [], 0.0
        width += (space if cur else 0) + wl
        cur.append((w, b))
    lines.append(cur)
    for ln in lines:
        x0 = x * K
        for w, b in ln:
            if write:
                d.text((x0, y * K), w, font=fnt, fill=bold_fill if b else fill, stroke_width=1 if b else 0,
                       stroke_fill=bold_fill if b else None)
            x0 += fnt.getlength(w) + (2 if b else 0) + space
        y += round(size * lead)
    return y


def qr_code(url, size, dark, light):
    """The free reader's address as a QR code, module by module, with its quiet zone, then read back."""
    import cv2
    import segno
    q = segno.make(url, error="m", micro=False)
    m = [list(r) for r in q.matrix]
    n, quiet = len(m), 4
    cell = (size * K) // (n + 2 * quiet)
    im = Image.new("RGB", (cell * (n + 2 * quiet),) * 2, light)
    dq = ImageDraw.Draw(im)
    for r, row in enumerate(m):
        for c, v in enumerate(row):
            if v:
                x0, y0 = (c + quiet) * cell, (r + quiet) * cell
                dq.rectangle((x0, y0, x0 + cell - 1, y0 + cell - 1), fill=dark)
    got, _, _ = cv2.QRCodeDetector().detectAndDecode(np.asarray(im.convert("L")))
    if got != url:
        raise SystemExit(f"the back cover: the QR code reads {got!r}, not {url!r}")
    return im


def portrait(size):
    """The author's portrait (assets/cover/source/author.png, from his own press material) as a disc, never enlarged."""
    ph = Image.open(SRC / "author.png").convert("RGB")
    side = min(ph.size)
    px = round(size * K)
    if px > side:
        raise SystemExit(f"the back cover: the portrait would be enlarged ({side} px to {px} px)")
    ph = ph.crop(((ph.width - side) // 2, (ph.height - side) // 2, (ph.width + side) // 2, (ph.height + side) // 2))
    ph = ph.resize((px, px), Image.LANCZOS)
    big = Image.new("L", (px * 4, px * 4), 0)
    ImageDraw.Draw(big).ellipse((0, 0, px * 4 - 1, px * 4 - 1), fill=255)
    return ph, big.resize((px, px), Image.LANCZOS)


def make_back(st, name, body, write=True):
    """The back cover on one ground, its description at `body` px; returns the free space above the author (negative:
    it overflows)."""
    g = GROUNDS[name]
    back = Image.new("RGB", (W, H), g["ground"])
    d = ImageDraw.Draw(back)
    right = LW - LEFT
    tw = right - LEFT

    y = spaced_lines(d, LEFT, 72, f"{st['title']} · {st['subtitle']}".upper(), font("inter", 14), g["quiet"], 0.16, tw)
    y += 16
    for sentence in st["tagline"].replace(". ", ".\n").split("\n"):
        draw_text(d, LEFT - 3, y, sentence, font("garamond", 60), g["title"])
        y += 70
    y += 22
    d.rectangle((LEFT * K, y * K, (LEFT + 64) * K, (y + 4) * K), fill=g["accent"])
    y += 34

    for para in st["back_blurb"]:
        if para.startswith("## "):
            y += 6
            draw_text(d, LEFT, y, para[3:].upper(), font("inter", 14), g["accent"], tracking=0.16)
            y += 30
        else:
            y = rich(d, LEFT, y, para, body, tw, g["body"], g["title"], write=write) + round(body / 2)
    if write:
        draw_text(d, LEFT, y + 2, st["back_runs"], font("inter", 17), g["title"])
    end_blurb = y + 30

    band = 1176                                     # the hairline above the imprint
    top = band - 186                                # the author's block
    if not write or end_blurb > top - 24:
        return top - 24 - end_blurb
    ph, mask = portrait(118)
    back.paste(ph, (LEFT * K, top * K), mask)
    tx = LEFT + 118 + 30
    draw_text(d, tx, top + 4, st["author"].upper(), font("inter", 16), g["title"], tracking=0.2)
    note_end = rich(d, tx, top + 36, st["back_author_note"], 18, right - tx, g["body"], g["title"], lead=1.42)
    if note_end > band - 16:
        raise SystemExit(f"the back cover: the author's note runs into the imprint ({note_end - (band - 16)} px too long)")

    d.rectangle((LEFT * K, band * K, right * K, band * K + 1), fill=g["rule"])
    lg = logo(150, g["logo"])
    back.paste(lg, (LEFT * K, (band + 34) * K), lg)
    draw_text(d, LEFT, band + 34 + round(lg.height / K) + 16, st["series"].upper(), font("inter", 14), g["quiet"], tracking=0.2)

    qr = qr_code(st["back_url"], 140, g["qr_dark"], g["qr_light"])
    back.paste(qr, (right * K - qr.width, (band + 22) * K))
    rest = st["back_url"].split("://", 1)[1]
    host, path = "/".join(rest.split("/", 2)[0:2]) + "/", rest.split("/", 2)[2]
    qx = right - round(qr.width / K) - 22
    f1, f2 = font("inter", 19), font("inter", 15)
    for i, (s, f, c) in enumerate(((st["back_free"], f1, g["title"]), (host, f2, g["quiet"]), (path, f2, g["quiet"]))):
        draw_text(d, qx - round(f.getlength(s) / K), band + 40 + (0, 36, 60)[i], s, f, c)

    foot = 1378
    fc = font("inter", 14)
    cat = st["back_category"].upper()
    lic = st["back_licence"].upper()
    draw_text(d, LEFT, foot, cat, fc, g["quiet"], tracking=0.12)
    lw = text_width(lic, fc, 0.12) / K
    draw_text(d, right - round(lw), foot, lic, fc, g["quiet"], tracking=0.12)
    if LEFT + text_width(cat, fc, 0.12) / K > right - lw - 30:
        raise SystemExit("the back cover: the shelf and the licence touch")

    out = OUT / f"back-{name}.png"
    back.save(out)
    print("wrote", out.name, back.size, f"body {body} px, {top - 24 - end_blurb} px free above the author")
    return top - 24 - end_blurb


def main():
    st = yaml.safe_load((ROOT / "src" / "structure.yaml").read_text(encoding="utf-8"))
    figure = figure_scaled(FIGURE_HEIGHT)
    for name in GROUNDS:
        make_front(st, name, figure)
    for body in BODY_SIZES:
        if make_back(st, "noir", body, write=False) >= 0:
            break
    else:
        raise SystemExit(f"the back cover's description does not fit at {BODY_SIZES[-1]} px: shorten it in src/structure.yaml")
    for name in GROUNDS:
        make_back(st, name, body)
    chosen = st.get("cover_ground", "noir")
    if chosen not in GROUNDS:
        raise SystemExit(f"src/structure.yaml: cover_ground is one of {', '.join(GROUNDS)}")
    shutil.copyfile(OUT / f"cover-{chosen}.png", OUT / "cover.png")
    shutil.copyfile(OUT / f"back-{chosen}.png", OUT / "back.png")
    print(f"cover.png and back.png are the {chosen} ground")


if __name__ == "__main__":
    if "--pin" in sys.argv:
        print(hashlib.sha256((SRC / "aicha.webp").read_bytes()).hexdigest())
        sys.exit(0)
    sys.exit(main())
