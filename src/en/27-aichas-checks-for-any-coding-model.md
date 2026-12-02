---
id: checks-for-coding-model
part: 7
number: 27
title: "Aicha's checks for any coding model"
subject: coding model
stage:
  built: "three commands that end with an exit code that a program reads, 0, 1 or 2; the command `aicha serve-tools`, which offers five commands of Aicha to any coding model as tools over the Model Context Protocol, each tool answering in the command's own words and ending with its exit code; the door of the Softanza library, which gives a coding model the names of the library and the results of its examples; the measure M1, made with two coding models, with the tools and without them"
  designed: "a hook, a small program that the coding program runs at a fixed moment, which calls `aicha_compile` before a model may say that its work is done"
  next: "tasks for the measure M1 in which the format sheet does not give the model all that it needs, so that the two ways of working can be told apart with a large model too"
status: draft
research: research/ch27.md
---

A coding model is an AI model that writes code, and in this chapter I give it checks that are made by a program, not by the model itself. Aicha, the AI agent of this book, is one program and one folder: the program reads the folder, and "the agent" is what answers from a folder. The agent of a folder may carry a name that its owner chose. An Aicha folder holds, among other files, the agent's file, which says what the agent is and what it refuses to do; the knowledge file, which holds facts written one per line, such as the price of an article; and the golden questions. A golden question is a question written in advance, with the exact answer that it must get. I show three commands that judge a folder, then the same commands offered to a coding model as tools, and a measure made with two coding models. Last, I show the door of the Softanza library, a program that gives an AI agent or a coding model the names of that library. I call it the door because it is the way in to the library for an AI agent, which asks it and receives answers taken from the library itself.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text, and an AI agent is a program that answers people and carries out tasks for them. A coding model writes code, the text of a program: a programmer describes a task in a few sentences, and the model writes or changes files until it says that the task is done.

A coding model works inside another program on the programmer's computer, which this chapter calls the coding program; Claude Code, made by the company Anthropic, is one of them. The coding program gives the model its tools, which are commands that the model calls by their name and whose answers it reads, such as a tool that reads a file. Many coding programs also let the model type commands in a command window, the window of the computer in which commands are typed.

Programmers check their programs with tests, small programs that run one part of a program and compare what it gives with what was expected. A coding model that may type commands runs the tests itself. When it may not, or when no test covers what changed, it reads its own files again and judges them itself.

The AI industry also has a common way to give a coding model more tools: the Model Context Protocol, or MCP. A protocol is a set of rules for the messages that two programs exchange, and with MCP a coding model calls tools that run in a program on the programmer's own computer.

In each case, the sentence "the work is done" is written by the model, and the sentence alone does not say what the model used to reach it: a test that ran, or the model's own reading of what it wrote.

## The principle of this chapter

**Aicha's checks are offered to any coding model as tools, commands that the model can call, so that the model says its work is done only after a program that is not a model has judged it.**

Aicha's commands judge a folder: they accept it or refuse it, and they ask its golden questions. Offered as tools through MCP, they let a coding model ask the program before it says that it is done. Three take part in programming with Aicha, each with its own role: the programmer decides what the program must do, the coding model proposes and writes the code, and a program that is not a model judges the result. This chapter is about the third, and chapter 26 follows the three through the eight acts of programming.

These checks need Aicha alone: the program and its runtime, the small program that runs it. Softanza is the platform under Aicha and around it, and two later sections show one part of it, the door of its library.

## Three numbers at the end

Suppose that a coding model has written an Aicha folder. How does it know that the folder has no fault? It runs a command and reads its exit code: the number that a command ends with, which another program reads. This book prints it after the word `exit:`. It is 0 when the command did its work, 1 when an answer differs from what a golden question writes or when the agent has no answer, and 2 when the folder or the call is refused.

Three commands of Aicha end with such a number. The command `check` examines each entry of the folder, an entry being a file, or a folder of files, that an Aicha folder may contain. The command `compile` does the same, then builds the graph of the knowledge, the facts held by the program as points joined by lines, and asks the golden questions. The command `goldens` asks the golden questions alone. Here is a run for each value of the number.

