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

The knowledge compiles. To compile is to check a thing as a whole before it is used. Here the thing is the folder of Aicha, the AI agent of this book. Before the first question, one command does three things. It checks every entry of the folder: an entry is one file, or one group of files, that the folder may hold, such as the knowledge, the words people use, or what the agent may do. It builds the graph, which is the same knowledge held by the program as points joined by lines. And it asks the questions that the owner wrote down in advance, each with the answer it must get. In this chapter I run that command on three folders. The first compiles. The second is refused for seven faults, and I read each one. The third is accepted and still does not compile, because the knowledge and the owner's questions disagree. I end on what the compilation leaves for a person to check.

## What is usually done

Programmers have a tool that reads a program before the program runs. It is called a compiler. It refuses the program when a name is used that nobody defined, or when a value is of the wrong kind: a word where a number was expected. A fault found this way never reaches a user. The compiler is the oldest protection in programming.

A database is a program that stores a large amount of information and finds it quickly. Databases have the same idea. Before a line of data is stored, it is compared with a description of what such a line must hold: this part is a date, that part is a number. A line that does not fit is refused.

Now take an AI agent as most companies build one today. At its centre is a large AI model: a program whose behaviour was learned from a great mass of text, which chapter 2 presented. Such an agent has no stage of this kind. What it is told to do is written in a prompt, a text of instructions in everyday language, and nothing checks that text. What the organisation knows is cut into pieces of documents and stored, and the store accepts whatever is put into it. So the faults are found late: when the agent is at work, by the people who use it. Its builders measure the quality afterwards, with lists of test questions that they score after each change.

## The principle of this chapter

**A folder is compiled before it answers: every entry is judged against the others, and a folder with one fault answers nothing.**

The compilation has one purpose. It makes sure that the files of the folder agree with each other, and that the knowledge agrees with the answers that the owner expects.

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
In words: The program checks the shop's folder. It refuses it for seven faults, four in the knowledge file, one in the lexicon and two in an act, and gives one notice about a law that applies to nothing.
:::

First, how to read a refusal. It begins with brackets. Inside them are a short code, then the sign `@`, then the file and the line. After the brackets, a sentence says what is wrong and what to write.

Four refusals come from the file above. Read each one with the file.

Line 14 opens a section called `rules`. A knowledge file has three sections, and a fourth is refused by name. Without this rule, the program would silently skip a section that it does not know. An owner who had written twenty rules there would believe that the program reads them.

A source is a line that says where a fact comes from. Line 19 is a source with four parts. A source has six, and the refusal lists them.

Line 12 gives tea a second price. The relation `costs` carries the law called unique: one thing has one price. Chapter 6 presented that law. The program refuses line 12 and names line 11, where the first price stands.

Line 18 is a well-formed source for a fact the file does not hold: the price of coffee. The owner meant to write the fact and wrote only where it came from. A source with no fact is refused, and the sentence of the refusal gives two ways to repair it.

Then the notice. Line 5 sets a law on `is-part-off`, with one letter too many. No fact uses that relation, so the law applies to nothing. The fact of line 8 uses the right spelling, and it has lost its law without anyone seeing it. A notice refuses nothing: an owner may set a law before the first fact that needs it. It says something true that would otherwise be found weeks later, by a wrong answer.

## Entries judged against each other

Three refusals of that plate are not about one file. They are about two entries that must agree.

The lexicon is the file that says which words people use for what the knowledge holds. Its one line reads `price | how much = cost`. The knowledge has a relation `costs`, and none called `cost`. A word can be read only as something the knowledge holds, so the line is refused. Had it been accepted, every question on a price would have been read as a relation that no fact bears.

An act is something the agent may do for the organisation, such as noting a price. An act is described in a file of the entry `dialogues/`. Here the file is `dialogues/note-a-price.txt`. Before it notes a price, the agent asks which product is meant. One line of the file, `known: is-a drink`, says which names it accepts: those that some fact calls a drink. But the knowledge calls tea and coffee products, never drinks. So no name could ever be accepted, and the act is refused before a person meets it.

