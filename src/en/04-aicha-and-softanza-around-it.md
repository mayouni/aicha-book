---
id: aicha-and-softanza-around-it
part: 1
number: 4
title: "Aicha, and Softanza around it"
subject: Softanza
stage:
  built: "Aicha as one program and one folder, which answer with no other part of Softanza on the machine; the Softanza library, with its entrance for AI agents; Takamba, the harness, in daily use; the Foundry, held by its own tests"
  designed: "Aicha hosted on Harobanda, the declared machine; an Aicha folder delivered inside a pack of the Foundry"
  next: "an organisation that runs all five floors, from its own screens down to a declared machine"
status: draft
research: research/ch4.md
---

Softanza is the platform inside which Aicha was first built, and the two are easy to take for one thing. They are two. In this chapter I draw both in one picture of five floors, and I say which floors are Aicha. I run Aicha alone, with no other part of Softanza on the machine. Then I name what Softanza puts under it and around it. I end with the two moments that every project lives, the day you build and the day it runs, which Part VII takes one by one.

## What is usually done

An organisation that takes an AI agent today is seldom told where the agent ends. The agent comes with an AI model. The model comes with a service that runs it. The service comes with a platform, and the platform with its own way of building software. Each part may be good. They arrive as one block, and taking the agent means taking all of it.

Builders solved this long ago for other software, with a picture of floors. Each floor has a name and an owner. You see which floor you are renting, and which one you could leave.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**Aicha is an agent that you can take alone, and Softanza is the platform that gives it foundations to rest on, and wings to go further than one folder on one machine.**

Keep those two words for the rest of this book. The foundations are what stands under Aicha: the things it rests on. The wings are what stands around it: the things that carry it further than one folder on one machine. You can take Aicha without either, and the rest of this chapter says what you gain with each.

## Five floors

Here is the picture. Read it from the top, the floor that a person sees, down to the floor that nobody sees.

::: figure five-floors.webp
alt: A building of five floors. Floor 5, the experience, is marked as yours. Floors 4, 3 and 2, the agent, the knowledge and the engines, are held by one bracket marked Aicha: one program, one folder. Floor 1, the host, is marked as any machine. Under the building, two boxes name the parts of Softanza: its foundations, which are its language, its engine and its declared machine, and its wings, which are its library, its three laws, its harness and its Foundry.
Five floors, from the most visible to the deepest. Aicha is the three in the middle. Softanza stands under them and around them, and each of its parts is taken on the day it is needed.
:::

**Floor 5, the experience.** What a person sees, hears and touches: the screens of your application, a chat page, a voice. This floor is yours, and Part VI shows what Aicha brings to it.

**Floor 4, the agent.** One file that says what the agent is: its name, what it covers, what it may do, and what it leaves to others. Chapter 19 opens that file, and Part V is about this floor.

**Floor 3, the knowledge.** What the organisation holds to be true, written by its own people: facts, texts, and the words its customers use. Parts II and III of this book live on this floor.

**Floor 2, the engines.** What computes an answer. Rules come first, with the algorithms that walk a graph. A small AI model, where a folder admits one, comes last, and it only names what a line means. Part IV lives on this floor.

**Floor 1, the host.** The machine on which all of this runs.

Now the sentence this chapter exists for. **Floors 2, 3 and 4 are Aicha.** The engines are its program. The knowledge and the agent are its folder. One program and one folder: three floors.

Floor 5 belongs to you, and floor 1 can be any machine you choose. Softanza has something to offer on each of those two floors, and on the sides of the building. But the three floors in the middle stand without it.

One more thing to see in the picture. Floors 3 and 4 are text files. Your own team reads them, corrects them and makes them grow, and nothing has to be trained again.

## Aicha alone

Words are easy, so let me show it. Below is the smallest agent of this book: a bakery, whose folder holds one file for the agent and one file of knowledge. The machine has a runtime of {{n:runtime.megabytes}} megabytes, and the program. It has no library, no AI model and no network. Ask a price.

::: plate The smallest agent, with nothing else on the machine
```aicha
> aicha ask samples/amina "What does millet cake cost?"
Aicha · bakery
Q: What does millet cake cost?
A: Millet cake costs 250 francs.
why:
  - millet cake | costs | 250 francs   (knowledge/bakery.zknw, line 18; source: Amina's price board)
step: knowledge
exit: 0
```
In words: The bakery's agent is asked what millet cake costs. It answers 250 francs, and names the fact the answer rests on, with its file, its line and the source its owner gave: Amina's price board.
:::

Read what came back, line by line. The answer first: millet cake costs 250 francs. Under it, the reason: one fact, in the file `bakery.zknw`, at line 18, with the source that the bakery's owner wrote beside it. And the last line but one, `step: knowledge`, says how the answer was made: from a fact, with no AI model.

Now count what you needed. Did you write a line in a programming language? No. Did you install the Softanza library? No. Did the question leave the machine? No.

That is Aicha alone.

One detail, so that nothing is hidden. The program is written in Haro, the language of Softanza, and the small runtime that runs it is a piece of Softanza. It comes in the same download, and you never open it. A team that builds its product in Python, in Java or in JavaScript keeps doing so. Aicha is a program beside theirs, and chapter 26 shows the three ways to plug it in.

