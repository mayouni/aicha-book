---
id: the-answer-as-data
part: 7
number: 26
title: The answer as data
subject: data
stage:
  built: "a command that answers one question as one line of data: who answers, the step, the words, each fact with its place and its source, and the words that were not read; a refusal given as data, with its exit code; the same fields served to a product that holds the house's key; no act started by a program's line"
  designed: "the agent's questions and its acts offered to other agents as typed tools, under the protocol the field uses for tools; an act asked by an agent that the folder declares and authorises"
  next: "a second program, written by another hand, that asks the agent and acts on its data alone"
status: draft
research: research/ch26.md
---

Data is what a program asks of an agent, where a person asks for a sentence. In a system of several agents, most of the questions an agent receives come from another program: a product, a script, a second agent that needs one fact to finish its own work. I show the command that answers a question as one line of data. I show what that line carries beside the sentence: the fact, its place, its source, and what was not read. And I show the one thing it never carries, which is an act.

[AUTHOR: the fields of the line are a proposal of the desk. A product of yours that asks an agent will say which fields it uses and which it misses.]

## The field

The field's agents call each other through tools. A tool is a function with a name, a description and a form for its arguments, and a protocol for offering tools to agents has spread across the field in a short time. This is solid work, and it gave agents hands that reach far.

What comes back through a tool is, most often, text. A model wrote it, and the model of the calling agent reads it and writes its own text from it. At each such step the sentence is kept and its support is dropped. After two agents, an answer has travelled through two models and has no line to point to. Where documents stand behind the first agent, what travels is a piece of a document, cut by length.

This is general knowledge of the field, set down as I hold it and read at no dated source for this page.

## The principle

**An agent that answers another program gives the facts with their place and their source, never the sentence alone, and starts no act on a program's word.**

The sentence is for the person at the end of the chain. The facts are for every program on the way, so that the last one can still say where the answer is written.

## One line of data

The command is `data`. It takes a folder and a question, as `ask` does, and prints one line.

::: plate A question answered as data
```aicha
> aicha data samples/amina "What does millet cake cost?"
{"who":"Aicha","step":"knowledge","words":"Millet cake costs 250 francs.",…"why":[{"fact":"millet cake | costs | 250 francs","where":"knowledge/bakery.zknw, line 18","source":"Amina's price board"}],…"notRead":[]}
exit: 0
```
In words: The smallest agent is asked the price of millet cake, as data. It prints one line that holds its name, the step that answered, the sentence, and the fact the sentence rests on with its file, its line and the source its owner gave: Amina's price board.
:::

Take the line apart, field by field. `who` is the name the owner gave the agent. `step` is the step of chapter 3, `knowledge` here: a calling program learns from one word how the answer was made. `words` is the sentence a person would have read.

Then `why`, which is the reason this chapter exists. It is a list, one entry for each fact the answer rests on. The entry holds the fact in its three parts, the file and the line where it is written, and its source: who said so. A program that receives this line can show the sentence to a person and keep the rest. It can pass the fact on to a third program, whole. And an auditor can open `knowledge/bakery.zknw` at line 18.

`notRead`, at the end, lists the words of the question that the agent did not read. It is empty here. When it holds a word, the caller knows that its question was understood in part.

Nothing in this line was made for the command. The program has one function that answers, and the sentence, the reasons and the step are the ones `ask` prints. A program and a person are told the same thing.

## A refusal is data too

A question outside the folder's domain is refused, and the refusal is a line of the same form.

::: plate A refusal, given as data
```aicha
> aicha data samples/market "What is the weather tomorrow?"
{"who":"Kadi","step":"outside","words":"That is outside the 'market' domain (I know 16 names and 8 relations).",…"why":[],…"notRead":[]}
exit: 1
```
In words: The market's agent is asked for tomorrow's weather, as data. It prints a line whose step is "outside", whose sentence says that the question is outside its domain, and whose list of reasons is empty. The run ends with exit code 1.
:::

Two signals tell a program that it has no answer, and it needs to parse neither sentence. The exit code is 1. And the step is `outside`, which tells it more than a failure would: this agent is the wrong one to ask. A caller that stands over several agents takes that word and asks the next one, which is what the head of chapter 15 does among folders.

The owner's refusals travel the same way.

::: plate What the owner excluded, as data
```aicha
> aicha data samples/softanza "Can you write a program for me?"
{"who":"Aicha","step":"not-mine","words":"That is something I do not do: writes no program for a person.",…"why":[],…"notRead":[]}
exit: 1
```
In words: The agent that knows Softanza is asked, as data, to write a program. Its line has the step "not-mine" and the sentence of its owner's list, and the run ends with exit code 1.
:::

`not-mine` is a different word from `outside`, and the difference matters to a system. `outside` says: I do not know this. `not-mine` says: my owner decided that I do not do this. The first is routed elsewhere. The second is a limit that the calling program should respect and report, since asking again in other words would be an attempt to get round a person's decision.