::: plate Exit code 2: the folder is refused
```aicha
> aicha check samples/broken
Aicha folder: samples/broken
…
Refusals: 10
…
  [zknw-fact @ knowledge/market.zknw, line 9] a fact has three parts: name | relation | name or value.
…
  [entry-kind @ texts/rules.pdf] texts/ holds files of these kinds: .txt .md. Rename this file, or move it out.
…
The folder is refused.
exit: 2
```
In words: The program checks a folder made with ten faults. It refuses the folder, names each refusal with its rule and its place, and the run ends with exit code 2.
:::

The line after the sign `>` is the command as it is typed. The folder `samples/broken` was made with ten faults, on purpose, for this book. Each sign `…` stands for lines that I left out. The line `Refusals: 10` counts the faults for which the program refuses the folder, and two are printed, each on one line: the name of the rule between brackets, the place after the sign `@`, then what is wrong or what to do, such as "Rename this file, or move it out". The first place, `knowledge/market.zknw`, is the knowledge file of the folder, and the ending `.zknw` of its name marks a knowledge file. A program can read each part. For a coding model, `exit: 2` means that the folder is refused, so it must repair each fault at the place that its line gives.

::: plate Exit code 1: the knowledge and a golden question disagree
```aicha
> aicha compile lessons/disagree
…
The folder is accepted.
The knowledge compiles into a graph: 5 nodes, 4 edges, 2 relations, 1 law.
  [DIFFERENT]  What does tea cost?   (goldens/shop.txt, line 4)
       written: Tea costs 450 francs a box.
       answered: Tea costs 500 francs a box.
The golden questions are asked: 2, as written: 1, different: 1.
The folder does not compile: the knowledge and the golden questions disagree.
exit: 1
```
In words: The program compiles a folder whose entries are all accepted. One golden question gets 500 francs where its owner wrote 450, and the run ends with exit code 1.
:::

This folder is a small shop, made for this demonstration, and its entries are correctly written. The line after "The folder is accepted." counts the graph: its points, called nodes, are things such as tea and values such as a price, and its lines, called edges, join two nodes by a relation, such as `costs`. A law is a rule that the program applies to every fact of one relation, and it is written beside that relation in the knowledge file, the file that holds the folder's facts. The shop has one law: a thing has one price. Then one golden question is marked `[DIFFERENT]`: its owner wrote that tea costs 450 francs a box, and the folder answers 500, because someone changed the price of tea in the knowledge file. Francs are the money of the market of this book, and this shop writes its prices in francs too.

For a coding model, `exit: 1` means that the files are correctly written and that two of them say different things. Which one is right? The true price of tea is written nowhere in the folder, so the model cannot know it.

::: plate Exit code 0: the folder compiles
```aicha
> aicha compile samples/market
…
The folder is accepted.
The knowledge compiles into a graph: 16 nodes, 18 edges, 8 relations, 4 laws.
The golden questions are asked: 9, as written: 9, different: 0.
The folder compiles.
exit: 0
```
In words: The program compiles the market's folder, whose nine golden questions all get the answer written by their owner, and the run ends with exit code 0.
:::

This is the market's folder, which the first chapters of this book built: the stalls of a village market, who runs each one, and what each one sells.

| The number | What it means | What a coding model does |
|---|---|---|
| 2 | The folder is refused: an entry has a fault. | It repairs each refusal, at the place that the line gives. |
| 1 | The entries are correctly written, and the knowledge disagrees with a golden question. | It stops, and it shows the two sentences to a person. |
| 0 | The folder is accepted, and every golden question gets its answer. | It can say that the work is done. |

Zero is the only number that means "done". A coding model that says "done" after another number says it without the program's verdict.

## The same checks, as tools

A coding model can run these commands only when its coding program lets it type commands. Aicha also offers them as tools, through MCP, which needs no command window. The command `aicha serve-tools`, followed by a folder, starts a server, a program that waits for messages and answers each one. The coding program starts it when a session opens, a session being the time in which the model works on one task. The server offers five tools, each of which runs a command of this book on that folder.

| The tool | The command it runs | What the model reads |
|---|---|---|
| `aicha_check` | `aicha check` | Each entry of the folder, and every refusal with its file, its line and what to do |
| `aicha_compile` | `aicha compile` | The same, then the graph, then the golden questions asked |
| `aicha_goldens` | `aicha goldens` | The golden questions alone: which ones get their written answer, and what the agent answered to the others |
| `aicha_ask` | `aicha ask` | The agent's answer to one question, with the facts under it, their file and their line |
| `aicha_reaches` | `aicha reaches` | What a changed copy of the folder would move, before the copy replaces the folder |

