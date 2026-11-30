---
id: what-the-measures-say
part: 9
number: 33
title: What the measures say
subject: measures
stage:
  built: "every figure of this book in one place, each with the day it was taken, the way it was taken, and the bound of what it says; a build that reads each figure from the program's own record and stops when one is missing"
  designed: "the same figures taken by an organisation on its own machine, with its own folder and its own people; a figure for each claim of this book that today rests on a design"
  next: "a second edition of this page, in which the column of bounds is shorter because others have measured"
status: draft
research: research/ch33.md
---

The measures of this book are few, and this chapter sets every one of them on a single page. For each I give three things: the figure, how it was taken, and where it stops being true. A reader who has skipped to this chapter will find the book's whole evidence here. A reader who has come the long way will find nothing new, and that is the point: no figure was kept for the end.

## What is usually done

The AI industry reports its agents in rates and in ranks: a percentage of a public test set passed, a place on a table that changes each month, a score given by a judge that is often another model. The figures are large, they are comparable between systems, and they travel well. What they say about one organisation's questions is left to that organisation to find out.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**The figures of this book are of three kinds, what the program holds, what its guards and deliberate faults prove, and what one machine measured on one day; each is printed with its method and the limit of what it shows, and a claim that has no figure is printed as a design.**

Every count on this page is read by the build from the program at commit {{n:pin.short}}, and every measure from the record its repository keeps of {{n:measures.day}}. A figure that the build cannot read stops the build.

## The program

| Figure | How it was taken | Where it stops |
|---|---|---|
| {{n:program.lines}} lines, {{n:program.bytes}} bytes | counted in the program's one file | it counts text, and says nothing of its quality |
| a runtime of {{n:runtime.megabytes}} megabytes, version {{n:runtime.version}} | the size of the one file that runs the program | the runtime is taken as built |
| {{n:folders.count}} folders that compile, in four languages | each compiled by the build of this book | all were written at the desk that built the program |

## The guards and the faults

| Figure | How it was taken | Where it stops |
|---|---|---|
| {{n:guards.count}} guards, {{n:guards.assertions}} assertions, all passing | each guard run on the program, in about {{n:guards.seconds}} seconds for all | a guard proves that the program does what the guard says |
| {{n:faults.count}} deliberate faults, {{n:faults.caught}} caught | each applied alone to a copy, the guards run on it | the faults are those their author could imagine |
| {{n:golden.questions}} golden questions, {{n:golden.as-written}} answered as written | each asked at compilation and compared letter by letter | the questions and the folders have one author |

## The graph

| Figure | How it was taken | Where it stops |
|---|---|---|
| {{n:graph.large.facts}} facts judged and compiled in {{n:graph.large.judge.seconds}} s; one question in {{n:graph.large.question.seconds}} s | a register made by a program, timed from the start of the process to its answer | one machine, one shape of knowledge: many names, few relations |
| the same folder before the graph: {{n:graph.large.before.judge.seconds}} s and {{n:graph.large.before.question.seconds}} s | the earlier program, same folder, same machine | given so that the first figure can be read against something |
| {{n:graph.huge.facts}} facts: {{n:graph.huge.judge.seconds}} s and {{n:graph.huge.question.seconds}} s | the same, five times larger | an organisation's real knowledge has longer names and more laws |
| {{n:index.insertions}} keys into the index in {{n:index.milliseconds}} ms | the index alone, timed in the program | a figure of the table, apart from any folder |

## The model and its court

| Figure | How it was taken | Where it stops |
|---|---|---|
| the program alone read {{n:court.floor.right}} of {{n:court.lines}} lines of free words | the depot's lines, no model on the machine | the lines were written to be hard for the rules |
| with {{n:court.model}}: {{n:court.model.right}} of {{n:court.lines}}; {{n:court.gained}} gained, {{n:court.lost}} lost; chance {{n:court.chance}} | the court of chapter 16 | the wording of the program's question was repaired while these lines were in view |
| at the first sitting: {{n:court.first.right}} of {{n:court.lines}} | the same court, before that repair | kept so that the repair can be seen |
| on {{n:court.fresh.lines}} lines written afterwards: {{n:court.fresh.right}} right; {{n:court.fresh.gained}} gained, {{n:court.fresh.lost}} lost; chance {{n:court.fresh.chance}} | written, then judged once | the same hand wrote both sets |
| {{n:court.seconds.a.line}} s a line with the model | the court's own timing | {{n:measures.machine}} |

