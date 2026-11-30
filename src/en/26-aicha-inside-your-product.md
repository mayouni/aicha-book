---
id: aicha-inside-your-product
part: 7
number: 26
title: Aicha inside your product
subject: product
stage:
  built: "three ways to put the agent in a product: a command that answers one question as one line of data, a chat page served on the machine's own address, and a service for a product that holds the organisation's key; each fact given with its place and its source; a refusal given as data, with its number; no act started on a program's word"
  designed: "the agent's questions and its acts offered to other agents as typed tools, in the form the AI industry uses for tools; an act asked by another agent that the folder names and allows"
  next: "a product written by another hand, in another language, that asks the agent and acts on its data alone"
status: draft
research: research/ch26.md
---

Your product is where an agent meets the people it was made for, and this chapter puts Aicha inside it. I show three ways in: a command, a page and a service. I read what the agent hands to your program beside its sentence: the fact, its place and its source. I show what your program may ask, and the one thing it may never start. And I answer the question that chapter 4 left open: where the product's own data lives, and who may write in it.

## What is usually done

The AI industry puts an AI agent in a product through a service. The product sends the user's words over the network to a large AI model, with instructions and a list of tools. It shows what comes back. This made agents easy to add, and that is a real gain.

Two things travel with it. The user's words leave the organisation. And what comes back is text that a model wrote: when your program passes it on to a second program, the sentence travels and what it rested on stays behind.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**Inside a product, Aicha gives your program each fact with its place and its source, and it starts no act at a program's request.**

The sentence is for the person at the end. The facts are for every program on the way, so that the last one can still say where the answer is written.

## Three ways in

A product is written in the language its team chose. Aicha asks nothing of that language. There are three ways to plug it in, from the lightest to the most complete.

| Way in | What your team does | When to choose it |
|---|---|---|
| A command | Your program runs `aicha data` with a question, and reads one line. | A script, a back office, a first trial. |
| A page | One command makes the agent serve a chat page on the machine's own address, and your application opens it or shows it in a frame. | You want a conversation, with typing, speaking and listening, and no interface to build. |
| A service | The same command, with the organisation's key set: your product sends its questions and receives the same line as data. | Your product has its own screens, and the agent answers behind them. |

In none of the three do you write a line of Haro or install the Softanza library. Chapter 24 walked through the page. This chapter reads the line that the other two give.

## One line of data

Ask the bakery the price of millet cake again, this time as a program would.

::: plate A question answered as data
```aicha
> aicha data samples/amina "What does millet cake cost?"
{"who":"Aicha","step":"knowledge","words":"Millet cake costs 250 francs.",…"why":[{"fact":"millet cake | costs | 250 francs","where":"knowledge/bakery.zknw, line 18","source":"Amina's price board"}],…"notRead":[]}
exit: 0
```
In words: The bakery's agent is asked the price of millet cake, as data. It prints one line that holds its name, the step that answered, the sentence, and the fact the sentence rests on with its file, its line and the source its owner gave: Amina's price board.
:::

One line, in a form that every language reads. Take it apart, name by name.

`who` is the name the owner gave the agent. `step` says how the answer was made: `knowledge` here, from a fact. `words` is the sentence a person would have read.

Then `why`, which is the reason this chapter exists. It is a list, with one entry for each fact the answer rests on. Each entry holds the fact in its three parts, the file and the line where it is written, and its source: who said so.

What can your program do with that? It shows the sentence to the customer. It keeps the rest. It can pass the fact on to another program, whole. And on the day an auditor asks, it can open `bakery.zknw` at line 18.

The last name, `notRead`, lists the words of the question that the agent did not read. It is empty here. When it holds a word, your program knows that its question was understood in part.

Nothing in this line was made for programs alone. The sentence, the reason and the step are the ones a person reads at the keyboard. A program and a person are told the same thing.

## A refusal your program can act on

What if the agent has no answer? It says so, in a line of the same form.

::: plate A refusal, given as data
```aicha
> aicha data samples/market "What is the weather tomorrow?"
{"who":"Kadi","step":"outside","words":"That is outside the 'market' domain (I know 16 names and 8 relations).",…"why":[],…"notRead":[]}
exit: 1
```
In words: The market's agent is asked for tomorrow's weather, as data. It prints a line whose step is "outside", whose sentence says that the question is outside its domain, and whose list of reasons is empty. The run ends with exit code 1.
:::

Your program does not need to read the sentence. Two signals are enough. The command ended with 1: there is no answer. And the step is `outside`: this agent is the wrong one to ask.

There is a second refusal, and it means something else.

