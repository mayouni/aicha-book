---
id: the-model-comes-last
part: 4
number: 15
title: The model comes last
subject: model
stage:
  built: "a small AI model that a folder admits as its last step: it is asked one closed question, which relation or which act the words of a person mean, or none; the agent says the model's reading before its answer; the fact still comes from the graph, and an act still waits for a yes"
  designed: "a small model that learns from sentences made out of the folder's own facts, as chapter 11 presented; a model that says an answer in other words, whose sentence the program accepts only when it says a fact of the graph"
  next: "the same last step measured in one organisation, on the sentences that its people really say"
status: draft
research: research/ch15.md
---

The model comes last in Aicha, the AI agent of this book. A model, here, is an AI model: a program that learned its behaviour from a very large amount of text. In this chapter I show the one place where Aicha uses such a model. I ask the same question twice, first without the model and then with it. I show what the model receives: one question, with a list of possible answers. I give the order of the steps of an answer. And I show that an act, which is something that the agent does for the organisation, still waits for a yes. I end with two questions that the model does not read, for two different reasons.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. In most of its agents, the model comes first. A request arrives. The model reads it, decides what to do, calls other programs, and writes the answer. Everything else is arranged around the model.

There is a good reason for this. No rule reads a sentence in any wording as well as a language model does. A language model is an AI model that works with text. And a small model now works on an ordinary computer.

The industry also knows that a small model makes more mistakes than a large one. It measures its models on public lists of questions. No organisation wrote these lists for itself, so they say little about the sentences of your own organisation.

## The principle of this chapter

**An answer goes through its steps in a fixed order, and the AI model is the last of them: it is asked one closed question, and its answer is a reading of the person's words, never a fact.**

A closed question is a question that comes with a list of possible answers: the model chooses one of them. And I use the word "reading" for what was understood of a sentence.

Which model? Its name is {{n:court.model}}. A model keeps what it learned as numbers, and the count of these numbers is its size. This one has one billion numbers, which is small for a language model: it works on an ordinary computer. The next chapter tests it on the depot's own sentences.

## The same question, without the model and with it

The folder of this chapter is the depot of chapter 14: a shop of building materials whose agent is named Awa. Its knowledge says that Salif keeps the paint shelf. In this fact, `keeps` is the relation: the word that links the two names. A person asks about it in other words: to look after a thing is to take care of it. First I ask on a computer that does not have the model.

::: plate Free words, read by the program alone
```aicha
> aicha ask samples/depot "who looks after the paint shelf"
Awa · depot
Q: who looks after the paint shelf
A: I know 'the paint shelf', and I have no fact that answers this.
not read: 'looks' and 'after'
step: no-fact
exit: 1
```
In words: The depot's agent is asked who looks after the paint shelf, on a machine with no model. It knows the shelf, does not read "looks after", and has no fact for the answer.
:::

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, `aicha`, then the command `ask`, which asks one question, then the place of the depot's folder, and my question between quotation marks. The second line gives the name of the agent, Awa, and its subject, the depot. The line `Q:` repeats the question, and the line `A:` is the answer.

The agent knows the paint shelf, and it has no fact that answers. The line `not read:` shows why: the program did not read the words "looks" and "after". The word after `step:` is `no-fact`. The last line, `exit: 1`, is a number for a program that uses Aicha: 1 means that the agent gave no fact.

This is the refusal of chapter 2. The fact exists, the name was found, and two words stand between them.

Now the same folder, on a computer that has the model. This model has passed its test for the depot, and the next chapter shows that test. The folder names its model in a small file, and here are two of its lines.

```file samples/depot/models/use.txt 3-4
```

The line `file:` gives the name of the file that contains the model. This file is large, and it is not in the folder of the depot: the owner copies it once onto the computer. The line `form:` tells the program how to present a question to this model: the person changes nothing in the way they write. Granite is the name of a family of models: models made by the same company, in several sizes. I ask the same question again.

::: plate The same line, with the folder's model
```aicha needs=model
> aicha ask samples/depot "who looks after the paint shelf"
Awa · depot
Q: who looks after the paint shelf
A: I read this as: keeps. Salif keeps the paint shelf.
why:
  - salif | keeps | the paint shelf   (knowledge/depot.zknw, line 12)
step: named
exit: 0
```
In words: The depot's agent is asked the same line with its model present. It says that it reads the line as the relation "keeps", and answers that Salif keeps the paint shelf, with the fact and its line.
:::

It answered. Read the answer in two halves.

The first half is new: "I read this as: keeps." The agent says aloud what the model understood of the person's words. If the reading is wrong, the person sees it before anything else.

The second half is the answer of chapter 1: the fact, with its file and its line under `why:`. The model did not write that sentence. The program found the fact in the graph, which is the form in which it keeps the facts, as it does for every question.

Look at the line `step:`. The word is `named`: the model named the relation. So a program that uses Aicha can tell an answer that passed through a model from an answer that did not. And `exit: 0` means that the agent answered.

## What the model receives

