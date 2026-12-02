---
id: checks-for-coding-model
part: 7
number: 27
title: "Aicha's checks for any coding model"
subject: coding model
stage:
  built: "three commands that end with an exit code that a program reads, 0, 1 or 2; the command `aicha serve-tools`, which offers five commands of Aicha to any coding model as tools over the Model Context Protocol, each tool answering in the command's own words and ending with its exit code; the door of the Softanza library, which gives a coding model the names of the library and the results of its examples; the measure M1, made with two coding models, with the tools and without them"
  designed: "a hook, a small program that the coding program runs at a fixed moment, which calls `aicha_compile` before a model may say that its work is done; it is one of the needs that chapter 30 brings to Takamba"
  next: "tasks for the measure M1 that the format sheet does not settle, so that the two ways of working can be told apart with a large model too"
status: draft
research: research/ch27.md
---

A coding model is an AI model that writes code, and in this chapter I give it checks that are made by a program, not by the model itself. Aicha, the AI agent of this book, has three commands that judge a folder and end with a number, and I first show what each value of that number tells a model. Then I show the same commands offered to any coding model as tools, with one small file that a programmer writes. I show a measure in which two coding models built folders with these tools and without them. And I end with the door of the Softanza library, which gives a coding model the names that the library contains.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry builds coding models, which are AI models that write code, the text of a program. A programmer describes a task in a few sentences, and the model writes or changes files until it says that the task is done.

A coding model works inside another program on the programmer's computer, which this chapter calls the coding program. The coding program gives the model its tools. A tool, here, is a command that the model can call by its name, and whose answer it reads: one tool reads a file, another writes one. Many coding programs also let the model type commands in a command window, which is the window in which commands are typed.

Programmers check their programs with tests. A test is a small program that runs one part of a program and compares what it gives with what was expected. When a coding model may type commands, it runs the tests itself and reads what they print. When it may not, or when no test covers what changed, the model reads its own files again and judges them itself.

The AI industry also has a common way to give a coding model more tools: the Model Context Protocol, or MCP. A protocol is a set of rules for the messages that two programs exchange. With MCP, a coding model calls tools that run on the programmer's own computer, in a program that the coding program starts for it.

In each of these cases, the sentence "the work is done" is written by the model, and the sentence alone does not say what it rests on: a test that ran, or the model's own reading of what it wrote.

## The principle of this chapter

**Aicha's checks are offered to any coding model as tools, commands that the model can call, so that the model says its work is done only after a program that is not a model has judged it.**

Here is what that sentence means. Aicha has commands that judge a folder: they accept it or refuse it, and they ask its golden questions. A golden question is a question that the owner of a folder wrote in advance, with the exact answer that it must get. The same commands are offered to a coding model as tools, through MCP, so that the model can ask the program before it says that it is done. Chapter 26 gave each act of programming to one of three: the programmer decides, the coding model writes, and a program that is not a model judges the result. This chapter is about the third.

These checks belong to Aicha, which is one program and one folder, taken alone: they need the program and its runtime, and nothing more. Two later sections show a part of Softanza, the platform under Aicha and around it: the door of its library.

## Three numbers at the end

Suppose that a coding model has written an Aicha folder: the agent's file, the knowledge, the golden questions. How does it know that the folder has no fault? It runs a command and reads the number at the end, which programmers call an exit code and which this book prints after the word `exit:`. As chapter 7 showed, a program reads this number without reading any sentence.

Three commands of Aicha end with such a number. The command `check` examines each entry of the folder, where an entry is one thing that a folder may contain: a file, or a folder of files. The command `compile` does the same, then builds the graph of the knowledge and asks the golden questions. And the command `goldens` asks the golden questions alone. The number has three values, and here is a run for each.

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
In words: The program checks a folder with ten things wrong. It refuses the folder, names each refusal with its rule, its file and its line, and the run ends with exit code 2.
:::

The folder `samples/broken` was made with faults, and chapter 3 showed it. Each sign `…` stands for lines that I left out, and two of the ten refusals are printed here. Each refusal stands on one line, in a form that a program can read part by part. The name of the rule comes first, between brackets; after the sign `@` comes the place, a file and a line; then a sentence says what is wrong or what to do. "Rename this file, or move it out" is an instruction that a coding model can carry out.

