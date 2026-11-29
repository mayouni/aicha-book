---
number: 3
title: Who she is, and what she refuses
status: draft
---

An assistant that does not know its own edges will be pushed past them. Aicha's edges are the first file of her folder.

```
pia: 3
name: market-guide
kind: pi
coverage: answers questions about the stalls of Zindara Village's market, from its knowledge base
reversibility: reversible
speaks: en
refuses:
  - sells nothing and holds no money
  - changes no stall's price
  - gives no advice on what to buy
```

`pia` is the version of the format. `name` names files, so it is small letters and hyphens; the name people call her is elsewhere, in `persona/`. `kind: pi` says she is programmatic intelligence. `coverage` is one sentence on what she answers about; the chat page prints it under her name, and when several folders stand side by side it tells a model what each one is for. `reversibility` says that what she does can be undone: she writes only into her own memory file, one fact at a time, and a person can delete the line.

And `refuses`. The list is required. A folder whose assistant refuses nothing is refused:

```
[zpia-refuses @ refuses] an agent must say WHAT IT DOES NOT DO: a line 'refuses:' and under
it one line '- ...' for each thing.
```

The reason is practical. The moment an assistant is useful, people ask it for the next thing: to change the price, to promise a delivery, to lend money. The owner has thought about that at a calm moment and written the answer down. The page shows the list to the person under "What she does not do". And when a request names the act of one of those lines, she answers with the line:

```
> lend me 5000 francs
Dado: That is something I do not do: lends no money.
```

## Judged before she speaks

The verb `check` reads the whole folder and gives a verdict on each entry.

```
> aicha check samples/market
Aicha folder: samples/market
  aicha.zpia     accepted  market-guide, kind pi, refuses 3 things
  knowledge/     accepted  files: 1, facts: 18, laws: 4, sources: 1
  persona/       accepted  called Kadi
  lexicon/       accepted  files: 2, words for her ear: 5, words she reads as others: 9
  texts/         accepted  files: 2, passages: 6
  skills/        kept      files: 1; she runs no skill at this rung
  charter.pset   kept      not enforced at this rung
  goldens/       accepted  files: 1, questions: 9
  dialogues/     accepted  acts: 1
Refusals: 0
The folder is accepted.
```

Every other verb runs the same judgement first. A folder that `check` refuses is never answered from: `ask` on it prints the refusal and gives no answer at all.

A refusal is a sentence made of four parts: a short code, the place, what is wrong, and what to write instead.

```
[folder-unknown @ notes.md] 'notes.md' is not an entry of an Aicha folder. Her entries:
aicha.zpia, knowledge/, texts/, lexicon/, skills/, dialogues/, persona/, charter.pset,
goldens/, models/, memory/, transcripts/. Move it out.
```

That one caught the project's own tests. During the test campaign a script file was dropped into four folders for convenience; she refused all four. The rule held against its author, which is what a rule is for.

The sample folder named `broken` holds ten planted faults, one per kind of entry, and she names all ten in one pass: she does not stop at the first, because a person correcting a folder wants the whole list.

## Why strict

A lenient reader that skips what it does not understand feels friendly on the first day. On the hundredth day the owner adds a line with a typing slip, the reader skips it without a word, and the assistant answers from the old fact. Strictness moves that cost to the moment of writing, where the person is looking at the file and the sentence tells them the line.

There are two softer levels, used with care. A **notice** is printed and does not refuse: for instance a model the folder names is absent from this machine, so she answers without it. And an entry she **keeps** without using is said to be kept.

## The persona

`persona/persona.txt` holds what people see of her: the name they call her, her greeting, her tone.

```
called: Kadi
languages: en
tone: short and plain
greeting: Good morning. Ask me about the market.
```

One program, and she is Kadi at the market, Awa at the depot, Nima at the school. A product that ships her gives her its own name here. The name `Aicha` stays the name of the program and of the folder's contract.

## Where it stands

**Built.** The agent file, the judgement of every entry with a sentence per fault, the refusal that quotes her own line, the persona.

**Designed.** A signed charter (`charter.pset`) that binds her, enforced at each act. Today the file is read and kept.

**Next.** Reading the same agent file by the Softanza library's own tools, which already accept the `.zpia` ending.
