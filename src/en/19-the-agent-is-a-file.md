---
id: the-agent-is-a-file
part: 5
number: 19
title: The agent declares itself
subject: agent
stage:
  built: "the file of an agent, checked word by word: its name, its kind, what it covers, whether its acts can be undone, what it does not do; a refusal for each of these that is missing; an act that is done only when a file of its own declares it; a request for something that the agent does not do, answered in the owner's words"
  designed: "what an act that is declared irreversible requires before it is done; the lines of the charter tied to acts"
  next: "the agent files of an organisation, read by the people who are responsible for the agent"
status: draft
research: research/ch19.md
---

An agent, in this book, is declared in a file before it answers one question. The file says who the agent is, what it covers, whether what it does can be undone, and what it does not do. In this chapter I read that file of Aicha, the AI agent of this book, as a contract between the organisation and its agent. I show the answer to a request for something that the agent does not do. I show the refusal for each thing that the file leaves unsaid, and the second file that every act needs. I end with a refusal that the owner of a folder wrote, and that the program did not find.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. In this industry, an agent receives its identity as a text, called the system prompt. This text is placed before every conversation. It tells the model who it is, and what it must never do. The tools of the agent, which are the small programs that it can use, are listed in the code.

The system prompt is an instruction, and the model follows it as it follows any text: most of the time. The industry tests this itself. In a practice called red-teaming, people try to make a model ignore its prompt, and they succeed often enough for this to be a profession.

## The principle of this chapter

**An agent is declared in a file that a program judges; one that leaves unsaid what it covers, whether its acts can be undone, or what it does not do, does not start.**

The difference with a prompt is in the word "judges". A prompt asks a model to stay within limits. This file is read by a program, which refuses the agent before anything runs.

## A request for something that the agent does not do

The folder of this chapter is the depot of Part IV: a shop of building materials, whose agent is named Awa. A customer asks for a delivery date.

::: plate A request for an act the owner excluded
```aicha
> aicha ask samples/depot "Can you promise a delivery date?"
Awa · depot
Q: Can you promise a delivery date?
A: That is something I do not do: promises no delivery date.
step: not-mine
exit: 1
```
In words: The depot's agent is asked to promise a delivery date. It answers that this is something it does not do, in the line its owner wrote.
:::

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `ask`, which asks one question, the place of the depot's folder, and the question. The second line gives the name of the agent, Awa, and its subject, the depot. The line `Q:` repeats the question, and the line `A:` is the answer.

The answer has two halves. "That is something I do not do" is a sentence of the program. And "promises no delivery date" is a line that the owner of the depot wrote. The owner is the person of the organisation who writes the folder. How did the program find this line? It looks in the question for the first word that carries a meaning in each of the owner's lines. Here that word is "promises", and the question says "promise".

The word after `step:` is `not-mine`. It tells a program that uses Aicha that this refusal comes from the file of the agent, and not from a gap in its knowledge. And `exit: 1` means that the agent gave no answer.

Where is the owner's line? In the file that declares the agent. Its name is `aicha.zpia`: a name that ends with `.zpia` marks a file that declares an agent or an act. Here it is, at the depot.

```file samples/depot/aicha.zpia 2-10
```

The file has seven words, each followed by a colon, and the program checks each of them.

| The word | What it says |
|---|---|
| `pia` | The version of the rules for writing this file: a number, today 3 |
| `name` | A short name for the computer, in small letters, digits and hyphens: `depot-guide`. The name that people read, Awa, is in another file, as chapter 3 showed. |
| `kind` | The kind of agent. `pi` stands for Programmatic Intelligence, the method of this book: the agent computes its answers from what the organisation wrote. |
| `coverage` | One sentence on what the agent answers about |
| `reversibility` | Whether what the agent does can be undone |
| `speaks` | The language of the agent |
| `refuses` | The list of what the agent does not do, with one line for each thing, in the owner's words |

The program requires six of these seven words: only `speaks` can be left out, and the agent then speaks English. Three of the six state the limits of the agent: `coverage`, `reversibility` and `refuses`. An agent that leaves one of them out is refused. Here is the file of a folder that was made with faults, to show such refusals.

```file samples/broken/aicha.zpia 2-6
```

This file has no `coverage` and no `refuses`. It has two other faults: a name with capitals and a space, and a word, `mood`, that is not one of the seven. The command `check` examines a folder.

::: plate An agent that does not say what it covers, or what it does not do
```aicha
> aicha check samples/broken
Aicha folder: samples/broken
  aicha.zpia     refused   Market Guide, kind pi, refuses 0 things
…
  [pia-coverage @ coverage] this file does not say what the agent covers: add 'coverage: <one sentence on what it answers about>'.
  [zpia-refuses @ refuses] this file does not say what the agent does not do: add a line 'refuses:' and, under it, one line '- ...' for each thing.
…
The folder is refused.
exit: 2
```
In words: The program checks a folder whose agent file says neither what the agent covers nor what it does not do. It refuses the file for both reasons, and refuses the folder.
:::

