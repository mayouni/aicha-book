---
id: judges-for-coding-agents
part: 7
number: 25
title: Judges for coding agents
subject: judges
stage:
  built: "in the library, a door for agents with three verbs, on the command line and as a server of typed tools, and a benchmark of 367 tasks judged by the runtime; in this program, three judges that answer by an exit code and refuse by name: the check, the compilation, the golden questions"
  designed: "one command of the platform whose verbs answer, check, hold a promise, rehearse a change and commit it; a change proposed as a typed refinement on a declared point, shown with the cascade it causes before it lands"
  next: "a coding agent that writes an Aicha folder for a house from the house's documents, with the three judges as its only way to say done"
status: draft
research: research/ch25.md
---

Judges are what a coding agent lacks most, and this chapter is about the ones Softanza gives it. A coding agent is a large model with hands: it reads files, edits them and runs commands. I show what the platform puts around those hands. I give the measure of the library's door on a benchmark of its own, with a large model and with a small one. And I show that the three commands which judged every folder of this book are judges of the same kind, ready for an agent that writes a folder.

[AUTHOR: the design of the platform's command was decided on your delegation on 2 October 2026. What you would have a coding agent do first with it belongs in "Where it stands".]

## The field

The field's coding agents have good hands. They search a project, read what they find, write a change across many files and run the project's tests. Their progress in two years is real, and a programmer who has worked beside one knows it.

What they are given to judge their own work is thinner. The tests, where the project has tests. The compiler, where the language has one. And the model's own reading of its change, which ends in the word "done". A change that looks right and passes what exists is accepted, and the practice has a name that its own adepts chose: vibe coding.

This is general knowledge of the field, set down as I hold it and read at no dated source for this page.

## The principle

**The agent keeps its hands, and the platform supplies the judges: each one a command that answers by an exit code and refuses by name.**

A judge of this kind holds no model. It reads what the agent wrote and answers from the library, the runtime or the folder. The agent brings the reasoning, and the judge brings the verdict.

## Hands and judges

The page of the Softanza site for coding agents states the position in two short sentences: "It supplies the judges", and "The agent keeps its hands." Softanza does not compete with an agent's tools for finding and editing code. It gives the agent something that knows what the library holds, something that checks a claim, and something that shows a change before it lands.

The design, decided on 2 October 2026, is one command with a few verbs. Some answer: what a method does, with an example and the place where it lives. One checks, and gives its findings as data: the rule, the file, the line, what to do. Some hold a written promise or a guard, kept or broken. One rehearses a change and shows it as a plan. Every verb follows the same laws. It answers as data when it is not talking to a person. It exits with 0 for success, 1 for findings and 2 for a refusal. And in the page's words: "It contains no AI model: the agent brings its model, Softanza brings the judgement."

The first part of that design that was built is the one the last chapter used: the door.

## The door, measured

The library's door has three verbs, `find`, `methods` and `run`, on the command line and as a server of typed tools for agents that have no command line. Beside it the library holds a benchmark made for one question: does an agent write correct programs of the library, and what helps it?

The benchmark has {{n:bench.tasks}} tasks. Each asks for a small program of the library, and the runtime is the judge: the program is run, and its result is compared with the expected one. The reference answers pass all {{n:bench.tasks}}.

On {{n:bench.day}} one large model, reached over the network, was given {{n:bench.sample}} of the tasks under four conditions. I read the figures in the benchmark's own record on {{n:library.read.day}}.

| What the agent was given | Tasks passed, of {{n:bench.sample}} |
|---|---|
| the task alone, answered from what the model knows | {{n:bench.cold}} |
| the library's source to read | {{n:bench.source}} |
| the door's `find` and `methods` | {{n:bench.door.low}} to {{n:bench.door.high}}, over three runs |
| the door's `find` and `run` | {{n:bench.doorrun}} |

Read the first line against the others. From memory, a large model passes {{n:bench.cold}} tasks in {{n:bench.sample}}: about one program in three is wrong, on a library it has seen little of. With the door it passes {{n:bench.door.low}} to {{n:bench.door.high}}, which is what reading the source gives, without opening a file of the source. With `run`, which lets it try its line before it answers, it passes {{n:bench.doorrun}}.

The spread of the third line is part of the measure. Three runs of one condition gave three figures, ten tasks apart. A difference smaller than that between two conditions says nothing.

On the whole set of {{n:bench.value}} tasks that are judged by their value, the same model with `find` and `methods` passed {{n:bench.whole.right}}.

## A small model at the same door

The same door was put before a small model that runs on a laptop, a coder of one and a half billion learned numbers. On the {{n:bench.small.tasks}} tasks that every model of that sitting answered, it passed {{n:bench.small.cold}} from memory and {{n:bench.small.door}} through the door.

Five is more than one, and it is far from the large model's score on the same tasks. The door gives names and examples. It does not give the reasoning that turns a task into the right call, and a small model has little of that to bring. This is the finding of chapter 13 again, from the other side: a small model is given one narrow task, and writing a program is not a narrow task.

## The same judges, in a folder

Now turn to this book's own program. An agent that can write files can write an Aicha folder: the agent file, the knowledge, the lexicon, the golden questions. What tells it that the folder is sound? The three commands of chapters 3 and 6, and each answers with one of three exit codes.

::: plate Exit code 2: the folder is refused
```aicha
> aicha check samples/broken
Aicha folder: samples/broken
…
Refusals: 10
…
  [zknw-fact @ knowledge/market.zknw, line 9] a fact has three parts: subject | relation | object.
…
  [entry-kind @ texts/rules.pdf] texts/ holds files of these kinds: .txt .md. Rename this file, or move it out.
…
The folder is refused.
exit: 2
```
In words: The program checks a folder with ten things wrong. It refuses the folder, names each refusal with its rule, its file and its line, and the run ends with exit code 2.
:::

A coding agent reads this in two passes. The exit code first: 2, refused, stop. Then the refusals, one line each, in a shape it can take apart: the rule between brackets, the place after the `@`, and a sentence that says what to do. "Rename this file, or move it out" is an instruction, and an agent can carry it out.

::: plate Exit code 1: the knowledge and a promise disagree
```aicha
> aicha compile lessons/disagree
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
In words: The program compiles a folder whose entries are all accepted. One golden question is answered differently from what its owner wrote, 500 francs where 450 was written, and the run ends with exit code 1.
:::

Exit code 1 is a finding. Every file is well formed, and two of them say different things. The golden question is a promise of the owner: this question is answered this way. The agent that changed the price broke the promise, and the command says which one, at which line, with both sentences.

::: plate Exit code 0: the folder compiles
```aicha
> aicha compile samples/market
…
The folder is accepted.
The knowledge compiles into a graph: 16 nodes, 18 edges, 8 relations, 4 laws.
…
exit: 0
```
In words: The program compiles the market's folder. It accepts it, builds a graph of sixteen nodes and eighteen edges, asks the golden questions, and the run ends with exit code 0.
:::

Zero is the only "done" there is. An agent that reports its work as finished on any other code is reporting its own opinion.

## The change as a refinement

The field's coding agents propose a change as a difference between two texts. The design for a coding agent of Softanza changes that unit, and the Softanza site states it in one phrase: "a typed refinement on a declared point, reviewed through the cascade it causes, shown before it lands".

The folder of this book is a small picture of why. A change to a folder is one fact added, one price replaced, one word given a reading. Each has a type, a place where it is allowed, and consequences that the compilation computes: the answers that change, the golden questions that now differ. A person who reviews "the price of tea goes from 450 to 500, and one promise breaks" reviews the change. A person who reviews a difference between two files reviews its spelling.

## What I refused

**I refused a model inside the judge.** A judge that guesses is a second opinion. The check, the compilation and the door answer from what is written, and give the same verdict on the same input.

**I refused "done" on the agent's word.** The word belongs to the exit code. This is the chapter's whole discipline, and it costs one line in any script that drives an agent.

**I refused the verdict in prose alone.** A refusal has a name between brackets, a place, and a sentence that says what to do. A person reads the sentence, and an agent reads all three.

**I refused to read a small difference as a result.** Three runs of one condition were ten tasks apart. The table gives the spread, and the text draws nothing from less.

## The court

The benchmark is this chapter's court, and the runtime is its judge: a task is passed when the program the agent wrote gives the expected value. The reference answers pass every task, which is what makes a failure the agent's.

The three judges of the folder are held by the guards of chapters 3 and 6 and by the deliberate faults of chapter 28: a check that ends with exit code 0 on a refused folder, a compilation that passes when a golden question is answered differently, a compilation that does not ask the golden questions. Each was noticed.

The plates of this page were run on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the field leads

The field leads on the hands. Its agents work across a whole project, in every language in wide use, inside the tools programmers already have. Softanza builds none of that and intends to build none.

The field leads on scale of use. Millions of programmers work with its agents each day, and their failures are found and fixed at that scale.

Softanza leads on the verdict. A name is checked against an index, a line is run before it is given, a folder is judged with an exit code, and a promise written as a question is held at every compilation.

## Where it stands

The door is built and measured: {{n:bench.doorrun}} of {{n:bench.sample}} for a large model that may find and run, against {{n:bench.cold}} from memory. The three judges of an Aicha folder are built, and they judged every folder of this book. The platform's one command, with its verbs that hold a promise and rehearse a change, is decided and designed, and the refinement as the unit of a change is designed with it.

## In your hands

You are the script that drives a coding agent. The agent was asked to raise the price of tea, it edited one line of the knowledge, and it says "done". You run the compilation and get exit code 1, with the plate above.

What do you do? Before reading on, choose between three moves: accept the agent's word, tell the agent to edit the golden question so that the codes agree, or stop and show the disagreement to a person.

The third. The first ignores the judge. The second is the tempting one, and it is the one this book was written against: the golden question is the owner's promise, and an agent that rewrites the promise to match its change has judged itself. The command gave the agent no way to know which of the two sentences is right, because the truth of a price is outside the folder. A person rules, the folder is corrected on one side, and the next compilation ends with 0. Write the three lines of that script in the language you use. What does it print for the person?

The unfinished part is the agent itself. This chapter measures a door and shows three judges. It does not show a coding agent writing an Aicha folder for a house from that house's documents, judged by these commands from its first file to its last. That is the trial this chapter owes, and its record will be printed here with every refusal the agent met on the way.

The next chapter turns the agent around: from one that answers a person to one that answers another program.
