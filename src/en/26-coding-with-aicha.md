---
id: coding-with-aicha
part: 7
number: 26
title: Coding with Aicha
subject: coding
stage:
  built: "three commands that check a folder, each ending with a number that a program reads; an agent that answers questions about the Softanza library with a definition and its place, or with an example that it ran; the library's entrance for AI agents, measured with a large model and with a small one; Takamba, a way of working for a team of people and AI agents, in daily use"
  designed: "a change given to the program as a small step with its description, and shown with what it causes before the file is changed; Aicha's own questions offered to other coding agents as tools"
  next: "a coding agent that writes a whole Aicha folder from an organisation's documents, checked by the three commands from its first file to its last"
status: draft
research: research/ch26.md
---

Coding means writing programs, and a programmer is a person who writes them. A project meets AI on two days: the day when it is built, and the day when it runs. This chapter is about the first day, with Aicha, the AI agent of this book. I start from the two ways in which programs are written with AI today. I show what Aicha asks of a programmer in their place, in five changes. I show an agent that answers questions about the Softanza library, and that gives a proof with each answer: the place of a definition, or the result of a run. I show three commands that check the work of any AI agent that writes files. And I end with two ways to work: alone, or in a team that uses Takamba.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry writes programs with AI in two ways.

In the first way, the programmer still writes the program line by line. An AI model completes a line, proposes the next ones, and explains an error. The programmer has read every line of the program.

The second way is called vibe coding, and chapter 22 presented it. The programmer describes what is wanted in a few sentences. A large AI model writes the whole program, and the programmer runs it and keeps what seems to work. It is fast, and it is a good way to make a prototype, which is a first version made to try an idea.

Its cost comes later, in three forms. First, nobody read the program: the model wrote it, and the programmer only ran it. Second, the model invents names. A library is a collection of ready-made pieces of program, and each piece has a name. When the model uses a library that it has seen little of, it writes names that sound right and that the library does not contain. Third, a change is hard to review. It is shown as the difference between two texts, hundreds of lines at a time, to a person who wrote none of them.

## The principle of this chapter

**With Aicha you code by writing down what must be true, and every proposed change is judged before it is applied.**

Here is what that sentence means. What must be true is written in the folder of the agent, as text: the facts that the organisation knows, and the questions that must always get the same answer. The owner makes a change in a file of that folder, and then runs a command, which accepts the folder or refuses it. A refused folder answers nobody. So the word "applied" has a precise meaning here: a change is judged before any person receives an answer that rests on it.

Chapter 22 named this practice Wise Coding, and it gave its rule: the program asks for what it needs, and it refuses what it cannot accept. This chapter shows what that rule changes in the day of a programmer.

## Five changes in your work

If you choose Aicha, your work changes in five ways. None of the five is new in this book: each one had its chapter.

| | The usual work | The work with Aicha | Where this book showed it |
|---|---|---|---|
| 1 | You write a program that computes each answer. | You write what the organisation knows, as facts of three parts in a text file. The program finds the answers. | Part II |
| 2 | You write one condition after another: if this is true, do that. | You state a rule once, and the program applies it everywhere. | Chapters 6, 7 and 19 |
| 3 | You build the screens. | You describe in a short text what a person sees, and a tool checks that text before a person sees the screen. | Chapter 20 |
| 4 | Your program calls a service: a program on the computer of another company, which it reaches through the internet. | The agent, its knowledge and its AI model, when it has one, are files on a computer of the organisation. | Chapters 20 and 21 |
| 5 | You rewrite a part of the program. | You make one small change at a time: one fact added, one price replaced, one word given a meaning. A command then shows what the change causes. | This chapter |

The first change has a name among programmers: knowledge engineering. It is the work of writing down what an organisation knows, in a form that a program can use.

The second change needs an example, and this book gave three kinds of rule. A rule can be a law on a relation, such as "a product has one price". It can be a line in the list of what the agent does not do, which its owner writes. And it can be a golden question: a question that the owner wrote in advance, with the exact answer that it must always get.

For the third and the fourth change, Softanza offers two tools, and chapter 20 showed both. Softanza is a set of tools for building software. Aicha is used without it, as chapter 4 showed, and a project takes each tool on the day when it needs it. Zayn checks the description of a screen. Harobanda describes a whole computer in one file. And an agent that is made of files on the organisation's own computer works without the internet.

The fifth change is the newest. A small change is easier to judge than a rewritten program, because a command can show what the change causes. A later section of this chapter shows it: one price changes, and one golden question no longer gets its answer. Another AYOUNI book, Refinement-Oriented Programming, is about this idea.

