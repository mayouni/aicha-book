---
id: the-research-dated
part: 9
number: 35
title: "The research, dated"
subject: research
stage:
  built: "the ideas of this book as code in a public repository, each dated by its first commit: natural code, chains of truth and of value, entities, constraints and rules on 12 March 2022; a narration on conditions and a part for programs written as sentences in 2024; a machine that computes over text and the knowledge graph in 2025; a call to a model as a function with a declared form, governed agents with a memory and the library's first domain language model in 2026"
  designed: "a page for each idea that puts its first code beside the AI industry's paper of the same year"
  next: "a public source, with its date, for the work that was done before the first commit"
status: draft
research: research/ch35.md
---

The ideas of this book have dates, and a reader can verify each one. Aicha, the AI agent of this book, gives the line of every answer, and a book about such an agent must do the same for its own claims. The ideas come from the Softanza library, which is kept in a public repository. A repository is a place where the files of a program are kept with their whole history. Each change in it is called a commit, and each commit has a date. This is a second use of the word: in chapter 32, to commit was to make a change that stays. In this chapter I put the dates of that library beside the dates of the AI industry. Each date of the library is a commit that you can open.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. In this chapter, the usual way is the way of the AI industry: its ideas are published in research papers and in announcements, each with its date. Here are four of these dates.

| When | What happened in the AI industry |
|---|---|
| January 2022 | A research paper, "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models", gave a name to a way of asking: a model is asked to write its steps in sentences before its answer. |
| 30 November 2022 | ChatGPT was announced, and a conversation with a large AI model became a common thing. |
| 2023 and 2024 | Grammars and structured outputs were added around the models. Both give a form to the text that a model writes, so that a program can read it. |
| 15 September 2026 | A decision model named Jev was launched. A program asks it a question whose possible answers are written in advance. The model chooses one of them, and it adds a probability, as its own announcement describes it. |

Here is an example of the last row. A program asks whether a request must be accepted, refused, or given to a person. The model answers "accept", with the probability 0.9. A probability is a number between 0 and 1 that says how sure the model is.

## The principle of this chapter

**The ideas that Aicha gathers are in Softanza's public code from March 2022 on, knowledge and rules on the first day, the knowledge graph in 2025, its first domain language model in 2026; each is dated by its first code, and never by the first use of its present name.**

One name of that sentence can mislead. A domain language model is not an AI model. A domain is the subject that an organisation works on, and a domain language model is the written language of one organisation: its names, its relations and its words. Part III presented the one of this book.

Here is an example of the rule of dating. Programmatic Intelligence is the name that chapter 1 explained: a program computes an answer from knowledge that a person wrote down. This name dates from February 2026. The code that it names is in the first commit of the library, four years earlier. So I give the date of the code.

## How a date is read

Each date of this chapter comes with a link, and the link opens a commit on the web. The page of a commit shows three things: its date, the name of its author, and the files that it adds or changes. The short name of a commit is a group of seven letters and figures, such as bd470d7.

