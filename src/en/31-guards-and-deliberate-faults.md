---
id: guards-and-deliberate-faults
part: 9
number: 31
title: Guards and deliberate faults
subject: guards
stage:
  built: "eighteen guards that verify what the program does, word for word; a file of deliberate faults, each one a small break of the program; a run that applies each fault alone to a copy and reports whether a guard noticed; the changes that the run itself made necessary in the program and in its guards"
  designed: "faults written by a person who did not write the guards; the fault run started by every change of the program, with no person asking"
  next: "the guards and the faults read by an auditor of an organisation that uses the agent"
status: draft
research: research/ch31.md
---

A guard is a small program that tests Aicha, the AI agent of this book. Every chapter until now named the guards behind its claims. In this chapter I show what a guard is, beginning with the smallest one, which you can write yourself. I show what a guard cannot prove. Then I show the method that tests the guards themselves: the deliberate fault, which is a small break made on purpose in a copy of the program, to see whether a guard notices. I give the count of the faults, and four things that the faults found without looking for them.

## What is usually done

Programmers test a program with other programs, which run it and compare what it does with what is expected. The AI industry is made of the companies and laboratories that build AI models and AI agents, and it tests the ordinary parts of an agent in the same way.

It cannot test the model at the centre in that way. An AI model is a program that learned its behaviour from a very large amount of text. The same question can give two different answers, and no line of a program says why. So the AI industry evaluates the model. It gives it a list of questions, people or other models judge the answers, and the result is a rate, such as 87 answers of 100 judged good.

Programmers also know a method to test the tests themselves. They change the program a little, on purpose, and they look whether a test fails. The name of this method is mutation testing. Many programmers speak well of it, and few use it.

## The principle of this chapter

**A guard is a test that compares what the program does with what was written: every claim about the agent has its guard, and every guard is itself tested by a deliberate fault that it must notice.**

## The smallest guard

The smallest guard is a golden question, and the owner of a folder writes it: a question, with the exact answer that it must get. The command `goldens` asks every golden question of a folder. Here are those of the depot.

::: plate The golden questions of the depot
```aicha
> aicha goldens samples/depot
  [AS WRITTEN] Who keeps the paint shelf?
  [AS WRITTEN] What does cement cost?
  [AS WRITTEN] How much is white paint?
  [AS WRITTEN] What does the tool wall hold?
Golden questions: 4, as written: 4, different: 0
exit: 0
```
In words: The program asks the depot's four golden questions and finds each answered as written.
:::

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `goldens`, and the place of the depot's folder. Each of the four lines that follow is one golden question. The words `[AS WRITTEN]` mean that the agent gave exactly the answer that the owner wrote, letter by letter. The next line counts: 4 questions, 4 answered as written, and 0 answered differently. The last line, `exit: 0`, is a number for programs, where 0 means that every answer is as written.

You can do the same with the download of chapter 1, whose folder is the market: type `aicha goldens market`. The market has nine golden questions.

## What a guard is

A guard does what a golden question does, with more means. It is a program, written in the language of Aicha. It asks the agent something, and it compares the result with a sentence that is written in the guard. One comparison of that sort is called an assertion.

A guard reaches the agent in one of three ways.

| The way | What the guard compares |
|---|---|
| It uses the pieces of the program one by one, and no command is typed. | A whole answer, the step, the facts under the answer |
| It runs a command, as a person does in the command window. | The lines that are printed, and the number after `exit:` |
| It starts the agent as a chat page, or as a service that waits for the questions of another program. Both use the computer's own address, which only this computer can open. | What the page receives, and each refusal, word for word |

The program has {{n:guards.count}} guards. Together they make {{n:guards.assertions}} assertions, and they run in about {{n:guards.seconds}} seconds. Each guard belongs to one part of this book: the answers, the check of a folder, the conversation and its acts, the line of data, the languages, the small model, the ear, the eye, the head, the graph, the page, the service, and the campaign of the next chapter. In each chapter, the section "The tests behind this chapter" named the guards of that chapter.

## What a guard cannot prove

A guard that passes shows that the program does what the guard expects. It does not show that the guard expects enough.

Here are three weak guards. The first verifies that an answer is a sentence, and it never reads the sentence. The second verifies the step, and it does not look at the facts under the answer. The third was written on the day when a part was built, and it never met the case that breaks that part. All three pass. And a count of assertions that pass says nothing against any of them.

