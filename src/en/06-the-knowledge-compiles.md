---
id: the-knowledge-compiles
part: 2
number: 6
title: The knowledge compiles
subject: knowledge compiles
stage:
  built: "one command in three stages: every entry judged, alone and against the others; the knowledge built into a graph; the golden questions asked, with exit code 1 when one is answered differently; a refusal for each fault, with its code, its place and its repair"
  designed: "the list of the facts that no golden question reaches; the refusals ordered so that the one that hides others comes first"
  next: "the compilation run by a house on every change of its folder, before the agent is put back to work"
status: draft
research: research/ch06.md
---

The knowledge compiles: before the first question, one command judges every entry of the folder, builds the graph and asks the questions the owner wrote down. In this chapter I run that command on three folders. The first compiles. The second is refused for seven faults, and I read each. The third is accepted and does not compile, because the knowledge and the owner's questions disagree. I end on what the compilation does not yet see.

[AUTHOR: compilation as a discipline. You have built languages and you hold that an error should be refused before a program runs: is there a sentence of yours on why the same must hold for knowledge?]

## The field

A compiler is the field's oldest safeguard. It reads a program before the program runs, and refuses it for a name that is not defined or a value of the wrong kind. Data has its own form of it: a schema that a record must fit before it is stored.

The agents the field builds from a large model have no stage of this kind. A prompt is a text and compiles against nothing. A store of document pieces accepts whatever is put into it. Faults are met when the agent is at work, by the people who use it, and the field measures quality afterwards, on sets of test questions scored after each change.

This is general knowledge of the field, set down as I hold it and read at no dated source for this page.

## The principle

**A folder is compiled before it answers: every entry is judged against the others, and a folder with one fault answers nothing.**

On 29 November 2026 I wrote what the compilation is for, as typed: "Aicha checks all that by compilation so the knlwoedge saty coherent with the converdational experience proposed to users (humans and AI agents)."

## Three stages, one command

::: plate A folder that compiles
```aicha
> aicha compile samples/market
Aicha folder: samples/market
  aicha.zpia     accepted  market-guide, kind pi, refuses 3 things
  knowledge/     accepted  files: 1, facts: 18, laws: 4, sources: 1
…
Refusals: 0
…
The folder is accepted.
The knowledge compiles into a graph: 16 nodes, 18 edges, 8 relations, 4 laws.
The golden questions are asked: 9, as written: 9, different: 0.
The folder compiles.
exit: 0
```
In words: The program compiles the market's folder. It accepts the entries, builds a graph of sixteen nodes and eighteen edges, asks the nine golden questions, finds each answered as written, and says that the folder compiles.
:::

Compiled. The command worked in three stages, and each has its line.

First, every entry is judged. This is the check of chapter 3: twelve entries, each accepted, kept, absent or refused. The folder is accepted when nothing is refused.

Second, the knowledge is built into a graph. The eighteen facts became eighteen edges between sixteen nodes, under eight relations, four of which bear a law. The next chapter opens that graph.

Third, the golden questions are asked. The market's owner wrote nine questions, each with the answer it must get. The program asked all nine and compared each answer with what was written, to the letter.

The exit code tells the three outcomes apart. It is 0 when the folder compiles, 2 when the folder is refused, and 1 when the folder is accepted and a golden question is answered differently. A house that changes one fact runs this command and reads one number.

## What a knowledge file may not hold

Here is a shop's knowledge file with five faults in nineteen lines.

```file lessons/unsound/knowledge/shop.zknw
```

::: plate A folder refused for seven faults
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
In words: The program checks the shop's folder. It refuses it for seven faults, four in the knowledge file, one in the lexicon and two in an act, and gives one notice about a law that applies to nothing.
:::

Four refusals come from the file above. Read them against it.

Line 14 opens a section called `rules`. A knowledge file has three sections, and a fourth is refused by name. Before this rule, the program passed over what it did not know, and an owner who had written twenty rules there would have believed them read.

Line 19 is a source with four parts. A source has six, and the sentence spells them.

Line 12 gives tea a second price. The unique law of the last chapter refuses it and names line 11.

Line 18 is a well-formed source for a fact the file does not hold: the price of coffee. The owner meant to write the fact and wrote only where it came from. A source with no fact is refused, and the sentence gives the two repairs.

Then the notice. Line 5 sets a law on `is-part-off`, with one letter too many. No fact bears that relation, so the law applies to nothing, and the fact of line 8 is no longer transitive. A notice refuses nothing: an owner may set a law before the first fact that needs it. It says something true that would otherwise be found by a wrong answer, weeks later.

## Entries judged against each other

Three refusals of that plate are not about one file. They are about two entries that must agree.

The lexicon says which words people use for what the knowledge holds. Its one line reads `price | how much = cost`. The knowledge has a relation `costs`, and none called `cost`. A word can be read only as something the knowledge holds, so the line is refused. Had it been accepted, every question on a price would have been read as a relation that no fact bears.

The act asks which product, and accepts the names that some fact calls a drink: `known: is-a drink`. The knowledge calls tea and coffee products. No name fits, so the question could never be answered, and the act is refused before a person meets it.