So five things changed: the knowledge, the rules, the screens, the place where the agent runs, and the size of a change. You did not change. You still design and you still decide, and the agent still asks before it acts.

## An agent that knows the Softanza library

One of the tools of Softanza is its library. Suppose that your programmers build your product with it. The library is large: it contains {{n:library.definitions}} definitions. A definition is one named piece of the library, written at one line of one file. Which definition removes the spaces of a text? A large AI model answers such a question from what it remembers. For a library that few people know yet, it can give a name that does not exist.

So the library has an entrance that was made for AI agents, and I call it the door. The door is a small program with three commands.

| Command of the door | What it does |
|---|---|
| `find` | It looks for the definitions that match a few words. |
| `methods` | It lists the definitions of one class. |
| `run` | It executes a few lines written with the library, and it gives back the result. |

Two words of that table belong to programmers. The library groups its definitions into classes. A class contains everything that the library can do with one type of thing: `stzString` is the class of texts, and programmers call a text a string. A definition inside a class is called a method.

Behind the door there is an index: a list that a program made from the library itself. The index gives every definition, with the file and the line where it is written. It also gives {{n:library.examples}} examples, each with the result that it produces. The door contains no AI model.

One folder of this book uses the door: `samples/softanza`, whose agent answers questions about the library. Its owner allowed the door, with a small file of the folder that names it: a folder without that file never uses the door. This folder is not in the download of chapter 1, because it needs the library on the computer. I ask it a beginner's question.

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

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `ask`, the place of the folder, and my question. The second line gives the name of the agent and its subject. The line `Q:` repeats the question, and the line `A:` is the answer.

The answer contains three things. The first is a name: `RemoveSpaces`, in the class `stzString`. The word `def` before the name is the word with which the library begins a definition. The second is the sentence after the colon, which is the library's own description of the method: it removes every space from the text. The words "in place" mean that the method changes the text itself, and makes no copy of it. The third is a place, between brackets: a file, and the line 22883, where you can open the definition yourself. In the name of the file, the sign `…` stands for a few characters that I left out.

Then comes one more sentence: "I found no example of it that I could run." The agent says what it did, and it also says what it did not do.

The line `step: library` says how the answer was made: through the door of the library. And `exit: 0` is a number for programs, where 0 means that an answer was given.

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

This answer begins with one line of program: `StzStringQ("…").ReverseQ().Content()`. That line makes a text, reverses the order of its letters, and gives the result. Between the first quotation marks, the sign `…` stands for a word of four letters. After the word `gives`, it stands for the same four letters in the opposite order: this is the result that the computer gave.

Two names of this line end with the letter Q, and both are names of the library. `StzStringQ` takes a text and makes it ready for the methods of the class `stzString`. `ReverseQ` is the method `Reverse`, in a form that lets another method follow it on the same line. A dot joins each method to the next one, and the last method, `Content`, gives the text that results.

Then comes the sentence "I ran it now." It is a fact about the computer. The agent gave the line to the door, the door executed it, and the result in the answer is the one that came back at that moment. The end of the answer names the method that the example uses, `Reverse`, with its description and its place.

Can the agent invent a name? No. Every name in its answers is taken from the index, and every result in its answers was computed during the run. Can it run a line of program that you type in your question? No. It runs only the examples that the door gave it. The owner of this folder wrote it in the agent's file, in the list of what the agent does not do: it "runs no code that a person gives".

## The door, given to a model that writes programs

Aicha answers a programmer. Does the same door help an AI model that writes whole programs? The authors of the library measured it.

They have a benchmark, which is a fixed list of tasks used to compare results. It contains {{n:bench.tasks}} small programs to write. No person judges the result. Each program that the model wrote is run, and what it prints is compared with what was expected. On {{n:bench.day}}, one large AI model received {{n:bench.sample}} of these tasks four times, each time with a different help.

| What the model was given | Programs that passed, of {{n:bench.sample}} |
|---|---|
| The task alone, answered from memory | {{n:bench.cold}} |
| The library's source, to read | {{n:bench.source}} |
| The door's `find` and `methods` | {{n:bench.door.low}} to {{n:bench.door.high}}, over three runs |
| The door's `find` and `run` | {{n:bench.doorrun}} |

The source of a library is its text, as its programmers wrote it. Read the first line of the table against the last one. From what it remembers, the model fails about one program in three. With the door, and the right to try a line before it answers, {{n:bench.doorrun}} of {{n:bench.sample}} programs pass.

Read the third line too. The same help was tried three times, and the three results differ: the lowest and the highest are ten programs apart. So a difference of less than ten between two lines of this table proves nothing. The table does not say which is better, the source or the door.