For a coding model, `exit: 2` means that the folder is refused, so it must stop and repair each fault at the place that its line gives.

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
In words: The program compiles a folder whose entries are all accepted. One golden question is answered differently from what its owner wrote, 500 francs where 450 was written, and the run ends with exit code 1.
:::

This folder is a small shop, made for this demonstration, and its entries are correctly written. The line after "The folder is accepted." counts the graph, the knowledge held by the program as points, called nodes, joined by lines, called edges, as chapter 7 showed. Then one golden question is marked `[DIFFERENT]`: its owner wrote that tea costs 450 francs a box, and the folder now answers 500 francs, because someone changed the price of tea in the knowledge.

For a coding model, `exit: 1` means that every file is correctly written and that two of them say different things. Which of the two is right? The true price of tea is written nowhere in the folder, so the model cannot know it.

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
In words: The program compiles the market's folder. It accepts it, builds a graph of sixteen nodes and eighteen edges, finds each of its nine golden questions answered as written, says that the folder compiles, and the run ends with exit code 0.
:::

Every golden question of the market gets the answer that its owner wrote, the program says "The folder compiles", and the run ends with `exit: 0`.

| The number | What it means | What a coding model does |
|---|---|---|
| 2 | The folder is refused: an entry has a fault. | It repairs each refusal, at the place that the line gives. |
| 1 | The entries are correctly written, and the knowledge disagrees with a golden question. | It stops, and it shows the two sentences to a person. |
| 0 | The folder is accepted, and every golden question gets its answer. | It can say that the work is done. |

Zero is the only number that means "done". A coding model that says "done" after another number gives its own opinion, and nothing more.

## The same checks, as tools

A coding model can run these commands only when its coding program lets it type commands. Aicha offers them in a second way, which needs no command window: as tools, through MCP. The command `aicha serve-tools`, followed by a folder, starts a server, which is a program that waits for messages and answers each one. The coding program starts this server when a session opens, a session being the time during which the model works on one task.

The server offers five tools, and each one runs a command of this book on the folder that the server was started for.

| The tool | The command it runs | What the model reads |
|---|---|---|
| `aicha_check` | `aicha check` | Each entry of the folder, and every refusal with its file, its line and what to do |
| `aicha_compile` | `aicha compile` | The same, then the graph, then the golden questions asked |
| `aicha_goldens` | `aicha goldens` | The golden questions alone: which ones get their written answer, and what the agent answered to the others |
| `aicha_ask` | `aicha ask` | The agent's answer to one question, with the facts under it, their file and their line |
| `aicha_reaches` | `aicha reaches` | What a changed copy of the folder would move, before the copy replaces the folder |

The tool `aicha_ask` takes a question, and `aicha_reaches` takes the place of a changed copy of the folder, a command that chapter 29 shows.

What does a tool answer? Here is the command that the tool `aicha_compile` runs, on the folder that chapter 28 opens: the price board of a market, an invented project whose decisions are written in an Aicha folder.

::: plate What the tool aicha_compile reads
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
In words: The program compiles the folder of the price board's project. It accepts every entry, builds a graph of twenty-nine nodes and forty-five edges, finds each of its ten golden questions answered as written, says that the folder compiles, and the run ends with exit code 0.
:::

When a coding model calls the tool `aicha_compile` on this folder, it receives exactly this text, from its first line to "The folder compiles.", and one line more, which gives the exit code in words. Here are the lines of the program that write that last line.

```file aicha.haro 4073-4081
```

Read them from the top. `tMeans` holds the words that say what the number means, and they are "done" at first. A 1 after a question gives "the agent has no answer", a 1 after the golden questions gives "an answer differs from what a golden question writes", and a 2 gives "refused". The last line sends the answer to the model: `$tHeld`, the text that the command printed and that the program kept, then the words `exit code:`, the number `nExit`, and its meaning between brackets. Its last part, `nExit = 2`, is true for a refusal only, and then the answer is marked as an error.

Why is a refusal an error, and a 1 is not? A refusal is a fault at a place that its line gives, and the model can repair it there. A 1 is a disagreement between the knowledge and the owner's golden question, and the folder does not say which of the two is right, so a 1 comes back as a result for a person to settle.