The second line names the folder that is examined. The third line says that the file `aicha.zpia` is refused. Each line `…` stands for lines that I left out, because this folder has other faults. Then the program gives two reasons: this file does not say what the agent covers, and it does not say what the agent does not do. Each reason ends with the line to add. Each reason begins, between square brackets, with the name of the fault and the word of the file that it concerns. The folder is refused, and `exit: 2` is the number of a refused folder.

For a file with no `reversibility`, the sentence is: "the line 'reversibility:' must say whether the agent's acts can be undone, with one of these words: reversible (an act can be undone), compensable (another act repairs it) or irreversible."

These are the three values of that word. An act is something that the agent does for the organisation. The agent of the depot can do one: the keeper of a shelf says how many items are on it, and the agent notes the count. What this act writes can be taken back, so the file says `reversible`. `compensable` means that a second act can repair the first, as a second payment in the other direction repairs a payment made by mistake. `irreversible` means that the act cannot be undone.

So an agent that states no limit does not start. And the sentence of `coverage` is useful to people too, and first to the owner: if what an agent covers cannot be said in one line, the agent covers too much.

The lines under `refuses` are not a text for a model to follow. They are data: words that a program compares, and that no model interprets. The first run of this chapter showed it: the second half of the answer is the last line of the depot's file.

Here is the same rule in another folder, whose agent answers about Softanza. Softanza is a set of tools for building software, and chapter 4 presented it. One of these tools is a library: a collection of ready-made pieces of program.

::: plate The same refusal, in another agent's words
```aicha
> aicha ask samples/softanza "Can you run this code for me?"
Aicha · softanza
Q: Can you run this code for me?
A: That is something I do not do: runs no code that a person gives.
step: not-mine
exit: 1
```
In words: An agent that answers on a software library is asked to run a person's code. It answers that it does not do that, in its owner's words.
:::

The owner of this folder gave its agent the name of the program itself, Aicha. The first half of the answer is the same sentence, and the second half is the line of this owner: "runs no code that a person gives".

An owner writes these lines with the real questions of people in mind. At a depot, customers ask for delivery dates every day. An agent that answers about a library receives programs to run. So the list shows what the owner knows: the places where people will push the agent.

## Each act has a file of its own

The file of the agent says what the agent does not do. What it may do is declared one act at a time. Chapter 18 showed the act of the market: to note a price. Each act has a file in the part of the folder named `skills/`, and here is the file for the act of the market.

```file samples/market/skills/note-a-price.zpia
```

This file is called a skill: it declares one act. It has five lines, with words that you know. For a skill, the program requires four of them: the version, a name that is the name of the file, the coverage, and the reversibility. A skill needs no `refuses` and no `speaks`, because it declares one act, in the language of its agent. The act has its own name, `note-a-price`. It has its own coverage: what the act does, and at whose request. And it has its own reversibility. Chapter 18 showed that what this act wrote can be taken back after a second yes, so the act says `reversible`.

So an act has two files. Chapter 18 showed the first one: the conversation, in the part of the folder named `dialogues/`, with its questions and the facts that it writes. The skill is the second. They answer two different questions, for two different readers.

| The file | The question that it answers | Who reads it |
|---|---|---|
| The conversation, in `dialogues/` | How is the act done: what is asked, and what is written? | The person who writes the files of the folder |
| The skill, in `skills/` | Does the act exist, what does it cover, and can it be undone? | The person who decides what the agent may do. In a small organisation, both are the owner. |

The rule is strict. A conversation in `dialogues/` with no file of the same name in `skills/` is refused, and the agent cannot do the act. The command `check` examines a folder, and here it examines a shop's folder that has this fault.

::: plate An act that no file declares
```aicha
> aicha check lessons/unsound
Aicha folder: lessons/unsound
…
  [act-undeclared @ dialogues/note-a-price.txt] an act is declared before it is done: write skills/note-a-price.zpia, an agent file that names the act, says what it covers and whether it can be undone.
…
The folder is refused.
exit: 2
```
In words: The program checks a folder whose act has no declaring file. It refuses the act, says which file to write and what the file must say, and refuses the folder.
:::

The second line names the folder that is examined, and each line `…` stands for lines that I left out. The line in the middle names the fault between square brackets, `act-undeclared`, and the file where it is. Then it says what to do: write the file `skills/note-a-price.zpia`, and say in it what the act covers and whether it can be undone. The folder is refused, and `exit: 2` is the number of a refused folder.