What did the model receive? It did not receive the question "what does this sentence mean?". It received the sentence of the person and a short list of possible meanings, and it had to answer with one letter. For the sentence above, the list had four choices.

| The letter | The choice | Where it comes from |
|---|---|---|
| A | The person asks: the paint shelf is part of what? | A relation of the paint shelf in the knowledge |
| B | The person asks: who or what keeps the paint shelf? | A relation of the paint shelf in the knowledge |
| C | The person asks: the paint shelf holds what? | A relation of the paint shelf in the knowledge |
| D | None of these | It is always the last choice |

The program wrote this list itself. It had found the name "the paint shelf" in the sentence, and it took the relations that this name has in the graph.

The model answered B. Then the program looked up the fact of `keeps` at the paint shelf, and it said that fact.

So the model can do very little here, and that is the purpose. It cannot answer with a relation that the knowledge does not contain, because such a relation is not in the list. It cannot write a fact, because it is never asked for one. The worst that it can do is to choose the wrong relation among those of one name. The answer is then a true fact of the organisation that does not fit the question, and the words "I read this as" show the mistake.

Here is a second sentence, where the words are further from the relation. In English, "to set someone back" a sum of money means to cost them that sum.

::: plate A reading the words do not hold at all
```aicha needs=model
> aicha ask samples/depot "what will a bag of cement set me back"
Awa · depot
Q: what will a bag of cement set me back
A: I read this as: costs. Cement costs 5500 francs a bag.
why:
  - cement | costs | 5500 francs a bag   (knowledge/depot.zknw, line 23; source: the price board)
step: named
exit: 0
```
In words: The depot's agent is asked what a bag of cement "will set me back". It reads the line as the relation "costs", and gives the price of cement with its fact, its line and its source.
:::

No word of "set me back" resembles "costs". And no owner would have thought of writing it in the lexicon, the file of the words that people use. Under `why:`, the fact carries its source: the owner wrote that this price comes from the price board. A language model does this reading better than any rule. Aicha uses a model for this one step, and for no other.

## The order of an answer

A question goes through the same steps, always in the same order. Each step is tried only when the steps before it gave nothing, and the answer names the step that gave it.

| Order | The step | The word after `step:` |
|---|---|---|
| 1 | The knowledge gives a fact, or several facts joined by a law, which is a rule on a relation that chapter 6 presented | `knowledge`, or `partial` when the agent gives a part of what was asked |
| 2 | The texts give a passage of the organisation's documents, quoted whole | `text` |
| 3 | The definitions of the Softanza library, a collection of ready-made pieces of program that chapter 4 presented. This step exists only in a folder about Softanza itself, and the depot does not have it. | `library` |
| 4 | The AI model names the relation or the act, and the program then takes the fact from the knowledge. This step exists in a folder that names a model, after a test has admitted it. | `named` |
| 5 | The agent says that the request is one of the things that it does not do. Its owner wrote the list of them. | `not-mine` |
| 6 | The agent refuses | `outside` when the question shares no word with the names and the relations of the folder, `no-fact` in every other case |

The model is the fourth row, and it is the last step that can find an answer. After it come only two ways of saying no.

So a question that a fact answers never reaches the model. In the folders of this book, most questions stop at the first step.

Why this order? Because it follows what the organisation can verify. A fact was written by the organisation, checked by the program, and tested by prepared questions. A passage was written by the organisation. A model was written by nobody: its behaviour was learned. So the model is asked when everything that the organisation wrote has been tried.

## An act still waits for a yes

The model can also recognise that the words of a person begin an act. An act is something that the agent does for the organisation, such as noting a quantity. The depot's folder declares one act: to count the stock.

For an act, I use the command `talk`, which opens a conversation, and I say who is speaking: Salif. In the run below, the first line is the command that I typed. After it, each line that begins with `>` is what Salif types, and each line that begins with `Awa:` is what the agent answers.

::: plate An act started by a reading, and its wait
```aicha needs=model
> aicha talk samples/depot as Salif
Awa: Good morning. Ask me about the depot.
> I have just counted what is on the shelves
Awa: I read this as: count the stock. Which product? ('white paint', 'primer', 'cement' and 'trowels')
> primer
Awa: How many are there?
> 14
Awa: I note that there are 14 of primer. Shall I write it? (yes, no, or change and the part to change)
> yes
Awa: Written: primer | has-in-stock | 14 (memory/told.zknw).
> bye
Awa: Goodbye.
exit: 0
```
In words: Salif tells the agent that he has counted the shelves. The agent says that it reads this as the act of counting the stock, asks which product and how many, says the act back, and writes on his yes.
:::

Follow the conversation. Salif does not say "count the stock". He says that he has just counted what is on the shelves. The agent answers "I read this as: count the stock": the model named the act, and the agent says so.

Then the act goes on by its own rules, with no model. The agent asks which product, and how many. It says back what it will write: "I note that there are 14 of primer." And it waits: Salif can answer yes, or no, or the word "change" with what must be changed. It writes only after Salif answers yes, and it shows the fact that it wrote, with the file where it is kept.

