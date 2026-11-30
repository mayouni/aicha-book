---
id: designing-an-agent-in-a-day
part: 6
number: 23
title: Designing an agent in a day
subject: designing an agent
stage:
  built: "the path from an empty folder to a working agent, in the order a crafter takes it: the agent's file, the first facts, the first questions, the golden set, the lexicon, the texts, one act and its skill, the persona; each stage checked by one command; nine folders in four languages written this way at the desk that built the program"
  designed: "the same path as a conversation, in which the program asks for each file; a starter folder for one trade"
  next: "a first folder written by an organisation's own people, and the hours it took them"
status: draft
research: research/ch23.md
---

Designing an agent, with this program, is a day's work of writing: eight small files, in an order that lets each be checked before the next is begun. In this chapter I follow that order. At each stage I say what is written, which command judges it, and what the agent can do when the stage is passed. I use the two folders you know: the bakery, which stops after the second stage, and the market, which goes to the end.

## What is usually done

The AI industry builds an agent in a week or in a quarter, and the time goes to assembly. A model is chosen and an account opened. Documents are gathered, cut and indexed. A framework is wired, prompts are written and rewritten, tools are connected, and an evaluation is set up to find out what the thing does. A first demonstration comes early, and the distance from that demonstration to something an organisation can be responsible for is where the months go.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**An agent is designed by writing what the organisation knows, one small file at a time, and each file is judged before the next is written.**

On 29 November 2026 I wrote of this ease, as typed: "The ease of design of a functional AI system with Aicha is not copmparable to any other AI stack today!" The sentence is a claim, and this chapter is its evidence: the stages, their commands, and what each one costs to write.

## Stage one: say who the agent is

The first file is the agent's own: nine lines, read in chapter 19. A name, what it covers, whether its acts can be undone, its language, and at least one thing it does not do.

The last is the one that makes a crafter stop and think, and it should. Before a single fact is written, the owner has said where the agent's work ends. It is the first question I would put to any project of this kind: what must it never do?

## Stage two: write the first facts

The second file is the knowledge. The bakery's has seventeen facts, and with these two files the folder is already an agent.

::: plate Two files, compiled
```aicha
> aicha compile samples/amina
Aicha folder: samples/amina
  aicha.zpia     accepted  aicha, kind pi, refuses 2 things
  knowledge/     accepted  files: 1, facts: 17, laws: 3, sources: 3
…
The folder is accepted.
The knowledge compiles into a graph: 19 nodes, 17 edges, 10 relations, 3 laws.
The folder compiles. It holds no golden question to hold its answers to.
exit: 0
```
In words: The program compiles the bakery's folder of two files. It accepts both, builds a graph of nineteen nodes, and says that the folder compiles and holds no golden question.
:::

It compiles, and the last line is the compiler asking for stage four. First, a question.

::: plate The agent's first answer
```aicha
> aicha ask samples/amina "What does Amina sell?"
Aicha · bakery
Q: What does Amina sell?
A: Amina sells bread. Amina sells millet cake.
why:
  - amina | sells | bread   (knowledge/bakery.zknw, line 15)
  - amina | sells | millet cake   (knowledge/bakery.zknw, line 16)
step: knowledge
exit: 0
```
In words: The bakery's agent is asked what Amina sells. It answers with two facts and their lines.
:::

This is the moment of the day that matters. The owner wrote two lines a few minutes ago, and the agent says them back as an answer, with the line numbers. From here on, the owner knows what the work is: more lines.

How to choose the first facts? Write the ten questions the organisation is asked most, then the facts that answer them. A relation gets a law when a question needs one: the bakery's file makes `is-part-of` transitive, and that one line is what answers a question on the village.

## Stage three: ask as people ask

Now ask a question as a customer would, and read what the agent does with it.

::: plate A question in a customer's words, before any lexicon
```aicha
> aicha ask samples/amina "How much is bread?"
Aicha · bakery
Q: How much is bread?
A: Bread is a product. Amina sells bread. Bread costs 150 francs. Bread contains wheat flour.
why:
  - bread | is-a | product   (knowledge/bakery.zknw, line 13)
  - amina | sells | bread   (knowledge/bakery.zknw, line 15)
  - bread | costs | 150 francs   (knowledge/bakery.zknw, line 17; source: Amina's price board)
  - bread | contains | wheat flour   (knowledge/bakery.zknw, line 19)
step: knowledge
exit: 0
```
In words: The bakery's agent is asked "How much is bread?". It finds the name and no relation, and gives the four facts it holds on bread.
:::

