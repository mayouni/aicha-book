---
id: what-the-measures-say
part: 10
number: 38
title: What the measures say
subject: measures
stage:
  built: "every figure of this book in one place, each with the day when it was obtained, the way it was obtained, and the limit of what it says; a program that reads each figure in the program's own record and stops when one is missing"
  designed: "the same figures obtained by an organisation on its own computer, with its own folder and its own people; a figure for each claim of this book that rests on a design today"
  next: "a second edition of this page, in which the column of limits is shorter because other people have measured"
status: draft
research: research/ch38.md
---

This chapter puts every measure of Aicha on one page. Three other measures of this book concern other programs, and they stay in their chapters: the benchmark of the Softanza library in chapter 27, the test of the four protections in chapter 32, and the test of the robot's project in chapter 33. Aicha, the AI agent of this book, answers from a folder of text files, and it prints under each answer the fact and the line of the file where that fact is written. A measure owes the same: for each figure I give how it was obtained, and where it stops being true. Three words come back in every table. A guard is a small program that tests Aicha. A deliberate fault is a small change that breaks a copy of the program on purpose, to see whether a guard notices. And a design is a thing whose plan is written and that is not built. If you came directly to this chapter, you find here the whole evidence of the book. If you read the chapters before, you find nothing new, and this is intended: no figure was kept for the end.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry reports on its agents with rates and with ranks. A rate is a share of a public list of questions that a system answered well. A rank is a place in a table of systems, which changes every month. The judge is often another model.

These figures are large, and they let a reader compare one system with another. What they say about the questions of one organisation is left to that organisation.

## The principle of this chapter

**The figures of this book are of three kinds, what the program holds, what its guards and deliberate faults prove, and what one machine measured on one day; each is printed with its method and the limit of what it shows, and a claim that has no figure is presented as a design, which is planned and not built.**

Every figure of the tables below is read from the program of Aicha, or from the record of the measures. A program counts what can be counted in the program: its lines, its guards, its faults. The measures were recorded in one file, each with its day and its computer: {{n:measures.day}}, on {{n:measures.machine}}. When a figure cannot be read, the book cannot be produced.

## One figure that you can obtain yourself

Before the tables, here is one figure with its run. A golden question is a question that the owner of a folder wrote in advance, with the exact answer that it must get. The command `goldens` asks every golden question of a folder, and here are those of the market, a folder of this book.

::: plate The golden questions of the market
```aicha
> aicha goldens samples/market
  [AS WRITTEN] Who runs the spice stall?
  [AS WRITTEN] What does the cloth stall sell?
  [AS WRITTEN] Is the bakery part of Zindara Village?
  [AS WRITTEN] When does the market open?
  [AS WRITTEN] What is the price of indigo cloth?
  [AS WRITTEN] Who keeps the bread stall?
  [AS WRITTEN] What happens when a weight is short?
  [AS WRITTEN] Where does the waste go?
  [AS WRITTEN] What is the weather today?
Golden questions: 9, as written: 9, different: 0
exit: 0
```
In words: The program asks the market's nine golden questions and finds each answered as written, the last one being a question that the market's agent must refuse.
:::

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `goldens`, and the place of the market's folder. Each of the nine lines that follow is one golden question, and the words `[AS WRITTEN]` mean that the agent gave exactly the answer that the owner wrote. The next line counts: 9 questions, 9 as written, 0 different. The last line, `exit: 0`, is a number for programs, where 0 means that every answer is as written.

Look at the ninth question. The market knows nothing about the weather, so the answer that its owner wrote is a refusal. A golden question can verify a refusal as it verifies an answer.

This figure, 9 of 9, has the three things that every row of this chapter has. The figure is 9 of 9. It was obtained by one command, on one folder. And it stops here: the owner who wrote the questions also wrote the facts. You can obtain it yourself with the download of chapter 1: type `aicha goldens market`. In the download, the folder of the market is beside the program, so its place is `market`.