So one question comes after "do the guards pass?". It is this one: would the guards fail, if the program were wrong? That question has a method.

## A deliberate fault

A deliberate fault is one small change that makes the program wrong, and the fault says what goes wrong. The faults are kept in one file, and each fault has three lines. Here is one.

```file guards/faults.txt 13-15
```

You do not need to know the language of the program to read a fault. The line that begins with `=` says what goes wrong: a transitive relation is not followed. The words "in a walk" name the way in which the program goes from one fact to the next. A relation is transitive when a part of a part is a part of the whole, as chapter 6 showed. The line that begins with `-` is a piece of the program as it is. The line that begins with `+` is what that piece becomes. Before the change, the program asks whether the relation has the law named `transitive`. After the change, the answer to that question is always false.

What does a person see? In chapter 1, the agent answered that the bakery is part of the village, through two facts. With this fault, it no longer finds that answer.

```file guards/faults.txt 187-189
```

This fault is more serious. In these lines, the sign `\t` stands for a tab, which is a wide space at the beginning of a line, and the sign `\n` stands for the end of a line. The beginning of each line, up to the sign `> 0`, means: when the words of the person contain a no. In the line that begins with `-`, the word `EndDialogue` ends the conversation, and "nothing" is the name of the sentence "Nothing is written". In the line that begins with `+`, the word `Commit` makes the agent write. So, before the change, when the person says no at the end of an act, the conversation ends and the agent says that nothing is written. After the change, a no does what a yes does: the agent writes. The whole of chapter 18 depends on these two lines of the program.

```file guards/faults.txt 700-702
```

And this fault shows nothing at first. The index is the list that says where each name is, as chapter 8 showed. Before the change, when the index is full, its size is multiplied by 4. After the change, it is multiplied by 1, so it stops growing. Nothing goes wrong with a small folder. With a large one, every search becomes slow. A guard notices this fault all the same: one guard verifies that the index grows when it receives many names.

## The run of the faults

The run of the faults is a program. It takes the faults one at a time, and it does four things with each.

1. It makes a copy of the program.
2. It applies one fault to the copy.
3. It runs the guards on the copy, in order, until one of them notices.
4. It restores the copy, and it takes the next fault.

The program itself is only read. The run never writes in it.

Here are the first lines of a run, and three of the lines that follow.

```
The unbroken copy
  every guard passes

One fault at a time
  [CAUGHT]      a transitive relation is not followed, in a walk   (a0_depth: 4 fail)
  [CAUGHT]      the reason of an answer is never kept   (a0_depth: stopped)
  [CAUGHT]      a no writes   (a2_talk: 8 fail)
```

Read it from the top. The run first verifies the copy that is not broken, and every guard passes. Then it takes the faults one at a time. The first line is the first fault that this chapter printed. It was caught by the guard named `a0_depth`, in which 4 assertions failed. The second line is a fault that this chapter did not print. It was caught in another way: the word `stopped` says that the broken copy stopped the guard before the end of its comparisons. The third line is the fault of the no that writes: 8 assertions of the guard `a2_talk` failed.

Each fault ends with one of three verdicts.

| The verdict | What happened | What follows |
|---|---|---|
| Caught | A guard failed on the broken copy. The run names that guard, with the count of its assertions that failed. | Nothing: the guard does its work. |
| Not noticed | Every guard passed on a program that is wrong. | A guard lacks an assertion, and it is added. |
| Not applied | The piece of program that the fault changes is no longer in the program, because the program changed. | The fault is written again. |

An earlier run gave the third verdict, and here is its line. A skill is a file of a folder that declares an act. The program had changed, and this fault was written again.

```
  [NOT APPLIED] a skill with no name is accepted -- the text to break is no longer in the program; write this fault again in faults.txt
```

The file contains {{n:faults.count}} faults. On {{n:measures.day}}, the run applied all of them, and {{n:faults.caught}} were caught.

This count is the count of one day. Each part of the agent was built with its guards, and then its faults were written. When a fault is not noticed, a guard receives the assertion that it lacked, and the run is made again.

## What the faults found

The run found four things that were not faults of the file.

