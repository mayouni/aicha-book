---
id: the-model-comes-last
part: 4
number: 15
title: The model comes last
subject: model
stage:
  built: "a small AI model admitted by a folder as its last resort: asked one closed question, which relation or which act a person's words mean, or none; its answer said back as a reading; the fact still taken from the graph, and an act still waiting for its yes"
  designed: "a model taught from the folder's own checked sentences, the second rung of chapter 11; a model asked to rephrase an answer, behind the same gate"
  next: "the same last step measured in an organisation, on the lines its people really say"
status: draft
research: research/ch15.md
---

A model has a place in this agent, and this chapter says exactly where: last. I give the order of the steps an answer goes through, and the one question a model is ever asked. I show the same line of free words refused without a model and read with one. I show what the model's answer is allowed to be: a reading of the person's words, said back aloud, and never a fact. I end on a line the model declines to read.

## What is usually done

The AI industry puts the model first. A request arrives, the model reads it, decides what to do, calls its tools and writes the answer. Everything else is arranged around that centre. For the reading of free words, nothing the AI industry has built comes close to a language model, and a small one, of a few billion learned numbers or fewer, now runs on an ordinary machine with no graphics card.

The AI industry also knows that small models err more than large ones, and it measures them on public test sets that no organisation wrote.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**An answer goes through its steps in a fixed order, and the AI model is the last of them: it is asked one closed question, and its answer is a reading of the person's words, never a fact.**

The Softanza library keeps a record of the small models it measured, task by task, against a plain program doing the same task. Of the models under one billion learned numbers, on three tasks, it concludes in four words: "none earns a place". The record then names the first model that did. The agent of this chapter uses that one.

## The order of an answer

A question goes through the same steps in the same order, and the answer names the step that gave it.

1. The knowledge. A fact, or a chain of facts along a law. Steps `knowledge` and `partial`.
2. The texts. A passage of the organisation's documents, quoted whole. Step `text`.
3. The library's door, in a folder that declares it: the Softanza library's own definitions, for an agent that answers on the library. Step `library`.
4. The model, in a folder that names one and whose court upheld it. Step `named`.
5. The owner's refusals. Step `not-mine`.
6. The refusal: `no-fact` or `outside`.

Each step is tried only when those before it gave nothing. So a question that a fact answers never reaches a model, and on the folders of this book most questions end at the first step.

The order is a ranking of trust. A fact was written, compiled and held to golden questions. A passage was written by the organisation. A model was written by nobody: its behaviour was learned. It is asked when everything the organisation wrote has been tried.

## The same line, without and with

The depot's knowledge says that Salif keeps the paint shelf. A person says it otherwise. First, the program alone.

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

This is the refusal of chapter 2. The fact exists, the name was found, and two words stand between them. Now the same folder on a machine that holds the model it names.

```file samples/depot/models/use.txt 3-4
```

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

Answered, and read the answer in two halves.

The first half is new: "I read this as: keeps." The agent says aloud what the model made of the person's words. If the reading is wrong, the person sees it before they see anything else.

The second half is chapter 1. The fact, its file, its line. The model did not write that sentence and did not see the price of anything. It was shown the name the program had found, the relations the knowledge holds for that name, and the person's line, and it was asked which relation the line means, or none. It answered with one of the choices. The program then looked up the edge, as it does for every question.

The step is `named`, so that a product can tell an answer that passed through a model from one that did not.

## One closed question

What the model is asked is narrow by design.

It is asked to choose, and the choices are the folder's own: the relations that the name said in the line bears in the graph, the acts the folder declares, and "none of these". It cannot answer with a relation the knowledge does not hold, because that is no choice. It cannot write a fact, because it is never asked for one.

So the worst a model can do here is choose the wrong relation among those of one name. The answer is then a true fact of the organisation that does not fit the question, and the first half of the sentence shows the misreading.

A second line, where the reading is further from the words.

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

No word of "set me back" is near "costs". No lexicon line would have been written for it. This is the reading in which the AI industry is ahead, brought into the agent for the one step where it is needed.