## The program

A runtime is the program that runs another program: here, the one file that runs Aicha. A folder compiles when the program accepts it and when each of its golden questions gets its written answer, as chapter 7 showed.

| The figure | How it was obtained | Where it stops |
|---|---|---|
| The program has {{n:program.lines}} lines and {{n:program.bytes}} bytes. | They were counted in the one file of the program. | A count of lines says nothing about the quality of the program. |
| The runtime has {{n:runtime.megabytes}} megabytes, in its version {{n:runtime.version}}. | It is the size of the one file that runs the program. | The size says nothing about what the runtime can do. |
| {{n:folders.count}} folders compile, in four languages. | Each one is compiled when this book is produced. | The author of the program wrote all of them. |

## The guards and the faults

A guard is a small program that tests Aicha, and an assertion is one comparison that a guard makes. A deliberate fault is a small change that breaks a copy of the program on purpose, to see whether a guard notices. Chapter 36 presented both.

| The figure | How it was obtained | Where it stops |
|---|---|---|
| {{n:guards.count}} guards make {{n:guards.assertions}} assertions, and all pass. | Every guard was run on the program, in about {{n:guards.seconds}} seconds for all of them. | A guard proves that the program does what the guard says. It does not show that the guards expect enough: the next row tests this. |
| Of {{n:faults.count}} deliberate faults, {{n:faults.caught}} were caught. | Each fault was applied alone to a copy, and the guards were run on that copy. | The faults are those that their author could imagine. |
| Of {{n:golden.questions}} golden questions, {{n:golden.as-written}} are answered as written. | Each one is asked at every compilation, and its answer is compared letter by letter. | The questions and the folders have one author. |

The guards and the faults were run again on {{n:faults.day}}, with the runtime in its version {{n:runtime.version}}, which is the one that the download holds. The other measures of this chapter were taken on {{n:measures.day}}, with the runtime in the version of that day, {{n:measures.runtime.version}}.

## The graph

The graph is the knowledge seen as points and lines, and the index is the list that says where each name is, as chapter 8 showed. A law is a rule on a relation, such as "a thing has one price". For these measures, a program wrote a folder of invented facts, and the time was measured from the start of the program to its answer.

| The figure | How it was obtained | Where it stops |
|---|---|---|
| A folder of {{n:graph.large.facts}} facts is checked and built into a graph in {{n:graph.large.judge.seconds}} seconds, and one question is answered in {{n:graph.large.question.seconds}} seconds. | The folder was written by a program, and timed on one computer. | It is one computer and one form of knowledge: it has many names, and only a few relations between them. |
| Before the graph existed, the same folder took {{n:graph.large.before.judge.seconds}} seconds to check and build, and {{n:graph.large.before.question.seconds}} seconds to answer one question. | The earlier form of the program, with the same folder, on the same computer. | It is given so that the first figure can be compared with something. |
| A folder of {{n:graph.huge.facts}} facts takes {{n:graph.huge.judge.seconds}} seconds to check and build, and {{n:graph.huge.question.seconds}} seconds to answer one question. | The same method, with five times more facts. | The real knowledge of an organisation has longer names and more laws. |
| The index receives {{n:index.insertions}} keys, which are the words by which a fact is found, in {{n:index.milliseconds}} milliseconds. | The index was timed alone, inside the program. | It is a figure of the index, with no folder around it. |

## The small model and its test

A folder can admit a small AI model for the sentences that people write as they wish. The command `court` tests that model on sentences of the folder, as chapter 16 showed. A sentence is read right when the model finds what it means: for example, "who looks after the paint shelf" is a question about the relation `keeps`. A sentence is gained when the model reads it right and the program alone does not. A sentence is lost when the model reads it wrong. A sentence that the program and the model both read right is neither gained nor lost, so these two counts do not add up to the sentences read. The chance is the probability that a model which reads no better than the program alone gets such a result by luck. It is given as a count of cases among all the possible cases: the smaller this share, the less the result owes to luck. The share of the second row is very small, and the share of the fourth row is larger.