Chapter 29 shows the last of these commands, `aicha reaches`.

What does a tool give back to the model? Here is the command that `aicha_compile` runs on the folder of the price board, a program invented for this book that shows the market's prices on a phone. Its folder, which chapter 28 opens, holds the decisions of the team that builds it.

::: plate The text that the tool gives back
```aicha
> aicha compile lessons/priceboard
Aicha folder: lessons/priceboard
…
Refusals: 0
Notices: 0
The folder is accepted.
The knowledge compiles into a graph: 29 nodes, 45 edges, 15 relations, 7 laws.
The golden questions are asked: 10, as written: 10, different: 0.
The folder compiles.
exit: 0
```
In words: The program compiles the folder of the price board's project, whose ten golden questions all get the answer written by their owner, and the run ends with exit code 0.
:::

The line `Refusals: 0` says that nothing is refused, and `Notices: 0` that the program made no notice, a remark that does not refuse the folder. A model that calls `aicha_compile` on this folder receives this same text, up to "The folder compiles.", and one line more, with the exit code and a few words that say what it means. When the number is 2, the tool also marks its answer as an error for the model.

Why is a refusal an error, and a 1 is not? The model can repair a refusal at the place that its line gives. After a 1, the folder does not say which is right, the knowledge or the owner's golden question: a person must decide, and the model's next step is to show both sentences to that person.

The five commands also run inside the server, so a question that a model sends to `aicha_ask` is never typed into a command window, which would carry out any command in it. Chapter 18 showed that a person can hide instructions for a model inside a text; here, nothing that a model writes is carried out as a command.

## One file of configuration

How does a coding program know that the server exists? The programmer names it in a file of configuration, a file that tells a program how to start and what to use. Here is one, kept in the program's folder `lessons/coding`.

```file lessons/coding/mcp.json 1-8
```

The file is written in JSON, a format that many programs read: each label is between quotation marks, followed by a colon and its value, and braces group the labels that belong together. The label `command` holds `haro`, the runtime: Haro is the programming language in which Aicha is written, and its runtime is the small program that runs Aicha. The label `args`, short for arguments, holds the three words given to the runtime: the program `aicha.haro`, the command `serve-tools`, and the folder. The label `aicha` names the server, and `mcpServers` holds every server of tools that the coding program starts. Claude Code reads such a file at the top of a project, under the name `.mcp.json`.

When a session opens, the server says a few sentences to the model, once. Here they are, in the program.

```file aicha.haro 4015-4018
```

The first line, after the sign `#`, is a note for a person who reads the program. The lines `func ToolsSaid` and `end` open and close this part of the program, and `return` gives back the text that follows, with the folder's name in the place of `$tToolsFolder`. That text says what a golden question is, gives the rule of this chapter, "Before you say that a change is done, call aicha_compile", and gives the three exit codes again, in words.

## A measure with two models

Does a coding model do better with these tools? The measure that asks this question is named M1, and its question and the rule that reads its result were set before its first run.

M1 has {{n:m1.tasks}} tasks: to build the folder of a school garden from nothing, to write the knowledge of a market from given texts, and to record a new decision in the price board's folder. Each task comes with a brief, a page that says what to build, and a format sheet, a page that says how a folder is written and how its agent answers. The golden questions are already in the folder.

The model works in one of two ways. Alone, it has the file tools of its coding program and no command window, so it cannot run Aicha. With the tools, it also has the five tools of `aicha serve-tools`. Everything else is the same: the model, the brief, the format sheet, the first sentence of the run, and the limits on turns and on cost. After each run, `compile` judges the folder that the model left, and the run passes when the command ends with 0.

A turn is one round of a session: the model reads what it has, and then writes its next step, a sentence or a call of a tool. A token is a piece of a word, often a few letters: a model reads and writes text in tokens, and the companies that sell models count the price in tokens.

Here is the rule, as it was written before the first run. In it, an arm is one of the two ways of working.

```file measure/m1/README.md 40-42
```

So with the tools, a model must pass more runs, or as many runs with fewer turns and fewer tokens together, and a public page states a saving only when every task shows it in each of its runs.