| What the run found | What it was | What changed |
|---|---|---|
| A fault that changed nothing | One fault removed a line of the program, and every guard passed. No assertion was missing. The line did nothing: another line already did the same work. | The line was removed from the program. |
| A guard that could wait without end | One fault made the agent start as a page, where a guard expected a refusal. A page that is started runs until something closes it, so the guard waited without end. | The guard now starts the page as a separate program. At its end, it closes that program and no other. |
| An error window on the screen | One fault made the broken copy open a file that the program never opens. The computer then showed an error window, and it waited for a click. | The run now begins with these windows switched off, for itself and for everything that it starts. |
| An expectation that was no longer true | After a change in one message of the program, a guard still expected the old words. | The run refuses to begin when a guard fails on the program that is not broken, and it names the guard. |

These four show the method at work. A run of faults reads the program and its guards a second time, and it finds mistakes that their author stopped noticing.

## What I chose not to do

**I refused the count of passing tests as a proof.** A thousand assertions that pass say that a thousand sentences are as expected. The faults say whether these thousand are the right ones.

**I refused the rate.** The evaluation of a model reports that most answers were good. A guard reports that this answer is this sentence, or that it is not.

**I refused to count in silence a guard that stopped.** A broken copy can stop a guard before the end of its comparisons. The run counts such a fault as caught, and it prints the word "stopped" beside it, so that the difference can be read.

**I refused to keep a fault that tests nothing.** When the break of a fault changes nothing in what the program does, the fault is removed, and the reason is written in the file.

## The tests behind this chapter

This chapter is the test of the other chapters, so its own test is small. The run of the faults is a program too, and it could be wrong. Two things protect it. Its first step runs every guard on the program that is not broken, and it refuses to continue when one fails. And each of its three verdicts was given at least once. Earlier runs gave the two verdicts other than "caught", so the run is able to give them.

The guards and the faults are other files, which the author keeps with the program. They are not in the download of chapter 1. With the download, you can run the smallest guards: the golden questions of the market, and those that you write for your own folder.

## Where the usual way is better

The AI industry does three things better.

| | The AI industry | Aicha |
|---|---|---|
| What is tested | Its evaluations cover the quality of the writing, the tone, the usefulness and the safety of the answers, on thousands of cases. | The guards verify what a sentence says, letter by letter. |
| Who tests | Its lists of questions are made by other people than the builders. So are its attacks, which are questions written to make an agent do what it must not do. | The guards and the faults of this chapter were written by the author of the program. A fault that the author cannot imagine is a fault that was not written. |
| Whether an answer is right | People judge whether an answer is the right one. | A guard proves that the program does what the guard says. A person decides whether what the guard says is right, and chapter 24 named the places where only a person can judge. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| Exactness | A guard fails when one word changes. |
| The second question | Would the guards notice a wrong program? The faults answer with a count. |
| Speed | All the guards run in less than a minute, after every change of the program. |

## What is built, what is designed

The program has {{n:guards.count}} guards and {{n:guards.assertions}} assertions. Its file of faults has {{n:faults.count}} faults, and a guard caught each one.

Two things are designed, which means that their plan is written and that they are not built: faults written by a person who did not write the guards, and a run of the faults that starts by itself at every change of the program.

## Try it yourself

Write a fault, in words and with no code. Chapter 6 gave a law named `unique`: a thing has one price. When a file gives two prices to one thing, the check refuses the folder, and it names the two lines.

Before you read on, answer two questions. Which small break would make the check accept a file with two prices for one thing, and say nothing? And which question, put to an agent, would show the break?

Here is my answer. The break is in the check. The check tests whether a thing already has a price, and in the broken copy this test always answers no. So the check never finds a second price, and it accepts the file. And what does a person see? A person who asks the price of that thing receives one price, and nothing says that the file contains another one. A guard catches this break when it prepares a folder with two prices and expects a refusal. The file of faults contains this fault, and the guards contain this guard.

Now a question that I leave to you. Think of a break that no test of this book would notice. Here is mine: a sentence of refusal in which the number of the line is right, and the name of the file is wrong. Most guards compare the whole sentence, so most guards would catch it. Would all of them? I cannot know before I write the fault. This is true of every set of tests: its gaps are found one fault at a time.

The next chapter takes the agent out of its own folders, to four organisations for which it was not built.