One more thing matters. The five commands run in the server itself, so a question that a model sends to `aicha_ask` is never typed into a command window, which carries out any command that it is given. Chapter 18 showed that a text can slip instructions to a model; here, no text that a model writes is ever carried out as a command.

## One file of configuration

How does a coding program know that the server exists? The programmer names it in a small file of configuration, which is a file that tells a program how to start and what to use. Here is one, kept with the program in its folder `lessons/coding`.

```file lessons/coding/mcp.json 1-8
```

The file is written in JSON, a format that many programs read: each label is between quotation marks and followed by a colon and its value, and braces group the labels that belong together. Read it from the inside. The label `command` holds `haro`, the runtime of chapter 3, which is the small program that runs a program written in Haro. The label `args`, short for arguments, holds the three words that follow it: the program `aicha.haro`, the command `serve-tools`, and the folder `lessons/priceboard`. The label `aicha` above them names the server, and `mcpServers` holds every server of tools that the coding program starts.

In a command window, the same line is `aicha serve-tools lessons/priceboard`, where the word `aicha` stands for the runtime and the program together. Claude Code, the coding program of the measure that follows, reads such a file at the top of a project, under the name `.mcp.json`.

When a session opens, the server says a few sentences to the model, once. Here they are, in the program.

```file aicha.haro 4015-4018
```

The first line is a comment, a line written for a person who reads the program. The second names this part of the program, `ToolsSaid`, and the last, `end`, closes it. The text between quotation marks is what the model reads, with the name of the folder in the place of `$tToolsFolder`. It says what a golden question is, gives the rule of this chapter, "Before you say that a change is done, call aicha_compile", and gives the three exit codes again, in words.

A model follows these sentences closely. In the measure of the next section, one run of a smaller model read an earlier version, which began "Before you change the folder, copy it, change the copy" (`measure/m1/README.md`, 2 December 2026). That run wrote its copy outside the folder where it was allowed to work. The sentence now asks for a copy "made only where you are allowed to write": the words of a tool are part of what a model does.

## A measure with two models

Does a coding model do better with these tools? The measure that asks this question is named M1. Its question was written down before any run, and so was the rule that would read the result.

The measure has {{n:m1.tasks}} tasks: to build the folder of a school garden from nothing, to write the knowledge of a market whose texts are given, and to record a new decision in the price board's project. Each task comes with a brief, a page that says what to build, and a format sheet, a page that says how a folder is written and how its agent answers. The golden questions that the folder must answer are already in the folder.

The model works in one of two ways. Alone, it has the file tools of its coding program, to read, write, change, find and search files, and no command window, so it cannot run the program. With the tools, it also has the five tools of `aicha serve-tools` on the task's folder. Everything else is the same: the model, the brief, the format sheet, the sentence that starts the run, and the limits on turns and on cost. After each run, the program's `compile` judges the folder that the model left, and the run passes when the command ends with 0.

Two words are needed to read the figures. A turn is one round of a session: the model reads what it has, and then writes its next step, a sentence or a call of a tool. A token is a piece of a word, often a few letters: a model reads and writes text in tokens, and the companies that sell models count the price in tokens.

Here is the rule that would read the result, as it was written before the first run. In it, an arm is one of the two ways of working.

```file measure/m1/README.md 40-42
```

So with the tools, a model must pass more runs, or as many with fewer turns and fewer tokens together, and a public page states a saving only when every task shows it in each of its runs.

The measure was made on {{n:m1.day}}, through Claude Code, with two coding models of the company that makes that program: {{n:m1.model}}, the larger, and {{n:m1.small.model}}, the smaller. The larger made {{n:m1.runs}} runs and the smaller {{n:m1.small.runs}}, half of them with the tools, each task as often in each half.

| The model | The way | Runs that passed | Turns | Tokens in all |
|---|---|---|---|---|
| {{n:m1.model}} | alone | {{n:m1.passed.alone}} | {{n:m1.turns.alone}} | {{n:m1.all.tokens.alone}} |
| {{n:m1.model}} | with the tools | {{n:m1.passed.aicha}} | {{n:m1.turns.aicha}} | {{n:m1.all.tokens.aicha}} |
| {{n:m1.small.model}} | alone | {{n:m1.small.passed.alone}} | {{n:m1.small.turns.alone}} | {{n:m1.small.all.tokens.alone}} |
| {{n:m1.small.model}} | with the tools | {{n:m1.small.passed.aicha}} | {{n:m1.small.turns.aicha}} | {{n:m1.small.all.tokens.aicha}} |

