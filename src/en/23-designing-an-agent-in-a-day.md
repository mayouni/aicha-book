---
id: designing-an-agent-in-a-day
part: 6
number: 23
title: Designing an agent in a day
subject: designing an agent
stage:
  built: "the path from an empty folder to a working agent, in seven stages: the file of the agent, the first facts, the first questions with the words that people use, the prepared questions, the documents, one act with its declaration, and the name of the agent; one command checks each stage; nine folders in four languages follow this path"
  designed: "the same path as a conversation, in which the program asks for each file; a starting folder for one trade, with the form and no fact"
  next: "a first folder written by the people of an organisation, and the hours that it took them"
status: draft
research: research/ch23.md
---

Designing an agent, with Aicha, the AI agent of this book, is a day of writing: a few small text files, in an order that lets you check each one before you begin the next. It is Wise Coding, the practice of chapter 22, followed through one day. In this chapter I follow that order, in seven stages. At each stage I say what is written, and what the agent can do when the stage is passed. For most stages, I run the command that checks the folder. I use two folders that you know: the bakery, which has only the first two files, and the market, which has them all. I end with two files for you to type and to run.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry builds an agent in a week, or in three months, and most of the time goes to putting pieces together.

| The step | What is done |
|---|---|
| A model | A model is chosen, and an account is opened with the company that sells it. |
| The documents | They are gathered, cut into pieces, and prepared so that pieces can be found. |
| The assembly | A set of ready-made programs joins the model, the documents and the tools. |
| The instructions | The texts given to the model are written, and written again. |
| The test | A test is set up, to learn what the agent really does. |

A first demonstration, which is a showing of the agent made to impress, comes early. After it, months of work remain before the organisation takes responsibility for the agent.

## The principle of this chapter

**An agent is designed by writing what the organisation knows, one small file at a time, and each file is judged before the next is written.**

The person who writes these files is the owner of the folder: a person of the organisation, who knows it well. No stage of this chapter needs a programmer.

## Stage one: say who the agent is

The first file declares the agent. Here is the file of the bakery.

```file samples/amina/aicha.zpia 2-10
```

Chapter 19 read such a file word by word. The lines `pia: 3` and `kind: pi` are the same in every folder. The other lines give the agent a name for the computer, one sentence on what it covers, a word on whether its acts can be undone, its language, and the list of what it does not do.

The last part, under `refuses`, is the one that makes an owner stop and think, and that is good. Before one fact is written, the owner has said where the work of the agent ends. It is the first question that I would ask about any project of this kind: what must the agent never do?

## Stage two: write the first facts

The second file is the knowledge: the facts that the organisation knows, each one as a sentence of three parts. Here are three facts of the bakery.

```file samples/amina/knowledge/bakery.zknw 15-17
```

The bakery's file has seventeen facts of this kind. With these two files, the folder is already an agent. The command `compile` checks the whole folder. To compile is to check a thing as a whole before it is used: the program reads all the files, and it builds what it answers from.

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

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `compile`, and the place of the bakery's folder. The second line names the folder. The next two lines say `accepted` for the two files, with what each contains: the knowledge has 17 facts. The line `…` stands for lines that I left out.

Then the program says that the folder is accepted. It builds the graph, which is the form in which it keeps the facts, as chapter 8 showed: a node is a name, and an edge is a fact. And it ends with a remark: the folder has no golden question. A golden question is a question that the owner prepares, with the exact answer that it must get. This remark announces stage four. The last line, `exit: 0`, is a number for a program that uses Aicha: 0 means that all went well.

Two commands examine a folder. The command `check` examines its files. The command `compile` does the same, and it also builds the graph and asks the golden questions.

Now I ask a question, with the command `ask`.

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

The second line gives the name of the agent and its subject, the bakery. The line `A:` is the answer, and under `why:` come the two facts from which it is made, with their file and their lines: 15 and 16, the first two lines that you read above. The word `knowledge` after `step:` means that the answer was found in the facts.

