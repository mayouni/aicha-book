---
id: the-knowledge-compiles
part: 2
number: 7
title: The knowledge compiles
subject: knowledge compiles
stage:
  built: "one command in three stages: every entry judged, alone and against the others; the knowledge built into a graph; the golden questions asked, with exit code 1 when one is answered differently; a refusal for each fault, with its code, its place and its repair"
  designed: "the list of the facts that no golden question reaches; the refusals ordered so that the one that hides others comes first"
  next: "the compilation run by an organisation on every change of its folder, before the agent is put back to work"
status: draft
research: research/ch7.md
---

The knowledge compiles. To compile is to check a thing as a whole before it is used, and here the thing is an Aicha folder. Before the first question, one command does three things. It checks every entry of the folder: an entry is one file, or one group of files, that the folder may hold, such as the knowledge, the words people use, or what the agent may do. It builds the graph, which is the same knowledge held by the program as points joined by lines. And it asks the questions that the owner wrote down in advance, each with the answer it must get. In this chapter I run that command on three folders. The first compiles. The second is refused for seven faults, and I read each one. The third is accepted and still does not compile, because the knowledge and the owner's questions disagree. I end on what the compilation leaves for a person to check.

## What is usually done

Programmers have a tool that reads a program before the program runs. It is called a compiler. It refuses the program when a name is used that nobody defined, or when a value is of the wrong kind: a word where a number was expected. A fault found this way never reaches a user. The compiler is the oldest protection in programming.

Databases have the same idea. Before a line of data is stored, it is compared with a description of what such a line must hold: this part is a date, that part is a number. A line that does not fit is refused.

Now take an AI agent as most companies build one today. At its centre is a large AI model: a program whose behaviour was learned from a great mass of text, which chapter 2 presented. Such an agent has no stage of this kind. What it is told to do is written in a prompt, a text of instructions in everyday language, and nothing checks that text. What the organisation knows is cut into pieces of documents and stored, and the store accepts whatever is put into it. So the faults are found late: when the agent is at work, by the people who use it. Its builders measure the quality afterwards, with lists of test questions that they score after each change.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**A folder is compiled before it answers: every entry is judged against the others, and a folder with one fault answers nothing.**

The compilation has one purpose, and I can say it in one sentence. Aicha checks all of this by compilation, so that the knowledge stays coherent with the conversation offered to its users, people and AI agents alike.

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

First, every entry is checked. Chapter 3 presented this check. A folder may hold twelve entries, and each one receives a word: accepted, refused, absent when the folder does not hold it, or kept when the program reads a file and leaves it as it is. The folder is accepted when nothing is refused.

Second, the knowledge is built into a graph. A graph is made of points, and of lines that join them. Each name of the knowledge, the bakery or the market, becomes a point, called a node. Each fact becomes a line between two nodes, called an edge. The eighteen facts of the market became eighteen edges between sixteen nodes. They use eight relations, a relation being the middle part of a fact, such as `sells` or `costs`. Four of the eight carry a law, which was the subject of the last chapter. The next chapter opens that graph.

Third, the golden questions are asked. A golden question is a question that the owner wrote down in advance, with the exact answer it must get. The market's owner wrote nine. The program asked all nine and compared each answer with the written one, letter by letter.

When a command ends, it gives back a number that another program can read. That number is called its exit code, and here it tells the three outcomes apart. It is 0 when the folder compiles, 2 when the folder is refused, and 1 when the folder is accepted and a golden question gets another answer than the written one. An organisation that changes one fact runs this command and reads one number.

## What a knowledge file may not hold

Here is a shop's knowledge file of nineteen lines. Four of its lines hold a fault. A fifth holds a slip of one letter, which the program reports without refusing the folder.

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

A source is a line that says where a fact comes from. Line 19 is a source with four parts. A source has six, and the refusal lists them.

Line 12 gives tea a second price. The relation `costs` carries the law called unique: one thing has one price. Chapter 6 presented that law. The program refuses line 12 and names line 11, where the first price stands.

Line 18 is a well-formed source for a fact the file does not hold: the price of coffee. The owner meant to write the fact and wrote only where it came from. A source with no fact is refused, and the sentence gives the two repairs.

Then the notice. Line 5 sets a law on `is-part-off`, with one letter too many. No fact uses that relation, so the law applies to nothing. The fact of line 8 uses the right spelling, and it has lost its law without anyone seeing it. A notice refuses nothing: an owner may set a law before the first fact that needs it. It says something true that would otherwise be found weeks later, by a wrong answer.

## Entries judged against each other

Three refusals of that plate are not about one file. They are about two entries that must agree.