| The figure | How it was obtained | Where it stops |
|---|---|---|
| The program alone read {{n:court.floor.right}} of {{n:court.lines}} free sentences. | The test sentences of the depot, a folder of this book, with no model on the computer. | These sentences were written so that the rules by which the program reads a sentence fail on most of them. |
| With the model {{n:court.model}}, {{n:court.model.right}} of {{n:court.lines}} were read: {{n:court.gained}} gained and {{n:court.lost}} lost, with a chance of {{n:court.chance}}. | The test of chapter 16. | The instruction that the program gives to the model was changed after these sentences were seen. So this result can be better than a result with new sentences, which the fourth row gives. |
| At the first test, {{n:court.first.right}} of {{n:court.lines}} were read. | The same test, before that repair. | It is kept so that the repair can be seen. |
| Of {{n:court.fresh.lines}} sentences written afterwards, {{n:court.fresh.right}} were read: {{n:court.fresh.gained}} gained and {{n:court.fresh.lost}} lost, with a chance of {{n:court.fresh.chance}}. | They were written, and then tested one time only. | The same author wrote the two lists of sentences. |
| The model takes {{n:court.seconds.a.line}} seconds for one sentence. | The time that the test itself measures. | It is the time of {{n:measures.machine}}. |

## The head

The head is the part of Aicha that chooses the folder that answers, when several folders stand side by side. Chapter 17 presented it.

| The figure | How it was obtained | Where it stops |
|---|---|---|
| The head sent {{n:head.right}} of {{n:head.questions}} questions to the folder that wrote them, in {{n:head.milliseconds}} milliseconds. | Every golden question of the six sample folders was put to the head. | The one other question is read equally by two folders, which contain the same facts. |
| On the four folders of the campaign, it sent {{n:head.campaign.right}} of {{n:head.campaign.questions}}. | The same method, with folders in three languages. | Four folders that have little in common are easy to tell apart. |
| The model {{n:head.model}}, used as the head, sent {{n:head.model.right}} of {{n:head.questions}}, in {{n:head.model.seconds}} seconds. | The same questions, with a sentence about each folder given to the model. | It is one model, one way of asking, and six small folders. |

## The ear and the door

The ear is the speech model that turns a recording into a sentence, as chapter 25 showed. Softanza is a set of tools for building software, and Aicha is used without it. One of these tools is a library, which is a collection of ready-made pieces of program. The door is a small program that gives the names and the examples of that library to AI agents, as chapter 27 showed.

| The figure | How it was obtained | Where it stops |
|---|---|---|
| {{n:ear.exact}} of {{n:ear.recordings}} recordings were heard word for word, in about {{n:ear.seconds}} seconds each. | Recordings of questions were given to the model {{n:ear.model}}, on the computer. | An artificial voice spoke the recordings, with no noise around it. |
| Of {{n:door.questions}} questions about the Softanza library, {{n:door.none}} were refused, {{n:door.example}} were answered with an example that the agent ran, and {{n:door.definition}} with a definition, which is one named piece of the library, and with the file and the line where it is written. | Questions that a beginner asks, put to the folder that uses the door. | This figure says how one folder of this book uses the door. It does not measure the door itself, which belongs to the library. |

## The campaign

A campaign is a series of trials with folders that the program was not built with, and a sitting is one whole conversation. Chapter 37 presented both.

| The figure | How it was obtained | Where it stops |
|---|---|---|
| {{n:campaign.folders}} new folders, {{n:campaign.lines}} lines of conversation, and {{n:campaign.findings}} findings, which are things that were wrong. | Whole sittings, read line by line. | The author of the program wrote every line, and no other person took part. |

## What the page says, taken together

Read the third column of the tables, from the first to the last. A few sentences come back: one computer, one author, one day. This is the true state of this evidence, and I printed it each time it applies.

