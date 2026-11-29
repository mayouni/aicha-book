# Aicha: the book

*Aicha · A programmable assistant made of text files, and the discipline that keeps her answers true.* By Mansour Ayouni. The fourth of the AYOUNI books.

Aicha is the assistant of the Softanza family: a folder of text files and one small program. This book builds her from the first fact to the last guard. Every conversation printed in it was copied from what she answered, and every figure was measured on the day the program was finished, 29 November 2026.

Every chapter is a **draft**: it was drafted by the desk that built the program, an AI model working at the author's request, and each chapter says so until the author has read it.

## Build

```bash
python tools/build_book.py
python tools/make_cover.py
```

The first writes `en/index.html`, one self-contained reader, from `src/en/*.md`. It refuses a chapter with no title, a status the house does not know, a chapter with no "Where it stands", and a sentence of the class the house's voice rule refuses. It needs Python 3 and the `markdown` package. The second draws the two covers and needs Pillow.

## Layout

| path | what it is |
|---|---|
| `src/en/` | the chapters, in Markdown, each with its number, its title and its status |
| `en/index.html` | the reader, built and committed |
| `assets/cover/` | the front and the back cover |
| `tools/` | the two build programs |

## Licence

The text is free to read and share under CC BY-NC-ND 4.0; code under the MIT licence. See `LICENSE.md`.