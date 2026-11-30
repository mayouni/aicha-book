---
id: the-research-dated
part: 8
number: 30
title: "The research, dated"
subject: research
stage:
  built: "the ideas of this book as code in a public repository, each dated by its first commit: natural code, chains of truth and of value, entities, constraints and rules on 12 March 2022; a narration on conditional code and a class for programs written as sentences in 2024; a machine that computes over text and the knowledge graph in 2025; a call to a model as a typed function, governed agents with a memory and the first domain language model in 2026"
  designed: "a page for each idea that sets its first code beside the AI industry's paper of the same year"
  next: "a public, dated source for the work done by hand before the first commit"
status: draft
research: research/ch30.md
---

The research behind this book is in a public repository, where every idea has the date of its first code. A book about answers that name their line owes the same to its own claims. In this chapter I set the dates of the Softanza library beside the AI industry's milestones: natural-language programming, chains written in code, knowledge and constraints, a model treated as one faculty among others. Each date of mine is a commit that you can open.

## What is usually done

The AI industry's recent history has dates that anyone can check. In January 2022, a paper named chain-of-thought prompting: a model is asked to write its steps in prose before its answer. On 30 November 2022, ChatGPT was announced, and conversation with a large AI model became common. In 2023 and 2024, grammars and structured outputs were added around the models, to give their text a shape. On 15 September 2026, a decision model named Jev was launched: typed questions in, typed answers with probabilities out, as its own company describes it.

These are public milestones of the AI industry, as I know them: this is general knowledge, read at no dated source for this page.

## The principle of this chapter

**The ideas that Aicha gathers are in Softanza's public code from March 2022 on, knowledge and rules on the first day, the knowledge graph in 2025, the first domain language model in 2026; each is dated by its first code, and never by the first use of its present name.**

The name Programmatic Intelligence is of February 2026. The code it names is in the library's first commit.

## The dates, side by side

