---
number: 2
title: Intelligence you can program
status: draft
---

There are two ways to get a useful answer out of a machine. One is to train a very large model on a very large part of what people have written, and ask it. The other is to write down what is known, write down how to reason over it, and run that. The first way is fluent and wide. The second is exact and narrow. Aicha begins from the second and lets the first in through one guarded door.

The Softanza project calls the second way **programmatic intelligence**. The idea is older than the name: when the knowledge of a trade is small, stable and owned by someone, the right place for it is a file that person can read, and the right engine is one whose every step can be shown.

## What a small domain needs

Think of what a village market's assistant must know. Who runs which stall. What each stall sells. What a thing costs. When the market opens. A few rules of the market, written on a board. That is forty facts and a page of text. A model with billions of weights knows none of it, and the forty facts fit on one screen.

What such an assistant must do with the facts is also small, and it can be listed:

- find the name and the relation a question speaks of;
- follow a relation that chains (*the bakery is part of the market, the market is part of the village*);
- read a relation from both sides when it has two (*is next to*);
- hold one value where only one is allowed (*costs*);
- say yes only when the chain of facts is complete;
- say which words of the question it did not read.

Each of those is a rule a programmer can write and a guard can check. None of them needs a statistic.

## What the rules buy

**The answer is the same tomorrow.** The same question on the same folder gives the same sentence, byte for byte. That is what lets a folder carry *golden questions*: questions written with the answer she must give, asked again after every change.

**The answer shows its reason.** A fact that answers is printed with its file and line. A person who doubts the answer opens the file.

**A wrong answer has an address.** When she says the cloth costs 4,000 francs and it costs 4,500, the fault is one line of one file, and the owner corrects it. Nothing is retrained.

**Refusal is cheap and exact.** Outside the folder she says "outside", with the count of what she knows. A fluent system must be taught to hold its tongue; a rule-based one must be given a reason to speak.

## Where the model belongs

People do not speak in the words of a knowledge file. The fact says `keeps`; the customer says "who looks after the paint shelf". For the common cases the folder's owner writes a line: *looks after means keeps*. For the uncommon ones, a small language model on the same machine is good at exactly this: reading a loose sentence and saying which of five listed things it means.

So the model gets a narrow job. It is shown the person's line and a short list of lettered choices drawn from the folder itself, and it writes one letter. Then the rules take over again and the answer comes from a fact. Chapter 9 shows the court that judges whether a given model is good enough at that job for a given folder.

The project measured why the door must be narrow. On tasks that ask small local models to *write* code for the Softanza library, they pass between 1 and 7 of 38. On the closed choice among a folder's own relations, the small model used in this book names 14 of 14 lines as written. Same class of model, two very different jobs. Aicha gives it the second.

## The lineage

Aicha gathers work the Softanza project did under other names, and it is worth saying which.

From the library's knowledge work she takes the **knowledge file**: facts as subject, relation, object, with laws on relations and a source for each fact. From its work on natural language she takes the habit of reading **whole words against a declared vocabulary**. From its agent work she takes the **agent file**, where an assistant states what it covers and what it refuses, and the **court**, a judge that compares a new piece against a floor on golden cases and upholds it only when the gain is real. From the declared-machine work of Harobanda she takes the house she can live in: a machine written as a file, with no network unless the file declares one. And from the project's testing discipline she takes guards, golden answers, and deliberate faults.

She adds little that is new as an idea. What she adds is the joining: one folder, one program, one order of trust.

## Where it stands

**Built.** Rules, knowledge, texts and a judged model, in that order, in one program. The model's job is a closed choice.

**Designed.** A cascade of several small readers, each a rule set, that settle on one reading together.

**Next.** A model trained on the library's own vocabulary, measured by the same court.
