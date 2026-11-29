"""Builds the reader of the book from src/en/*.md: one self-contained page, en/index.html.

    python tools/build_book.py

A chapter is a Markdown file that begins with a few lines of `key: value` between two `---` lines:
number, title, status (draft, review or published). The build refuses a chapter with no title,
a status the house does not know, a chapter that does not end with "Where it stands", and a
sentence of the class the house's voice rule refuses. It needs Python and the `markdown` package.
"""
import html
import pathlib
import re
import sys

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
TITLE = "Aicha"
SUBTITLE = "A programmable assistant made of text files, and the discipline that keeps her answers true"
AUTHOR = "Mansour Ayouni"
SERIES = "Fourth of the AYOUNI books"
COLOPHON = "Copyright © 2026 Mansour Ayouni. Free to read and share under CC BY-NC-ND 4.0; code under the MIT licence."
STAGES = {"draft": "Draft", "review": "In review", "published": "Published"}
VOICE = [r"\bnot yet\b", r"\b(?:is|are|was|were|has|have)\s+not\b[^.]{0,40}\byet\b", r"\bnobody ha[sd]\b", r"\bno one ha[sd]\b",
         r"\bnever (?:been|run|measured|shown|tested|perceived)\b", r"\bhas not been\b", r"\blimits?:",
         r"\bnot (?:been )?(?:measured|shown|tested|perceived|run)\b", r"\bunmeasured\b", r"\buntested\b", r"\bunproven\b",
         r"\byet to\b", r"\bnothing runs\b", r"\bsubstrate\b", r"\bmakers?\b", r"\bleverage\b", r"\butilize\b",
         r"\bbest practices?\b", r"\bstakeholders\b", r"\bweak\b", r"\bfalls short\b", r"\brevolutionary\b"]

CSS = """
:root{--paper:#f6f1e7;--card:#fffdf8;--ink:#1c2430;--soft:#4d5968;--line:#d8cfbf;--accent:#0f5c7a;--mark:#f3c74f}
*{box-sizing:border-box}html{font-size:18px;scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font:1rem/1.65 Georgia,"Iowan Old Style","Times New Roman",serif}
a{color:var(--accent)}a:focus-visible,summary:focus-visible{outline:3px solid var(--mark);outline-offset:2px}
.shell{display:grid;grid-template-columns:19rem 1fr;min-height:100vh}
aside{background:var(--card);border-right:1px solid var(--line);padding:1.2rem 1rem;position:sticky;top:0;height:100vh;overflow-y:auto;font:0.86rem/1.4 system-ui,"Segoe UI",Arial,sans-serif}
aside .book{font:700 1.3rem/1.2 Georgia,serif;margin:0 0 .2rem}aside .by{color:var(--soft);margin:0 0 1rem}
aside ol{list-style:none;margin:0;padding:0}aside li{margin:0}
aside a{display:block;padding:.32rem .4rem;border-radius:.3rem;text-decoration:none;color:var(--ink)}
aside a:hover{background:#efe8d9}aside .n{display:inline-block;width:1.7rem;color:var(--soft)}
main{max-width:44rem;padding:2rem 1.4rem 5rem;margin:0 auto;width:100%}
.cover{min-height:70vh;display:flex;flex-direction:column;justify-content:center;border-bottom:1px solid var(--line);margin-bottom:3rem}
.cover h1{font-size:4rem;line-height:1;margin:0 0 .6rem}.cover .sub{font-size:1.35rem;color:var(--soft);max-width:30ch;margin:0 0 2rem}
.cover .who{font:600 1rem system-ui,"Segoe UI",Arial,sans-serif;margin:0}.cover .series{color:var(--soft);font:0.9rem system-ui,"Segoe UI",Arial,sans-serif;margin:.2rem 0 0}
section.chapter{padding-top:2.5rem;margin-top:2.5rem;border-top:1px solid var(--line)}
.kicker{font:700 .8rem system-ui,"Segoe UI",Arial,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin:0}
h2.title{font-size:2.1rem;line-height:1.15;margin:.2rem 0 .8rem}
h3{font-size:1.25rem;margin:2rem 0 .4rem}h4{font:700 .95rem system-ui,"Segoe UI",Arial,sans-serif;margin:1.4rem 0 .3rem}
.status-banner{display:inline-block;font:600 .78rem system-ui,"Segoe UI",Arial,sans-serif;background:#fbf1cf;border:1px solid #e3c96a;border-radius:1rem;padding:.1rem .7rem;margin:0 0 1rem}
pre{background:#18222d;color:#e9eef3;padding:.9rem 1rem;border-radius:.5rem;overflow-x:auto;font:.8rem/1.5 ui-monospace,"Cascadia Mono",Consolas,monospace}
code{font:.86em ui-monospace,"Cascadia Mono",Consolas,monospace;background:#ece5d6;padding:.05em .3em;border-radius:.25em}pre code{background:none;padding:0;font-size:1em}
blockquote{margin:1rem 0;padding:.2rem 1rem;border-left:4px solid var(--accent);background:var(--card);color:var(--soft)}
table{border-collapse:collapse;width:100%;margin:1rem 0;background:var(--card);font:.9rem/1.45 system-ui,"Segoe UI",Arial,sans-serif}
th,td{text-align:left;vertical-align:top;padding:.45rem .6rem;border:1px solid var(--line)}th{background:#efe8d9}
.stands{background:var(--card);border:1px solid var(--line);border-radius:.6rem;padding:.2rem 1.1rem 1rem;margin-top:2rem}
.colophon{margin-top:4rem;padding-top:1rem;border-top:1px solid var(--line);color:var(--soft);font:.85rem system-ui,"Segoe UI",Arial,sans-serif}
@media(max-width:60rem){.shell{display:block}aside{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line)}.cover h1{font-size:3rem}}
@media print{aside{display:none}.shell{display:block}body{background:#fff}}
"""