| Date | In Softanza's repository | In the AI industry |
|---|---|---|
| January 2022 | | A paper names chain-of-thought prompting. |
| {{n:history.first.day}} | The library's first public commit, [bd470d7](https://github.com/mayouni/stzlib/commit/bd470d74c), an import of {{n:history.first.files}} files. It holds natural code, chains of truth and of value, entities, constraints and rules. | |
| 30 November 2022 | | ChatGPT is announced. |
| 2023 and 2024 | | Grammars and structured outputs give a model's text a shape. |
| 26 June 2024 | A narration on conditional code, [cfc631a](https://github.com/mayouni/stzlib/commit/cfc631af9). | |
| 11 November 2024 | A class for programs written as sentences, [6c75ce9](https://github.com/mayouni/stzlib/commit/6c75ce9e7). | |
| 17 December 2024 | A narration on knowledge programming, [c54c077](https://github.com/mayouni/stzlib/commit/c54c07728). | |
| 5 February 2025 | A small machine that computes over text, the first of a family, [94211d6](https://github.com/mayouni/stzlib/commit/94211d66e). | |
| 23 November 2025 | The knowledge graph, [4980365](https://github.com/mayouni/stzlib/commit/4980365ed). | |
| 14 July 2026 | A call to a model written as a pure typed function, [71218cb](https://github.com/mayouni/stzlib/commit/71218cb34); governed agents with a memory, [57b0d50](https://github.com/mayouni/stzlib/commit/57b0d50e3); the first domain language model, [97f4f1b](https://github.com/mayouni/stzlib/commit/97f4f1b2d). | |
| 15 September 2026 | | Jev, a decision model, is launched. |
| 28 November 2026 | Aicha: one program and one folder, on the organisation's own machine. | |

The dates of the middle column are those of the commits, read on {{n:history.read.day}} in a history of {{n:history.commits}} commits. The first commit is an import. The work before it was done by hand, and its date here is the day that work became public.

## A sentence the machine executes

In the library's first commit, a condition is written as a chain that reads like a sentence: a value is a string, which is lowercase, containing a given letter. The machine evaluates each link. The file calls it a natural-coding framework, in four parts: a chain of truth, a chain of value, a chain of code, and natural code. It was public eight months before conversation with a large model became common.

The AI industry's chain of thought and these chains are contemporaries, a few weeks apart, and they are different in kind. One is a way to prompt a model, whose steps are prose. The other is code, whose links are evaluated one by one. A large model writes the likeliest text for a sentence. Natural code is executed: the same sentence gives the same result on every run, and a sentence that the language does not hold is refused.

The agent of this book is that idea, four years on. Ask the store a question that no single line of its file answers.

::: plate A chain, evaluated link by link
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

No line of the file says that paint is part of the store. A law of chapter 6 walked two facts to reach it, and both are printed. Each link of that answer was evaluated, and none of it was generated.

## Knowledge and constraints, first day

The same first commit holds entities, constraints and rules: what a thing is, what must stay true of it, and what follows. The line runs through a narration on knowledge programming in 2024 and the knowledge graph of 2025, to the domain language model of 2026: the language of one organisation, made from its knowledge, with no neural network in its first level.

The AI industry, in those years, retrieved pieces of documents and let a model write from them. Part II of this book is the other road: derive from facts first, and quote a text whole when a text is the answer.

## A model as one faculty

In July 2026 the library's doctrine wrote that an AI model is a pluggable faculty, and gave a call to a model the form of a pure typed function: typed questions in, typed answers out. Two months later, the decision model Jev was launched on the same diagnosis: software needs typed answers from a model, in a declared set, and prose is the wrong output for a program. The two works were done independently, and they agree.

| | A decision model | Softanza and Aicha |
|---|---|---|
| What answers | A trained model, in one fast pass | The facts and their laws first; a small model last, where a folder admits one |
| What comes back | A typed answer with a probability | A typed answer with its fact, its file and its line |
| What holds it | Probabilities measured against outcomes | Golden questions, a court on the organisation's own lines, and a yes before any act |
| Where it runs | A service | The organisation's own machine |

The two compose. A decision model is one more faculty that a folder may admit under its court, as the last chapter's fourth join would admit any other.

## What I chose not to do

**I refused a date older than the history shows.** The repository begins on {{n:history.first.day}}. The years of work before it are real, and this page states them at the size a reader can check: an import of {{n:history.first.files}} files on one day.

**I refused to date an idea by its name.** A name can be given years after the code, and a present name read into an old file would claim more than the file holds.

**I refused the word "first".** Eight months before one milestone, and a few weeks beside another, are what the commits show. Who thought of what first is a question for a historian with every laboratory's notebooks.

**I refused to set a product below its own description.** The comparison with Jev uses what its own company published, and gives it its lead.

## The tests behind this chapter

Each date of the middle column is the date of a commit in a public repository, and each short name in the table opens that commit. They were read on {{n:history.read.day}}, in a history of {{n:history.commits}} commits. The right column holds public milestones of the AI industry, each with its day or its month.

A reader can take this court again in a minute: open a commit, read its date, and read the files it adds.

The plate of this page was run on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in the written record. Its ideas are in papers, reviewed, cited and built upon by many hands. Softanza's record is code and narrations in one repository.

The AI industry is ahead in scale. Its models were trained on a large part of what people have written, and they are used across every trade.

The AI industry is ahead in measured outcomes. A decision model's probabilities are checked against what happened next, at a scale that no single organisation reaches.

Aicha is ahead in the reason. An answer that is computed keeps its steps, and a date that is a commit can be opened by anyone.

## What is built, what is designed

The ideas of this book stand as code in a public repository since {{n:history.first.day}}, each with its first commit. The chapter claims what those commits show: eight months before conversation with a large model became common, and a few weeks beside the paper that named chain-of-thought prompting.

## Try it yourself

Open the first commit from the table, and read one file of it. Which sentence of that file do you recognise in this book?

Then date an idea of your own organisation. Take a rule that your people apply every day, and find the oldest dated thing that holds it: a form, a memo, a line of a program. That date is the rule's, whatever name the rule bears today.

The unfinished part is the years before the first commit. That work was done by hand, and a public, dated trace of it is mine to bring to this page.

The next part lays out the evidence for everything before it: the guards, the faults, the campaign and the measures.