## The foundations

What does Softanza put under Aicha? Three things.

| Foundation | What it is | What Aicha gains |
|---|---|---|
| Haro and its runtime | The language the program is written in, and the small program that runs it. | The agent is text that you can read, and it starts at once on a plain machine. |
| The engine | A set of fast libraries for text, speech, pictures and numbers. | The ear, the eye and the voice of chapter 24. |
| Harobanda | An operating system in which the whole behaviour of the machine is written in one short file, checked at every start. | A host on which the agent has the files, the model and the network that the file grants it, and nothing more. |

The first comes in the box. The second is needed on the day your agent must hear, read a picture or speak. The third is for an organisation that wants to be responsible for the machine itself, and chapter 20 presents it, with its stage.

## The wings

And around Aicha? Four things, each for a need that one folder does not have.

| Wing | What it is | When you want it |
|---|---|---|
| The Softanza library | Thousands of ready-made definitions for writing programs, with an entrance made for AI agents. | When your programmers build the product itself on Softanza. |
| Zayn, Prosa and Minwel | Three small languages that judge an interface, a text and a lesson before they reach a person. | When what people see and read must be governed too. |
| Takamba | A harness: the rules and the files that hold a team of coding agents together on one body of work. | When several people and several AI agents build together. |
| The Foundry | The part of Softanza that delivers a group of agents, supervises them, and keeps a record of every run. | When your product runs many agents and someone must be responsible for all of them. |

Take none of them, and Aicha answers as you just saw. Take one, and that one need is met. This is what foundations and wings mean here: Softanza carries Aicha, and Aicha is free to work without it.

## Two moments, two paths

One distinction is left, and it clears most of the confusion around AI in software. A project meets AI at two moments.

**The day you build.** Programmers write the product, and an AI agent helps them write. People call this coding with AI.

**The day it runs.** The product is in its users' hands, and an AI agent is inside it, answering them. People call this an agentic product.

These are two jobs. An agent that helps a programmer is judged on the programs that come out. An agent inside a product is judged on every answer it gives a customer. Aicha does both, and at each moment you choose between two paths.

| | On its own | With the wings of Softanza |
|---|---|---|
| **The day you build** | A text editor, a folder, and three commands that judge it. | An agent that knows the Softanza library, and Takamba to hold the team. |
| **The day it runs** | A folder beside your application, or several folders behind one door. | Harobanda to host them, and the Foundry to deliver and supervise a fleet. |

The left column is where everyone can start today, with one download. The right column is where an organisation goes when the stakes grow. Part VII takes both rows: chapter 25 for the day you build, chapters 26 and 27 for the day it runs.

## What I refused

**I refused the block.** An agent that can only be taken with its whole platform is a contract before it is a tool. Aicha runs alone, and each part of Softanza is added on the day an organisation needs it.

**I refused a floor with no name.** Every floor of the picture has an owner: you, Aicha, the machine. You can point at any page of this book and say which floor it stands on.

**I refused to put the model at the bottom.** In the AI industry's picture, everything stands on a large model. In this one the knowledge stands in the middle, written by the organisation, and a model is one engine among others.

## How this chapter is checked

Everything this chapter says of Aicha alone, you can repeat. The plate above was run by the build of this book with none of the other parts of Softanza within reach: no library, no engine, no AI model, no network. The program's own tests run the same way. There are {{n:guards.count}} of them. They are called guards, and each one asks the agent something and compares its answer letter by letter.

The plates of this page were run on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in the single block. One contract, one bill and one support line are a real comfort, and an organisation that wants that comfort finds it there. Aicha asks you to know which floors you took.

The AI industry is ahead in reach. Its platforms connect to hundreds of services on the first day. Aicha connects to what you plug it into.

Aicha is ahead in the choice: you take one floor or five. And it is ahead in the way out, since the knowledge and the agent are text files of yours, which you can read without Aicha.

## What is built, what is designed

Aicha runs alone today, from one download, on a Windows machine. Every part of Softanza named in this chapter exists, each at its own stage, and the chapter that presents each one gives that stage. Hosting Aicha on Harobanda, and delivering it inside a pack of the Foundry, are designed.

## Try it yourself

Take a product you know well, yours or one you use every day, and draw its five floors on a sheet of paper. Who owns each floor? Which floors could you move to another supplier next year without rewriting the rest?

Then do the same for the bakery. Here is its folder, judged entry by entry.

::: plate The bakery's folder, entry by entry
```aicha
> aicha check samples/amina
Aicha folder: samples/amina
  aicha.zpia     accepted  aicha, kind pi, refuses 2 things
  knowledge/     accepted  files: 1, facts: 17, laws: 3, sources: 3
…
The folder is accepted.
exit: 0
```
In words: The program judges the bakery's folder. It accepts the agent's file and the knowledge, which holds seventeen facts, and it accepts the folder.
:::

Two entries carry the whole agent. On which floor does each of them stand?

And here is a question I leave open on purpose. The picture has no floor for the bakery's till, where every sale is recorded. Where would you draw it? And should the agent be allowed to write in it? Keep your answer. Chapter 26 gives mine.

The next part goes down to floor 3, where everything starts: what your organisation knows, written as sentences.
