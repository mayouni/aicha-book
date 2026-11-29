"""Draws the front and the back cover of the book: assets/cover/cover.png and back.png.

    python tools/make_cover.py

It needs Pillow and two type families of the machine it runs on (Georgia and Segoe UI on Windows;
the faces it falls back to are DejaVu). The drawings are committed: a reader's machine needs none.
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H = 1600, 2400
PAPER, INK, SOFT, ACCENT, MARK, LINE = "#f6f1e7", "#1c2430", "#4d5968", "#0f5c7a", "#f3c74f", "#d8cfbf"


def face(names, size):
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


SERIF = ["georgiab.ttf", "DejaVuSerif-Bold.ttf"]
SERIF_PLAIN = ["georgia.ttf", "DejaVuSerif.ttf"]
SANS = ["segoeui.ttf", "DejaVuSans.ttf"]
SANS_BOLD = ["segoeuib.ttf", "DejaVuSans-Bold.ttf"]
MONO = ["consola.ttf", "DejaVuSansMono.ttf"]


def wrap(draw, text, font, width):
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            line = trial
        else:
            lines.append(line)
            line = word
    return lines + [line]


def front():
    image = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(image)
    d.rectangle([0, 0, W, 26], fill=ACCENT)
    d.text((140, 190), "AYOUNI PRESS", font=face(SANS_BOLD, 38), fill=ACCENT)
    # a folder, drawn as the lines of its listing: the book's subject is a folder of text files
    mono = face(MONO, 44)
    y = 420
    for name, note in [("aicha.zpia", "who she is"), ("knowledge/", "what she knows"), ("texts/", "what she quotes"),
                       ("lexicon/", "the words people use"), ("dialogues/", "her acts"), ("memory/", "what she was told")]:
        d.text((140, y), name, font=mono, fill=INK)
        d.text((640, y), note, font=face(SANS, 40), fill=SOFT)
        d.line([140, y + 74, W - 140, y + 74], fill=LINE, width=2)
        y += 104
    d.rectangle([140, 1250, 300, 1266], fill=MARK)
    d.text((132, 1300), "Aicha", font=face(SERIF, 330), fill=INK)
    sub = face(SERIF_PLAIN, 64)
    y = 1740
    for line in wrap(d, "A programmable assistant made of text files, and the discipline that keeps her answers true", sub, W - 280):
        d.text((140, y), line, font=sub, fill=SOFT)
        y += 88
    d.text((140, H - 260), "Mansour Ayouni", font=face(SANS_BOLD, 62), fill=INK)
    d.text((140, H - 170), "Fourth of the AYOUNI books", font=face(SANS, 40), fill=SOFT)
    image.save(ROOT / "assets" / "cover" / "cover.png", optimize=True)


def back():
    image = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(image)
    d.rectangle([0, 0, W, 26], fill=MARK)
    big = face(SERIF_PLAIN, 78)
    y = 300
    for line in wrap(d, "She answers from what the folder says, shows the fact and its line, and writes nothing before a yes.", big, W - 280):
        d.text((140, y), line, font=big, fill=PAPER)
        y += 112
    body = face(SANS, 44)
    y += 90
    for paragraph in [
        "Aicha is the Softanza assistant: a folder of text files and one small program. Change the folder and she is another assistant, in another trade and another language.",
        "This book builds her from the first fact to the last guard: how she reads a question, when she quotes a text, how an act waits for its yes, how a local model is judged by a court before it may name anything, how she hears and speaks.",
        "Every claim comes with the number that was measured for it.",
    ]:
        for line in wrap(d, paragraph, body, W - 280):
            d.text((140, y), line, font=body, fill="#d5dde6")
            y += 66
        y += 44
    d.text((140, H - 250), "AYOUNI PRESS", font=face(SANS_BOLD, 40), fill=MARK)
    d.text((140, H - 180), "Free to read and share under CC BY-NC-ND 4.0", font=face(SANS, 36), fill="#d5dde6")
    image.save(ROOT / "assets" / "cover" / "back.png", optimize=True)


if __name__ == "__main__":
    front()
    back()
    print("wrote assets/cover/cover.png and back.png")