## An act named, and still a yes

The model may also recognise that a person's words start an act.

::: plate An act started by a reading, and its wait
```aicha needs=model
> aicha talk samples/depot as Salif
Awa: Good morning. Ask me about the depot.
> I have just counted what is on the shelves
Awa: I read this as: count the stock. Which product? ('white paint', 'primer', 'cement' and 'trowels')
> primer
Awa: How many are there?
> 14
Awa: I note that there are 14 of primer. Shall I write it? (yes, no, or change and what)
> yes
Awa: Written: primer | has-in-stock | 14 (memory/told.zknw).
> bye
Awa: Goodbye.
exit: 0
```
In words: Salif tells the agent that he has counted the shelves. The agent says that it reads this as the act of counting the stock, asks which product and how many, says the act back, and writes on his yes.
:::

The reading started the act, and the act went on as in chapter 18: its questions, its summary, its wait. The model named. Salif said yes. The library's sentence from that chapter is the whole of this plate: the model proposes.

## What I refused

**I refused the model first.** A model that reads every question would read the ones a fact answers too, and could misread them. The steps before it are exact, so they go first.

**I refused the open question.** The model is never asked "what does this mean?" It is asked "which of these?", and the list is the folder's.

**I refused the silent reading.** The agent says what it read before it answers. A reading that is hidden is a guess that looks like knowledge.

**I refused a model that no court has heard.** A folder may name a model, and the agent still does not ask it until the court of the next chapter has upheld it on the folder's own lines.

## How this chapter is checked

The step is held by the guard of the model, which stands a stub in the model's place so that every path is tried with no model on the machine: a line named as a relation, a line named as an act, a line named as none, a choice outside those offered. A second guard loads the real model and asks real lines.

The deliberate faults break the gate: a model with no verdict of the court is asked, a letter past the choices offered is taken, the model is shown every relation of the folder and not those of the name said, the agent does not say what the model named. Each was noticed.

The plates of this page marked as needing the model were run with {{n:court.model}} on {{n:measures.day}}; the first was run with none. All were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in this step, plainly. The reading of free words is what a language model does better than any rule, and the plates above use one for it.

The AI industry is ahead in what else a model can do. It drafts, summarises, translates. In this agent it chooses among a few relations.

The AI industry is ahead in size. A large model reads harder lines than a small one. The agent uses a model of one billion learned numbers, on a machine with no graphics card, at {{n:court.seconds.a.line}} seconds a line.

Aicha is ahead in the place. The model is the last step and a narrow one. It is ahead in the display: the reading is said. And it is ahead in the fall-back: the first plate of this section is what the agent does without its model, and it is a true answer.

## What is built, what is designed

A folder may name a small model, and the agent asks it one closed question after every other step. A model taught from the folder's own sentences is designed, and so is a model that rephrases an answer behind the same gate.

## Try it yourself

Here is a line that names something of the depot and asks for nothing the knowledge holds. Say what you expect the model to choose, and what the agent then says.

::: plate For you: a line the model declines
```aicha needs=model
> aicha ask samples/depot "tell me a story about paint"
Awa · depot
Q: tell me a story about paint
A: I have no fact that answers this. Close to your words, I know 'the paint shelf' and 'white paint'.
not read: 'story' and 'paint'
step: no-fact
exit: 1
```
In words: The depot's agent is asked for a story about paint. Its model names none of the folder's relations or acts, and the agent answers that it has no fact for this, with the two names close to the person's words.
:::

The model chose "none of these". That is the answer I value most from it: a model that always finds a reading is a model that guesses. The agent then did what it does with no model at all, and offered the two names it knows that hold the word "paint".

Now the unfinished part. The model declined here, and the court of the next chapter counted this line among its fourteen. But how would you know, for your own organisation, that the model declines when it should? You would write lines whose right answer is "none", as many as the lines that have one. The depot's list has two such lines, and twelve that have a meaning. That is too few, and the next chapter says what a court can and cannot conclude from fourteen lines.

The next chapter opens that court: the lines, the test, and the verdict a folder keeps.
