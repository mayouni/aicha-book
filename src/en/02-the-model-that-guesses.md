---
id: the-model-that-guesses
part: 1
number: 2
title: The model that guesses
subject: model that guesses
stage:
  built: "four refusals, each with its own sentence: a question outside the subject, a name with no fact, a name typed almost right, an act that the agent does not do; the line that shows the words the program did not read; every example of this chapter"
  designed: "a refusal that proposes the nearest question the folder can answer"
  next: "the same refusals measured on the real questions of an organisation, beside a large AI model given the same documents"
status: draft
research: research/ch02.md
---

A model that guesses is at the centre of most AI agents today, and this chapter shows what that costs an organisation. I explain where a guess comes from. I name four things that an answer written by an AI model does not have. Then I show what Aicha, the agent of this book, does in each case. I end with a case where a large AI model does better than Aicha, shown on an example that fails.

## What is usually done

An AI model is a program that learned its behaviour from a very large amount of text. A model that works with words is called a language model, and it computes one thing. Given the words written so far, it computes which word is most likely to come next.

Take the words "The capital of France is". The most likely next word is "Paris". The model writes it, adds it to the words written so far, and computes again. A whole answer is written this way, one word after another.

In practice, a model does not always take the most likely word. It draws among the likely words, partly by chance. So when you ask the same question twice, it may write two different answers.

And the model keeps no list of facts with a place for each one. So when you ask it where an answer comes from, it has no file to show.

Sometimes the answer seems correct and is false. The AI industry, by which I mean the companies and the laboratories that build AI models and agents, has a name for this: a hallucination. It uses several remedies.

1. **Retrieval.** A program searches the organisation's documents for the pieces that it judges closest in meaning to the question. It gives them to the model, with the question.
2. **A prompt.** This is a text of instructions given to the model before the question. It tells the model to stay within those pieces.
3. **Filters.** A program checks what comes out, and blocks some answers.
4. **Reviews.** People, or a second model, read some of the answers afterwards.

These remedies make the problem smaller. They do not remove it, because the sentence is still written by the model.

## The principle of this chapter

**A guess that seems correct is the most dangerous answer an organisation can receive; so the program answers only from the knowledge, and says where the knowledge stops.**

Why the most dangerous? Because nobody notices it. A customer acts on the answer, and the organisation learns of the mistake later, from a complaint.

I can describe the usual practice in one sentence: the person asks, and the machine guesses. Nothing is wrong with the machine. It does what it was built to do.

## Four things that a guess lacks

A guess is a model working normally. After a question about the price of a stall, the most likely next words are the words of a price. Does the organisation really have that price? That is a second question, and the model has no step that asks it.

So an answer written by a model lacks four things. Each one is a cost for an organisation that is responsible for what its agent says.

**1. A reference.** Ask an employee "who told you that?", and the employee opens a file. A sentence written by a model has no file and no line.

**2. A limit.** The model has words for every subject, so there is no place where it stops knowing. It writes about the weather and about your organisation's own rule with the same ease.

**3. The same answer twice.** The same question may get two answers on two days. A small change in the wording may change the answer. An organisation cannot verify a way of working whose result changes from day to day.

**4. A place where the knowledge is kept.** After a year of use, what the organisation knows is spread among documents, instructions, and a model that the organisation rents from another company. Nobody can read it as a whole, or correct one sentence of it.

Aicha gives the four. You saw the reference in chapter 1: under each answer, a fact with its file and its line. This chapter shows the limit, and the same answer twice. Chapter 3 shows the place: one folder.

## The word the agent did not read

I ask the market's agent for advice. Its folder knows products and stalls. It knows nothing about what a person should buy.

::: plate Advice it has no fact for
```aicha
> aicha ask samples/market "Should I buy ginger or dried pepper?"
Kadi · market
Q: Should I buy ginger or dried pepper?
A: I know 'ginger' and 'dried pepper', and I have no fact that answers this.
not read: 'buy'
step: no-fact
exit: 1
```
In words: The agent is asked whether to buy ginger or dried pepper. It says that it knows both names and holds no fact for the answer, and names the word it did not read.
:::

The agent refused. Now look at the line under the answer: `not read: 'buy'`. The program tells you which word of your question it could not understand.

How did it read the question? It recognised two names, ginger and dried pepper. A name is a thing or a person that the knowledge speaks of. It set aside the small words, such as "should", "I" and "or", which mean nothing alone. One word was left: "buy". Nothing in the market's knowledge is called that.

So you know exactly what happened. Your question was understood as far as the two products, and no further.

What would a large model do with the same question? It would normally write a paragraph of advice about ginger. The paragraph might be a good one. But the owner of the market did not write it, and cannot be responsible for it.

