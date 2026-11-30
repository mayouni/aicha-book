---
id: coding-with-aicha
part: 7
number: 25
title: Coding with Aicha
subject: coding
stage:
  built: "three commands that judge a folder, each ending with a number that a program reads; an agent that answers on the Softanza library with a definition and its place, or with an example it ran; the library's entrance for AI agents, measured with a large model and with a small one; Takamba, the harness, in daily use"
  designed: "a change proposed as a small typed step, shown with what it causes before it lands; Aicha's own questions offered to other coding agents as typed tools"
  next: "a coding agent that writes a whole Aicha folder from an organisation's documents, judged by the three commands from its first file to its last"
status: draft
research: research/ch25.md
---

Coding with Aicha changes what a programmer's day is made of, and this chapter says how. I start from the two ways the AI industry codes with AI today. I show what Aicha asks of you in their place, in five moves. I show what it gives you when you build on the Softanza library: an agent that knows that library from the library's own index. I show three commands that judge the work of any coding agent, whichever one you use. And I end with the two ways to work: with a text editor alone, or inside Takamba, the harness that Softanza offers to a team.

## What is usually done

The AI industry codes with AI in two ways.

The first is the old craft with a faster hand. The programmer writes the program line by line, and an AI model completes the line, suggests the next function, explains an error. The programmer has read every line, because the programmer wrote it.

The second has a name of its own: vibe coding. The programmer describes what is wanted in a few sentences, a large model writes the whole program, and the programmer runs it and keeps what seems to work. It is fast, and for a first prototype it is a joy.

Its cost comes later. No one read the program. On a library that the model has seen little of, it writes names that sound right and exist nowhere. And a change is reviewed as a difference between two texts, hundreds of lines at a time, by a person who wrote none of them.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**With Aicha you code by writing down what must be true, and every proposed change is judged before it is applied.**

This practice has a name in this book, Wise Coding, and chapter 22 gave its rule: the program asks for what it needs, and refuses what it cannot admit. Here I show what that rule does to a working day.

## Five moves

Opting for Aicha moves your work in five ways. None of them is new to this book: each had its chapter. Seen together, they are a different job.

**1. From code to knowledge.** You write what the organisation knows, as sentences of three parts, in a text file. The program derives the answers. This is knowledge engineering, and Part II taught it.

**2. From conditions to rules.** Where you would have written one `if` after another, you state a rule once: a law on a relation, a line in the owner's list of what the agent leaves to others, a golden question that must always get the same answer. This is rules design.

**3. From screens to a declared interface.** What a person sees is declared in a short text, and judged before a person sees it. On Softanza, Zayn does this. This is the governance of the interface.

**4. From a service to your own machine.** The agent, its knowledge and its AI model, when it has one, are files on a machine of the organisation. The machine itself can be declared, on Harobanda. Nothing in the design waits for a network. This is what local-first means, and what a sovereign agent on a sovereign machine is.

**5. From rewriting to refining.** A change is a small step with a name: one fact added, one price replaced, one word given a meaning. It is shown with what it causes, before it lands. The Softanza site says it in one phrase: "a typed refinement on a declared point, reviewed through the cascade it causes, shown before it lands". Another AYOUNI book, on refinement-oriented programming, is given to that idea.

Five moves: knowledge, rules, interface, machine, refinement. What stays the same is you. You still design, you still decide, and the agent still asks before it does.

## An agent that knows Softanza

Suppose now that you build your product on the Softanza library. The library is large: {{n:library.definitions}} definitions. Which one removes the spaces of a text? A large model answers from memory, and on a young library, memory invents.

So the library was given an entrance made for AI agents. I call it the door. It is a small program with three verbs. `find` looks for the definitions that match a few words. `methods` lists what one class can do. `run` executes a few lines of the library and gives back what they print. Behind the door stands an index that a program made from the library itself: every definition with the file and the line where it is written, and {{n:library.examples}} examples, each with the result it gives. No AI model sits in the door.

Aicha has a folder that uses this door. Ask it a beginner's question.

