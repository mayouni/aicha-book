---
id: an-agent-in-one-folder
part: 1
number: 3
title: An agent in one folder
subject: agent in one folder
stage:
  built: "the folder with its twelve entries, two of them required; the check that accepts or refuses a folder before any question, each refusal with a code, a place and what to write; the file that gives the agent its own name; one program and the small program that runs it"
  designed: "the two programs delivered as one file that carries the organisation's own name for its agent; a folder that carries a mark proving who wrote it"
  next: "an organisation that writes its first folder alone, with this book"
status: draft
research: research/ch03.md
---

An agent in one folder: that is the whole design of Aicha, the AI agent of this book. There is one folder of text files, the program that reads it, and the small program that runs that program. Nothing else is needed on the computer. In this chapter I open that folder. I show the smallest agent that the program accepts, then a complete one. I show how an organisation gives the agent a name of its own. And I show the check that examines a folder before the first question is asked.

## What is usually done

Take a shop that wants an AI agent to answer its customers. Today, most companies would assemble that agent from several products.

1. An AI model, which is a program that learned its behaviour from a very large amount of text. It is reached over the internet, or installed on a powerful computer.
2. A database for the shop's documents. A database is a program that stores a large amount of information and finds it quickly.
3. A program that links the two: it takes the question, finds pieces of documents, and gives everything to the model.
4. Connections to the shop's mail, files and other databases.

Each product is updated separately, and each has its own account and its own settings. Someone must keep them working together, month after month.

## The principle of this chapter

**An agent is one folder of text files that a person can read, and one program runs any such folder.**

The folder holds three things: what the organisation knows, the words its people use, and what the agent may do.

What does this give an organisation? It can start with nothing else installed, not even the rest of Softanza, the set of tools with which Aicha was first built. And it can open every file of its agent and read it.

## The smallest agent

Here is the smallest folder that the program accepts. It belongs to a bakery, and it is named `amina`, after the baker. It contains two things: a file that says who the agent is, and a folder of knowledge.

Here is the file. Its name is `aicha.zpia`: a name that ends with `.zpia` marks the file that describes an agent. You do not need to know what the letters stand for.

```file samples/amina/aicha.zpia 2-10
```

The file uses seven words, each at the beginning of a line.

| The word | What it says |
|---|---|
| `pia` | A number that says which form of this file is used. Today it is 3. |
| `name` | The name of the agent for files and programs, in small letters. |
| `kind` | Which agent this is. `pi` stands for Programmatic Intelligence: an agent that answers from its knowledge. |
| `coverage` | One sentence on what the agent answers about. |
| `reversibility` | Whether what the agent does can be undone. An agent can do more than answer: chapter 18 shows it. |
| `speaks` | The language of the agent. |
| `refuses` | Each thing that the agent does not do, in the owner's own words, one line for each. |

Now I ask the program to check the folder. The command is `check`. A folder may contain up to twelve things, and I call each of them an entry. The check prints one line for each entry.

::: plate The smallest folder, checked
```aicha
> aicha check samples/amina
Aicha folder: samples/amina
  aicha.zpia     accepted  aicha, kind pi, refuses 2 things
  knowledge/     accepted  files: 1, facts: 17, laws: 3, sources: 3
  memory/        absent
  persona/       absent
  lexicon/       absent
  texts/         absent
  skills/        absent
  charter.pset   absent
  goldens/       absent
  models/        absent
  dialogues/     absent
  transcripts/   absent
Refusals: 0
Notices: 0
The folder is accepted.
exit: 0
```
In words: The program checks the smallest folder. It accepts the agent's file and the knowledge, lists ten entries as absent, and accepts the folder.
:::

The folder is accepted. Two entries are present, and ten are absent. Absent is allowed. An agent with one file and seventeen facts already answers questions. Every other entry is added on the day the organisation needs it. The next section says what each one is.