And a small AI model, of the size that runs on a laptop? One received {{n:bench.small.tasks}} tasks. It passed {{n:bench.small.cold}} from what it remembers, and {{n:bench.small.door}} with the door. The door gives names and examples. It does not give the reasoning that turns a task into a program. This is the reason why this book gives a small model one narrow task, as chapter 15 said. It leaves the writing of programs to a person, or to a large model that uses the door.

So here is the place of Aicha on the day when you build with the Softanza library. Aicha does not write your program. It tells you what the library contains, with the place of each definition and with results that were computed. And the door gives the same to any AI agent that writes for you.

## Three numbers that judge a coding agent

Now leave Softanza aside. Suppose that you build with another programming language, and with the coding agent that you prefer. A programming language is the language in which a program is written. A coding agent is an AI agent that writes programs and files. Aicha gives it something that it lacks: a verdict that does not come from itself.

A coding agent can write an Aicha folder: the agent's file, the knowledge, the golden questions. How does it know that the folder has no fault? It runs a command, and it reads the number at the end. Programmers call that number an exit code, and this book prints it after the word `exit:`. A program reads it without reading any sentence.

Three commands of Aicha end with such a number. The command `check` examines each entry of the folder. An entry is one thing that a folder may contain: a file, or a folder of files. The command `compile` does the same, then builds the graph of the knowledge and asks the golden questions. And the command `goldens` asks the golden questions alone. The number has three values, and here is a run for each.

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

The folder `samples/broken` was made with faults, and chapter 3 showed it. Each sign `…` stands for lines that I left out. The line `Refusals: 10` gives the count, and two of the ten refusals are printed here.

Each refusal stands on one line, in a form that a program can take apart. The name of the rule is between brackets, before the sign `@`. The place comes after the `@`: a file, and a line when there is one. Then a sentence says what is wrong, or what to do. "Rename this file, or move it out" is an instruction, and a coding agent can carry it out.

The run ends with `exit: 2`. For a coding agent, 2 means: the folder is refused, so stop and repair it.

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

This folder is a small shop, and I made it for this demonstration. Its entries are correctly written, and the program says so: "The folder is accepted." The next line counts the graph. A graph is the knowledge seen as points and links: each name is a node, and each fact is an edge between two nodes, as chapter 8 showed.

Then one golden question is marked `[DIFFERENT]`. Its owner wrote that tea costs 450 francs a box, and the folder now answers 500 francs. Someone changed the price of tea in the knowledge. The command shows what that change causes. One question no longer gets the answer that its owner wrote, at line 4 of the file of golden questions, and the two sentences are printed one under the other.

The run ends with `exit: 1`. For a coding agent, 1 means: every file is correctly written, and two of them say different things. Look at this run once more. It is the fifth change of this chapter, at a small size: a change that is seen through what it causes.

::: plate Exit code 0: the folder compiles
```aicha
> aicha compile samples/market
…
The folder is accepted.
The knowledge compiles into a graph: 16 nodes, 18 edges, 8 relations, 4 laws.
…
exit: 0
```
In words: The program compiles the market's folder. It accepts it, builds a graph of sixteen nodes and eighteen edges, asks the golden questions, and the run ends with exit code 0.
:::

The market's folder is accepted, its graph is built, and every golden question gets the answer that its owner wrote. The run ends with `exit: 0`.

| Number | What it means | What a coding agent does |
|---|---|---|
| 2 | The folder is refused: an entry has a fault. | It repairs each refusal, at the place that the line gives. |
| 1 | The entries are correctly written, and the knowledge disagrees with a golden question. | It stops, and it shows the two sentences to a person. |
| 0 | The folder is accepted, and every golden question gets its answer. | It can say that the work is done. |

Zero is the only number that means "done". A coding agent that says "done" after another number gives its own opinion, and nothing more.

## Alone, or in a team with Takamba

You can do all of this alone, with a text editor and a command window, which is the window in which commands are typed: one person, one folder, three commands. A text editor is a program in which you type plain text, such as Notepad. Chapter 23 built an agent in one day in this way.

A team is different. Put five programmers and twelve coding agents on one product, and new questions appear. Who does which part? How does work pass from one to the next? Where is a decision written, so that the next agent does not decide it a second time?

A set of rules and files that answers these questions is called a harness. Softanza has one, and its name is Takamba.

Takamba is a music and a dance of the Songhai and Tuareg peoples of Niger and Mali, and its name is traditionally explained as "take the hand". The harness has this name for what it does: it passes a task from one working session to the next. A working session is one person, or one AI agent, at work on one part of the product. Each session has its own part. Each passing of work is written down, and a decision is written with its date. All of this is done with ordinary files and with Git, a common program that keeps every version of a set of files. There is no other software to learn.