def fail(message):
    print("  [REFUSED] " + message)
    return 1


def read_chapter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        return None, None
    meta = dict((k.strip(), v.strip()) for k, v in (line.split(":", 1) for line in match.group(1).splitlines() if ":" in line))
    return meta, match.group(2)


def main():
    faults = 0
    chapters = []
    for path in sorted((ROOT / "src" / "en").glob("*.md")):
        meta, body = read_chapter(path)
        if meta is None or not meta.get("title") or not meta.get("number"):
            faults += fail(f"{path.name}: a chapter begins with its number and its title between two --- lines")
            continue
        if meta.get("status") not in STAGES:
            faults += fail(f"{path.name}: status is draft, review or published")
            continue
        if "## Where it stands" not in body:
            faults += fail(f"{path.name}: a chapter ends with the part 'Where it stands'")
        plain = re.sub(r"```.*?```", " ", body, flags=re.S)
        plain = re.sub(r"`[^`]*`", " ", plain)
        for pattern in VOICE:
            for hit in re.finditer(pattern, plain, re.I):
                faults += fail(f"{path.name}: the voice rule refuses: ...{plain[max(0, hit.start() - 40):hit.end() + 30].strip()}...")
        chapters.append((meta, body, path.stem))
    if not chapters:
        faults += fail("no chapter in src/en")
    if faults:
        print(f"Chapters: {len(chapters)}, refusals: {faults}")
        return 1
    words = 0
    nav, parts = [], []
    for meta, body, slug in chapters:
        words += len(re.findall(r"\w+", body))
        head, _, stands = body.partition("## Where it stands")
        text = markdown.markdown(head, extensions=["fenced_code", "tables"])
        stands_html = markdown.markdown(stands, extensions=["fenced_code", "tables"])
        # inside a chapter, a part is a third-level heading
        text = re.sub(r"<(/?)h2>", r"<\1h3>", text)
        number = html.escape(meta["number"])
        label = "Chapter " + number if number.isdigit() else number
        nav.append(f'<li><a href="#{slug}"><span class="n">{number if number.isdigit() else ""}</span>{html.escape(meta["title"])}</a></li>')
        parts.append(
            f'<section class="chapter" id="{slug}"><p class="kicker">{label}</p><h2 class="title">{html.escape(meta["title"])}</h2>'
            f'<p class="status-banner st-{meta["status"]}">{STAGES[meta["status"]]}: the author reads this chapter before it is final</p>'
            f'{text}<div class="stands"><h3>Where it stands</h3>{stands_html}</div></section>')
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}: {html.escape(SUBTITLE)}</title>
<meta name="description" content="{TITLE}. {html.escape(SUBTITLE)}. {SERIES}, by {AUTHOR}.">
<meta name="author" content="{AUTHOR}">
<style>{CSS}</style>
</head>
<body>
<div class="shell">
<aside><p class="book">{TITLE}</p><p class="by">{AUTHOR}</p><nav id="contents" aria-label="Contents"><ol>{''.join(nav)}</ol></nav></aside>
<main>
<div class="cover"><h1>{TITLE}</h1><p class="sub">{html.escape(SUBTITLE)}</p><p class="who">{AUTHOR}</p><p class="series">{SERIES} · AYOUNI Press</p></div>
{''.join(parts)}
<p class="colophon">{COLOPHON}</p>
</main>
</div>
</body>
</html>
"""
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en" / "index.html").write_text(page, encoding="utf-8", newline="\n")
    (ROOT / "index.html").write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=en/index.html"><title>Aicha</title></head><body><p><a href="en/index.html">Open the book</a></p></body></html>\n', encoding="utf-8", newline="\n")
    print(f"Chapters: {len(chapters)}, words: {words}, refusals: 0; wrote en/index.html ({len(page) >> 10} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