The price is in the answer, among three other things. The agent read "bread" and nothing else: "how much" is no word of this folder. So it gave everything it holds on the name, which is what it does when a person names a thing and asks nothing it can read.

The repair is the third file, and it is one line: the lexicon of chapter 9, `price | how much = costs`. With it, the market's agent answers the same form of question with one fact. A crafter writes the lexicon exactly this way: by asking as people ask, and adding a line each time the agent read less than was said.

## Stage four: write the questions down

The compiler asked for golden questions, and now there are answers worth keeping. The crafter copies each good exchange into a file: the question, and the answer it must get, letter by letter.

From this stage on, the folder is under test. Every later change, a fact corrected, a word added, is followed by one command, and the command says whether everything that worked still works. The market has nine such questions, and chapter 7 ran them.

I put this stage fourth and not last, on purpose. The golden questions are what lets the rest of the day go fast.

## Stage five: add the organisation's texts

The rules, the notices and the procedures go into `texts/` as plain text, one paragraph for each rule. Nothing is rewritten. A passage is quoted when no fact answers, as chapter 10 showed, and two of the market's golden questions hold its texts in place.

This stage takes the time it takes to turn the organisation's documents into clean text, and no more.

## Stage six: one act, and its declaration

If the agent is to write anything, the crafter writes two files: the conversation of the act, and the skill that declares it. Chapters 18 and 19 read both. Seven lines and five.

One act is enough for a first day. The discipline of the yes costs nothing to add, and an agent that notes one thing well teaches an organisation more than one that claims to do ten.

## Stage seven: the name and the voice

Last, the persona: the name people read, the greeting, and for an organisation whose language is not English, the two files of chapter 13. The market's agent became Kadi in four lines.

I put this stage last because it is the one an owner most wants to do first. A name on an agent that knows nothing is a promise. A name on an agent that already answers is a signature.

## The day, counted

The market's folder, at the end, is eleven files. The check of chapter 3 lists what is in them: eighteen facts, four laws, nine words of the lexicon, six passages, one act, nine golden questions.

The nine folders of this book that compile were each written this way, and four of them on one day: the school, the cooperative, the pharmacy and the bakery of chapter 32's campaign, in three languages. They were written at the desk that built the program, by someone who knew its rules. That is the true size of the figure. What an organisation's own people need for their first folder is this chapter's next measure, and I would rather print it when I have it than guess it now.

## What I refused

**I refused the generator.** A tool that writes the folder from a description would give the owner a folder they did not write. The value of the day is that every line was a decision.

**I refused the template of knowledge.** A starter file of "typical facts for a shop" fills a folder with sentences that are true of no shop in particular. A starter folder that holds the shape and no fact is designed.

**I refused to hide the order.** The stages could be done in any order, and the check would accept the result. I give an order because the fourth stage protects the last three.

**I refused the demonstration.** At every stage of this chapter the agent is small and sound. At no stage does it appear to do more than it does.

## How this chapter is checked

Each stage has its command, and each command its guards: the check, the compilation, the golden questions, the conversation. The folders of this chapter are themselves a court: all of them are compiled by the build of this book, and every plate above was run against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in the first demonstration. A model with a prompt shows something impressive in an hour.

The AI industry is ahead in breadth from the first day. Its agent speaks of anything in the documents it was given. The agent of this chapter speaks of what was written, and on the first morning that is seventeen facts.

The AI industry is ahead in tools. Its frameworks connect an agent to the systems an organisation already runs.

Aicha is ahead in the distance between the first answer and an agent that an organisation can be responsible for, which is short because each stage was sound when it was passed. It is ahead in who can do the work. And it is ahead in the last hour of the day, when the owner reads the folder and finds nothing in it that they did not put there.

## What is built, what is designed

The path has seven stages, each judged by one command, and nine folders in four languages were written along it. The same path as a conversation, in which the program asks for each file, is designed.

## Try it yourself

Take an organisation you know well: a shop, a class, an office. On paper, in the format of this book, write stage one and stage two.

Five lines for the agent. Give it a name in small letters, one sentence of coverage, and two things it does not do. The second is harder than the first.

Then ten facts. Write the five questions that the organisation is asked most, and under each the fact that answers it, in three parts. You will find that the five questions need more than five facts, that two of them use the same relation, and that one of them needs a law.

Now the unfinished part, and it is yours and mine together. You cannot yet give those two files to the program: the book you are reading runs it at build time, on the folders of this repository. What you can do is read your ten facts aloud, as the agent would say them. Do they sound like your organisation? If a fact reads wrong aloud, it is written wrong, and no compiler will tell you so.

The next chapter gives the agent an ear, a voice and a page.