## No act on a program's word

In a conversation, the market's agent can note a price. Chapter 17 showed the act: three questions, a sentence that says the whole act back, and a yes. The line that opens it is "note a price". Send that line as data.

::: plate A line that opens an act in a conversation, sent as data
```aicha
> aicha data samples/market "note a price"
{"who":"Kadi","step":"no-fact","words":"I have no fact that answers this.",…"written":[],…"why":[],…"notRead":["note"]}
exit: 1
```
In words: The market's agent is sent, as data, the line that opens the act of noting a price in a conversation. It reads it as a question, finds no fact that answers it, writes nothing, and the run ends with exit code 1.
:::

Nothing started. The command holds no conversation, so there is no place in it for the yes, and an act with no yes does not exist in this program. The field `written` is in the line, and it is empty.

The service of chapter 20 follows the same rule. A product that holds the house's key is answered with these fields, and its line may start no act. What a product asked is kept in the agent's transcript, with the hour, like a person's question.

## What a system gains

Set this beside the library's design for governed agents, which chapter 27 presents. One of its contracts is on grounding: an agent in a governed system is to be grounded on facts that carry their provenance and their authority, and never on pieces of text. The line of this chapter is that contract at the size of one folder. The fact is whole, in three parts. Its provenance is the file, the line and the source. Its authority is the folder's owner, whose file it is.

A system built on such lines keeps a property that systems of models lose. However many programs an answer passes through, the last one can print where it is written. The chain can be audited from its end.

## What I refused

**I refused the sentence alone.** A program that receives a sentence must trust it or parse it. The line gives it the step, the facts and the exit code, and it needs to do neither.

**I refused the act on a program's word.** A person's yes commits an act. A program's line is a question, at the command and at the service.

**I refused a second truth for programs.** One function answers. What a product is told is what a person at the keyboard is told, with the same reasons.

**I refused to hide what was not read.** A caller that sent six words and was understood on four is told which two.

## The court

A guard asks the command four things: a question answered as one line, with the step, the words and the fact with its place; a refusal that is data too, with exit code 1; and the usage, with exit code 2, when no question is given. A second guard holds the fields themselves, 41 assertions on the line a page and a product receive. A third starts the agent as a service for a product and holds its three refusals: no key, a call from a browser, a line that would start an act.

Two deliberate faults were written for the command: a refusal given as data ends with exit code 0, and the command prints the answer as a person reads it. Both were noticed.

The plates of this page were run on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the field leads

The field leads on the protocol. Its way of offering tools to agents is spoken by many programs, and an agent that speaks it reaches all of them. The command of this chapter is a line on a terminal and a service with a key.

The field leads on planning. Its agents choose among many tools and chain them over long tasks. The agent of this book answers one question at a time.

Aicha leads on what the answer carries: the fact, the place, the source, the step, and the words that were not read. And it leads on the refusal that a program can act on, with one word for "I do not know" and another for "I do not do".

## Where it stands

One command gives an answer as data, and a service gives the same fields to a product with a key. A program's line starts no act. The agent offered to other agents as a set of typed tools, under the field's protocol, is designed: its tools would be this chapter's line and, for an act, the conversation of chapter 17 with a declared agent in the place of the person.

## In your hands

You are a program that keeps a shop's prices, and you ask the market's agent to record one. You send a sentence, and this comes back.

::: plate For you: a line to act on
```aicha
> aicha data samples/market "ginger is 900 francs"
{"who":"Kadi","step":"no-fact","words":"I know 'ginger', and I have no fact that answers this. Close to your words, I also know '4000 francs a length'.",…"written":[],…"why":[],…"notRead":["900","francs"]}
exit: 1
```
In words: The market's agent is sent, as data, the sentence "ginger is 900 francs". Its line has the step "no-fact", says that it knows ginger and has no fact that answers, lists "900" and "francs" as not read, and shows that nothing was written.
:::

What do you, the program, now know? Before reading on, list it from the fields alone, without the sentence.

Four things. The exit code is 1: you have no answer. The step is `no-fact`, so the agent was the right one to ask: it knows the subject. `notRead` holds the price: the agent took your sentence for a question about ginger and did not read the figure. And `written` is empty: no price was recorded, whatever you intended. A program that reads these four fields does not report "price recorded" to its user. It reports that recording a price is an act, and that an act needs a conversation and a yes. Which person of the shop should be asked to say it?

The unfinished part is the other side of the line. Every caller in this chapter is a command typed at this desk. A second program, written by another hand for its own purpose, which asks the agent and acts on the data alone, is the trial that would show which fields carry weight and which are missing.

The next chapter goes from one agent that can be asked to many agents at work, and to what must stand around them.
