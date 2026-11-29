---
number: 12
title: Tested to be trusted
status: draft
---

A program that says "I have no fact that answers this" is making a promise about every answer it does give. This chapter is about what stands behind that promise. It has four layers, and the fourth is the one most projects skip.

## Guards

A guard is a small program that uses her and fails loudly. There are sixteen, one or two for each stage of her building and one for what the test campaign changed, and together they hold 915 assertions. An assertion is one line of this shape: a question and the exact sentence she must give, or a broken folder and the exact refusal.

```
Say("Is the market part of the bakery?", "partial",
    "I have no fact that says so. What I know: The bakery is part of the market.")
```

Most guards load her program into their own process and call her functions, so fourteen of them run in about a second each. Two start her as a server and call her over the network of the machine, the way a page and a product do. The whole set runs before every commit, in under a minute.

One more, the *live* guard, loads the real language model, the real speech model, the machine's real voice and the real library, and checks thirty things end to end. It runs alone, and a scene whose model is absent from the machine is printed as skipped, by name: a skipped check must never look like a check that passed.

## Golden questions

Every folder can carry the questions it must go on answering, with the answer written under each.

```
Q: What does Sira grow?
A: Sira grows tomatoes. Sira grows onions.
```

`aicha goldens <folder>` asks them and compares, to the letter. Golden questions are the owner's guard. They do not test the program; they test that the folder still says what its owner means, after a month of small edits. Across the eight folders of this book there are 49, and she gives 49 as written.

## Deliberate faults

Here is the layer that is usually missing. A test that passes proves little until you know it *can fail*. So the program is broken on purpose, one fault at a time, and the guards are run against each broken copy.

A fault is three lines in a file: what goes wrong, the text of the program to break, and what it becomes.

```
= a yes is given when a word was not read
- elseif YesNoShape(tQ) and bAllRead and tMissing = ""
+ elseif YesNoShape(tQ) and tMissing = ""
```

There are 211. Each is a mistake a tired programmer could make: a condition dropped, a law not applied, a check that always passes, a file left on the disk. The run plants each one in a copy and stops at the first guard that notices. A fault that no guard notices is printed **not noticed**, and that is a hole in a guard, to be closed before the work is committed.

The holes it found are the proof that it earns its fifteen minutes. A few of them:

- No guard told *the passage that holds the most words* from *the last passage that counts*. The cases all happened to put the best passage last.
- No guard gave a slot more than eight fitting names, so the rule that she then asks for a name without listing them could be removed unseen.
- A rule on small letters was a second check of something already guaranteed. The fault run showed that removing it changed nothing, and it was removed for good.

Each hole became an assertion. On the run made as this book was written, 211 of 211 faults were caught, each by a named failing check.

The fault run tested itself once, too. A fault in the newest stage made a guard start a server and wait on it, and the run hung. A second fault then appeared to be caught when the guard had merely stopped halfway, on a file that was absent. A guard that stops is counted as having caught the fault, which is safe and can flatter. The guard was rewritten so that it always reaches its last line, and the verdict for each of those faults is now a check that fails by name.

## The campaign

Guards are written by the person who wrote the program, and they share that person's blind spots. So when every stage was built, she was used in ways no stage had planned: a school, a cooperative, a Spanish pharmacy, an Arabic bakery, questions shouted in capitals, a line of markup, a database command typed as a question, knowledge bases of twenty thousand facts.

The campaign's conversations are plain text, one line a turn, held as one sitting. Each answer was read. It found eleven things, told across this book: the Spanish and Arabic marks, the yes-or-no question with no opening word, the slot named in Arabic, the weight that said its unit twice, the text shown beside the question, the heading she did not read, the refusal she could have quoted.

One finding deserves its own paragraph, because it is a correction of a correction. The rule that lets her quote her own refusal ("That is something I do not do: lends no money") was first written to match any word of a refusal. Within a minute the guards showed it telling a person who asked *the price of bread* that she "sets no price". The person had asked for a price; she had refused to set one. The rule now matches the **act** of the refusal alone. New rules are where new errors come from, and the old guards are what catches them.

## What a person adds

Every number in this book was produced by a program checking a program. That is what such numbers can be, and they are worth having: they show that she is consistent, that her refusals hold, that a planted fault is seen.

They do not show that a baker finds her useful at six in the morning. A page can pass every check and be hard to read at a phone's width. A voice can be understood by a speech model and tire the ear. The project's rule for work that reaches a person through a sense is that it is finished when a named person has perceived it and what they said is written down. The first of those lines are the author's to write.

## Where it stands

**Built.** Sixteen guards with 915 assertions, a live guard of 30, 211 deliberate faults, 49 golden questions, a campaign of 105 lines in four languages.

**Designed.** The transcript as a test: a real conversation an owner marks as right becomes a golden sitting.

**Next.** The record of the first named people who used her, and what they said.