::: plate A question on the library, answered with a definition
```aicha needs=door
> aicha ask samples/softanza "How do I remove the spaces of a string?"
Aicha · softanza
Q: How do I remove the spaces of a string?
A: The Softanza library has stzString  def RemoveSpaces(): Removes every space from the text, in place. (base/string/stzString.…:22883). I found no example of it that I could run.
step: library
exit: 0
```
In words: The agent is asked how to remove the spaces of a string. It answers with the method of the library that does it, on the class of strings, with the sentence that describes it and the file and line where it is defined. It adds that it found no example of it that it could run.
:::

Three things to read in that answer. The name: `RemoveSpaces`, on the class `stzString`. The sentence after the colon: the library's own description of the method. And the place: a file, and the line 22883, where you can open the definition yourself.

Then comes a fourth sentence, the one I like best: "I found no example of it that I could run." The agent says what it did, and what it did not do.

Some questions meet an example that stands alone: a few lines of the library that need nothing else. Then the agent goes one step further.

::: plate A question answered with an example the agent ran
```aicha needs=door
> aicha ask samples/softanza "How do I reverse a string?"
Aicha · softanza
Q: How do I reverse a string?
A: In the Softanza library, StzStringQ("…").ReverseQ().Content() gives "…". I ran it now. It rests on stzString  def Reverse(): Reverses the order of the characters, in place. (base/string/stzString.…:2962).
step: library
exit: 0
```
In words: The agent is asked how to reverse a string. It answers with one line of the library that makes a string, reverses it and gives its content, with the result that line gave when the agent ran it a moment before, and with the method it rests on and its place.
:::

Ran! "I ran it now" is a fact about the machine. The agent passed the line to the door, the runtime executed it, and the result in the answer is what came back a moment before.

Could the agent have guessed a name? It cannot guess. A name in its answer is a name that the library defines, and a result in its answer is a result that the machine computed.

## The door, in the hands of a large model

Aicha answers a programmer. Does the same door help an AI model that writes whole programs? The library measured it.

Its benchmark has {{n:bench.tasks}} small programs to write. The judge is the runtime: each program is run, and its result is compared with the expected one. On {{n:bench.day}}, one large model was given {{n:bench.sample}} of these tasks, four times, with four different kinds of help.

| What the model was given | Programs that passed, of {{n:bench.sample}} |
|---|---|
| The task alone, answered from memory | {{n:bench.cold}} |
| The library's source, to read | {{n:bench.source}} |
| The door's `find` and `methods` | {{n:bench.door.low}} to {{n:bench.door.high}}, over three runs |
| The door's `find` and `run` | {{n:bench.doorrun}} |

Read the first line against the last. From memory, about one program in three is wrong. With the door, and the right to try a line before answering, {{n:bench.doorrun}} of {{n:bench.sample}} pass.

Read the third line too. Three runs of the same condition gave three figures, ten programs apart. So a difference smaller than ten between two lines of this table says nothing.

And a small model, the size that runs on a laptop? On {{n:bench.small.tasks}} tasks, it passed {{n:bench.small.cold}} from memory and {{n:bench.small.door}} through the door. The door gives names and examples. It does not give the reasoning that turns a task into a program. That is why this book keeps a small model for one narrow job, as chapter 15 said, and leaves the writing of programs to a person, or to a large model that holds the door.

Here is the place of Aicha, then, on the day you build on Softanza. It does not write your program. It tells you, and any AI agent that writes for you, what the library holds, with the place and with a result that was computed. A programmer who builds on Softanza opens it first.

## Three judges for any coding agent

Now forget Softanza for a moment. You build in another language, with the coding agent that you like. Aicha still gives that agent something it lacks: a judge.

An AI agent that writes files can write an Aicha folder: the agent's file, the knowledge, the golden questions. How does it know that the folder is sound? It runs a command, and the command ends with a number that any program can read. Programmers call that number an exit code. There are three.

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

Two means refused: stop. Each refusal stands on one line, in a shape that a program can take apart. The rule is between brackets. The place comes after the `@`. And the sentence says what to do: "Rename this file, or move it out" is an instruction, and a coding agent can carry it out.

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