And the act itself is announced nowhere. An agent may do only what a file of the entry `skills/` announces, with a word on whether the act can be undone. Part V presents that rule.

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

Accepted, and it does not compile. Every file is correctly written. The knowledge says 500 francs, and the owner's question expects 450.

Which is wrong? The program does not say, and it cannot know. Either the price went up and nobody corrected the question, or someone typed the price badly. Both are the organisation's facts. What the program knows is that the two disagree, and that an agent put to work in this state would give a customer an answer its owner did not expect.

A golden question is a sentence of the conversation, written in advance. The set of them is the owner's description of what the agent must say. The first two stages make the knowledge coherent with itself. This one makes it coherent with the people it will speak to.

## What I chose not to do

**I refused the warning.** Many tools have three levels: an error stops the work, a warning lets it continue, and a notice only informs. I kept two. A fault refuses the folder. A notice is kept for one case: something true and allowed, which an owner would want to know. I left out the warning, because a warning is a fault that somebody decided to accept.

**I refused to pass over what the program does not read.** An unknown section, a source with too few parts, a stray file: each was once skipped in silence, and each is now refused. What the owner wrote is either used or refused by name.

**I refused the repair.** The program does not correct `cost` into `costs`, though it could guess. It says what is wrong and what to write. The owner's file is changed by the owner.

**I refused a compiled file.** A compiler usually writes a second file, which holds the program in another form. Aicha's compilation writes nothing. The graph is built again, in the computer's memory, each time the program starts, in the time that the next chapter measures. So the text is the only form of the knowledge, and no second copy can differ from it.

## The tests behind this chapter

A guard is a small program that tests Aicha. For each refusal of this chapter, a guard prepares a folder with that one fault, runs the command, and compares the refusal with the expected one, word for word. A second group of tests checks what is true of every refusal: each has a code, a place and a sentence, and the exit code of a refused folder is 2.

The guards are tested too. A deliberate fault is a small change that breaks the program on purpose, to see whether a guard notices it. Four were made in the compilation: a section that is none of the three is read, a source for a fact the knowledge does not hold is kept, a law that applies to nothing is not reported, a compilation passes when a golden question gets another answer. A guard noticed each one.

## Where the usual way is better

Three usual ways of checking do something better.

| | The usual way | Aicha |
|---|---|---|
| Contradictions | Knowledge engineering, the discipline that chapter 5 presented, has programs called reasoners. A reasoner finds that two statements contradict each other across a chain of ten definitions. | The compilation finds one contradiction: two values for a relation that allows one. |
| Number of tests | The AI industry tests with thousands of questions, and follows the scores over time. | A folder has a few dozen golden questions, each compared letter by letter. |
| Data that arrives | A database checks each line of data when it arrives. | The compilation checks a folder as a whole, when someone runs the command. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The moment | The faults of this chapter were found before any person asked anything. |
| The unit | The whole folder is checked, each entry against the others. |
| The sentence | Each refusal gives a code, a place, and what to write. |

## What is built, what is designed

The command is built, with its three stages and its three exit codes.

Two things are designed, which means that their plan is written and that they are not built: a list of the facts that no golden question reaches, and an order of the refusals that puts the most important one first.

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

Compare the nine questions with the market's knowledge file, which chapter 5 printed. Which facts does no question touch? The day the market closes is one. Change `friday` to `sunday` in the knowledge, compile, and the folder compiles: no golden question asks about that fact.

The last question is the weather. Its written answer is the refusal. A golden question may hold what the agent must not answer, and that is as much a part of the conversation as the rest.

So how many golden questions are enough? One for each fact is too many to maintain, and nine for eighteen left the closing day without a question. A list of the facts that no question reaches is designed. Today the list above and the file are yours to compare by hand.

The next chapter opens the second stage: the graph, and how a question is answered from it without reading a single line of text.