The first two columns say something simple too. A program of a few thousand lines answers from written knowledge, and it gives the line of each fact. Guards verify its claims, and deliberate faults verify the guards. A small model reads free sentences, after a test on the sentences of the organisation itself. And a head sends each question to the folder that reads it best.

What can you obtain again yourself? With the download of chapter 1, you have the program and the market's folder. You can ask the nine golden questions of the market, as the first run of this chapter did. And you can obtain the same sorts of figure for a folder of your own, with three commands. The command `aicha check`, followed by the name of your folder, judges each file of the folder. The command `aicha goldens` asks its golden questions. And when several folders are in one folder, the command `aicha heads`, which chapter 17 showed, counts the questions that the head sends to the right folder.

The guards, the deliberate faults and the folders of the campaign are other files, which the author keeps with the program. They are not in the download. Their figures are those of the author, and a reader cannot obtain them again today.

## What I chose not to do

**I refused the figure without its limit.** Each row has a third column, and no row leaves it empty.

**I refused to print a figure that cannot be read again.** A number that is typed in a chapter becomes false when the program changes. Each number of this book is read again each time the book is produced.

**I refused to turn a design into a measure.** Where this book says that a thing is designed, no figure stands beside it.

**I refused a comparison that was never made.** In every chapter, this book puts its agent beside what the AI industry does, as that industry describes it. It measures no other agent, and it claims no rank.

## The tests behind this chapter

The figures of this chapter are read from the program and from the record, as the principle said. The run of this chapter has its tests in the program. The golden questions of a folder are kept in a text file, and here are two lines of the market's file.

```file samples/market/goldens/market.txt 2-3
```

A line that begins with `Q:` is a question, and the line `A:` under it is the answer that the owner wrote. Here are three deliberate faults, each in its own broken copy.

1. In the first copy, every golden question is said to be answered as written.
2. In the second copy, a line `A:` that has no line `Q:` before it is accepted.
3. In the third copy, any line of that file counts as an answer.

A guard noticed each one.

## Where the usual way is better

The AI industry does three things better.

| | The AI industry | This book |
|---|---|---|
| Comparison | Its public tables let a reader put ten systems side by side. | This page describes one system. |
| Who measures | Its figures are often obtained by other people than the builders. | Every figure of this page was obtained where the program was written. |
| The size of the evidence | Thousands of cases, many organisations, many months. | A few folders, one computer, one day. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The same count at every run | A command that counts answers gives the same count each time: the market answers 9 of 9 on your computer as on mine. |
| The limit | It is printed beside each figure. |
| What is measured | An answer, compared letter by letter with what an organisation wrote. |

## What is built, what is designed

The evidence of this book is built: one page of figures, each obtained on one day and in one place, with its method and its limit.

One thing is designed, which means that its plan is written and that it is not built: the same page, obtained by an organisation with its own folder and its own people. This book was written to make that page possible.

## Try it yourself

Choose the figure of this chapter that matters most to you. Then write how you would obtain it in your own organisation. The table gives one question for each of four figures.

| If you choose | Ask yourself | A way to do it |
|---|---|---|
| The golden questions | Who writes them? | The person who wrote the facts will write questions that the facts answer. Ask a person who serves the customers. |
| The test of the model | Who writes the free sentences? | Record what people really say during one week. Take the sentences from there: half of them must ask something that the agent answers, and half must not. |
| The ear | Who speaks? | Ten people of the organisation, in the room where the agent will be used. Each one asks the three things that they ask every day. |
| The campaign | Who uses the agent? | A person who did not build the folder uses the agent for a month of real work, and writes down each answer that was a surprise. |

Each of these four is still to be done, and none of them is mine to do. The program is built, its folder is text, and its figures can be obtained again on your own folder. What an organisation knows, and how its people speak, never came from the program.

This is where the first chapter began: with knowledge that a person wrote down.