Two entries are required. Remove the file `aicha.zpia`, and the check says: "create this file, which describes the agent". Remove the folder `knowledge/`, and it says: "create this folder, with one file of facts whose name ends in .zknw".

## Twelve entries

The market's folder uses nine of the twelve entries.

::: plate A full folder, checked
```aicha
> aicha check samples/market
Aicha folder: samples/market
  aicha.zpia     accepted  market-guide, kind pi, refuses 3 things
  knowledge/     accepted  files: 1, facts: 18, laws: 4, sources: 1
  memory/        absent
  persona/       accepted  called Kadi
  lexicon/       accepted  files: 2, words for the ear: 5, words read as others: 9
  texts/         accepted  files: 2, passages: 6
  skills/        accepted  files: 1, acts declared: 1
  charter.pset   kept      read and kept with the folder
  goldens/       accepted  files: 1, questions: 9
  models/        absent
  dialogues/     accepted  acts: 1
  transcripts/   absent
Refusals: 0
Notices: 1
  [charter-kept @ charter.pset] the charter is read and kept with the folder. The rules that the agent follows are the lines under 'refuses:' in aicha.zpia.
The folder is accepted.
exit: 0
```
In words: The program checks the market's folder. It accepts eight entries, keeps the charter, finds three absent, gives one notice about the charter, and accepts the folder.
:::

Each line gives one entry, its state, and what the program counted in it. The table below says what each entry contains and who writes it.

| Entry | What it contains | Who writes it |
|---|---|---|
| `aicha.zpia` | Who the agent is, what it answers about, what it does not do | The owner |
| `knowledge/` | The facts, the laws on relations, and where each fact comes from | The owner |
| `texts/` | The organisation's documents. A passage is quoted whole when it answers a question | The owner |
| `lexicon/` | The words that people use for what the knowledge contains | The owner |
| `persona/` | The name that people read, the greeting, the sentences that the agent says | The owner |
| `skills/` | One file for each thing that the agent may do. Such a thing is called an act | The owner |
| `dialogues/` | What the agent asks before an act, and what it then writes | The owner |
| `goldens/` | Questions that the agent must answer, each with its exact answer | The owner |
| `models/` | The small AI model that the agent may use, and the result of its test | The owner |
| `charter.pset` | A text on what the agent must never become | The owner |
| `memory/` | What the agent was told and wrote down, after a person confirmed it with a yes. Chapter 18 shows it | The agent |
| `transcripts/` | Every exchange, as it happened | The agent |

Count the last column. Ten entries belong to the owner. While it answers, the program reads them and never writes in them. Two entries belong to the agent: its memory and its transcripts.

This separation is the first rule of this book on who decides. What the organisation decided and what the agent recorded are never in the same file.

I must explain two lines of this check.

The line of the lexicon counts two sorts of words. Five are "words for the ear": they help the agent to recognise names when a person speaks. Nine are "words read as others": words that people use in place of the words of the knowledge. Part III explains these, and chapter 25 explains the words for the ear.

Two other lines can surprise you. The line of the knowledge counts `laws: 4`: four relations of this folder have a law, and chapter 6 shows that there are three sorts of law. And the entry `transcripts/` is absent, although the agent keeps a record of every exchange: this check was made on a new copy of the folder, before any question.

The line of the charter says `kept`, and the check adds a notice about it. A notice refuses nothing. It tells the owner something true that could be misunderstood. Here it says that the program keeps the charter with the folder and does not apply it. What really limits the agent is the list under `refuses` in its file. Why keep a text that the program does not apply? Because people read it. It is the owner's statement about the agent.

## A name of its own

The owner of the market did not call the agent Aicha. The folder contains a persona: a small file that says how the agent presents itself.

```file samples/market/persona/persona.txt 2-5
```

Four lines: the name that people read, the language, a tone, a greeting. I greet the agent.