## The head

| Figure | How it was taken | Where it stops |
|---|---|---|
| {{n:head.right}} of {{n:head.questions}} questions sent to the folder they belong to, in {{n:head.milliseconds}} ms | every golden question of the six sample folders, through the head | the one miss is a tie between two folders that hold the same facts |
| {{n:head.campaign.right}} of {{n:head.campaign.questions}} on the campaign's four folders | the same, on folders in three languages | four folders with little in common are easy to tell apart |
| {{n:head.model}} as the head: {{n:head.model.right}} of {{n:head.questions}}, in {{n:head.model.seconds}} s | the same questions, the model shown what each folder covers | one model, one way of asking, six small folders |

## The ear and the door

| Figure | How it was taken | Where it stops |
|---|---|---|
| {{n:ear.exact}} of {{n:ear.recordings}} recordings heard word for word, about {{n:ear.seconds}} s each | recordings of questions, given to {{n:ear.model}} on the machine | the recordings were spoken by a synthetic voice, in a quiet file |
| of {{n:door.questions}} questions on the Softanza library: {{n:door.example}} answered with an example that was run, {{n:door.definition}} with a definition and its place, {{n:door.none}} with a refusal | questions a beginner asks, through the library's own door | the door is the library's, and this figure is of one folder that uses it |

## The campaign

| Figure | How it was taken | Where it stops |
|---|---|---|
| {{n:campaign.folders}} new folders, {{n:campaign.lines}} lines of conversation, {{n:campaign.findings}} findings | whole sittings, read line by line | typed at the desk that built the program |

## What the page says, taken together

Read the third column from top to bottom. The same few sentences return: one machine, one author, one desk. That is the true state of this evidence, and I have printed it as many times as it applies.

What the first two columns say is also plain. A program of a few thousand lines answers from written knowledge, with the line of each fact. Its claims are held by guards, and the guards by faults. It reads free words with a small model that a court admitted on the organisation's own lines. It routes among folders by their own reading. And every number of that sentence can be taken again by anyone who holds the program, on their own machine, in an afternoon.

That last property is the one I would ask a reader to weigh. A rate on a public table cannot be taken again by an organisation. Every figure of this page can.

## What I refused

**I refused the figure without its bound.** Each row has a third column, and no row was allowed to leave it empty.

**I refused to print a figure I could not read again.** A number typed into a chapter is a number that goes stale. Every one here is a token that the build fills from the record.

**I refused to turn a design into a measure.** Where this book says that something is designed, no figure stands beside it. The stage line of each chapter keeps the two apart.

**I refused the comparison I did not make.** This book sets its agent beside what the AI industry does, in every chapter, from common knowledge. It measures no other agent, and claims no rank.

## How this chapter is checked

The court of this chapter is the build. It reads each figure from the program's record and each count from the program itself, and a token that names nothing stops it. The record is one file of the program's repository, with the day and the machine of every measure.

## Where the usual way is better

The AI industry is ahead in comparison. Its public tables let a reader set ten systems side by side. This page describes one.

The AI industry is ahead in independence. Its figures are taken by third parties. Every figure here was taken where the program was written.

The AI industry is ahead in scale of evidence: thousands of cases, many organisations, many months.

Aicha is ahead in repetition: every figure can be taken again, exactly, by its reader. It is ahead in the bound, printed beside each figure. And it is ahead in what is measured: an answer compared letter by letter with what an organisation wrote.

## What is built, what is designed

The evidence of this book is one page of figures, each taken on one day at one desk, each with its method and its bound. The same page, taken by an organisation on its own folder and its own people, is the measure this book is written to make possible.

## Try it yourself

Choose the figure of this page that matters most to you, and write how you would take it again in your own organisation.

If it is the golden questions: who writes them? The person who wrote the facts will write questions the facts answer. Ask someone who serves customers.

If it is the court: who writes the lines of free words? Record what people really say for a week, and take the lines from there, with as many that mean nothing as that mean something.

If it is the ear: who speaks? Ten people of the organisation, in the room where the agent will stand, each asking the three things they ask every day.

If it is the campaign: whose month is it? A person who was not at the desk, using the agent for their real work, and writing down each answer that surprised them.

Every one of those is unfinished, and none of them is mine to finish. The program is built, its folder is text, and its evidence can be taken again. What an organisation knows, and how its people speak, were never the program's to supply.

That is where the first chapter began: with knowledge that a person wrote down.
