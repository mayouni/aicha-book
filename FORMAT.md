# Format: where the reader and the tools come from

This book is built on the reader of AYOUNI Press, as the Zayn book carries it. Three files are copied unchanged; the table
gives the digest of each on the day it was copied.

| file | from | sha256 |
|---|---|---|
| `reader/shell.refine.html` | the Zayn book, `reader/shell.refine.html` | `58d6be2eba53d97b1d2c3de7374d7ba68a3c1b6b1e553030889374bd4ca29df4` |
| `reader/logo-sprite.html` | the Zayn book, `reader/logo-sprite.html` | `4745778161d6249b2f00d94db533d85cea34de73ad3c2e27b95bfc384ccf5152` |
| `tools/as_read.py` | the Zayn book, `tools/as_read.py` | `dde396c4f95b35a430324393919d714c6f469b15ca089b1d57d0081a99ba3cf3` |

The fonts in `assets/fonts/` are the press's: EB Garamond, Inter and Archivo Black, each with its Open Font License
beside it.

## Adapted

| file | from | what changed |
|---|---|---|
| `tools/build_book.py` | the Zayn book's builder | the title and the storage keys are this book's; a Zayn declaration and its verdict are replaced by a run of the Aicha program and the lines it must print; a `file` fence reads lines of a file of Aicha at the pin |
| `tools/book_common.py` | the Zayn book's | the snapshot is the Aicha repository at the pin; a run is a command line and what it must print |
| `tools/book_run.py` | new | runs every plate against the pin, one fresh copy of the snapshot for each chapter |
| `tools/book_facts.py` | new | counts read from the snapshot; measures read from Aicha's `doc/measures.json` at the pin |
| `tools/make_cover.py` | the Zayn book's cover tool | the figure is the author's illustration, cut from its white ground; three grounds are drawn, each with its back |

## The fences of a chapter

A run stands inside a plate and is followed by one sentence that says it in words:

    ::: plate A question, and the fact that answers it
    ```aicha
    > aicha ask samples/market "Who runs the spice stall?"
    A: Fatouma runs the spice stall.
    step: knowledge
    exit: 0
    ```
    In words: The agent is asked who runs the spice stall, and answers with the fact.
    :::

The first line is the command as a person types it. Every other line is a line the program must print, in that order;
`…` stands for anything, and a line that is only `…` for lines left out. `exit: N` is the exit code. For `talk`, each
further line that begins with `> ` is a line the person types. After `aicha`, `needs=model`, `needs=ear`, `needs=eye` or `needs=door`
says what the run needs of the machine.

A file of Aicha is never typed: ` ```file samples/market/aicha.zpia 2-11 ` reads those lines at the pin.

A count is a token, `{{n:guards.count}}`, filled from `data/facts.json`.
