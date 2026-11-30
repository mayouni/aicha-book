# Aicha: the book

*Aicha: Programmatic Intelligence and Domain Language Models for governed, sovereign AI agents.* By Mansour Ayouni. The fourth of the AYOUNI books.

Aicha is a governed AI agent made of one program of a few megabytes and one folder of text. This book is about what it
stands for: **Programmatic Intelligence**, where a program computes the answer from knowledge a person wrote and a model
proposes and never decides; the **Domain Language Model**, the governed language of one organisation; and **Wise Coding**, the
practice of whoever builds with them. It is written for the person who must put AI into an enterprise or a critical
system and answer for it.

The book runs. Every command line a chapter prints is given to the program when the book is built, and a page whose
answer differs by one word stops the build. Every count is read from the program's own files, and every measure carries
its day.

Every page is a **draft** until its author has read it; the reader says so on each page.

## Layout

| path | what it is |
|---|---|
| `src/structure.yaml` | the title block, the introduction, the nine parts with the sentence each one says, the chapters, the appendices |
| `src/en/` | the chapters, in Markdown, in the fixed shape `CLAUDE.md` describes |
| `en/index.html` | the reader, built and committed: one self-contained page |
| `assets/cover/` | the front and the back cover on three grounds, and the figure they are drawn from |
| `assets/figures/` | the pictures a chapter shows, embedded in the reader by the build |
| `data/` | what the last build read and ran: the facts, and the verdict of each run |
| `reader/` | the press's reader shell, as the press carries it |
| `tools/` | the build: the runs, the facts, the pages, the covers |
| `research/` | the briefs of the chapters, and the first draft that this book replaced |
| `DECISIONS.md` | the decisions on the book, each with the author's words where he gave them |
| `FORMAT.md` | where the reader and the tools come from |

## Build

Three variables name what is on the machine: `AICHA_REPO`, the folder of the Aicha repository; `HARO`, the runtime that
runs the program; and `AYOUNI_INVITE_MAIL`, the address of the reader's invitation. No path and no address is written in
a file of this repository.

```bash
python tools/book_facts.py      # the counts and the measures, read from Aicha at the pin
python tools/build_book.py      # runs every plate, then writes en/index.html
python tools/make_cover.py      # draws the covers on the three grounds
node tools/balance_measure.mjs  # reads every page at six widths: no title or block of text ends on one word alone
```

The build needs Python 3 with PyYAML; the covers need Pillow, numpy, segno and OpenCV.

## Licence

The text is free to read and share under CC BY-NC-ND 4.0; code under the MIT licence. See `LICENSE.md`.