| | Alone, with a text editor | In a team, with Takamba |
|---|---|---|
| Who works | One person, or a few | Several people and several AI agents |
| Where a decision is written | In the folder: the agent's file and the golden questions | In the folder, and in a written record of every passing of work |
| What checks the work | The three commands | The three commands, and the rules of Takamba |

Takamba is in daily use: the tools of Softanza are built in this way.

## What I chose not to do

**I refused the program that nobody read.** What an organisation knows is written as sentences that its own people can read. And a command shows what a change causes.

**I refused the name taken from memory.** A name in an answer about the library comes from the index of the library. When the index has no name for a question, the agent has none to give.

**I refused the result that was not computed.** After the word "gives", an answer prints what the computer gave during the run. When no example could be run, the answer says so.

**I refused "done" without a verdict.** The work is done when the command ends with 0, and at no other number.

**I refused to run a person's code.** The agent runs examples of the library that the door gave it, and nothing else. A line of program that a person types in a question stays a line of text.

## The tests behind this chapter

A guard is a small program that tests Aicha. One guard runs the commands of this chapter as a person does, and it compares the number after `exit:` with the expected one. Another guard tests the agent that uses the door.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are five of them, each in its own broken copy.

1. In the first copy, a folder whose owner did not allow the door uses it all the same.
2. In the second copy, the agent prints the result that is written beside an example in the index, without running the example.
3. In the third copy, an example that does not stand alone is run.
4. In the fourth copy, the agent finds a definition, and it gives as its answer an example that uses a different definition.
5. In the fifth copy, a folder that disagrees with a golden question is said to compile.

A guard noticed each one.

Two measures stand behind the sections on the library. The first is the benchmark, which the authors of the library ran on {{n:bench.day}}. Here is exactly what was measured: one large model, {{n:bench.sample}} tasks, and ten programs of difference between three runs of the same help. The second is Aicha's own. On {{n:door.questions}} questions written as a beginner asks them, the agent answered {{n:door.example}} with an example that it ran and {{n:door.definition}} with a definition and its place. It gave no answer to {{n:door.none}}.

## Where the usual way is better

The AI industry does two things better.

| | The AI industry | Aicha |
|---|---|---|
| Writing programs | A large AI model writes a whole program in a minute, in any programming language. | Aicha writes no program. |
| Tools | Its coding agents work inside the editors that programmers already use, and they are connected to many other tools. | Aicha is a command in a command window. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| Names | Every name in an answer about the library exists in the library. |
| Results | Every result in an answer was computed during the run. |
| The verdict | It is a number that a program reads, and it does not come from the agent that did the work. |
| What the work becomes | Knowledge and rules that the people of the organisation can read, where they had a program that only programmers could read. |

## What is built, what is designed

The three commands and their numbers are built. So is the agent that answers questions about the Softanza library, and so is the door. Takamba is in daily use. Aicha answers and checks. The writing of a program stays with you, or with a large model to which you give the door.

One thing is designed, which means that its plan is written and that it is not built. Today, you make a change in a file, and the command then judges the folder, before the agent is used again. In the design, you give the change to the program as a small step with its description, such as "replace this price". The program then shows what the step causes, before the file is changed.

## Try it yourself

Imagine that you wrote a short program. It starts a coding agent, it waits until the agent has finished, and then it runs a command on the folder and reads its number. One day, the coding agent is asked to raise the price of tea. It changes one line of the knowledge, and it says "done". Your program runs `aicha compile` on the folder. It gets the number 1, with the run of this chapter in which tea costs 450 francs and 500 francs.

What does your program do next? Before you read on, choose one of three moves.

1. It accepts the word of the coding agent.
2. It tells the coding agent to change the golden question, so that the two files agree.
3. It stops, and it shows the disagreement to a person.

The right move is the third. The first move ignores the verdict. The second is the tempting one, and this book was written against it. The golden question is a promise of the owner. A coding agent that rewrites the promise so that it matches its own change has judged itself.

Now the part that I leave to you. The command cannot know which sentence is right, 450 or 500: the true price of tea is not in the folder. A person of the organisation decides. The folder is corrected on one side, and the next run of the command ends with 0.

What does your program print for that person? Write its message on paper, in three lines at most. And in your organisation, who is that person?

You can also run one command of this chapter yourself. The folder of the small shop is not in the download of chapter 1, and the market's folder is, at the place `market`. Type `aicha compile market`, and read the last lines of the answer.

The next chapter is about the second day, the day when the project runs: Aicha inside your product.