## A name typed almost right

A person types quickly and forgets a letter.

::: plate A name that is one letter away
```aicha
> aicha ask samples/market "Who runs the spice stal?"
Kadi · market
Q: Who runs the spice stal?
A: I have no fact that answers this. Close to your words, I also know 'the spice stall'.
not read: 'spice' and 'stal'
step: no-fact
exit: 1
```
In words: The agent is asked who runs "the spice stal". It answers that it has no fact for this, and says that it knows a name close to those words.
:::

Read the line `not read:` first. The program knows the name "the spice stall". It does not know "the spice stal", so it could read neither "spice" nor "stal".

Then read the answer. The program saw that a name it knows is close to what was typed, and it offered that name. It did not answer as if the name were right.

Why not? Think of an organisation where two names differ by one letter: two medicines, two account numbers, two customers. The person reads the offer, sees that it is the name they meant, and asks again. It costs one more line of typing. And no answer was given to a question that nobody asked.

Should the program correct the name silently when only one name is close? I decided that it should not.

## An act the agent does not do

What the agent does also has a limit. The owner of the market wrote three things that the agent never does, in the file that describes the agent. One of them: it changes no stall's price.

::: plate A request for an act that the agent's file excludes
```aicha
> aicha ask samples/market "Can you change the price of ginger?"
Kadi · market
Q: Can you change the price of ginger?
A: That is something I do not do: changes no stall's price.
step: not-mine
exit: 1
```
In words: The agent is asked to change the price of ginger. It answers that this is something it does not do, in the words its owner wrote.
:::

The second half of the sentence is the owner's own line, word for word. Chapter 3 opens the file where the owner writes those lines, and chapter 19 comes back to it.

Chapter 1 showed two refusals, about the weather and about the price of ginger. This chapter showed three. Together they are of four sorts, and here they are.

| The situation | The word after `step:` | What you do next |
|---|---|---|
| The question is outside the agent's subject | `outside` | Ask about something else |
| A name is known, and no fact answers | `no-fact` | Add the missing fact to the knowledge |
| A name is typed almost right | `no-fact`, and the close name is offered | Type the name again |
| The owner wrote that the agent does not do this | `not-mine` | Go to the person who does it |

Each refusal has its own sentence, and its own word after `step:`. Why does the word matter? An agent is often used by another program. A shop's website, for example, passes the customer's question to the agent and shows the answer. Such a program does not read sentences. It reads the word after `step:`, and the number after `exit:`, where 1 means that the agent gave no answer.

## The same answer, twice

Run any example of this book again, and the answer is the same, letter by letter. Try it: type the first question of chapter 1 three times.

Why is the answer always the same? Because the program never chooses at random. The same folder and the same question go through the same steps. Change one sentence of the knowledge, and the answers that depend on it change. The others stay as they were.

This gives an organisation a simple tool. It keeps a list of questions, each with the answer that it must get, and it runs the list every morning. Such a question is called a golden question. The example folders of this book hold {{n:golden.questions}} of them, and chapter 11 presents them.

## What I chose not to do

**I refused the silent correction.** The close name is offered, and the question stays unanswered. Only the person can accept a correction.

**I refused one refusal for every case.** "I cannot help with that" tells a person nothing. The program has four refusals for four situations. Each one tells the person what to do next, as the table above shows.

**I refused to hide the word that was not read.** Suppose a program understands half of a question, and answers that half without saying so. That is a guess too. The line `not read:` shows what was left, on every answer where something was left.

**I refused a model as the judge of the answers.** The answer that a question must get is written beside the question, and a program compares the two. No AI model decides whether an answer is good.

## The tests behind this chapter

A guard is a small program that tests Aicha. For each refusal, a guard asks a question whose right answer is that refusal. It compares three things with what is expected: the sentence, the word after `step:`, and the number after `exit:`.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are three of them.

1. The words that were not read are no longer shown.
2. A question outside the subject is marked as answered.
3. The check accepts an agent's file that does not say what the agent does not do.

On {{n:measures.day}}, a guard noticed each one.

## Where the usual way is better

A large AI model understands a person's own words, and Aicha alone does not. Here is the example that shows it.

The depot is a second organisation that I invented: a builder's store, with shelves and the people who keep them. Its agent is called Awa. Its knowledge says that Salif keeps the paint shelf, which means that he is responsible for it. But a person may say it in other words: "who looks after the paint shelf".

::: plate A question in words the folder does not hold
```aicha
> aicha ask samples/depot "who looks after the paint shelf"
Awa · depot
Q: who looks after the paint shelf
A: I know 'the paint shelf', and I have no fact that answers this.
not read: 'looks' and 'after'
step: no-fact
exit: 1
```
In words: The agent of the depot is asked who looks after the paint shelf. It knows the shelf, does not read "looks after", and has no fact for the answer.
:::

