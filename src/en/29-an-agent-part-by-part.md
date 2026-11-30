---
id: an-agent-part-by-part
part: 8
number: 29
title: "An agent, part by part"
subject: part
stage:
  built: "the program's own answer to each of thirteen parts of an agent built around a large AI model: declared skills, the folder as context, a memory of facts written on a yes, texts quoted whole, a graph with an index, answers computed on the organisation's processor, a declared language, a fixed order of steps, the owner's list, one machine, golden questions and a court, a head with no model, a transcript; three ways to work beside a model stack"
  designed: "a large remote model admitted as one more reader of free lines, under the same court as a small one; the agent's questions offered to other agents as typed tools"
  next: "the seconds and the model's name printed under an answer that a model helped to read; a second agent declared to give the yes"
status: draft
research: research/ch29.md
---

Part by part, an agent built around a large AI model can be set beside the agent of this book. The AI industry's agent is made of a dozen parts that every builder now names: skills, a context, a memory, retrieved files, vectors, tokens, prompts, a loop, guardrails. This book answered each of them along the way, in the chapter where the need arose. Here I put the two columns side by side. I say what an answer costs in each, and I show the three places where the two kinds of agent work together.

## What is usually done

The AI industry builds an AI agent around a large AI model. The model reads a prompt, and everything else exists to fill that prompt or to act on what comes back. Tools are functions described in prose. The context is a window of tokens, sent again at every turn. Memory is what the model summarised for itself, and retrieval pastes the nearest pieces of documents into the window. A loop asks the model to plan, act and observe until it judges the task done, and guardrails filter what goes in and what comes out.

This is solid engineering. It gave one model a thousand uses, and its vocabulary is now the vocabulary of the trade.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**Every part of an AI agent as it is usually built, its tools, its memory, its prompts, its loop, has an answer written in the organisation's files, and the model is one part among the others.**

Another AYOUNI book states the same law in one sentence, and I quote it from its ninth chapter, as I read it on 29 November 2026.

> The mind is programmatic by default; an AI model is one faculty among others, the last one called, and what it says is a proposal that the gate admits or refuses.
> *Refinement-oriented Programming*, chapter 9

## Thirteen parts, side by side

The middle column is the AI industry's agent, as the section above described it. The right column is this book, with the chapter that built each answer.

| The part | In a model-centred agent | In this book |
|---|---|---|
| Skills and tools | A function described in prose. The model decides when to call it, and with what. | A skill is a file that the folder declares: what it covers, and whether it can be undone. An act that no file declares is refused at the check. Chapter 19. |
| Context | A window of tokens, sent again at every turn and cut when it is full. | The folder is the context. Every fact is found by its name, whatever the size of the knowledge. Chapter 8. |
| Memory | Summaries or vectors that the model writes for itself. | A file of facts in three parts, written on a person's yes, each with who said it and when, and taken back on a second yes. Chapter 18. |
| Retrieved files | Documents cut into pieces by length. The nearest pieces are pasted into the prompt. | The facts are tried first. A text is quoted whole, as written, with its title and its line. Chapter 10. |
| Vectors | A matrix of embeddings, kept in a database of its own. | A graph with an index: a name or a relation is found by its hash, {{n:index.insertions}} insertions in {{n:index.milliseconds}} milliseconds. Chapter 14. |
| Tokens and their cost | Every question is priced by the tokens that go in and come out. | An answer is computed on the organisation's own processor. A small model, where a folder admits one, costs seconds of that processor. Chapter 33. |
| Prompts | Instructions in prose, tuned by trial, and tuned again for each model. | A declared language: the words people use, the sentences the agent says and the dialogue of each act, each in a file that the compilation tests. Chapters 11 to 13. |
| The loop | Plan, act, observe, and again, until the model judges the task done. | A fixed order of steps for an answer, each one printed. An act is a dialogue with a known end: yes, no, or a change. Chapters 15 and 18. |
| Guardrails | Filters before and after the model, and instructions that it is trusted to follow. | The owner's list of what the agent leaves to others, the yes before any act, and a model that only names. Chapters 15, 18 and 19. |
| Security | Keys, a network, and the organisation's data sent to a service. | One program and one folder on the organisation's machine. A model is a file whose digest is checked before it loads, and a product needs the organisation's key. Chapter 21. |
| Evaluation | Sets of prompts, often judged by another model. | Golden questions held letter by letter at every compilation, a court for the model on the organisation's own lines, and deliberate faults for the program. Chapters 7, 16 and 31. |
| Many agents | An orchestrating model decides who speaks next. | A head with no model: each folder reads the line with its own language, and the line goes to the folder that reads the most of it. Chapter 17. |
| The trace | Logs of prompts and completions. | A transcript of every exchange with its step, and under every answer the fact, its file and its line. Chapter 21. |

## The folder is the context

Take the second row, where the two kinds of agent differ most. A window of tokens has a size, and what does not fit is cut. A folder is compiled once, and then it is whole.

::: plate A whole context, counted
```aicha
> aicha graph site/hero
The knowledge compiles into a graph: 10 nodes, 9 edges, 8 relations, 2 laws.
…
  costs                   1 edge   unique
…
  is-part-of              2 edges   transitive
exit: 0
```
In words: The program compiles the store's knowledge and prints its graph: ten nodes, nine edges, eight relations and two laws, with each relation, its edges and its law.
:::

Everything this agent can say about the store is in that count. There is no window to fill, and nothing to cut when a conversation grows long. A question finds its facts by their names, in a graph of ten nodes as in one of {{n:graph.large.facts}} facts.

## What an answer costs