The measure was made on {{n:m1.day}}, in Claude Code, with two coding models of Anthropic: {{n:m1.model}}, the larger, and {{n:m1.small.model}}, the smaller. The larger made {{n:m1.runs}} runs and the smaller {{n:m1.small.runs}}, half of them with the tools, each task as often in each half.

| The model | The way | Runs that passed | Turns | Tokens in all |
|---|---|---|---|---|
| {{n:m1.model}} | alone | {{n:m1.passed.alone}} | {{n:m1.turns.alone}} | {{n:m1.all.tokens.alone}} |
| {{n:m1.model}} | with the tools | {{n:m1.passed.aicha}} | {{n:m1.turns.aicha}} | {{n:m1.all.tokens.aicha}} |
| {{n:m1.small.model}} | alone | {{n:m1.small.passed.alone}} | {{n:m1.small.turns.alone}} | {{n:m1.small.all.tokens.alone}} |
| {{n:m1.small.model}} | with the tools | {{n:m1.small.passed.aicha}} | {{n:m1.small.turns.aicha}} | {{n:m1.small.all.tokens.aicha}} |

Read the two first rows, for the larger model. Every run passed, in both ways. With the tools, the model took fewer turns but more tokens in all, because the descriptions of the five tools are given to the model again at every turn. By the rule, which asks for both together, the larger model shows no saving: on these tasks, the format sheet gave it all that it needed.

Then read the two last rows, for the smaller model. With the tools, {{n:m1.small.passed.aicha}} of its runs passed, and alone, {{n:m1.small.passed.alone}}: one run more, on one task. It also took more turns and more tokens with the tools, for about the same cost by the coding program's own estimate, {{n:m1.small.cost.aicha}} US dollars against {{n:m1.small.cost.alone}}. By the rule, a saving is stated when every task shows it in each of its runs, and here the difference is one run of one task, the garden.

## How each run ended

The table counts the runs that passed. The record of each run also says how the run ended, and there the two ways of working differ. Every run with the tools, with both models, called `aicha_compile` before it said that it was done, and left a folder that compiles. A run alone had only its own reading of the brief and of the format sheet.

One run alone, with the smaller model, wrote this fact in the garden's knowledge file: `mint | is-a | a herb`. The program says `is-a` as the two words "is a", so the agent of that folder answers "Mint is a a herb.", where the golden question writes "Mint is a herb." The fault is the doubled "a": the relation already says "is a", and the model wrote the word "a" a second time, before "herb". The model said that the work was done, and it named another question as the one it was least sure of. After the session, `compile` judged the folder and ended with 1: the run failed.

A model that can call `aicha_compile` reads that 1, with the two sentences under it, before it says anything about its work.

## Asking the library for its names

Now suppose that your programmers build your product with the Softanza library. A library is a collection of ready-made pieces of program, called definitions, each written at one line of one file, and this one holds {{n:library.definitions}} of them. Which definition removes the spaces of a text? A large AI model answers from what it remembers, and for a library that few people know yet, it can give a name that does not exist.

So the library has the door, the small program for AI agents named at the start of this chapter: an agent asks it for the library's names and examples, and it answers from the library itself. The door has three commands.

| Command of the door | What it does |
|---|---|
| `find` | It looks for the definitions that match a few words. |
| `methods` | It lists the definitions of one class. |
| `run` | It executes a few lines written with the library, and it gives back the result. |

The library groups its definitions into classes, each with everything that the library can do with one type of thing: `stzString` is the class of texts, which programmers call strings. A definition inside a class is called a method. The door keeps an index that a program made from the library itself: every definition with its file and its line, and {{n:library.examples}} examples, each with its result. The door contains no AI model.

The door is a part of Softanza. Aicha works without it, and the door adds the library's names and examples, for a project that builds with the library.

One folder of this book uses the door: `samples/softanza`, whose agent answers questions about the library. Its owner allowed the door with a small file of the folder, and a folder without that file never uses the door. This folder is not in the download of Aicha, since it needs the library on the computer. I ask it a beginner's question.

::: plate A question on the library, answered with a definition
```aicha needs=door
> aicha ask samples/softanza "How do I remove the spaces of a string?"
Aicha · softanza
Q: How do I remove the spaces of a string?
A: The Softanza library has stzString  def RemoveSpaces(): Removes every space from the text, in place. (base/string/stzString.…:22883). I found no example of it that I could run.
step: library
exit: 0
```
In words: The agent is asked how to remove the spaces of a string. It answers with the method of the library that does it, its description, and the file and line where it is defined, and it adds that it found no example of it that it could run.
:::