And the act itself is declared nowhere. A folder may do only what a file of `skills/` declares, with a word on whether it can be undone. Part V reads that rule.

This is what I mean by coherence. The knowledge, the lexicon, the acts and the skills are four entries written at four moments, perhaps by four people. The compilation holds them to each other.

## The questions the owner wrote

The last stage holds the knowledge to the conversation. Here is a folder that passes every judgement.

```file lessons/disagree/goldens/shop.txt
```

::: plate A folder that is accepted and does not compile
```aicha
> aicha compile lessons/disagree
Aicha folder: lessons/disagree
…
The folder is accepted.
The knowledge compiles into a graph: 5 nodes, 4 edges, 2 relations, 1 law.
  [DIFFERENT]  What does tea cost?   (goldens/shop.txt, line 4)
       written: Tea costs 450 francs a box.
       answered: Tea costs 500 francs a box.
The golden questions are asked: 2, as written: 1, different: 1.
The folder does not compile: the knowledge and the golden questions disagree.
exit: 1
```
In words: The program compiles a shop's folder. It accepts the entries and builds the graph, then finds that one of the two golden questions is answered with another price than the one written, and says that the folder does not compile.
:::

Accepted, and it does not compile. Every file is well formed. The knowledge says 500 francs, and the owner's question expects 450.

Which is wrong? The program does not say, and it cannot know. Either the price went up and nobody corrected the question, or someone typed the price badly. Both are the house's facts. What the program knows is that the two disagree, and that an agent put to work in this state would give a customer an answer its owner did not expect.

A golden question is a sentence of the conversation, written in advance. The set of them is the owner's description of what the agent must say. The first two stages make the knowledge coherent with itself. This one makes it coherent with the people it will speak to.

## What I refused

**I refused the warning.** A fault refuses the folder. A notice is kept for one case: something true and lawful that an owner would want to know. There is no third level between them, because a warning is a fault that somebody decided to ship.

**I refused to pass over what the program does not read.** An unknown section, a source with too few parts, a stray file: each was once skipped in silence, and each is now refused. What the owner wrote is either used or refused by name.

**I refused the repair.** The program does not correct `cost` into `costs`, though it could guess. It says what is wrong and what to write. The owner's file is changed by the owner.

**I refused a compiled file.** Nothing is written by the compilation. The graph is built in memory each time the program starts, in the time the next chapter measures, so the text is the only form of the knowledge and nothing can fall out of step with it.

[AUTHOR: the place of this command in a house's routine. Who runs it: the person who writes the knowledge, a reviewer, a scheduled job? Your own practice on your projects.]

## The court

Each refusal of this chapter is held by a guard that plants a folder with that one fault and compares the refusal word for word. A second group of assertions holds laws that are true of every refusal: each has a code, a place and a sentence, and the exit code of a refused folder is 2.

The deliberate faults break the compilation itself: a section that is none of the three is read, a source for a fact the knowledge does not hold is kept, a law that applies to nothing is not said, a compilation passes when a golden question is answered differently. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the field leads

The field leads on consistency in rich logics. A reasoner finds that two statements about classes cannot both hold, across a chain of ten definitions. The compilation here finds the contradiction of one law: two objects for a unique relation.

The field leads on evaluation at scale. Its test sets hold thousands of cases with scores and statistics over time. The golden questions of a folder are tens, each compared to the letter.

The field leads on data in motion. A schema validates each record as it arrives. This compilation judges a folder as a whole, when someone runs it.

Aicha leads on the moment: the faults of this chapter were found before any person asked anything. It leads on the unit, which is the whole folder, each entry held to the others. And it leads on the sentence: a code, a place, and what to write.

## Where it stands

The command has three stages and three exit codes. The list of the facts that no golden question reaches is designed, and so is an order of the refusals that puts first the one that hides others.

## In your hands

The market compiles with nine golden questions for eighteen facts. Here they are, asked one by one.

::: plate For you: the golden questions of the market
```aicha
> aicha goldens samples/market
  [AS WRITTEN] Who runs the spice stall?
  [AS WRITTEN] What does the cloth stall sell?
  [AS WRITTEN] Is the bakery part of Zindara Village?
  [AS WRITTEN] When does the market open?
  [AS WRITTEN] What is the price of indigo cloth?
  [AS WRITTEN] Who keeps the bread stall?
  [AS WRITTEN] What happens when a weight is short?
  [AS WRITTEN] Where does the waste go?
  [AS WRITTEN] What is the weather today?
Golden questions: 9, as written: 9, different: 0
exit: 0
```
In words: The program asks the market's nine golden questions and finds each answered as written.
:::

Read the nine against the file of chapter 4. Which facts does no question touch? The day the market closes is one. Change `friday` to `sunday` in the knowledge, compile, and the folder compiles: nothing held that fact to an expected answer.

The last question is the weather. Its written answer is the refusal. A golden question may hold what the agent must not answer, and that is as much a part of the conversation as the rest.

So how many golden questions are enough? One for each fact is too many to keep, and nine for eighteen left a closing day unguarded. The program does not yet print the facts that no question reaches. Until it does, the list above and the file are yours to compare by hand.

The next chapter opens the second stage: the graph, and how a question is answered from it without reading a single line of text.
