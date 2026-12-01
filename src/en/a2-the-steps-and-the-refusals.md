---
id: the-steps-and-the-refusals
appendix: B
number: 102
title: The steps and the refusals
subject: steps
status: draft
---

A step is one word that says how an answer was made. The program prints it after the word `step:`, under every answer, and a program that asks the agent reads it before any sentence. This appendix lists the steps of an answer and the steps of a conversation. Then it shows the refusals of the command `check`, on the two folders of this book that were made with faults. It ends with the numbers that the commands give when they end.

## The steps of an answer

The last column gives the number that the command `ask` gives when it ends, which this book prints after the word `exit:`. Appendix C prints a whole run of this command, with its line `step:`.

| The step | What happened | The number |
|---|---|---|
| `knowledge` | A fact answered, or several facts joined by a law. | 0 |
| `partial` | The agent answered a part of the question, or it gave the facts that are close and left the conclusion to the person. | 0 |
| `text` | A paragraph of a document of the organisation is quoted, with its place. | 0 |
| `hello` | The person greeted the agent. | 0 |
| `library` | The door of the Softanza library answered. This library is a collection of ready-made pieces of program, and its door is a small program that gives its names and its examples. A folder allows the door with a file named `library-door.zpia` in its entry `skills/`. | 0 |
| `named` | A small AI model that the folder admits said what the person's sentence means, and a fact answered. | 0 |
| `not-mine` | The person's sentence asks for something that the owner excluded. | 1 |
| `no-fact` | The agent knows a name of the sentence, and no fact answers. It can offer a close name. | 1 |
| `outside` | The person's sentence contains no name and no relation of the folder. | 1 |

## The steps of a conversation

A conversation is opened by the command `talk`, or on the chat page. In a conversation, an act can be done: something that changes what the agent knows, such as noting a price.

| The step | What happened |
|---|---|
| `dialogue` | An act began, and the agent asks for one thing. |
| `confirm` | The agent said back what it will write, or what it will take back, and it waits for a yes or a no. |
| `written` | The person said yes. The agent wrote, and it names the facts. |
| `undone` | The person said yes to an undo. The agent took back what the last yes wrote. |
| `cancelled` | The person said no, or stopped the act, or there was nothing to write. Nothing changed. |
| `refused-act` | The knowledge of the organisation forbids what the act would write. |
| `act` | A sentence that begins an act arrived outside a conversation, and nothing began. |

## A folder with ten faults

The command `check` examines a folder before any question. For each fault it prints one refusal, in three parts: a short name between brackets, the place of the fault after the sign `@`, and a sentence that says what to write. The folder below was made with ten faults.

::: plate The folder made to be refused
```aicha
> aicha check samples/broken
Aicha folder: samples/broken
…
Refusals: 10
  [zpia-word @ aicha.zpia, line 6] 'mood' is not a key of an agent file. Its keys: pia, name, kind, coverage, reversibility, speaks, refuses.
  [zpia-name @ name] the name 'Market Guide' must be small letters, digits and hyphens, with no space: it names files. The name people read is 'called:' in persona/persona.txt.
  [pia-coverage @ coverage] this file does not say what the agent covers: add 'coverage: <one sentence on what it answers about>'.
  [zpia-refuses @ refuses] this file does not say what the agent does not do: add a line 'refuses:' and, under it, one line '- ...' for each thing.
  [zknw-fact @ knowledge/market.zknw, line 9] a fact has three parts: name | relation | name or value.
  [zknw-unique @ knowledge/market.zknw, line 8] 'the market' already has a value for 'opens-at' ('7 in the morning', knowledge/market.zknw, line 7). The relation is unique, which allows one value: remove one of the two lines.
  [persona-called @ persona/persona.txt] persona.txt has no line 'called:': add 'called: <the name that people read>'.
  [entry-kind @ texts/rules.pdf] texts/ holds files of these kinds: .txt .md. Rename this file, or move it out.
  [golden-pair @ goldens/market.txt, line 1] this question has no answer: put a line 'A: ...' under it.
  [folder-unknown @ notes.md] 'notes.md' is not an entry of an Aicha folder. Its entries: aicha.zpia, knowledge/, texts/, lexicon/, skills/, dialogues/, persona/, charter.pset, goldens/, models/, memory/, transcripts/. Move it out.
Notices: 0
The folder is refused.
exit: 2
```
In words: The program checks a folder with ten faults put there on purpose. Four are in the agent's file and two in the knowledge. The persona, the texts and the golden questions hold one each, and the last is a file that belongs to no entry. It names each and refuses the folder.
:::