Take the first one, [bd470d7](https://github.com/mayouni/stzlib/commit/bd470d74c). Its page gives the date {{n:history.first.day}}, and it lists {{n:history.first.files}} files. This commit brought all these files at one time. The work that they contain was done before that day, and {{n:history.first.day}} is the day when it became public.

## The dates, side by side

| Date | In the public repository of Softanza | In the AI industry |
|---|---|---|
| January 2022 | | A paper names chain-of-thought prompting. |
| {{n:history.first.day}} | The first public commit of the library, [bd470d7](https://github.com/mayouni/stzlib/commit/bd470d74c), with {{n:history.first.files}} files. It contains natural code, chains of truth and of value, entities, constraints and rules. | |
| 30 November 2022 | | ChatGPT is announced. |
| 2023 and 2024 | | Grammars and structured outputs give a form to the text of a model. |
| 26 June 2024 | A narration about conditions written in code, [cfc631a](https://github.com/mayouni/stzlib/commit/cfc631af9). | |
| 11 November 2024 | A part of the library for programs written as sentences, [6c75ce9](https://github.com/mayouni/stzlib/commit/6c75ce9e7). | |
| 17 December 2024 | A narration about knowledge programming, [c54c077](https://github.com/mayouni/stzlib/commit/c54c07728). | |
| 5 February 2025 | A small machine that computes over text, the first of several, [94211d6](https://github.com/mayouni/stzlib/commit/94211d66e). | |
| 23 November 2025 | The knowledge graph, [4980365](https://github.com/mayouni/stzlib/commit/4980365ed). | |
| 14 July 2026 | A call to a model written as a function with a declared form, [71218cb](https://github.com/mayouni/stzlib/commit/71218cb34). Governed agents with a memory, [57b0d50](https://github.com/mayouni/stzlib/commit/57b0d50e3). The library's first domain language model, [97f4f1b](https://github.com/mayouni/stzlib/commit/97f4f1b2d). | |
| 15 September 2026 | | Jev, a decision model, is launched. |
| 28 November 2026 | Aicha begins: one program and one folder, on the organisation's own computer. | |

The dates of the middle column are the dates of the commits. On {{n:history.read.day}}, the history had {{n:history.commits}} commits. The last row of the table has no link, because the repository of Aicha is not public.

The words of the middle column need an explanation.

| The word | What it means |
|---|---|
| Natural code, and programs written as sentences | A program whose lines read like sentences of English, and which the machine executes. |
| A chain of truth | One line of such a program: it asks several questions about a value, and it answers true or false. The next section shows one. |
| A chain of value, a chain of code | Two other parts that the same file names. This chapter does not show them. |
| Entities, constraints and rules | An entity is a thing that a program knows. A constraint is what must stay true of it. A rule says what follows from it. |
| A narration | A text that explains one idea of the library, written beside its code. |
| Knowledge programming | Writing what is known as facts and rules, from which a program derives its answers. |
| A machine that computes over text | A small program that finds every piece of a text that has a given form, such as every number, and that computes with what it finds. |
| A knowledge graph | The knowledge seen as points and lines: each name is a point, and each fact joins two names, as chapter 8 showed. |
| A function with a declared form | A function is a named piece of program. Its form is declared when what goes in and what comes out are written in advance. |
| A governed agent with a memory | An agent that proposes an act, while a person, or a program that a person chose, performs it, as chapter 32 showed. Its memory is what it keeps from one exchange to the next. |
| A domain language model | The written language of one organisation, made from its knowledge. It is not an AI model. |

## A sentence that the machine executes

A condition is a question that a program asks before it acts, and whose answer is yes or no. In the first commit of the library, a condition is written as a chain of truth, which reads like a sentence. Here is the line, as one file of that commit writes it.

```
if _("…").IsA(:String).Which(:IsLowercase).Containing(TheLetter("g")).Having('FirstChar() = "r"')._
```

Read it from left to right. The word `if` begins a condition. The sign `_(` begins the chain with a value. Here the value is a word of four letters, and the sign `…` stands in its place. Then each dot adds one question about that value. Is it a text? Is it in small letters? Does it contain the letter g? Is its first letter r? The sign `._` ends the chain. The machine evaluates each question, which means that it computes its answer, one after the other. The chain is true when every answer is yes.

A comment is a text for a person, written inside a file of program. The comment at the top of that file says that such a chain makes a condition simple to write. It names the whole "the Natural-coding framework", and it names its four parts: a chain of truth, which is this one, a chain of value, a chain of code, and natural code. This file was public eight months before a conversation with a large model became a common thing.

The agent of this book keeps one thing of that idea: the program evaluates a sentence step by step, and it guesses nothing. I ask the store of chapter 33 a question that no single line of its file answers.

::: plate A chain, evaluated step by step
```aicha
> aicha ask site/hero "Is paint part of the store?"
Aicha · store
Q: Is paint part of the store?
A: Yes. Paint is part of hardware. Hardware is part of the store.
why:
  - paint | is-part-of | hardware   (knowledge/store.zknw, line 16)
  - hardware | is-part-of | the store   (knowledge/store.zknw, line 15)
step: knowledge
exit: 0
```
In words: The store's agent is asked whether paint is part of the store. It answers yes by two facts, that paint is part of hardware and that hardware is part of the store, and prints each with its line.
:::

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `ask`, the place of the store's folder, and the question. The second line gives the name of the agent and its subject. The line `A:` is the answer: yes, and the two sentences that prove it.

Under `why:` come the two facts, each with its file and its line. No line of the file says that paint is part of the store. Line 16 says that paint is part of hardware, and line 15 says that hardware is part of the store. A law joined them: the relation `is-part-of` is transitive, which means that a part of a part is a part of the whole, as chapter 6 showed.

The line `step: knowledge` says that the answer comes from the facts, and `exit: 0` is a number for programs, where 0 means that an answer was given. Each step of this answer was evaluated by the program. No part of it was written by a model.

The chain of thought of the AI industry and the chains of the library have nearly the same age: the paper is a few weeks older than the first commit. But they are two different things.

| | The chain of thought of the AI industry | The chains of the library |
|---|---|---|
| What it is | A way to ask a model: the model writes its steps in sentences. | Code: each part of the chain is evaluated by the machine. |
| The same sentence, at two runs | The model writes the most likely text, which can change. | The result is the same at every run. |
| A sentence that does not follow the rules | The model still writes an answer. | The sentence is refused. |

## Knowledge and constraints, on the first day

The same first commit contains entities, constraints and rules: what a thing is, what must stay true of it, and what follows from it. This idea continues in the table of the dates. It passes through the narration about knowledge programming, in 2024, and through the knowledge graph, in 2025. It arrives at the library's first domain language model, in 2026. Chapter 11 presented the domain language model of this book, whose first level uses no AI model.

In those years, the AI industry searched pieces of documents and let a model write from them. Part II of this book is the other way: the program derives the answer from the facts first, and it quotes a document whole when a document is the answer.

## A model as one helper

In July 2026, the library wrote its rule about AI models. A model is a helper that can be added and removed. And the program asks a model through a function with a declared form: what goes in and what comes out are written in advance.

Two months later, the decision model Jev was launched, and its announcement starts from the same observation. A program needs an answer that is chosen in a list written in advance, and free sentences are the wrong output for a program. The commit of the library is two months older, and the two works agree.

| | A decision model | Aicha |
|---|---|---|
| What answers | A trained model, in one fast pass | The facts and their laws first; a small model last, when a folder admits one |
| What comes back | An answer chosen in a declared list, with a probability | An answer with its fact, its file and its line |
| What verifies it | The probabilities are compared with what happened afterwards | Golden questions, a test of the model on the organisation's own sentences, and a yes before any act |
| Where it runs | A service, on the computers of its company | The organisation's own computer |

The third row needs an explanation. A decision model said "accept" with the probability 0.9. Later, the organisation learns whether accepting was right, and it compares many such answers with what happened.

The two can work together. A decision model is one more helper that a folder could admit under its test, in the fourth way that chapter 34 presented, which is designed.

## What I chose not to do

**I refused a date that is older than the history shows.** The repository begins on {{n:history.first.day}}. The years of work before that day are real. This page gives them at the size that a reader can verify: {{n:history.first.files}} files brought on one day.

**I refused to date an idea by its name.** A name can be given years after the code. A present name, read into an old file, would claim more than the file contains.

**I refused to say who was first.** The commits show eight months before one event, and a few weeks after another. Who had an idea before the others is a question for a historian, who would need the notebooks of every laboratory.

**I refused to describe a product as less than its own announcement says.** The comparison with Jev uses what was published about it.

## The tests behind this chapter

Each date of the middle column is the date of a commit in a public repository, and each short name in the table opens that commit. You can verify a date in a minute: open the commit, read its date, and read the files that it adds. The right column contains public events of the AI industry, each with its day or its month.

The run of this chapter has its tests in the program. A guard is a small program that tests Aicha, and a deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are three faults, each in its own broken copy.

1. In the first copy, a transitive relation is not followed from one fact to the next.
2. In the second copy, a fact is followed in the wrong direction.
3. In the third copy, a law that the program does not know is accepted.

A guard noticed each one.

## Where the usual way is better

The AI industry does three things better.

| | The AI industry | This book |
|---|---|---|
| The written record | Its ideas are in research papers, which other researchers review, cite and continue. | The record of the Softanza library is code and narrations, in one repository. |
| Scale | Its models learned from a large part of what people have written, and they are used in every trade. | Aicha answers about what one organisation wrote down. |
| Measured results | The probabilities of a decision model are compared with what happened afterwards, on more cases than one organisation has. | The tests of an Aicha folder use the sentences of one organisation. |

And here is where this book does more.

| | What it gives |
|---|---|
| Aicha | An answer that is computed keeps its facts, and they are printed under it. |
| The Softanza library | Each of its dates is a commit that anyone can open. |

## What is built, what is designed

The ideas of this book exist as code in a public repository since {{n:history.first.day}}, each with its first commit. This chapter claims what those commits show, and no more: eight months before a conversation with a large model became a common thing, and a few weeks after the paper that named chain-of-thought prompting.

One thing is designed, which means that its plan is written and that it is not built: a page for each idea, which puts its first code beside the paper of the AI industry of the same year.

## Try it yourself

Open the first commit, with its link in the table. Read its date, and read the count of the files that it changed. Are they the date and the count of this chapter?

Then give a date to an idea of your own organisation. Take a rule that your people apply every day. Find the oldest thing with a date that contains it: a form, a memo, a line of a program. That date is the date of the rule, whatever name the rule has today.

The next part presents the evidence for everything before it: the guards, the deliberate faults, a campaign of trials in four languages, and the measures.