::: plate The agent answers under its owner's name
```aicha
> aicha ask samples/market "Hello"
Kadi · market
Q: Hello
A: Good morning. Ask me about the market.
step: hello
exit: 0
```
In words: The agent is greeted. It answers with the greeting its owner wrote, under the name its owner gave it.
:::

The agent is called Kadi. The name on the first line and the greeting both come from the owner's file. The depot of chapter 2 named its agent Awa. The program itself knows neither name.

It goes further. In a folder that speaks French, Spanish or Arabic, every sentence that the agent says is written by the owner, in a file of the persona. Chapter 13 shows it. So an organisation can give its agent its own name, its own language and its own manner.

Why are there two names, `market-guide` and Kadi? They do two different jobs. `market-guide` is the name used by files and programs, and it never changes. Kadi is the name that a person reads, and the owner may change it at any time.

## Three things to copy

Aicha is one text file of {{n:program.lines}} lines. It is written in Haro, the programming language of Softanza. A programming language is the language in which a person writes a program. A program written in Haro needs a second, small program to run it, which is called the runtime. Haro's runtime is one file of {{n:runtime.megabytes}} megabytes, in its version {{n:runtime.version}}.

So to install an agent, you copy three things: the runtime, the program, and the folder.

Now count what you did not need. You started no database. You opened no account anywhere. And no other computer can reach the agent. There is one exception: Aicha can show a page where a person types questions, in a web browser. The owner asks for that page with a command, and even then it is reached only from the same computer.

A folder that names no AI model uses none. The agent of this chapter answered every example without one.

## What I chose not to do

**I refused a database for the knowledge.** A fact in a text file can be read by its owner. To see what changed between two copies of the file, you use a program that shows the lines that differ, and many free programs do this. The file can be carried on a USB key. And this costs nothing in speed. Each time it starts, the program turns the files into a form that it can search quickly, and chapter 8 measures it.

**I refused a file that the program does not know.** If someone leaves a note in the folder, the check refuses it by name and says: "Move it out." Everything in the folder is part of the agent. A folder with forgotten files in it is a folder that nobody can inspect.

**I refused the agent that starts with a part missing.** One entry with a fault refuses the whole folder, and a refused folder answers no question. Think of an agent that started without its lexicon, or with half of its facts. It would give wrong answers, and nothing would warn the person.

**I refused to let the agent write in the owner's entries.** What the agent learns goes into `memory/`, with the name of the person who said it and the date. The knowledge that the organisation wrote stays as the organisation wrote it.

## The tests behind this chapter

A guard is a small program that tests Aicha. Two guards test the command `check`.

The first one prepares folders that each contain one fault. It runs the check on each folder, and compares the refusal with the expected one, word for word.

The second one runs the command as a person does, and reads the number after `exit:`. It must be 0 for an accepted folder and 2 for a refused one.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are three of them.

1. An entry with a fault is listed as correct.
2. The last line says "accepted" for a refused folder.
3. A question is answered from a refused folder.

A guard noticed each one. In all, Aicha has {{n:guards.count}} guards, which verify {{n:guards.assertions}} things.

## Where the usual way is better

An agent assembled from several products does three things better.

| | An agent assembled from several products | Aicha |
|---|---|---|
| Connections | It reads mail, calendars and databases as they change. | It knows what is in its folder. A fact that changes in a database reaches it when someone writes it down. |
| Size | Its database stores millions of pieces of documents. | The folders of this book hold a few dozen facts. Chapter 8 measures the program with {{n:graph.huge.facts}} facts. |
| Many people at once | An online service answers a thousand people at the same moment. | It answers one conversation at a time, on one computer. |

And here is where Aicha does better.

| | Aicha |
|---|---|
| Installing | You copy three things. |
| Reading | The folder is the agent. Whoever reads the folder knows everything that the agent knows and does. |
| Inspecting | To see what changed in an agent, you compare two copies of its text files. |
| Lasting | A text file needs no special program to be opened, so the folder can still be read in twenty years. |

