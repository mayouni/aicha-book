---
id: introduction
part: 0
number: 0
title: An AI you can answer for
subject: AI
says: "This book shows how an organisation gives itself an AI agent that it can answer for. It is written for the person who decides, the person who designs a product and the person who writes the software, and the introduction sets the scene: one run, the three sentences on the cover, what Aicha is, where to get the program, and the map of the nine parts."
status: draft
---

An AI that an organisation can answer for is what this book teaches you to build. The idea is simple, and everything else follows from it: before the agent says a word, someone in your organisation wrote down what is true. In this introduction I set the scene. I show the whole thing in one run. I read the three sentences on the cover. I say what Aicha is, and what Softanza is. I say whom the book is for. And I give the map of its nine parts, so that you know where you are at every page.

## One run, to begin

Here is a store. Its owner wrote the store's rules in a text file, one sentence on each line: who runs the store, who approves a refund, what a refund needs. A customer asks a question.

::: plate A store's agent, asked one question
```aicha
> aicha ask site/hero "Who approves a refund?"
Aicha · store
Q: Who approves a refund?
A: The manager approves a refund.
why:
  - the manager | approves | a refund   (knowledge/store.zknw, line 9)
step: knowledge
exit: 0
```
In words: The store's agent is asked who approves a refund. It answers that the manager does, and names the sentence of the owner's file that the answer rests on, with its line.
:::

Read the answer, then the line under it. The manager approves a refund: that is the answer. Under it stands where the answer comes from: one sentence of the owner's file, at line 9.

Nobody trained anything. The owner wrote a sentence, and a program computed the answer from it. If the rule changes tomorrow, the owner changes the sentence, and the next answer follows.

That is the whole book, in small. The rest is how to do it well, at the size of a real organisation.

## Three sentences on the cover

The cover of this book carries three short sentences. Each is a promise, and each has its parts of the book.

**Write the knowledge.** What an organisation knows is written down by its own people, as plain sentences. The organisation can be a shop, a school, a ministry or a bank: whoever owns the knowledge. Parts II and III show how an organisation writes what it knows, and the words its people use.

**The model proposes.** An AI model is a program whose behaviour was learned from a great mass of text. It may help to read what a person meant. What it gives is a proposal, and the program checks that proposal against the knowledge. Part IV gives the model its place, which is the last.

**A governed actor commits.** To commit is to make a change that stays: a price noted, an order recorded. Only an actor under rules may do that: a person, or someone that a person entitled. The agent says what it is about to do, and it waits for a yes. Part V is about that yes.

## What Aicha is

Aicha is an AI agent made of two things: one small program, and one folder of text. The folder holds what your organisation knows, and what the agent may do. The program reads the folder and answers from it.

This way of answering has a name: Programmatic Intelligence. An answer is computed, by rules, from knowledge that a person wrote down. An AI model may help to read a question, where an organisation admits one, and it never writes the answer. Part I gives the idea its full size.

## Aicha and Softanza

Aicha was first built inside Softanza, a platform for building software, and the two are different things.

You can use Aicha alone: one download, and no other piece of Softanza on your machine. And when you do build on Softanza, it gives Aicha foundations to stand on and wings to go further. Chapter 4 draws the two in one picture. From there on, each time this book names a part of Softanza, it says what Aicha does without it.

## Who this book is for

Three readers, and each has a way through the book.

| If you are | You want to know | Start with |
|---|---|---|
| The person who decides | Whether an AI can be answered for, and what taking it asks of your organisation | This introduction, Part I, then Part VII |
| The person who designs a product | Where the agent sits in your product, and what it may do there | Part I, Part V, then chapters 26 and 27 |
| The person who writes the software | How an agent is built, and how it changes your working day | Every part, in order, with the program open |

There is a fourth reader: an AI agent. The book is written so that an agent reads it as plainly as a person does. Every claim is a sentence, and every run is the program's own answer.

## The map

Nine parts. Read their nine lines in a row, and you have read the book once.

| Part | What it gives you |
|---|---|
| I · The Idea | An answer computed from what your own people wrote down, and the agent that carries it. |
| II · The Knowledge | How an organisation writes what it knows, as plain sentences, and how its texts are quoted whole. |
| III · The Language | How the agent learns the words of your organisation. |
| IV · The Engines | What computes an answer: rules first, a small AI model last. |
| V · The Governance | Why the agent does nothing before a person says yes. |
| VI · The Craft | How an agent is built in a day, and how people speak to it. |
| VII · The Adoption | How to take it: on the day you build, and on the day your product runs. |
| VIII · The Field | Where Aicha stands beside the agents that the field builds. |
| IX · The Evidence | What was run and measured, each with its date. |

Parts II to VI build the agent, one piece at a time. Parts VII to IX are for the day you decide to take it: how, beside what, and on what proof.

## How to read it

Every command printed in this book was given to the program on the day the book was built, and what you read under it is what the program answered. So read with the program open, and run what you read. The program is one download for a Windows machine, from the Aicha site, at `https://mayouni.github.io/aicha-site/`. Appendix C lists its commands.

Each chapter ends on something left in your hands. Do it before you turn the page: it is where the chapter becomes yours.

The first part begins with the idea itself.