::: plate What the owner excluded, as data
```aicha
> aicha data samples/softanza "Can you write a program for me?"
{"who":"Aicha","step":"not-mine","words":"That is something I do not do: writes no program for a person.",…"why":[],…"notRead":[]}
exit: 1
```
In words: The agent that knows Softanza is asked, as data, to write a program. Its line has the step "not-mine" and the sentence of its owner's list, and the run ends with exit code 1.
:::

Two different words, and the difference matters to a product. `outside` says: I do not know this. Send the question elsewhere. `not-mine` says: my owner decided that I do not do this. Respect it, and tell the user. Asking again in other words would be an attempt to get round a person's decision.

## No act on a program's word

So far the agent answered. It can also do something: in this book, that is called an act. The market's agent has one act, noting a price, and chapter 18 showed it. The agent asks three questions, says the whole act back, and writes on a person's yes.

Now send the line that opens that act, as a program.

::: plate A line that opens an act in a conversation, sent as data
```aicha
> aicha data samples/market "note a price"
{"who":"Kadi","step":"no-fact","words":"I have no fact that answers this.",…"written":[],…"why":[],…"notRead":["note"]}
exit: 1
```
In words: The market's agent is sent, as data, the line that opens the act of noting a price in a conversation. It reads it as a question, finds no fact that answers it, writes nothing, and the run ends with exit code 1.
:::

Nothing started. Look at the name `written`: it is in the line, and it is empty.

Why? A command holds no conversation. With no conversation there is no place for a yes, and in this program an act without a yes does not exist. The service follows the same rule: a product that holds the organisation's key gets answers, and its line starts no act.

## Where your data lives

Chapter 4 left you with a question. The picture of five floors has no floor for the bakery's till, where every sale is recorded. Where would you draw it? And may the agent write in it?

Here is my answer. The till is on floor 5, in your product, and it stays there. The agent never opens it.

When your product needs the agent, it asks a question and receives a line. When something must be written in the till, your product writes it, after its own checks, as it always did. The agent writes in one place only: its own memory, one fact for each yes that a person gave, with who said it and when.

So the border is clean. Your data is yours, on your floor. The agent's knowledge is its folder, on its floors. And the line of data is the only thing that crosses.

## What I refused

**I refused the sentence alone.** A program that receives a sentence must trust it or take it apart. The line gives it the step, the facts and the number at the end, and it needs to do neither.

**I refused the act on a program's word.** A person's yes commits an act. A program's line is a question, at the command and at the service.

**I refused a second truth for programs.** One function answers. What a product is told is what a person at the keyboard is told, with the same reasons.

**I refused to hide what was not read.** A caller that sent six words and was understood on four is told which two.

## How this chapter is checked

Each plate of this page was run by the build of this book, and each ended with the number you read. The line of data has a test of its own in the program, which holds its names one by one. Another test starts the agent as a service and holds its three refusals: a product with no key, a call that comes from a browser, and a line that would start an act.

The plates of this page were run on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in the common form. Its way of offering tools to agents is spoken by many programs, and an agent that speaks it reaches all of them. Aicha speaks through a command, a page and a service with a key.

The AI industry is ahead in long tasks. Its agents choose among many tools and chain them for hours. The agent of this book answers one question at a time.

Aicha is ahead in what the answer carries: the fact, the place, the source, the step, and the words that were not read. And it is ahead in a refusal that a program can act on, with one word for "I do not know" and another for "I do not do".

## What is built, what is designed

A command gives an answer as one line of data. A page serves a conversation. A service gives the same line to a product that holds the organisation's key. A program's line starts no act. Offering the agent to other agents as a set of typed tools, in the AI industry's common form, is designed.

## Try it yourself

You are a program that keeps a shop's prices, and you ask the market's agent to record one. You send a sentence, and this comes back.

::: plate For you: a line to act on
```aicha
> aicha data samples/market "ginger is 900 francs"
{"who":"Kadi","step":"no-fact","words":"I know 'ginger', and I have no fact that answers this. Close to your words, I also know '4000 francs a length'.",…"written":[],…"why":[],…"notRead":["900","francs"]}
exit: 1
```
In words: The market's agent is sent, as data, the sentence "ginger is 900 francs". Its line has the step "no-fact", says that it knows ginger and has no fact that answers, lists "900" and "francs" as not read, and shows that nothing was written.
:::

What do you, the program, now know? Before you read on, list it from the names alone, without the sentence.

Four things. The command ended with 1: you have no answer. The step is `no-fact`: the agent was the right one to ask, for it knows ginger. `notRead` holds the price: the agent took your sentence for a question, and did not read the figure. And `written` is empty: no price was recorded, whatever you intended.

A program that reads these four names does not tell its user "price recorded". It tells the user that recording a price is an act, and that an act needs a conversation and a yes.

One thing is left for you to decide, and no chapter can decide it for you. In your shop, which person is asked to say that yes?

The next chapter goes from one agent in your product to many, and to what must stand around them.