This is the important moment of the day. The owner wrote two lines a few minutes ago, and the agent says them back as an answer, with the numbers of the lines. From this moment, the owner knows what the work is: to write more lines.

How do you choose the first facts? Write the ten questions that people ask the organisation most often, and then the facts that answer them. Give a law to a relation when a question needs it. A law is a rule on a relation, and chapter 6 presented the three laws. Here are the laws of the bakery.

```file samples/amina/knowledge/bakery.zknw 5-8
```

The word `ontology` opens the list of the laws. The first law gives `transitive` to the relation `is-part-of`. It means: when the bakery is part of the market, and the market is part of the village, the bakery is part of the village too. With this one line, the agent answers that question. The second law, `symmetric`, means: when the bakery is next to the well, the well is next to the bakery. The third, `unique`, means: a thing has one price.

## Stage three: ask as people ask

Now ask a question as a customer would ask it, and read what the agent does.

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

The price is in the answer, with three other things. Why? The agent read the name "bread", and it read no relation. A relation is the middle part of a fact, such as `costs`. The words "how much" are not in this folder. So it gave every fact that it has about bread. It does this when a person names a thing and asks nothing that the program can read.

The repair is the third file, `lexicon/says.txt`. It is the lexicon of chapter 9: the file of the words that people use. The bakery's folder has none. The market's folder has one, with this line: `price | how much = costs`. It reads: when a person says "price" or "how much", understand the relation `costs`. Here is a question of the same form at the market.

::: plate A question of the same form, in a folder that has a lexicon
```aicha
> aicha ask samples/market "How much is indigo cloth?"
Kadi · market
Q: How much is indigo cloth?
A: Indigo cloth costs 4000 francs a length.
why:
  - indigo cloth | costs | 4000 francs a length   (knowledge/market.zknw, line 23)
step: knowledge
exit: 0
```
In words: The market's agent is asked how much indigo cloth is. It reads "how much" as the relation "costs", and answers with the one fact that gives the price.
:::

This time the answer is one fact: the price, and nothing else.

An owner writes the lexicon in exactly this way: by asking questions as people ask them, and by adding a line each time the agent read less than was said.

## Stage four: write the questions down

The program asked for golden questions, and now the folder has answers that are worth keeping. The owner copies each good exchange into a file: the question, and the answer that it must get, letter by letter. Here are the first two of the market.

```file samples/market/goldens/market.txt 2-6
```

From this stage, the folder is under test. After each later change, a fact that is corrected or a word that is added, the owner types one command: `compile`. Here it is, at the market.

::: plate The command that an owner types after each change
```aicha
> aicha compile samples/market
Aicha folder: samples/market
…
The folder is accepted.
The knowledge compiles into a graph: 16 nodes, 18 edges, 8 relations, 4 laws.
The golden questions are asked: 9, as written: 9, different: 0.
The folder compiles.
exit: 0
```
In words: The program compiles the market's folder. It accepts it, builds the graph, asks the nine golden questions, finds each answered as written, and says that the folder compiles.
:::

The line about the golden questions is the one to read: nine questions were asked, nine received the written answer, and none received another answer. So the nine things that worked before the change still work.

I put this stage fourth, and not last, on purpose: the golden questions are what makes the rest of the day go fast.

## Stage five: add the documents of the organisation

The rules, the notices and the procedures of the organisation go into the part of the folder named `texts/`, as ordinary text, with one paragraph for each rule. You do not turn the documents into facts: you copy them as they are. When no fact answers a question, the agent quotes a paragraph whole, as chapter 10 showed. Here is such an answer, at the market.

::: plate An answer that quotes a document of the organisation
```aicha
> aicha ask samples/market "What happens when a weight is short?"
Kadi · market
Q: What happens when a weight is short?
A: I found this in "The rules of the market of Zindara Village" (texts/market-rules.txt, line 9): A buyer who finds a weight short brings it to the market's keeper the same day. The keeper weighs it again in front of both.
not read: 'happens'
step: text
exit: 0
```
In words: The market's agent is asked what happens when a weight is short. It quotes a paragraph of the market's rules whole, with the title of the document, its file and its line.
:::