The lexicon is the file that says which words people use for what the knowledge holds. Its one line reads `price | how much = cost`. The knowledge has a relation `costs`, and none called `cost`. A word can be read only as something the knowledge holds, so the line is refused. Had it been accepted, every question on a price would have been read as a relation that no fact bears.

An act is something the agent may do for the organisation, such as noting a price. This one asks which product is meant, and it accepts the names that some fact calls a drink: `known: is-a drink`. The knowledge calls tea and coffee products. No name fits, so the question could never be answered, and the act is refused before a person meets it.

And the act itself is declared nowhere. A folder may do only what a file of `skills/` declares, with a word on whether it can be undone. Part V presents that rule.

This is what I mean by coherence. The knowledge, the lexicon, the acts and the skills are four entries written at four moments, perhaps by four people. The compilation checks that they agree.

## The questions the owner wrote

The last stage compares the knowledge with the conversation that the owner expects. Here is a folder in which every entry is accepted.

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

Which is wrong? The program does not say, and it cannot know. Either the price went up and nobody corrected the question, or someone typed the price badly. Both are the organisation's facts. What the program knows is that the two disagree, and that an agent put to work in this state would give a customer an answer its owner did not expect.

A golden question is a sentence of the conversation, written in advance. The set of them is the owner's description of what the agent must say. The first two stages make the knowledge coherent with itself. This one makes it coherent with the people it will speak to.

## What I refused

**I refused the warning.** A fault refuses the folder. A notice is kept for one case: something true and lawful that an owner would want to know. There is no third level between them, because a warning is a fault that somebody decided to deliver anyway.

**I refused to pass over what the program does not read.** An unknown section, a source with too few parts, a stray file: each was once skipped in silence, and each is now refused. What the owner wrote is either used or refused by name.

**I refused the repair.** The program does not correct `cost` into `costs`, though it could guess. It says what is wrong and what to write. The owner's file is changed by the owner.

**I refused a compiled file.** Nothing is written by the compilation. The graph is built again, in the computer's memory, each time the program starts, in the time that the next chapter measures. So the text is the only form of the knowledge, and no second copy can differ from it.

## How this chapter is checked

A guard is a small program that tests the main program. For each refusal of this chapter, a guard prepares a folder with that one fault, runs the command, and compares the refusal with the expected one, word for word. A second group of tests checks what is true of every refusal: each has a code, a place and a sentence, and the exit code of a refused folder is 2.

The guards are tested too. A deliberate fault is a small change that breaks the program on purpose, to see whether a guard notices it. Four were made in the compilation: a section that is none of the three is read, a source for a fact the knowledge does not hold is kept, a law that applies to nothing is not reported, a compilation passes when a golden question gets another answer. A guard noticed each one.

The runs printed in this chapter were given to the program in the version numbered {{n:pin.short}}.

## Where the usual way is better

Knowledge engineering, the discipline that chapter 5 presented, has programs called reasoners. A reasoner can find that two statements contradict each other across a chain of ten definitions. The compilation here finds one contradiction: two values for a relation that allows one.

The AI industry tests in far larger numbers. Its lists of test questions hold thousands of cases, with scores followed over time. A folder has tens of golden questions, each compared letter by letter.

Databases check data as it arrives, one line at a time. This compilation checks a folder as a whole, at the moment someone runs the command.

Aicha is better at three things. The moment: the faults of this chapter were found before any person asked anything. The unit: the whole folder is checked, each entry against the others. And the sentence: each refusal gives a code, a place, and what to write.

## What is built, what is designed

The command is built, with its three stages and its three exit codes. Two things are designed: a list of the facts that no golden question reaches, and an order of the refusals that puts first the one that hides others.

## Try it yourself

The market compiles with nine golden questions for eighteen facts. Here they are, asked one by one. To run a command yourself, open a command window in the folder where you unpacked Aicha, and type what follows the `>` sign; in that folder the market is named `market`.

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

Compare the nine questions with the market's knowledge file, which chapter 5 printed. Which facts does no question touch? The day the market closes is one. Change `friday` to `sunday` in the knowledge, compile, and the folder compiles: nothing held that fact to an expected answer.

The last question is the weather. Its written answer is the refusal. A golden question may hold what the agent must not answer, and that is as much a part of the conversation as the rest.

So how many golden questions are enough? One for each fact is too many to keep, and nine for eighteen left a closing day unguarded. A list of the facts that no question reaches is designed. Today the list above and the file are yours to compare by hand.

The next chapter opens the second stage: the graph, and how a question is answered from it without reading a single line of text.