Read the two first rows, for the larger model. Every run passed, in both ways. With the tools, the model took fewer turns and more tokens in all, because the descriptions of the five tools are given to the model again at every turn. The rule asks for fewer turns and fewer tokens together, so by the rule written before the runs, the larger model shows no saving: on these tasks, the format sheet gave it all that it needed.

Then read the two last rows, for the smaller model. With the tools, {{n:m1.small.passed.aicha}} of its runs passed, and alone, {{n:m1.small.passed.alone}}. That is one run more with the tools, and the difference is one run wide: one run, of one task. With the tools, this model also took more turns and more tokens, for about the same cost by the coding program's own estimate: {{n:m1.small.cost.aicha}} US dollars for its runs with the tools, and {{n:m1.small.cost.alone}} for its runs alone. The rule asks for a difference in every task before a page states a saving, so this page states the count, and the count is one run.

## How each run ended

The table counts the runs that passed. The record of each run also says how the run ended, and there the two ways of working differ.

Every run with the tools, with both models, called `aicha_compile` before it said that it was done, and every one of those runs left a folder that compiles. A run alone had only its own reading of the brief and of the format sheet when it said that it was done.

One run alone, with the smaller model, wrote this fact in the garden's knowledge: `mint | is-a | a herb`. The program says the relation `is-a` as the two words "is a", so the name written after it needs no article of its own. The agent of that folder therefore answers "Mint is a a herb.", with the word "a" twice, where the golden question writes "Mint is a herb." The model said that the work was done, and it named another question as the one it was least sure of. After the session, the program's `compile` judged the folder that the model left, and it ended with 1: the run failed.

A model that can call `aicha_compile` would read that 1, with the two sentences under it, before it says anything about its work. This is the use of the tools that the measure shows, run by run: with the tools, the sentence "done" came after the program's verdict, every time.

## The door to the library

Now suppose that your programmers build your product with the Softanza library. A library is a collection of ready-made pieces of program, and this one contains {{n:library.definitions}} definitions. A definition is one named piece of the library, written at one line of one file. Which definition removes the spaces of a text? A large AI model answers such a question from what it remembers, and for a library that few people know yet, it can give a name that does not exist.

So the library has an entrance that was made for AI agents, and I call it the door. The door is a small program with three commands.

| Command of the door | What it does |
|---|---|
| `find` | It looks for the definitions that match a few words. |
| `methods` | It lists the definitions of one class. |
| `run` | It executes a few lines written with the library, and it gives back the result. |

Two words of that table belong to programmers. The library groups its definitions into classes, and a class contains everything that the library can do with one type of thing: `stzString` is the class of texts, which programmers call strings. A definition inside a class is called a method. Behind the door there is an index, a list that a program made from the library itself: it gives every definition with its file and its line, and {{n:library.examples}} examples, each with the result that it produces. The door contains no AI model.

The door is a part of Softanza, the platform under Aicha and around it. Aicha works without it, since the exit codes and the five tools of this chapter need only the program and its runtime. What the door adds is the library itself, its names and its examples, for a project that builds with it.

One folder of this book uses the door: `samples/softanza`, whose agent answers questions about the library. Its owner allowed the door with a small file of the folder that names it, and a folder without that file never uses the door. This folder is not in the download, because it needs the library on the computer. I ask it a beginner's question.

::: plate A question on the library, answered with a definition
```aicha needs=door
> aicha ask samples/softanza "How do I remove the spaces of a string?"
Aicha · softanza
Q: How do I remove the spaces of a string?
A: The Softanza library has stzString  def RemoveSpaces(): Removes every space from the text, in place. (base/string/stzString.…:22883). I found no example of it that I could run.
step: library
exit: 0
```
In words: The agent is asked how to remove the spaces of a string. It answers with the method of the library that does it, on the class of strings, with the sentence that describes it and the file and line where it is defined. It adds that it found no example of it that it could run.
:::