One means a finding. Every file is well formed, and two of them say different things. A golden question is a promise of the owner: this question always gets this answer. Someone changed the price of tea, and the command shows what the change causes: one promise breaks, at this line, with both sentences side by side.

Look at that plate once more. It is the fifth move of this chapter, on a small scale: a change seen through what it causes.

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

Zero is the only "done" there is. A coding agent that reports its work as finished on any other number is reporting its own opinion.

## Alone, or in a harness

You can do all of this with a text editor and a terminal. One person, one folder, three commands. Chapter 23 built an agent that way in a day.

A team is another matter. Put five programmers and a dozen AI coding agents on one product, and new questions appear. Who does which part? How does work pass from one to the next? Where is a decision written, so that the next agent does not decide it again?

What answers those questions is called a harness: the rules and the files that hold a team of coding agents together. Softanza has one, and its name is Takamba.

Takamba is a music and a dance of the Songhai and Tuareg peoples of Niger and Mali, and its name is traditionally explained as "take the hand". The harness carries the name for what it does: it hands a task on, from each working session to the next. Each working session has its own part. Each handover is written down. A decision is quoted with its date. And all of it is done with a directory and a version control system, with no framework to learn.

| | With a text editor | Inside Takamba |
|---|---|---|
| Who works | One person, or a few | Several people and several AI agents |
| Where a decision lives | In the folder: the agent's file and the golden questions | In the folder, and in a written record of every handover |
| What judges the work | The three commands | The three commands, and the rules of the harness |

Softanza itself is built inside Takamba, and so was the program of this book.

## What I refused

**I refused the program that no one read.** What an organisation knows is written as sentences that its own people can read, and a change names what it causes.

**I refused the name from memory.** A name in an answer on the library comes from the library's index, or the agent has none to give.

**I refused the result that was not computed.** "Gives" is followed by what the machine gave. An example that failed is left out, and the answer says so.

**I refused "done" without a verdict.** Zero, or it is not done.

**I refused to run a stranger's code.** The agent runs the library's own examples. A line that a person types into a conversation stays a line of text.

## How this chapter is checked

The three plates of the judges are their own proof: the build of this book ran them, and each ended with the number you read. The two answers on the library were given with the library on the build's machine.

The benchmark's figures are the library's own record of {{n:bench.day}}, at their size: one large model, {{n:bench.sample}} tasks, and ten programs of spread between three runs of one condition. On {{n:door.questions}} questions written as a beginner asks them, Aicha answered {{n:door.example}} with an example that it ran and {{n:door.definition}} with a definition and its place, and it refused {{n:door.none}}.

The plates of this page were run on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in writing. A large model writes a whole program in a minute, in any language. Aicha writes none.

The AI industry is ahead in tools. Its coding agents live inside every editor, with years of integrations. Aicha is a command in a terminal.

Aicha is ahead in names that exist, on results that were computed, and on a verdict that a machine can read. And it is ahead in what the work becomes: knowledge and rules that the organisation itself can read, in place of a program that its own organisation could not read.

## What is built, what is designed

The three judges are built, and so is the agent that knows the Softanza library. Takamba is in daily use. Aicha answers and judges, and the writing of a program stays with you, or with a large model that you give the door. A change proposed as a typed step, shown with what it causes, is designed.

## Try it yourself

You are the script that drives a coding agent. The agent was asked to raise the price of tea. It edited one line of the knowledge, and it says "done". You run the compilation and get exit code 1, with the second plate of the judges.

What do you do? Before you read on, choose between three moves. Accept the agent's word. Tell the agent to edit the golden question, so that the two files agree. Or stop, and show the disagreement to a person.

The third. The first ignores the judge. The second is the tempting one, and it is the one this book was written against: the golden question is the owner's promise, and an agent that rewrites the promise to match its change has judged itself.

Now the part that I leave to you. The command cannot know which of the two sentences is right, 450 or 500: the true price of tea is outside the folder. A person of the organisation rules, the folder is corrected on one side, and the next compilation ends with 0. Write the three lines of that script in the language you use. What does it print for the person? And in your organisation, who is that person?

The next chapter takes the second moment: the day it runs, with Aicha inside your product.
