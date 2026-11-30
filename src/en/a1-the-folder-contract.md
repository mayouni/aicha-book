---
id: the-folder-contract
appendix: A
number: 101
title: The folder contract
subject: folder contract
status: draft
---

The folder contract is given here entry by entry: what each entry of an agent's folder is, the form of its files, and one file of each kind, read from the program's repository at the commit named under the title. Two entries are required, the agent's file and the knowledge. A file that is none of the twelve entries is refused by name.

| Entry | Its files | Written by | Read in chapter |
|---|---|---|---|
| `aicha.zpia` | one file: lines of `key: value` | the owner | 19 |
| `knowledge/` | `*.zknw`: an ontology, facts, a provenance | the owner | 5 |
| `texts/` | `*.txt` and `*.md`: paragraphs, with a title or headings | the owner | 10 |
| `lexicon/` | `says.txt`, `reading.txt`, `words.txt` | the owner | 9, 12, 13, 24 |
| `persona/` | `persona.txt`, and `sentences.txt` for a language other than English | the owner | 3, 13 |
| `skills/` | `*.zpia`: one file for each thing the agent may do | the owner | 19 |
| `dialogues/` | `*.txt`: one file for each act | the owner | 18 |
| `goldens/` | `*.txt`: questions with their answers; `intents.txt` for a model | the owner | 7, 16 |
| `models/` | `use.txt`; `court.txt`, written by the court | the owner and the court | 15, 16, 24 |
| `charter.pset` | one file: what the agent must never become | the owner | 19 |
| `memory/` | `told.zknw`: what the agent was told, one fact for each yes | the agent | 18 |
| `transcripts/` | one file a day: every exchange, with its hour and its step | the agent | 21 |

## The agent's file

Seven words: `pia`, `name`, `kind`, `coverage`, `reversibility`, `speaks`, `refuses`. Under `refuses`, one line for each thing the agent does not do.

```file samples/market/aicha.zpia 2-11
```

## A knowledge file

A first line names the domain. Three sections follow, each opened by its name alone on a line. A law is `relation | law`, and the laws are `transitive`, `symmetric` and `unique`. A fact is `subject | relation | object`. A source repeats its fact and adds `| source | text |` and where the fact comes from. In a part, a bar is written `\p`.

```file samples/depot/knowledge/depot.zknw
```

## The lexicon

`says.txt` gives the words people use: on the left the words, with a bar between two ways of saying, and on the right one name or one relation of the knowledge.

```file samples/market/lexicon/says.txt 2-5
```

`words.txt` gives the ear the names of the organisation, one on each line.

```file samples/depot/lexicon/words.txt 2-5
```

`reading.txt` gives the words the agent reads in a language other than English, one line for each key: `small`, `what-is`, `about`, `articles`, `ask-first`, `ask-open`, `yes`, `no`, `cancel`, `change`, `undo`, `bye`, `is-a`, `is`, `hello`.

```file samples/marche/lexicon/reading.txt 2-15
```

## The persona

```file samples/market/persona/persona.txt 2-5
```

`sentences.txt` gives each sentence the agent says in the folder's language. The places `{1}`, `{2}`, `{3}` receive what the agent knows.

```file samples/marche/persona/sentences.txt 2-14
```

## An act, and its declaration

A conversation: the words that start it, one `ask` for each thing it needs, what the agent says back, and what a yes writes. The kinds of thing an act may ask for are `text`, `amount`, `number`, `known`, `known:` with a relation and an object, and `one of:` with its choices.

```file samples/market/dialogues/note-a-price.txt 2-8
```

The skill of the same name declares the act.

```file samples/market/skills/note-a-price.zpia
```

## Golden questions

A line `Q:`, then a line `A:` with the answer the question must get, letter by letter.

```file samples/depot/goldens/depot.txt
```

## A model, and its verdict

```file samples/depot/models/use.txt 3-6
```

The same file names what the agent hears with and what it reads a picture with: an ear, and an eye.

```file samples/marche/models/use.txt
```

```file samples/depot/models/court.txt 2-12
```