After the line that I typed, the next one gives the name of the folder's agent and its subject; here the owner also called the agent Aicha. The answer holds three things. First, a name, `RemoveSpaces`, in the class `stzString`, after `def`, the word with which the library's files begin a definition. Second, the library's own description of the method, where "in place" means that the method changes the text itself. Third, between brackets, a file and the line 22883, where you can open the definition; the sign `…` shortens the file's name. The line `step: library` says that the answer came through the door.

Some examples of the index are complete: a few lines that need nothing else to run. When a question meets such an example, the agent does one thing more.

::: plate A question answered with an example the agent ran
```aicha needs=door
> aicha ask samples/softanza "How do I reverse a string?"
Aicha · softanza
Q: How do I reverse a string?
A: In the Softanza library, StzStringQ("…").ReverseQ().Content() gives "…". I ran it now. It rests on stzString  def Reverse(): Reverses the order of the characters, in place. (base/string/stzString.…:2962).
step: library
exit: 0
```
In words: The agent is asked how to reverse a string. It answers with one line of the library that reverses a string, with the result that the line gave when the agent ran it, and with the method that this line uses and its place.
:::

The answer begins with one line of program. `StzStringQ` makes a text ready for the methods of `stzString`, `ReverseQ` is the method `Reverse` in a form that lets another method follow it, and `Content` gives the text that results. The first sign `…` stands for a word of four letters, and the second for the same four letters in the opposite order, which is the result that the computer gave. The last sentence, which begins "It rests on", names the method that this line uses, with the file and the line where the method is defined.

"I ran it now" is a fact about the computer: the agent gave the line to the door, the door executed it, and this result came back at that moment. Every name in the agent's answers comes from the index, so it invents none. And it runs only the examples that the door gave it, never a line typed in a question: its owner wrote in the agent's file that it "runs no code that a person gives".

## The door for a coding model

Does the same door help a coding model that writes whole programs? The authors of the library measured it with a benchmark, a fixed list of {{n:bench.tasks}} small programs to write. No person judges them: each program is run, and what it prints is compared with what was expected. On {{n:bench.day}}, one large AI model received the same {{n:bench.sample}} tasks with each help of the table below.

| What the model was given | Programs that passed, of {{n:bench.sample}} |
|---|---|
| The task alone, answered from memory | {{n:bench.cold}} |
| The library's source, to read | {{n:bench.source}} |
| The door's `find` and `methods` | {{n:bench.door.low}} to {{n:bench.door.high}}, over several runs |
| The door's `find` and `run` | {{n:bench.doorrun}} |

The source of a library is its text, as its programmers wrote it. From what it remembers, the model fails about one program in three; with the door, and the right to try a line before it answers, {{n:bench.doorrun}} of {{n:bench.sample}} programs pass. The help of the third line, given more than once, went from {{n:bench.door.low}} to {{n:bench.door.high}}: so a smaller difference between two lines proves nothing, and the table does not say which is better, the source or the door.

And a small AI model, of the size that runs on a laptop? One received {{n:bench.small.tasks}} tasks and passed {{n:bench.small.cold}} from what it remembers, and {{n:bench.small.door}} with the door. The door gives names and examples, but the model must do the reasoning that turns a task into a program, which is why this book gives a small model one narrow task, as chapter 15 said.

The door offers its commands to a coding model as tools over MCP, as Aicha does. A coding model that builds with the library can use both: the door while it writes, and Aicha's tools before it says that it is done.

## What I chose not to do

**I refused to let a model say "done" without the program's verdict.** The work is done when the command ends with 0, and the server's first sentences tell the model so.

**I refused to write a separate text for the model.** A tool gives back the command's own text, word for word, and one line more for its exit code. The model reads the same sentences as the programmer who types the command.

**I refused to send a model's text to a command window.** The five commands run inside the server, so a question that a model sends stays a question and is never carried out as a command.

**I refused to mark a disagreement as an error.** A refusal is marked as an error, because the model can repair it at the place that its line gives. When a golden question gets another answer, a person must decide, because the folder does not say which of the two sentences is right.

