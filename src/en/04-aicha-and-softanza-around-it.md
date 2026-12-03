---
id: aicha-and-softanza-around-it
part: 1
number: 4
title: "Aicha, and Softanza around it"
subject: Softanza
stage:
  built: "Aicha as one program and one folder, which answer with no other part of Softanza on the computer; the Softanza library, with its way in for AI agents; Takamba, in daily use; the Foundry, with its own tests"
  designed: "Aicha running on Harobanda, the operating system of Softanza; an Aicha folder delivered by the Foundry"
  next: "an organisation that runs all five floors, from its own screens down to its own operating system"
status: draft
research: research/ch4.md
---

Softanza is a set of tools for building software. Aicha was first built with it, and the two are easy to take for one thing. They are two. In this chapter I draw both in one picture of five floors, and I say which floors are Aicha. I run Aicha alone, with no other part of Softanza on the machine. Then I name what Softanza puts under it and around it. I end with the two moments in the life of every project, the day you build and the day it runs. Parts VII and VIII take them one by one.

## What is usually done

An organisation that takes an AI agent today is seldom told where the agent ends. The agent comes with an AI model. The model runs on the computers of the company that sells its use. That company has its own tools, and its own way of building software. Each part can be good. But they arrive together, as one block, and taking the agent means taking all of it.

People who build software have long used a simple picture to make such a block clear: the floors of a building. Each floor has a name and an owner. You see which floor you are renting, and which one you could leave.

## The principle of this chapter

**Aicha is an agent that you can take alone, and Softanza is the set of tools that gives it foundations to rest on, and wings to go further than one folder on one computer.**

Keep those two words: they come back each time this book presents a tool of Softanza. The foundations are what stands under Aicha: the things it rests on. The wings are what stands around it: the things that take it further than one folder on one computer. You can take Aicha without either, and the rest of this chapter says what you gain with each.

## Five floors

Here is the picture. Read it from the top, the floor that a person sees, down to the floor that nobody sees.

::: figure five-floors.webp
alt: A building of five floors. Floor 5, the experience, is marked as yours. Floors 4, 3 and 2, the agent, the knowledge and the engines, are held by one bracket marked Aicha: one program, one folder. Floor 1, the host, is marked as any machine. Under the building, two boxes name the parts of Softanza: its foundations, which are its language, its fast libraries and its operating system, and its wings, which are its library, its three checking languages, Takamba and the Foundry.
Five floors, from the most visible to the deepest. Aicha is the three in the middle. Softanza stands under them and around them, and each of its parts is taken on the day it is needed.
:::

**Floor 5, the experience.** What a person sees, hears and touches: the screens of your application, a chat page, a voice. This floor is yours, and chapter 25 shows what Aicha brings to it.

**Floor 4, the agent.** One file that says what the agent is: its name, what it covers, and what it does not do. Chapter 3 opens that file, chapter 19 comes back to it, and Part V is about this floor.

**Floor 3, the knowledge.** What the organisation holds to be true, written by its own people: facts, texts, and the words its customers use. Parts II and III explain this floor.

**Floor 2, the engines.** An engine is the part of a program that computes. Here the engines compute the answer. Exact methods come first: they follow the facts, one after another. A small AI model can be added. It is used last, and only to say what a person's question means. Part IV explains this floor.

**Floor 1, the host.** The computer on which all of this runs.

Now the sentence this chapter exists for. **Floors 2, 3 and 4 are Aicha.** The engines are its program. The knowledge and the agent are its folder. One program and one folder: three floors.

Floor 5 belongs to you, and floor 1 can be any computer you choose. Softanza has something to offer on each of those two floors, and on the sides of the building. But the three floors in the middle stand without it.

One more thing to see in the picture. Floors 3 and 4 are text files. Your own team reads them, corrects them and adds to them. No AI model has to be taught again, which is slow and costly.

## Aicha alone

Let me show it. Below is the smallest agent of this book: a bakery, whose folder holds one file for the agent and one file of knowledge. The computer has two programs: Aicha, and the small program that runs it, which is called the runtime and takes {{n:runtime.megabytes}} megabytes. It has nothing else of Softanza, no AI model, and no connection to a network. Ask a price.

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

Read what came back, line by line. The answer first: millet cake costs 250 francs. Under it, the reason: one fact, in the file `bakery.zknw`, at line 18, with the source that the bakery's owner wrote beside it. The line `step: knowledge` says how the answer was made: from a fact, with no AI model. And the last line, `exit: 0`, is a number that means that the question was answered.

Now count what you needed. Did you write a line in a programming language? No. Did you install anything else of Softanza? No. Did the question leave the computer? No.

That is Aicha alone.

One detail, so that nothing is hidden. The program is written in Haro, the programming language of Softanza, and the runtime that runs it is a piece of Softanza. It comes in the same download, and you never open it. A team that builds its product in Python, in Java or in JavaScript keeps doing so. Aicha is a program beside theirs, and chapter 31 shows the three ways to connect it.

## The foundations

What does Softanza put under Aicha? Three things.