The first line, after the sign `>`, is what I typed: the name of the program, the command `ask`, the place of the folder, and my question. The second line gives the name of the folder's agent, which its owner also called Aicha, and its subject. The answer, after `A:`, contains three things. The first is a name, `RemoveSpaces`, in the class `stzString`; the word `def` before it is the word with which the library begins a definition. The second is the library's own description of the method, after the colon, where "in place" means that the method changes the text itself and makes no copy of it. The third is a place between brackets: a file, and the line 22883, where you can open the definition yourself. In the name of the file, the sign `…` stands for a few characters that I left out. The last sentence says what the agent could not do, and the line `step: library` says that the answer was made through the door.

Some examples of the index stand alone: they are a few lines that need nothing else to run. When a question meets such an example, the agent does one thing more.

::: plate A question answered with an example the agent ran
```aicha needs=door
> aicha ask samples/softanza "How do I reverse a string?"
Aicha · softanza
Q: How do I reverse a string?
A: In the Softanza library, StzStringQ("…").ReverseQ().Content() gives "…". I ran it now. It rests on stzString  def Reverse(): Reverses the order of the characters, in place. (base/string/stzString.…:2962).
step: library
exit: 0
```
In words: The agent is asked how to reverse a string. It answers with one line of the library that makes a string, reverses it and gives its content, with the result that line gave when the agent ran it a moment before, and with the method it rests on and its place.
:::

This answer begins with one line of program, which makes a text, reverses the order of its letters, and gives the result. `StzStringQ` makes the text ready for the methods of the class `stzString`, `ReverseQ` is the method `Reverse` in a form that lets another method follow it, and `Content` gives the text that results. Between the first quotation marks, the sign `…` stands for a word of four letters. After the word `gives`, it stands for the same four letters in the opposite order: this is the result that the computer gave.

"I ran it now" is a fact about the computer: the agent gave the line to the door, the door executed it, and the result is the one that came back at that moment. Every name in the agent's answers is taken from the index, so it invents none. And it runs only the examples that the door gave it, never a line that you type in your question: its owner wrote in the agent's file that it "runs no code that a person gives".

## The door, given to a coding model

Aicha answers a programmer. Does the same door help a coding model that writes whole programs? The authors of the library measured it.

They have a benchmark, which is a fixed list of tasks used to compare results. It contains {{n:bench.tasks}} small programs to write. No person judges the result: each program that the model wrote is run, and what it prints is compared with what was expected. On {{n:bench.day}}, one large AI model received the same {{n:bench.sample}} tasks with each of the helps in the table below.

| What the model was given | Programs that passed, of {{n:bench.sample}} |
|---|---|
| The task alone, answered from memory | {{n:bench.cold}} |
| The library's source, to read | {{n:bench.source}} |
| The door's `find` and `methods` | {{n:bench.door.low}} to {{n:bench.door.high}}, over several runs |
| The door's `find` and `run` | {{n:bench.doorrun}} |

The source of a library is its text, as its programmers wrote it. Read the first line of the table against the last one. From what it remembers, the model fails about one program in three. With the door, and the right to try a line before it answers, {{n:bench.doorrun}} of {{n:bench.sample}} programs pass.

Read the third line too. The same help was given more than once, and its results differ: {{n:bench.door.low}} at the lowest and {{n:bench.door.high}} at the highest. So a difference smaller than that one, between two lines of this table, proves nothing. The table does not say which is better, the source or the door.

And a small AI model, of the size that runs on a laptop? One received {{n:bench.small.tasks}} tasks. It passed {{n:bench.small.cold}} from what it remembers, and {{n:bench.small.door}} with the door. The door gives names and examples, and the reasoning that turns a task into a program stays with the model. This is why this book gives a small model one narrow task, as chapter 15 said.

The door offers its commands to a coding model as Aicha offers its checks, as tools over MCP. A coding model that builds with the library can use both: the door while it writes, and Aicha's tools before it says that it is done.

## What I chose not to do

**I refused "done" without a verdict.** The work is done when the command ends with 0, and at no other number. The first sentences that the server says to a model give this rule.

**I refused a second text for the model.** A tool answers with the command's own text, word for word, and one line more for its exit code. The programmer who types the command and the model that calls the tool read the same sentences.

**I refused to send a model's text to a command window.** The five commands run inside the server. A question that a model sends stays a question, and nothing that a model writes is carried out as a command.