The model proposed an act, and a person decided. Chapter 18 presents this rule: nothing is written before the yes.

## What I chose not to do

**I refused to put the model first.** A model that reads every question would also read the questions that a fact answers, and it could misread them. The steps before it are exact, so they come first.

**I refused the open question.** The model is never asked "what does this mean?". It is asked "which of these?", and the list comes from the folder.

**I refused the hidden reading.** The agent says what the model read before it answers. A reading that is hidden is a guess, and the person takes it for knowledge.

**I refused a model without a test.** A folder can name a model, and the agent still does not ask it. First the model must pass a test on the organisation's own sentences. The next chapter presents that test.

## The tests behind this chapter

A guard is a small program that tests Aicha. One guard tests this step on a computer that has no model. It puts a small piece of program in the place of the model, which answers with letters that the guard chose. In this way every case is tried: a sentence named as a relation, a sentence named as an act, a sentence named as none, and a letter that is outside the list. A second guard uses the real model, with real sentences.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are four of them, each in its own broken copy.

1. In the first copy, a model that did not pass its test is asked.
2. In the second copy, a letter that is outside the list is accepted.
3. In the third copy, the model receives every relation of the folder, where it should receive those of the name that the person said.
4. In the fourth copy, the agent does not say what the model read.

A guard noticed each one.

The runs of this chapter that use the model were made with {{n:court.model}} on {{n:measures.day}}.

## Where the usual way is better

For this step, the usual way is better, and I say it plainly.

| | The usual way | Aicha |
|---|---|---|
| Reading any wording | A language model reads a sentence better than any rule, and the runs above use one for that reason. | The rules of chapter 12 read first, and the model reads what they did not. |
| Other tasks | A model also writes a first version of a text, summarises it and translates it. | The model chooses among a few relations and acts. |
| Size | A large model reads harder sentences than a small one. | The model has one billion numbers. It works on an ordinary computer, in {{n:court.seconds.a.line}} seconds for one sentence. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The place of the model | It is the last step, and a narrow one. |
| What the person sees | The reading of the model is said before the answer. |
| Without the model | The agent still replies, and what it says is true: that it has no fact. The first run of this chapter shows it. |

## What is built, what is designed

A folder can name a small AI model. After a test has admitted the model, the agent asks it one closed question, when every step before it gave nothing.

Two things are designed, which means that their plan is written and that they are not built. Both belong to the second level that chapter 11 presented. The first is a small model that learns from sentences made out of the folder's own facts. The second is a model that says an answer in other words. The program would accept its sentence only when the sentence says a fact that the graph contains.

## Try it yourself

Here is a question that names a product of the depot, cement. It asks whether the cement is of good quality, and the knowledge says nothing about that. The model receives three relations of cement, `holds`, `costs` and `comes-from`, and the choice "none of these". Cement has a fourth relation, `is-a`, which says what a thing is. The program reads the question "what is cement?" by its own rules, so it does not offer this relation to the model. Before you read the answer, say which choice a good model must take, and what the agent will then say.

::: plate For you: a question that the model declines to read
```aicha needs=model
> aicha ask samples/depot "is the cement any good"
Awa · depot
Q: is the cement any good
A: I know 'cement', and I have no fact that answers this.
not read: 'good'
step: no-fact
exit: 1
```
In words: The depot's agent is asked whether the cement is any good, with its model present. The model names none of the relations of cement, and the agent answers that it knows cement and has no fact for this.
:::

The model chose "none of these". It is the answer that I value most from a model. A model that finds a meaning in every sentence is a model that guesses. After this choice, the agent did what it does on a computer with no model: it said that it knows cement, that it has no fact, and which word it did not read.

Now a second question, on the same computer. Does the model read it?

::: plate For you: a question that does not reach the model
```aicha needs=model
> aicha ask samples/depot "tell me a story about paint"
Awa · depot
Q: tell me a story about paint
A: I have no fact that answers this. Close to your words, I know 'the paint shelf' and 'white paint'.
not read: 'story' and 'paint'
step: no-fact
exit: 1
```
In words: The depot's agent is asked for a story about paint. No name of the depot is read in the line, so the model has nothing to choose from, and the agent answers that it has no fact, with the two names close to the person's words.
:::

The model was not asked at all. The word "paint" alone is no name of the depot: its names are "the paint shelf" and "white paint". With no name, the program has no relation to propose. And a question that is typed with `ask` never begins an act. So the list would contain one choice only, "none of these", and the program does not ask a model to choose among one. The agent offers the two names that contain the word "paint", as it does with no model. And the word after `step:` is `no-fact`, where you perhaps expected `outside`: the question shares a word with two names of the depot.

One question remains, and it is for you. For your own organisation, how would you know that the model declines when it must? You would write sentences whose right reading is "none", as many as the sentences that have a meaning. The depot's owner wrote two of them, and twelve that have a meaning. Is that enough? The next chapter says what a test can conclude from fourteen sentences.

The next chapter presents that test, which the program calls a court: the sentences, the count, and the verdict that a folder keeps.