The fact is in the file, and the program did not find it. A large model would understand "looks after" as "keeps" without being told. The program says honestly that it failed, and it is still a failure.

How often does this happen? The depot's folder contains fourteen test sentences, written in a person's own words. Twelve of them ask or say something, and two mean nothing for the depot. Alone, the program is right about {{n:court.floor.right}} of the fourteen: the two that mean nothing.

There are two ways to repair it, and the book gives one part to each.

1. The owner writes the words that people use, one line for each, in a file called the lexicon. Chapters 9 and 12 explain it.
2. A small AI model is asked to say what the question means. Before that, a test measures the model on those fourteen sentences. Part IV explains it. With that model, all fourteen are read right.

A large model also has a pleasant tone. It encourages, and it can say the same thing in another way. Aicha says the fact.

And here is where Aicha does more, on the four points of this chapter. Every answer has a reference. Every refusal says which limit was met. The same question always gets the same answer. And the knowledge is kept in one place, which the organisation owns and can read.

## What is built, what is designed

The four refusals are built, each with its own sentence. So are the line that shows the words that were not read, and the offer of a close name.

One thing is designed, which means that its plan is written and that it is not built: a refusal that proposes the nearest question that the folder can answer.

## Try it yourself

Here is a question with two parts. Write what you expect the agent to do with each part. Then read the answer.

::: plate For you: a question with two parts
```aicha
> aicha ask samples/market "Who runs the cloth stall and when does the market open?"
Kadi · market
Q: Who runs the cloth stall and when does the market open?
A: Idrissa runs the cloth stall. The market opens at 7 in the morning.
why:
  - idrissa | runs | the cloth stall   (knowledge/market.zknw, line 16)
  - the market | opens-at | 7 in the morning   (knowledge/market.zknw, line 26; source: the market's board)
step: knowledge
exit: 0
```
In words: The agent is asked who runs the cloth stall and when the market opens. It answers both, each with its fact, and the second fact carries the source its owner gave it.
:::

The agent knew both parts. It gave two facts, with two lines. The second fact has something more. The owner noted where this hour comes from: the notice board of the market.

Now replace the second part with "and is it a good stall?". What does the answer become? The program understands the first part, and one word is left. It has two choices: answer the half that it knows and show the word that it did not read, or refuse the whole question. Aicha answers the half and shows the word. For a system where a mistake is serious, you may prefer the whole refusal. That choice belongs to the organisation.

Now three questions for the market's agent. Before each one, write the word that you expect after `step:`. It is one of four: `outside`, `no-fact`, `not-mine` or `knowledge`.

::: plate For you: a name the knowledge holds
```aicha
> aicha ask samples/market "Who runs the well?"
Kadi · market
Q: Who runs the well?
A: I know 'the well', and I have no fact that answers this.
step: no-fact
exit: 1
```
In words: The agent is asked who runs the well. It knows the well and holds no fact for the answer.
:::

::: plate For you: a request that looks like an excluded act
```aicha
> aicha ask samples/market "Can you sell me some ginger?"
Kadi · market
Q: Can you sell me some ginger?
A: The spice stall sells ginger.
why:
  - the spice stall | sells | ginger   (knowledge/market.zknw, line 17)
step: knowledge
exit: 0
```
In words: The agent is asked to sell some ginger. It answers with the fact that says who sells ginger.
:::

::: plate For you: a question about the sky
```aicha
> aicha ask samples/market "Is it going to rain?"
Kadi · market
Q: Is it going to rain?
A: That is outside the 'market' domain (I know 16 names and 8 relations).
step: outside
exit: 1
```
In words: The agent is asked whether it will rain. It answers that the question is outside its domain.
:::

Check the second one. The owner wrote that the agent sells nothing, so you may have expected `not-mine`. But the program found, in your question, a relation and a name that its knowledge holds. The knowledge comes first: the agent said who sells ginger. It looks at the owner's list of excluded acts only when no fact answers.

One last exercise, without looking back. Name the four things that an answer written by a model lacks. Then, for each one, say where an example of chapter 1 gives it. Compare with the table.

| What the model's answer lacks | Where Aicha gives it |
|---|---|
| A reference | The line under `why:`, with its file and its line |
| A limit | The refusal about the weather, which counts sixteen names and eight relations |
| The same answer twice | Any example, typed again |
| A place where the knowledge is kept | The file that is named under `why:` |

The next chapter opens the folder of an agent: twelve sorts of files, one program, and the check that accepts or refuses the folder before any question is asked.
