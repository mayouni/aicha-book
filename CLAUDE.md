# The Aicha book: rules for whoever writes here

This repository is one book of AYOUNI Press: *Aicha: Programmatic Intelligence and Domain Language Models for governed,
sovereign AI agents*, by Mansour Ayouni, the fourth of the AYOUNI books. It instantiates the **AYOUNI Writing Framework 0.8**
(the house's `writing-framework/`): read its `FRAMEWORK.md` whole before touching prose. Where this file is silent, the
framework rules; where the house's `CLAUDE.md` speaks of every book, it rules here too.

## What the book is about

The author's words of 29 November 2026 are the brief, quoted in `DECISIONS.md` (SCOPE-01). The subject is **Programmatic
Intelligence** and the **Domain Language Model** that Aicha proposes, and **Wise Coding** as what its user practises. Aicha
is the vehicle: a governed AI agent made of a program of a few megabytes and a folder of text. The book is for whoever must
put AI into an enterprise or a critical system and answer for it.

## The evidence: the book runs

- Every command line a chapter prints is given by the build to the Aicha program at the **pin** (`tools/book_common.py`,
  `PIN`), in a fresh copy of its folders, and every line printed under the command must be among what the program
  printed, in order. A run that does not answer as printed fails the build.
- No file of Aicha is typed in a chapter: a `file` fence names the file and its lines, and the build reads them at the pin.
- A picture is a figure (`DECISIONS.md`, FIGURE-01): `::: figure <file of assets/figures>`, a line `alt: ...` that says what it shows, its caption, `:::`. The build embeds it; a figure with no `alt` or no caption fails the build.
- No count is typed: a count is a token, `{{n:key}}`, read from `data/facts.json`, which `tools/book_facts.py` reads from
  the pin (counts) and from Aicha's own `doc/measures.json` (measures, with their day).
- A sentence of the record is quoted with its source and its date, never reused as prose.
- What is usually done is described from the author's experience, with no source cited: the introduction says so once, where it presents that section, and no chapter repeats it.

## The plan of the book (PLAN-06; the framework's C13, checked by the build)

- The book opens on an **introduction that sets the scene** (`src/en/00-introduction.md`, number 0), before Part I. The preface is the author's, and is written last.
- **Ten parts, each named for what it gives**: The Idea, The Knowledge, The Language, The Engines, The Governance, The Craft, Programming with Aicha (since 2026-12-02, PART-07), The Adoption, The Comparison, The Evidence. The first chapter of a part is the thing its title names. No part is named for what is wrong.
- **Every part has one sentence that says what it says** (`says`, in `src/structure.yaml`), and every chapter has one: its principle. The contents print both, and the build fails on a part or a page with none. Read in a row, they are the book's argument: when a chapter's principle changes, read the contents again.
- After a change of a title, a part or the order: a contents reading by a fresh reader, with the framework's `briefs/contents-reader.md`.

## The shape of a chapter (SHAPE-02 and SHAPE-03, checked by the build)

1. The opening: in the first person, a few sentences; its first sentence says what the chapter's subject is.
2. `## What is usually done`: how the subject is handled today, and by whom, named in each sentence: programmers, knowledge engineering, databases, or the AI industry. Never "the field".
3. `## The principle of this chapter`: opens on one bold sentence, which the contents print.
4. Free sections (a title of six words at most) that show and run the program: run, then read.
5. `## What I chose not to do`: the choices the author did not make when he designed Aicha, and why. Each begins "I refused".
6. `## The tests behind this chapter`: the guards, the golden questions, the deliberate faults and the measures that hold what the chapter says of the program, each word explained.
7. `## Where the usual way is better`: the loss printed beside the win.
8. `## What is built, what is designed`: Built, Designed, Next, from the front matter's `stage`, then the claim at its true size in
   affirmative sentences.
9. `## Try it yourself`: an exercise on something real and unfinished, named as such.
10. A closing bridge to the next chapter, never a summary.

Front matter: `id`, `part`, `number`, `title` (six words at most), `subject` (the term the title and the first sentence
hold), `stage` (`built`, `designed`, `next`), `status: draft`, `research`.

## The voice

**A page speaks to its reader, and to no one else** (`DECISIONS.md`, VOICE-02; the author, 30 November 2026: "the book is not a technical trial, it's a material for external people (and agents) to read"). Six rules follow, and they come before every other line of this section:

1. **Never the builder's side.** No "the desk", no "I read", "I wrote" or "I measured" about the making of the book or the program, no sentence on what a chapter "owes", no "trial", no question to the author in a page. "I" is the author as teacher and as designer of Aicha.
2. **Every new word is introduced.** The sentence that first uses a word of the book (door, head, harness, pack, exit code, act) says what it is, in each chapter that uses it.
3. **Teach as he teaches.** A question to the reader, then the run, then the answer read line by line, then a verdict of a few words. Counted sets with names. A table when two things are set side by side.
4. **Say which is Aicha and which is Softanza.** Aicha is one program and one folder, taken alone. Softanza is the platform under it and around it. A page that names a part of Softanza says that Aicha works without it, and what it adds.
5. **No figure where a plain word exists** (VOICE-03; the author, 30 November 2026: "be simple, declarative and didactic"). The book says "organisation", never "house". An agent introduces no figure of its own (the framework's C5). A figure stays when it is the author's and is explained where it is first used (foundations and wings; the door), or when it names a command of the program (the court, the head, a guard).
6. **The reader is met with care** (VOICE-04; the framework's C14; the author, 30 November 2026: "take the reader with care and compassion and explian things to him"). The reader may live anywhere, with no tradition of books on computing. A general word never stands where a precise thing is meant ("the field" is refused by the voice gate); every term is explained where a chapter first uses it; no stock expression of the trade and no English idiom ("leads on", "to answer for", "to the letter", "at scale"); nothing is assumed. Before a chapter is shown, a newcomer reads it: the framework's `briefs/newcomer-reader.md`, given the chapter's source and nothing else.

- "I" is the witness and the opinion; "we" is the pair at the keyboard inside a worked example; "you" is the reader with
  the editor open. Imperatives are the spine: run, save, try, look.
- **Aicha is "it"**, as the author writes it (PRONOUN-01). A persona of a folder (Kadi, Awa) keeps the name its owner gave.
- Plain words a non-native reader parses. A long cumulative sentence is followed by a verdict of a few words.
- No line lists what has not been done, shown, measured or perceived. A thing that is neither built nor designed is told
  by the stage it has reached.
- The words: **crafter**, never the other word; **programmer**; "AI model" and "AI agent" at first use in a page;
  the language is **Haro**, and the former host language is named nowhere (`tools/withheld.json`).
- No emoji. No superlative without a source. A number read from a run carries its date and its commit.

## What an agent never does here

- Fill a hole where a particular of the author's belongs with a plausible one. The hole is written as a question in `QUESTIONS-FOR-THE-AUTHOR.md`, never in a page (VOICE-02).
- Invent a name, a date, a place, a memory or a sentence of the author's.
- Move a page beyond `draft`: only the author does.
- Name a customer, a partner, or anything read in a customer's project, beyond what the author released in his own words (`DECISIONS.md`, NAMES-01: IRIS and its chief executive, DIKO as an NGO from Niger, Marbooha; chapter 28 only).
- Type a count, a file of the program, or the program's answer.

## Working

- Build: `python tools/book_facts.py`, then `python tools/build_book.py`, with the environment variables `AICHA_REPO`,
  `HARO` and `AYOUNI_INVITE_MAIL` set. The build holds no address and no path of a machine.
- Lint: `python <house>/writing-framework/tools/style_lint.py src/en --strict`. Style court: `book.proz`, judged by Prosa. Instruction court: `book.minwel`, judged by Minwel (Part I). Before a push, the press's voice gate on the sources: no phrase that lists what is missing.
- **The last line** (LAYOUT-01; the Zayn design system's rule B): after a build and before a page is shown, `node tools/balance_measure.mjs` (with `BALANCE_ALL=1` to list every block). It must print 0 titles, 0 paragraphs, 0 table cells and 0 words cut in two lines at every width from 820 pixels up (LAYOUT-04: a file's name in a narrow cell was cut between two letters), and 0 kinds of text that do not follow the reading-size buttons (LAYOUT-02: the measure presses them). A size added to the book's stylesheet is written in the type scale, never as bare pixels, so that the buttons act on it. Balance is on for the whole page in the book's stylesheet, never for a list of elements; a title of several groups of sense declares them (`subtitle_sense`), and no break is placed by hand.
- Stage files by explicit path, never `git add -A`. Every stamp is read from the clock.
- The repository is public: a push publishes. Publishing is the author's word, each time.