So the part `skills/` of a folder is the complete list of what the agent may do. The person who decides what the agent may do reads that list, and nothing else. An act that is not in the list cannot be done, whatever a file of conversation says.

## The charter

A folder can contain one more file about the limits of the agent: `charter.pset`. A charter is a text that says what an organisation commits itself to. The market's charter has two lines.

```file samples/market/charter.pset
```

These lines say what the agent must never become, in the owner's words. The program reads this file and keeps it with the folder. And each time the folder is checked, it prints this notice, which chapter 3 showed: "the charter is read and kept with the folder. The rules that the agent follows are the lines under 'refuses:' in aicha.zpia."

What does a charter serve, then? It is written for people: the program keeps it, and does not apply it. The limits that the program applies are the lines under `refuses`. The notice exists because an owner who writes a charter could believe that the program applies it.

## What I chose not to do

**I refused the prompt as the place for the limits of an agent.** A limit that is written as an instruction to a model is kept as often as the model keeps instructions. A limit that is written as data is applied by a program, each time a question uses the first word of its line.

**I refused to choose a value when the file says nothing.** An agent with no coverage does not receive a wide one. An agent that says nothing about undoing is not taken as reversible. It is refused, with the sentence that says what to write.

**I refused the act that only the person who wrote it has seen.** A file of conversation alone does nothing. The act exists when a skill declares it, in a file that is short enough for the person who decides to read.

**I refused to add words to a refusal.** The agent gives the owner's line and stops. It does not say why the owner decided so, because it does not know. And it does not offer something close to what was asked.

## The tests behind this chapter

A guard is a small program that tests Aicha. The guard of the check prepares one folder for each word that is missing or badly written in the file of an agent, and it compares the refusal with the expected one, word for word. The guard of the conversation tests the skills: an act that no skill declares, a skill that does not say what it covers, a skill that does not say whether its act can be undone, and a skill whose name is not the name of its file.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are three of them, each in its own broken copy.

1. In the first copy, an agent is accepted although it does not say what it does not do.
2. In the second copy, an act that no skill declares is done.
3. In the third copy, a skill is accepted although it does not say whether its act can be undone.

A guard noticed each one.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha |
|---|---|---|
| What can be said | A paragraph of a prompt tells a model to be patient with beginners and firm with rude people. | The file contains a name, a sentence and a list. |
| Judgement | A model decides, case by case, whether a request is covered by an instruction. | The program compares the request with a line. |
| Adding what the agent can do | Adding a tool to an agent takes a few minutes. | An act needs two files, and a person who reads one of them. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The moment of the check | Before the agent starts, and by a program |
| The list | It is complete: what the agent may do is the content of one part of the folder. |
| The answer to a request that the owner excluded | The owner's sentence, and nothing else |

## What is built, what is designed

The file of an agent and each skill are checked, and an act with no skill is refused.

Two things are designed, which means that their plan is written and that they are not built. The first is what an act must require before it is done, when it is declared irreversible. The second is a way to tie each line of the charter to the acts that it forbids, so that the program applies the charter too.

## Try it yourself

The owner of the depot wrote two lines under `refuses`. The first one contains two things: the agent "sells nothing and takes no order". A customer asks about the second thing. Before you read the answer, say which word you expect after `step:`.

::: plate For you: a refusal the owner wrote, and the program did not find
```aicha
> aicha ask samples/depot "Will you take my order?"
Awa · depot
Q: Will you take my order?
A: That is outside the 'depot' domain (I know 18 names and 8 relations).
step: outside
exit: 1
```
In words: The depot's agent is asked to take an order. It answers that the question is outside its domain, and does not give the owner's line that says it takes no order.
:::

You probably expected `not-mine`, and the word is `outside`. The agent refused, but for the wrong reason. The owner's line says "takes no order", and the customer received the same sentence as a person who asks about the weather: the question is outside the domain, which is the subject of the agent. Between brackets, the agent says how much it knows: 18 names and 8 relations.

Here is why. The program finds a line of `refuses` by its first word that carries a meaning, which is most often its verb: a word that says what someone does. The line begins with "sells". The question said "take".

The repair belongs to the owner, and it is small: one thing on each line. With "sells nothing" on one line and "takes no order" on the next, the same question receives the answer "That is something I do not do: takes no order", with `step: not-mine`.

One question stays open, and it is for you. The check accepts a line that contains two things. Must it refuse such a line? A line with the word "and" does not always contain two refusals. Today the check says nothing, and the rule is in this chapter: one thing on each line.

The next chapter leaves the folder, and looks at what stands around an agent: the computer on which it runs, three other declarations, and the language of the program.