## What is built, what is designed

The folder has twelve entries, and the check examines each one. The persona gives the agent its own name. The program and its runtime are two files.

Two things are designed, which means that their plan is written and that they are not built. The first is to deliver the two files as one, under the organisation's own name for its agent. The second is a folder that carries a mark proving who wrote it.

## Try it yourself

Here is the agent's file from a folder that I made to be refused. It has five lines. Before you read the check, write the refusals that you expect from these five lines alone.

```file samples/broken/aicha.zpia 2-6
```

::: plate For you: a folder with ten faults, put there on purpose
```aicha
> aicha check samples/broken
Aicha folder: samples/broken
  aicha.zpia     refused   Market Guide, kind pi, refuses 0 things
…
Refusals: 10
  [zpia-word @ aicha.zpia, line 6] 'mood' is not a key of an agent file. Its keys: pia, name, kind, coverage, reversibility, speaks, refuses.
  [zpia-name @ name] the name 'Market Guide' must be small letters, digits and hyphens, with no space: it names files. The name people read is 'called:' in persona/persona.txt.
  [pia-coverage @ coverage] this file does not say what the agent covers: add 'coverage: <one sentence on what it answers about>'.
  [zpia-refuses @ refuses] this file does not say what the agent does not do: add a line 'refuses:' and, under it, one line '- ...' for each thing.
…
  [folder-unknown @ notes.md] 'notes.md' is not an entry of an Aicha folder. Its entries: aicha.zpia, knowledge/, texts/, lexicon/, skills/, dialogues/, persona/, charter.pset, goldens/, models/, memory/, transcripts/. Move it out.
Notices: 0
The folder is refused.
exit: 2
```
In words: The program checks a folder with ten faults that were put there on purpose. It refuses the agent's file for four reasons, refuses a note that does not belong in the folder, and refuses the folder.
:::

Four refusals came from the five lines. Did you find all four?

1. A word that an agent's file does not have: `mood`.
2. A name with a capital letter and a space.
3. No sentence on what the agent answers about.
4. Nothing under `refuses`.

Look at the fourth. An agent that does not say what it does not do is refused. An agent with no stated limit is exactly what this book wants to avoid.

Each refusal has three parts: a short code between brackets, the place of the fault, and a sentence that says what to do.

Five more refusals are behind the two lines marked `…`. They are in the knowledge, the persona, the texts and the golden questions. In which order would you repair the ten? The program lists them entry by entry, and you choose where to begin.

Two more exercises end this chapter.

**The folder.** Hide the table of the twelve entries. Chapter 2 named four things that an answer written by a model lacks. For each one, name the entry of the folder that gives it, and say who writes that entry. Then compare with the table below.

| What is needed | The entry that gives it |
|---|---|
| A reference | `knowledge/`: each fact is kept with its file and its line |
| A limit | `knowledge/` for what the agent knows, and `aicha.zpia` for what it does not do |
| The same answer twice | `goldens/`: the questions, each with the answer that it must get |
| A place where the knowledge is kept | The folder itself |

The owner writes all four. The agent writes only its memory and its transcripts.

**The smallest folder.** The bakery's knowledge has no relation `runs`. For the question below, write the word that you expect after `step:`, and the word that you expect after `not read:`.

::: plate For you: a question the smallest folder cannot read
```aicha
> aicha ask samples/amina "Who runs the bakery?"
Aicha · bakery
Q: Who runs the bakery?
A: I know 'the bakery', and I have no fact that answers this.
not read: 'runs'
step: no-fact
exit: 1
```
In words: The smallest agent is asked who runs the bakery. It knows the bakery, does not read "runs", and holds no fact for the answer.
:::

In the market's folder, `runs` is a relation of the knowledge, and a question with that word is understood. In this folder it is not, so the program shows it as not read. The program is the same in both cases. What an agent understands is decided by its folder.

The next chapter says what Aicha is, and what Softanza adds around it.