The agent says where it found the paragraph, and it quotes it as it was written. The word `text` after `step:` means that the answer is a quotation. The line `not read:` gives a word of the question that the program did not read.

This stage takes the time that is needed to turn the documents of the organisation into clean text, and no more. The command that checks it is the same as before, `compile`, and it is the same for the two stages that follow.

## Stage six: one act, and its declaration

An act is something that the agent does for the organisation, such as noting a price. If the agent must write anything, the owner writes two files, which chapters 18 and 19 read. The first is the conversation of the act: the questions that the agent asks, and the facts that it writes. It has seven lines. The second is called a skill: a short file that declares the act. Here is the skill of the market.

```file samples/market/skills/note-a-price.zpia
```

It names the act, says what it covers, and says that what it wrote can be taken back.

One act is enough for a first day. The rule of chapter 18 comes with it at no cost: the agent writes nothing before a person answers yes. And an agent that notes one thing well teaches an organisation more than an agent that is said to do ten.

## Stage seven: the name of the agent

The last file gives the agent the name that people read, and its greeting. It is the persona, and here is the market's.

```file samples/market/persona/persona.txt 2-5
```

With these four lines, the agent of the market is called Kadi. For an organisation whose language is not English, this stage also includes the two files of chapter 13: the words that the agent reads, and the sentences that it says.

I put this stage last, although it is the one that an owner most wants to do first. A name that is given last goes to an agent that the owner has already heard answer.

## The day, counted

At the end, the folder of the market has eleven files, and about a hundred lines. The command `check` counts what they contain.

| What the folder contains | The count |
|---|---|
| Facts | 18 |
| Laws | 4 |
| Words of the lexicon, read as words of the knowledge | 9 |
| Paragraphs of documents | 6 |
| Acts | 1 |
| Golden questions | 9 |

This is why I say a day. A person who knows the organisation writes a hundred lines of this kind in a day. A larger organisation writes more facts, and the seven stages stay the same.

The folders of this book follow this path: nine of them, in four languages. How many hours a first folder takes the people of an organisation, each organisation will measure for itself.

## What I chose not to do

**I refused the program that writes the folder.** A tool that writes a folder from a description would give the owner a folder that the owner did not write. The value of the day is that every line was a decision.

**I refused a ready-made file of facts.** A starting file of "usual facts for a shop" fills a folder with sentences that are true of no shop in particular. A starting folder that gives the form, and no fact, is designed: its plan is written, and it is not built.

**I refused to hide the order.** The stages could be done in any order, and the check would accept the result. I give an order because the fourth stage protects the last three.

**I refused to show more than the agent does.** At every stage of this chapter, the agent is small and correct. At no stage does it seem to do more than it does.

## The tests behind this chapter

Each stage has its command, and each command is tested by guards. A guard is a small program that tests Aicha. The folders of this chapter are a test too: every run above is the program's own answer.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha |
|---|---|---|
| The first demonstration | A model with a text of instructions shows something impressive in one hour. | The first hour gives two files and one answer. |
| Many subjects on the first day | Its agent speaks about everything that is in the documents that it received. | The agent speaks about what was written. On the first morning, that is seventeen facts. |
| Tools | Ready-made programs join an agent to the systems that an organisation already uses. | The agent answers, and notes facts in its folder. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| From the first answer to an agent that an organisation accepts | The distance is short, because each stage was correct when it was passed. |
| Who can do the work | A person who knows the organisation |
| The last hour of the day | The owner reads the folder, and finds nothing in it that the owner did not put there. |

## What is built, what is designed

The path has seven stages, and one command checks each of them.

Two things are designed, which means that their plan is written and that they are not built. The first is the same path as a conversation, in which the program asks for each file. The second is a starting folder for one trade, with the form and no fact.

## Try it yourself

You will now do stage one and stage two yourself, and run them. Here is a folder of two files that you can type exactly: an evening class, in a library. In the book, this folder is at the place `lessons/class`. On your computer, it will be a folder named `class`.