Here are the ten refusals, in the order of the run.

| The refusals | Where the fault is | What is wrong |
|---|---|---|
| The first four | The agent's file | A word that this file does not know, a name with a space and capital letters, no sentence on what the agent covers, and no list of what it does not do |
| The fifth and the sixth | The knowledge | A fact that does not have three parts, and a second hour for a relation that the law `unique` allows one time. |
| The seventh | The persona | No line that gives the name that people read |
| The eighth | The documents | A file of a sort that the entry `texts/` does not accept |
| The ninth | The golden questions | A question with no answer under it |
| The tenth | The folder itself | A file that is none of the twelve entries |

The run ends with `exit: 2`: the folder is refused, and its agent answers nobody.

## A folder whose files disagree

In the second folder, most faults are between two files: one file names a thing that another file does not contain.

::: plate The folder whose entries disagree
```aicha
> aicha check lessons/unsound
Aicha folder: lessons/unsound
…
Refusals: 7
  [zknw-section @ knowledge/shop.zknw, line 14] 'rules' is not a section of a knowledge file. Its sections: 'facts', 'ontology' (the laws of the relations) and 'provenance' (where a fact comes from).
  [zknw-source @ knowledge/shop.zknw, line 19] a line of provenance has six parts: name | relation | value | source | text | where the fact comes from. The words 'source' and 'text' are written as they are.
  [zknw-unique @ knowledge/shop.zknw, line 12] 'tea' already has a value for 'costs' ('500 francs a box', knowledge/shop.zknw, line 11). The relation is unique, which allows one value: remove one of the two lines.
  [zknw-source @ knowledge/shop.zknw, line 18] this line of provenance names a fact that the knowledge files do not hold: write the fact under 'facts', or correct this line.
  [says-target @ lexicon/says.txt, line 1] 'cost' is neither a name nor a relation of the knowledge: words are read only as something the knowledge holds.
  [act-undeclared @ dialogues/note-a-price.txt] an act is declared before it is done: write skills/note-a-price.zpia, an agent file that names the act, says what it covers and whether it can be undone.
  [dialogue-known @ dialogues/note-a-price.txt, line 2] no name of the knowledge files fits 'known: is-a drink': they hold no fact with this relation and this name.
Notices: 1
  [law-idle @ knowledge/] the law 'transitive' is set on 'is-part-off'; no fact has that relation and no act writes it, so the law applies to nothing.
The folder is refused.
exit: 2
```
In words: The program checks a shop's folder whose entries disagree. Four faults are in the knowledge file. A lexicon line means nothing the knowledge holds. An act is declared by no file, and asks for a name no fact gives. The program names each, gives a notice on a law that applies to nothing, and refuses the folder.
:::

| The refusals | Where the fault is | What is wrong |
|---|---|---|
| The first four | The knowledge | A section that does not exist, a source with a part missing, a second price for tea, and a source for a fact that the file does not contain |
| The fifth | The lexicon | A word of the people that is given a meaning which the knowledge does not contain |
| The sixth | The act | No file of the entry `skills/` declares this act |
| The seventh | The act | The act asks for a name that is a drink, and no fact of the knowledge says that a thing is a drink |

Under the refusals comes one notice. A notice refuses nothing: it tells the owner something true that deserves a look. Here a law is given to a relation that no fact uses, because its name was typed with one letter too many.

## The numbers at the end of a command

Each command ends with a number, which this book prints after the word `exit:`. A program reads this number without reading any sentence. Appendix C says what each command does.

| The command | 0 | 1 | 2 |
|---|---|---|---|
| `check` | The folder is accepted. | | The folder is refused. |
| `compile` | The folder is accepted, and every golden question gets its answer. | A golden question gets another answer. | The folder is refused. |
| `ask` and `data` | An answer was given. | No fact was given: the step is `not-mine`, `no-fact` or `outside`. | The folder is refused, or the command is badly written. |
| `goldens` | Every answer is as written. | One answer differs. | The folder is refused, or it has no golden question. |
| `court` | The model is admitted. | The model is not admitted. | The folder is refused, or it names no model to test. |