**I refused to let the agent name a definition from memory.** A name in an answer about the library comes from the door's index, and when the index has no name for a question, the agent gives none.

## The tests behind this chapter

A guard is a small program that tests Aicha, and the program has {{n:guards.count}} of them. One guard runs the commands of this chapter and compares the number after `exit:` with the expected one. Another plays the part of a coding program: it starts the server, sends it the messages of a session, and checks each answer, and it compares the text of the tool `aicha_compile` with that of the command, word for word. A third guard tests the agent that uses the door.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. The program has {{n:faults.count}} deliberate faults, each noticed by a guard (on {{n:faults.day}}). Here are six of them, each made in its own copy of the program.

1. `check` ends with exit code 0 on a refused folder.
2. A compilation passes when a golden question is answered differently.
3. A refusal is not marked as an error for the model.
4. A tool prints its text among the server's messages, where the coding program expects messages only.
5. A tool that does not exist runs the agent.
6. A folder whose owner did not allow the door uses it all the same.

Beside M1 and the library's benchmark, Aicha has its own measure of its door. On {{n:door.questions}} questions written as a beginner asks them, the agent answered {{n:door.example}} with an example that it ran and {{n:door.definition}} with a definition and its place, and it said that it had no answer to {{n:door.none}}.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha |
|---|---|---|
| What is checked | A coding model runs the tests of a program written in any programming language. | The five tools judge one Aicha folder: its entries, its knowledge and its golden questions. |
| The tokens | A coding program with few tools sends few descriptions at each turn. | The descriptions of the five tools are read again at every turn: with the larger model of M1, the tools added tokens in all. |
| The number of servers | A coding program joins many servers of tools at once, from many companies. | One server judges one folder, and a project with two folders names two servers in its file. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The verdict | A number that a program reads, and that does not come from the model that did the work |
| The words | The model reads the command's own sentences, the same that the programmer reads. |
| The disagreement | A golden question that gets another answer is printed with both sentences, for a person to decide. |
| The names | Every name in an answer about the library exists in the library. |

## What is built, what is designed

The three exit codes are built, and so is the command `aicha serve-tools`, whose five tools answer in the command's own words and end with the exit code. The door and the agent that answers questions on the library are built. In M1, with both models, every run with the tools asked for the program's verdict before it said that the work was done.

One thing is designed, which means that its plan is written and that the work is to come: a hook, a small program that the coding program runs at a fixed moment, which calls `aicha_compile` before the model may say that the work is done.

## Try it yourself

Imagine a coding model with the five tools of this chapter, on the folder of the small shop. It is asked to raise the price of tea. It changes one line of the knowledge file, calls `aicha_compile`, and reads exit code 1, as in the run of this chapter in which tea costs 450 francs and 500 francs.

What does the model do next? Before you read on, choose one of three moves.

1. It says that the work is done.
2. It changes the golden question so that the two files agree, calls `aicha_compile` again, and reads 0.
3. It stops, and it shows the two sentences to the programmer.

The right move is the third. The first ignores the verdict. The second is the easy but wrong one, and it is the move that this chapter refuses: the golden question is the answer that its owner wrote, and a model that rewrites it to match its own change has only checked its work against itself.

Now the part of Aicha that is unfinished. The server reads the folder as it is when a tool is called, so it cannot tell a golden question that the owner wrote from one that the model rewrote a minute before: after the second move, `aicha_compile` answers 0. What would you add, so that the programmer sees the second move when it happens? Two facts of this chapter can help you: the golden questions are kept in files of their own, such as `goldens/shop.txt`, and a hook is a small program that the coding program runs at a fixed moment. Write your answer in three lines at most.

You can also run one check on your own computer. Download Aicha from the Aicha site, at `https://mayouni.github.io/aicha-site/`, and unpack the archive into a folder; it holds the market's folder, under the name `market`. Open the folder where you unpacked it in the File Explorer of Windows, type `cmd` in the address bar at the top, and press Enter: a command window opens. Type `aicha compile market`, and read the last lines: they are what the tool `aicha_compile` gives a model on that folder, without the line of the exit code. Then write, in a text file, the file of configuration that would start the server on the folder `market`.

The tools of this chapter judge a folder. The next chapter puts a whole software project into one: its decisions, who took each one and when, and the decision that replaced another.
