---
id: introduction
part: 0
number: 0
title: An AI agent you can check
subject: AI
says: "This book shows how an organisation builds an AI agent that it can check and be responsible for, because every answer shows where it comes from; its introduction explains the words, shows one example, says whom the book is for and gives the map of the nine parts."
status: draft
---

An AI agent that your organisation can check, and be responsible for: that is what this book teaches you to build. Three expressions of that sentence need explaining, and I begin with them.

**AI** is short for artificial intelligence. It is a program that does something we would call intelligent in a person, such as answering a question asked in everyday words.

**An AI agent** is such a program put to work for someone. It answers the customers of a shop, or it helps the employees of a ministry to find a rule. It may also do things: note an order, record a visit.

**To check it, and to be responsible for it,** means this: when the agent gives an answer, someone in the organisation can see where that answer comes from, and can stand behind it. Most AI agents today do not offer that. They write the answer that seems most likely, and nobody can point to its source. This book shows another way. Before the agent says a word, someone in your organisation wrote down what is true, and the agent answers from that.

In this introduction I show the whole method on one small example. I read the three rules printed on the cover. I say what Aicha is, and what Softanza is. I say whom the book is for. And I give the map of its nine parts, so that you know where you are at every page.

## One example, to begin

Here is a store. Its owner wrote the store's rules in a text file, one sentence on each line: who runs the store, who approves a refund, what a refund needs. A customer asks a question.

To put the question to the agent, I type one line at the keyboard. Such a line is called a command. In this book a command is printed after the sign `>`, and what the program answers is printed under it.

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

Read it line by line.

The first line is the command. `aicha` is the name of the program. `ask` says what I want from it. `site/hero` is the folder that holds the store's files. Then comes the question, between quotation marks.

The line that begins with `A:` is the answer. The manager approves a refund.

Under `why:` stands where the answer comes from: one sentence of the owner's file, with the name of the file and the number of the line, which is 9.

The last two lines are written for programs more than for people. `step: knowledge` says that the answer was found in the knowledge that the owner wrote. `exit: 0` is a number, and 0 means that the command ended well.

Most AI today is made by showing a program a very large number of examples, until it imitates them. Nothing of the kind happened here. The owner wrote a sentence, and the program computed the answer from it. If the rule changes tomorrow, the owner changes the sentence, and the next answer follows.

This small example holds the whole method of the book. The rest shows how to do it well, at the size of a real organisation.

## The three rules on the cover

The cover of this book carries three short sentences. They are its three rules, and each one has its parts of the book.

**Write the knowledge.** What an organisation knows is written down by its own people, as plain sentences. The organisation can be a shop, a school, a ministry or a bank: whoever owns the knowledge. Parts II and III show how to write it, with the words that the organisation's people use.

**The model proposes.** An AI model is a program that nobody wrote rule by rule: it learned its behaviour from a very large amount of text. It is good at understanding a question that a person asks in free words. In this book a model may help to understand the question. It never writes the answer, which is computed from the knowledge. Part IV shows where a model is used. It is used last, when every other means was tried.

**A governed actor commits.** To commit is to make a change that stays: a price noted, an order recorded. A governed actor is someone who works under rules and has the right to make that change: a person, or someone to whom a person gave that right. The agent itself only proposes. It says what it is about to do, and it waits for a yes. Part V is about that yes.

## What Aicha is

Aicha is an AI agent made of two things: one small program, and one folder of text files. The folder holds what your organisation knows, and what the agent may do. The program reads the folder and answers from it.

This way of answering has a name: Programmatic Intelligence. It means that an answer is computed by a program, following rules, from knowledge that a person wrote down. Part I explains the idea in full.

## Aicha and Softanza

Softanza is a set of tools for building software, made by the author of this book. Aicha was first built with it, and the two are different things.

You can use Aicha alone. You download it once, and you need no other part of Softanza on your computer. If you do build your software with Softanza, Aicha gains two things. It gains foundations to rest on: the programming language it is written in, and the system that runs it. And it gains wings to go further: a large library of ready-made methods, a workshop for programmers, and a place to run many agents together. Chapter 4 shows the two in one picture. From there on, each time this book names a part of Softanza, it says what Aicha does without it.

## Who this book is for

The book has three kinds of readers, and each has a way through it.

| If you are | You want to know | Start with |
|---|---|---|
| The person who decides | Whether your organisation can be responsible for an AI agent, and what adopting one asks of it | This introduction, Part I, then Part VIII |
| The person who designs a product | Where the agent sits in your product, and what it may do there | Part I, Part V, then chapters 31 and 32 |
| The person who writes the software | How an agent is built, and how it changes your working day | Every part, in order, with the program running beside the book |

There is a fourth reader: an AI agent. More and more, programs read books to learn from them. This book is written so that an agent reads it as easily as a person does. Every claim is a full sentence, and every example was run.

## The map

The book has ten parts. Read their ten lines one after the other, and you have read the book once.

| Part | What it gives you |
|---|---|
| I · The Idea | An answer computed from what your own people wrote down, and the agent that works this way. |
| II · The Knowledge | How an organisation writes what it knows, as plain sentences, and how its texts are quoted whole. |
| III · The Language | How the agent learns the words that your people use. |
| IV · The Engines | What computes an answer: exact methods first, a small AI model last. |
| V · The Governance | Why the agent does nothing before a person says yes. |
| VI · The Craft | How an agent is built in a day, and how people speak to it. |
| VII · Programming with Aicha | How a programmer works with a coding model and with Aicha, which keeps the project and checks the work. |
| VIII · The Adoption | How to put the agent inside your product, with one agent or with several. |
| IX · The Comparison | Where Aicha stands beside the AI agents that most companies build today. |
| X · The Evidence | What was run and measured, each with its date. |

Parts II to VI build the agent, one piece at a time. Part VII is for the programmer who builds software with a coding model and with Aicha. Parts VIII to X are for the day you decide to adopt it: how to do it, how it compares with other agents, and what evidence there is.

## How to read it

Every command printed in this book was given to the program on the day the book was built, and what you read under it is what the program answered. So read with the program running beside you, and type what you read. The program is one download for a Windows computer, from the Aicha site, at `https://mayouni.github.io/aicha-site/`. Appendix C lists its commands.

Every chapter is built the same way, so that you always know where you are.

| Section | What it holds |
|---|---|
| What is usually done | How the subject is handled today, by programmers in general or by the AI industry: the companies and the laboratories that build AI models and AI agents. I describe it from my own experience, and I cite no book or article for it. |
| The principle of this chapter | The idea of the chapter, in one sentence. The program at work follows it, under titles of their own. |
| What I chose not to do | The choices I did not make when I designed Aicha, and why. |
| The tests behind this chapter | The tests that keep true what the chapter says about the program. |
| Where the usual way is better | What other approaches do better than Aicha, said plainly. |
| What is built, what is designed | What runs today, and what is planned. |
| Try it yourself | An exercise. Do it before you turn the page: that is how the chapter becomes useful to you. |

The first part begins with the idea itself.