In a model-centred agent, every question is priced by the tokens that go in and the tokens that come out, and the window is paid again at each turn. Here, no token is bought to answer a question from the facts.

An answer on {{n:graph.large.facts}} facts takes {{n:graph.large.question.seconds}} seconds on a laptop. A head routes {{n:head.questions}} questions among {{n:head.folders}} folders in {{n:head.milliseconds}} milliseconds. The runtime is {{n:runtime.megabytes}} megabytes. Where a folder admits a small model for free words, a line costs {{n:court.seconds.a.line}} seconds of the organisation's own processor.

These figures were taken on {{n:measures.day}}, on {{n:measures.machine}}, and chapter 33 gives each with its bound.

## Beside any model stack

None of this takes anything away from a stack built on a large model. It gives that stack the part a model cannot give itself: an answer that is computed, with its fact and its line. There are three joins.

**As the grounded tool of another agent.** An agent built on any model asks one question and receives one line of data.

::: plate One line for another agent
```aicha
> aicha data site/hero "What does a refund need?"
{"who":"Aicha","step":"knowledge","words":"A refund needs a receipt.",…"why":[{"fact":"a refund | needs | a receipt","where":"knowledge/store.zknw, line 10","source":""}],…"notRead":[]}
exit: 0
```
In words: The store's agent is asked, as data, what a refund needs. It prints one line that holds the step, the sentence, and the fact the sentence rests on with its file and its line.
:::

A refusal comes back the same way, with a word that says why. Chapter 26 read both lines item by item.

**As the judge of what a model writes.** A coding agent can write a whole folder of knowledge. Three commands judge it, and an exit code says whether it may go on: accepted, a promise broken, or refused. That was chapter 25.

**With a small model inside, last.** Where people ask in free words, a folder may admit a small model on its own machine. It names which question a line means, and a court of the folder's own lines decides whether it stays. That was chapters 15 and 16.

A fourth join is designed: a large remote model admitted as one more reader of free lines, under the same court as a small one.

## What the AI industry does well

The AI industry's best habits are in this agent, each with one thing added.

Typed tools gave a call a name and a form. The agent keeps the form and adds the declaration: what the skill covers, and whether its act can be undone.

A person in the loop approves a risky step. Here the yes is the rule for every act, and it has a way back.

Grounding taught models to cite the passage they read. Here the answer is computed from the fact, so the citation is the answer's own line.

Evaluation sets measure a system on questions it must get right. Here they are held at every compilation, letter by letter.

## What I refused

**I refused the model at the centre.** A model at the centre reads everything and decides everything. Here it comes last, names one thing, and stays only while a court upholds it.

**I refused a context cut by length.** What the agent may say is a folder, whole, and a fact is found by its name.

**I refused a memory that the model writes for itself.** A memory is a fact in three parts, written on a person's yes, with who said it and when.

**I refused a price by the token.** An answer from the facts is computed on the organisation's own processor, and costs what that processor costs.

**I refused to set the two against each other.** An organisation that needs both gives the words to the model, and gives this agent what must be true and what may be done.

## How this chapter is checked

Each row of the table has its check in the chapter that built it, and Part IX gives them together: the guards, the deliberate faults, the golden questions, the court of a folder's model, and the measures with their day.

The comparison has a court of its own size. Its middle column is common knowledge about how AI agents are built today. Its right column is what the program does today. The table sets a family of agents beside one agent, row by row. The one measure of this book on a common task is in chapter 25: a coding task answered with the library's door, and without it.

The plates of this page were run on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in words. A large model writes, summarises, translates and holds an open conversation on any subject. This agent answers on what one organisation wrote down.

The AI industry is ahead in the open task. Its loop plans over many steps and many tools. The agent of this book answers one question at a time, and an act is a dialogue with a known end.

The AI industry is ahead in the first hour. A model answers on a pile of documents the day they are given to it. A folder is written, sentence by sentence.

Aicha is ahead in the answer an organisation can sign: computed, with its fact and its line, the same on every run. It is ahead in cost, since no token is bought for it. And it is ahead in what stays: the folder is the organisation's, whatever model stands beside it.

## What is built, what is designed

Thirteen parts have an answer in the program, each built in the chapter that needed it. Three joins with a model stack are built: the line of data, the judges of a folder, the small model under a court. A large remote model as one more reader, under the same court, is designed.

## Try it yourself

Take an AI agent you know, or one your organisation is building, and write its parts in a column: its tools, its context, its memory, its retrieved files, its prompts, its loop, its guardrails.

Beside each part, write the file of your organisation that would answer it. Who would write that file? And for which part does your organisation still hold the knowledge only in its people's heads?

Then try the smallest join. You are an agent built on a large model, and a customer asks you about the weather at the store. You pass the question on.

::: plate For you: a refusal to act on
```aicha
> aicha data site/hero "What is the weather today?"
{"who":"Aicha","step":"outside","words":"That is outside the 'store' domain (I know 10 names and 8 relations).",…"why":[],…"notRead":[]}
exit: 1
```
In words: The store's agent is asked, as data, what the weather is today. Its line has the step "outside", says that the question is outside its domain, holds no reason, and the run ends with exit code 1.
:::

What do you tell the customer? The step is `outside`: the store's agent holds nothing on the weather, and says so in one word that you read without parsing its sentence. A model would have written a likely answer. This line lets you say where the store's knowledge ends, or ask another agent.

The unfinished part is the fourth join. A large remote model that reads free lines for a folder, held by that folder's court like a small one, is drawn in the design and waits for an organisation that needs it. Which of your lines would you give it, and which would you keep for the rules?

The next chapter gives these ideas their dates: when each one first stood as code, beside the AI industry's own milestones.