| Foundation | What it is | What Aicha gains |
|---|---|---|
| Haro and its runtime | The programming language that Aicha is written in, and the small program that runs it. | The agent is text that you can read, and it starts at once on an ordinary computer. |
| The fast libraries | Ready-made pieces of program for text, speech, pictures and numbers. | The agent can hear, read a picture and speak. Chapter 25 shows it. |
| Harobanda | The tool of Softanza for the computer itself. Everything that the computer contains and may do is written in one short file, which a checker reads. | A computer on which the agent has the files, the model and the network that the file allows, and nothing more. |

The first comes in the same download as Aicha. The second is needed on the day your agent must hear, read a picture or speak. The third is for an organisation that wants to be responsible for the computer itself. Chapter 20 presents it, and says how far it is built.

## The wings

And around Aicha? Four things, each for a need that one folder does not have.

| Wing | What it is | When you want it |
|---|---|---|
| The Softanza library | A library is a collection of ready-made pieces of program. This one has thousands, and a way in that was made for AI agents. | When your programmers build the product itself with Softanza. |
| Zayn, Prosa and Minwel | Three small languages that check a screen, a text and a lesson before a person sees them. | When what people see and read must be checked too. |
| Takamba | A harness, which means the rules and the files that keep one programmer and many sessions of AI agents working together on one project, each handover written in a file. | When one person builds with many sessions of AI agents. |
| The Foundry | The part of Softanza that delivers a group of agents, watches over them, and keeps a record of everything they do. | When your product runs many agents and someone must be responsible for all of them. |

Take none of them, and Aicha answers as you just saw. Take one, and that one need is met. This is what foundations and wings mean here: Softanza carries Aicha, and Aicha is free to work without it.

## Two moments, and two ways for each

One distinction is left, and it removes most of the confusion about AI in software. A project meets AI at two moments.

**The day you build.** Programmers write the product, and an AI agent helps them write. People call this coding with AI.

**The day it runs.** The product is in its users' hands, and an AI agent is inside it, answering them. People call this an agentic product.

These are two jobs. An agent that helps a programmer is judged on the programs that come out. An agent inside a product is judged on every answer it gives a customer. Aicha does both, and at each moment you choose between two ways.

| | On its own | With the wings of Softanza |
|---|---|---|
| **The day you build** | A text editor, a folder, and the commands that check it. | An agent that knows the Softanza library, and Takamba to keep each handover between sessions in files. |
| **The day it runs** | A folder beside your application, or several folders with one agent in front of them. | Harobanda to run them, and the Foundry to deliver many agents and watch over them. |

The left column is where everyone can start today, with one download. The right column is where an organisation goes when more depends on its agents. Part VII takes the day you build, in chapters 26 to 30, and Part VIII the day it runs, in chapters 31 and 32. Chapter 20 presents Harobanda.

## What I chose not to do

**I refused the block.** An agent that can only be taken with everything around it forces you to accept the whole before you can use one part. Aicha runs alone, and each part of Softanza is added on the day an organisation needs it.

**I refused a floor with no name.** Every floor of the picture has an owner: you, Aicha, the machine. You can point at any page of this book and say which floor it stands on.

**I refused to put the model at the bottom.** In the AI industry's picture, everything stands on a large model. In this one the knowledge stands in the middle, written by the organisation, and a model is one engine among others.

## The tests behind this chapter

Everything this chapter says about Aicha alone, you can repeat. The example above was run when this book was built, on a computer that had none of the other parts of Softanza: no library, no fast libraries, no AI model, no connection to a network. The program's own tests run the same way. There are {{n:guards.count}} of them. They are called guards, and each one asks the agent something and compares its answer with the expected one, letter by letter.

The examples of this chapter are run again each time this book is produced, with the program in its version numbered {{n:pin.short}}.

## Where the usual way is better

The single block is simpler to buy. One supplier means one contract, one bill and one place to call for help. That is a real comfort, and an organisation that wants it finds it there. Aicha asks you to know which floors you took.

The single block connects to more. The products of the AI industry connect to hundreds of services from the first day. Aicha connects to what you connect it to.

Aicha gives you the choice: you take one floor or five. And it lets you leave: the knowledge and the agent are text files of yours, which you can read without Aicha.

## What is built, what is designed

Aicha runs alone today, from one download, on a Windows computer. Every part of Softanza named in this chapter exists, and the chapter that presents each one says how far it is built. Two things are designed: running Aicha on Harobanda, and delivering an Aicha folder with the Foundry.

## Try it yourself

Take a product you know well, yours or one you use every day, and draw its five floors on a sheet of paper. Who owns each floor? Which floors could you move to another supplier next year without rewriting the rest?

Then do the same for the bakery. Here is its folder, checked entry by entry. An entry is one thing that a folder may contain, as chapter 3 showed.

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

Two entries make the whole agent. On which floor does each of them stand?

And here is a question I leave open on purpose. The picture has no floor for the bakery's cash register, where every sale is recorded. Where would you draw it? And should the agent be allowed to write in it? Keep your answer. Chapter 31 gives mine.

The next part goes down to floor 3, where everything starts: what your organisation knows, written as sentences.
