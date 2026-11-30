---
id: the-steps-and-the-refusals
appendix: B
number: 102
title: The steps and the refusals
subject: steps
status: draft
---

This appendix lists the steps an answer may bear, and shows the refusals of the check on the two folders that this book wrote to be refused. A step is the last line but one of every answer, and a product that calls the agent reads it before it reads a word.

## The steps of an answer

| Step | What happened | Exit code at the command line |
|---|---|---|
| `knowledge` | a fact answered, or a chain of facts along a law | 0 |
| `partial` | facts are near and the conclusion is left to the person, or a part of the question was answered | 0 |
| `text` | a passage of the organisation's texts is quoted, with its place | 0 |
| `hello` | the agent was greeted | 0 |
| `library` | the Softanza library's own door answered, in a folder that declares it | 0 |
| `named` | a model that the folder's court upheld named the line, and a fact answered | 0 |
| `not-mine` | the line asks for an act that the owner excluded | 1 |
| `no-fact` | a name is known and no fact answers, or a near name is offered | 1 |
| `outside` | the line names nothing the folder holds | 1 |

## The steps of a conversation

| Step | What happened |
|---|---|
| `dialogue` | an act is under way, and the agent asks for one thing |
| `confirm` | the agent has said back what it will write, or take back, and waits |
| `written` | a yes wrote, and the facts are named |
| `undone` | a yes took back what the last yes wrote |
| `cancelled` | a no, a cancel, or nothing to write: nothing changed |
| `refused-act` | the organisation's knowledge forbids what the act would write |
| `act` | a line that starts an act arrived outside a conversation, and nothing was begun |

## The refusals of the agent's file

Every refusal has a code, a place and a sentence that says what to write. The folder below has ten faults.

::: plate The folder made to be refused
```aicha
> aicha check samples/broken
Aicha folder: samples/broken
…
Refusals: 10
  [zpia-word @ aicha.zpia, line 6] 'mood' is not a word of an agent file. Its words: pia, name, kind, coverage, reversibility, speaks, refuses.
  [zpia-name @ name] the name 'Market Guide' must be small letters, digits and hyphens, with no space: it names files. The name people read is 'called:' in persona/persona.txt.
  [pia-coverage @ coverage] an agent must say WHAT IT COVERS.
  [zpia-refuses @ refuses] an agent must say WHAT IT DOES NOT DO: a line 'refuses:' and under it one line '- ...' for each thing.
  [zknw-fact @ knowledge/market.zknw, line 9] a fact has three parts: subject | relation | object.
  [zknw-unique @ knowledge/market.zknw, line 8] 'the market' already bears 'opens-at' (to '7 in the morning', knowledge/market.zknw, line 7); the relation is unique.
  [persona-called @ persona/persona.txt] a persona says how the agent is called: a line 'called: <the name people read>'.
  [entry-kind @ texts/rules.pdf] texts/ holds files of these kinds: .txt .md. Rename this file, or move it out.
  [golden-pair @ goldens/market.txt, line 1] this question has no answer: put a line 'A: ...' under it.
  [folder-unknown @ notes.md] 'notes.md' is not an entry of an Aicha folder. Its entries: aicha.zpia, knowledge/, texts/, lexicon/, skills/, dialogues/, persona/, charter.pset, goldens/, models/, memory/, transcripts/. Move it out.
Notices: 0
The folder is refused.
exit: 2
```
In words: The program checks a folder with ten planted faults. Four are in the agent's file and two in the knowledge. The persona, the texts and the golden questions hold one each, and the last is a stray file. It names each and refuses the folder.
:::

## The refusals of the compilation

The second folder is sound in each file and unsound between them.

::: plate The folder whose entries disagree
```aicha
> aicha check lessons/unsound
Aicha folder: lessons/unsound
…
Refusals: 7
  [zknw-section @ knowledge/shop.zknw, line 14] 'rules' is not a section of a knowledge file: ontology, facts or provenance.
  [zknw-source @ knowledge/shop.zknw, line 19] a source has six parts: subject | relation | object | source | text | where the fact comes from.
  [zknw-unique @ knowledge/shop.zknw, line 12] 'tea' already bears 'costs' (to '500 francs a box', knowledge/shop.zknw, line 11); the relation is unique.
  [zknw-source @ knowledge/shop.zknw, line 18] this source names a fact the knowledge does not hold: write the fact under 'facts', or correct the source.
  [says-target @ lexicon/says.txt, line 1] 'cost' is neither a name nor a relation of the knowledge: words are read only as something the knowledge holds.
  [act-undeclared @ dialogues/note-a-price.txt] an act is declared before it is done: write skills/note-a-price.zpia, an agent file that names the act, says what it covers and whether it can be undone.
  [dialogue-known @ dialogues/note-a-price.txt, line 2] no name of the knowledge fits 'known: is-a drink': the knowledge base holds no such fact.
Notices: 1
  [law-idle @ knowledge/] the law 'transitive' is set on 'is-part-off'; no fact bears that relation and no act writes it, so the law applies to nothing.
The folder is refused.
exit: 2
```
In words: The program checks a shop's folder whose entries disagree. Four faults are in the knowledge file. A lexicon line means nothing the knowledge holds. An act is declared by no file, and asks for a name no fact gives. The program names each, gives a notice on a law that applies to nothing, and refuses the folder.
:::

## The exit codes

| Command | 0 | 1 | 2 |
|---|---|---|---|
| `check` | the folder is accepted | | the folder is refused |
| `compile` | the folder compiles | a golden question is answered differently | the folder is refused |
| `ask` | the question was answered | the agent refused | the folder is refused, or the call is malformed |
| `goldens` | every question is answered as written | one differs | the folder is refused, or holds no golden question |
| `court` | the model is upheld | the model is not upheld | no model to judge, or the folder is refused |