**The first file** is named `aicha.zpia`. These eight lines are the whole file.

```file lessons/class/aicha.zpia 2-9
```

The lines `pia: 3` and `kind: pi` are the same in every folder: copy them as they are. The line `reversibility: reversible` is right for an agent that only answers.

**The second file** is named `class.zknw`, and it goes into a folder named `knowledge`.

```file lessons/class/knowledge/class.zknw
```

The first line gives a name to the knowledge. Under the word `ontology` comes one law: `costs | unique` says that a thing has one price. Under the word `facts` come five facts, each in three parts. The spaces at the beginning of a line do not count: you can leave them out. The bar `|` is one key of the keyboard. Its place depends on the keyboard, and if you do not find it, copy it from this page.

**Where to type them.** In the folder of your download, beside the folder `market`, create a folder named `class`, and put the first file in it. Inside `class`, create a folder named `knowledge`, and put the second file in it. Write the two files with a program for plain text, such as Notepad. One caution: Notepad adds `.txt` to the name of a file, and Windows often hides that ending. When you save each of the two files, choose "All files" in the list of types, so that the names are exactly `aicha.zpia` and `class.zknw`.

**The check.** Open the command window, as chapter 1 showed: in the File Explorer of Windows, open the folder of your download, type `cmd` in the address bar at the top, and press Enter. Then type `aicha check class`. Here is the answer of the program about this folder.

::: plate For you: the check of a folder of two files
```aicha
> aicha check lessons/class
Aicha folder: lessons/class
  aicha.zpia     accepted  class-guide, kind pi, refuses 2 things
  knowledge/     accepted  files: 1, facts: 5, laws: 1, sources: 0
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
In words: The program checks a folder of two files. It accepts the agent's file and the knowledge, with five facts and one law, finds every other part absent, and accepts the folder.
:::

On your screen, the name of the folder is `class`, and the rest is the same. The two files are `accepted`. The ten other parts of a folder are `absent`: you did not write them, and the folder does not need them.

If the program refuses your folder, read the refusal: it names the file and the line, and it says what to write. Here is one case. If Notepad saved your first file as `aicha.zpia.txt`, the program says: "the folder has no aicha.zpia: create this file, which describes the agent."

**The first question.** Type `aicha ask class "Who teaches the evening class?"`.

::: plate For you: the first answer of your folder
```aicha
> aicha ask lessons/class "Who teaches the evening class?"
Class-guide · class
Q: Who teaches the evening class?
A: Salma teaches the evening class.
why:
  - salma | teaches | the evening class   (knowledge/class.zknw, line 7)
step: knowledge
exit: 0
```
In words: The agent of the evening class is asked who teaches it. It answers that Salma teaches the evening class, with the fact and its line.
:::

The agent answers with the fact that you typed, and with its line. After this first question, you will find a new folder named `transcripts` inside `class`: the agent keeps there the record of the questions and of their answers.

**Now your own organisation.** Make a copy of the folder `class`, give the copy another name, and change its two files for an organisation that you know well: a shop, a class, an office. You choose the words of your relations yourself, and a relation of several words is written with hyphens, as `meets-on`. Write your facts in English for this exercise: chapter 13 showed what a folder in another language needs. Give your agent a name in small letters, one sentence of coverage, and two things that it does not do. The second thing is harder to find than the first. Then take a sheet of paper. Write the five questions that people ask your organisation most often, and under each one the fact that answers it, in three parts. The questions stay on the paper, and only the facts go into the file. Check the folder, and ask your five questions. Your folder has no lexicon, so ask with the words of your facts: each name as you wrote it, and each relation as you wrote it.

What did you find? Here is what I expect. Your five questions needed more than five facts. Two of them used the same relation. And one of them needed a law.

One more test, which no program can do for you. Read your facts aloud, as the agent will say them. Do they sound like your organisation? If a fact reads wrongly aloud, it is written wrongly, and the check will not tell you so.

The next chapter shows what a person sees and does in a conversation with an agent, and the one after it gives the agent an ear, an eye, a voice and a page.