**I refused to mark a disagreement as an error.** A refusal is marked as an error, because the model can repair it at the place that its line gives. A golden question that gets another answer is a result for a person, because the folder does not say which of the two sentences is right.

**I refused the name taken from memory.** A name in an answer about the library comes from the index of the library. When the index has no name for a question, the agent has none to give.

## The tests behind this chapter

A guard is a small program that tests Aicha, and the program has {{n:guards.count}} of them. One guard runs the commands of this chapter as a person does, and it compares the number after `exit:` with the expected one. Another guard plays the part of a coding program: it starts the server, sends it the messages of a session, and checks each answer, from the first sentences of the server to a call of each tool. For `aicha_compile`, it also runs the command in a command window and compares the two texts word for word. A third guard tests the agent that uses the door.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are six of them, each in its own broken copy.

1. In the first copy, `check` ends with exit code 0 on a refused folder.
2. In the second copy, a compilation passes when a golden question is answered differently.
3. In the third copy, a refusal is not marked as an error for the model.
4. In the fourth copy, a command that runs as a tool prints its text among the server's messages, where the coding program expects messages only.
5. In the fifth copy, a tool that does not exist runs the agent.
6. In the sixth copy, a folder whose owner did not allow the door uses it all the same.

A guard noticed each one. On {{n:faults.day}}, every one of the program's {{n:faults.count}} deliberate faults was applied, each in its own copy, and a guard noticed {{n:faults.caught}} of them.

Three measures stand behind the chapter: M1, whose rule and figures are printed above; the benchmark of the library, whose results differ between runs of the same help; and Aicha's own measure of its door. On {{n:door.questions}} questions written as a beginner asks them, the agent answered {{n:door.example}} with an example that it ran and {{n:door.definition}} with a definition and its place, and it said that it had no answer for {{n:door.none}}.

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
| The disagreement | A golden question that gets another answer is printed with both sentences, for a person to settle. |
| The names | Every name in an answer about the library exists in the library. |

## What is built, what is designed

The three exit codes are built, and so is the command `aicha serve-tools`, whose five tools answer in the command's own words and end with the exit code. The door and the agent that answers questions on the library are built. The measure M1 was made with two models: with the larger, every run passed in both ways, and with the smaller, one run more passed with the tools. With both, every run with the tools asked for the program's verdict before it said that the work was done.

One thing is designed, which means that its plan is written and that it is not built. Today the server's first sentences ask the model for the verdict. In the design, the coding program itself asks for it: a hook, which is a small program that the coding program runs at a fixed moment, calls `aicha_compile` before the model may say that the work is done. Chapter 30 places this hook in the way of working of a team.

Next come tasks for M1 that the format sheet does not settle, so that the two ways of working can be told apart with a large model too.

## Try it yourself

Imagine a coding model with the five tools of this chapter, on the folder of the small shop. It is asked to raise the price of tea. It changes one line of the knowledge, calls `aicha_compile`, and reads exit code 1, with the run of this chapter in which tea costs 450 francs and 500 francs.

What does the model do next? Before you read on, choose one of three moves.

1. It says that the work is done.
2. It changes the golden question so that the two files agree, calls `aicha_compile` again, and reads 0.
3. It stops, and it shows the two sentences to the programmer.

The right move is the third. The first move ignores the verdict. The second is the tempting one, and it is the move that this chapter refuses. The golden question is a promise of the owner, and a model that rewrites the promise so that it matches its own change has judged itself.

Now the part that is unfinished. The server reads the folder as it is when a tool is called, so a golden question that the owner wrote and one that the model rewrote a minute before are alike for it. After the second move, `aicha_compile` answers 0. What would you add, so that the programmer sees the second move when it happens? Write your answer in three lines at most. Chapter 29 gives you material for it, with a command that prints every golden question that a change moves, and so does chapter 30, with the record that a team keeps of each piece of work.

You can also run one check of this chapter on your own computer. The download of Aicha, whose address is in the introduction, holds the folder `market`. Type `aicha compile market` in the command window, and read the last lines: they are the text that the tool `aicha_compile` gives a model on that folder, without its line for the exit code. Then write, in a text file, the file of configuration that would start the server on the folder `market`.

The tools of this chapter judge a folder. The next chapter puts a whole software project into one: its decisions, who took each one and when, and the decision that replaced another.
