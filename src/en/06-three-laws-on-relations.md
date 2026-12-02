---
id: three-laws-on-relations
part: 2
number: 6
title: Three laws on relations
subject: laws on relations
stage:
  built: "the three laws, transitive, symmetric and unique; an answer computed with a law is shown with the facts that were followed; two values for a unique relation are refused, with both lines; every example of this chapter"
  designed: "another law: the unique law seen from the other end of a fact, to say that a stall has one keeper"
  next: "the laws that a working organisation asks for, found in the refusals that it receives"
says: "A relation can have a law, and this chapter shows three: transitive, where a part of a part is a part of the whole; symmetric, where what is true in one direction is true in the other; or unique, where a thing has the relation one time only; the program applies a law by following the facts one after another, and every answer shows the facts that it followed."
status: draft
research: research/ch6.md
---

The laws on relations are the whole logic of a knowledge file in Aicha, the AI agent of this book. Logic is the way of drawing a conclusion from what is known. A law is a rule about one relation. For example: what is part of a part is part of the whole. There are three laws: transitive, symmetric and unique. Each one is a single word, written once beside a relation. In this chapter I take them one at a time. For each law I show the line that gives it, a question whose answer depends on it, and what the law does not let the program conclude. I end with a fourth law that the file cannot express today.

Two words first, from chapter 5. A fact is a sentence of three parts: `fatouma | runs | the spice stall`. The relation is the middle part: `runs`.

## What is usually done

Knowledge engineering is the discipline that writes down what people know, so that a computer can reason with it. It has special languages, made for logic, in which one can say a great deal about a relation. Take the market. Such a language can say that "is run by" is the reverse of "runs". It can say that every stall has exactly one keeper. It can say that what is next to a part of the market is in the market too.

A program called a reasoner then computes everything that follows from what was written.

This power has a cost. With the richest of these languages, some questions take so long that the answer never arrives. So every such language is a choice between two things: how much you can say, and how surely the program reaches an answer.

## The principle of this chapter

**A relation has a law, transitive, symmetric or unique, or none; the program applies a law by following the facts one after another, and every answer shows the facts that it followed.**

This chapter shows three laws, the ones that knowledge of every kind needs. The program applies a fourth, `retires`: it says that what a fact points to no longer holds, as a decision that another decision replaces. Chapter 28 shows it, on the decisions of a software project.

Aicha makes the choice in one direction: say little, and always reach an answer. Three laws are few. But every answer can be checked by a person, with the file open.

## Transitive: a chain is followed

In the market's file, the ontology has this line: `is-part-of | transitive`. The ontology is the first section of a knowledge file, where laws are written. This one line means that the facts of `is-part-of` can be followed one after another.

In chapter 1, I asked whether the bakery is part of the village. The program went from the part to the whole: from the bakery to the market, from the market to the village. Now I ask from the whole.

::: plate A transitive relation, from the whole to its parts
```aicha
> aicha ask samples/market "What is part of Zindara Village?"
Kadi · market
Q: What is part of Zindara Village?
A: The market is part of zindara village. The bakery is part of the market. The spice stall is part of the market. The cloth stall is part of the market.
why:
  - the market | is-part-of | zindara village   (knowledge/market.zknw, line 10)
  - the bakery | is-part-of | the market   (knowledge/market.zknw, line 11)
  - the spice stall | is-part-of | the market   (knowledge/market.zknw, line 12)
  - the cloth stall | is-part-of | the market   (knowledge/market.zknw, line 13)
step: knowledge
exit: 0
```
In words: The agent is asked what is part of the village. It gives the market, then the three stalls that are part of the market, each with its fact.
:::

Four facts answer one question. Only the first one names the village. The three others name the market. The program reached them because the market is itself part of the village.

Notice what the agent did not say. It did not say "The bakery is part of zindara village" as a sentence of its own. No line of the file says so. It said the two things that are written, in the order that leads to the conclusion.

I chose this on purpose. If the program printed a computed sentence as if it were a fact, the owner would look for it in the file, and would not find it. So the answer is the chain of facts.

What happens without the law? Remove the line from the ontology, and the same question gets one fact: the market. The three stalls are not reached. One word makes that difference.

## Symmetric: true in both directions

The ontology also has this line: `is-next-to | symmetric`. The file says that the spice stall is next to the bakery. It does not say that the bakery is next to the spice stall.

::: plate A symmetric relation, read from its other side
```aicha
> aicha ask samples/market "Is the bakery next to the spice stall?"
Kadi · market
Q: Is the bakery next to the spice stall?
A: Yes. The spice stall is next to the bakery.
why:
  - the spice stall | is-next-to | the bakery   (knowledge/market.zknw, line 25)
step: knowledge
exit: 0
```
In words: The agent is asked whether the bakery is next to the spice stall. It says yes, and shows the fact, which is written from the spice stall's side.
:::

The agent says yes, from a fact that is written the other way round. Look at the answer: it keeps the order of the fact, "The spice stall is next to the bakery". So the person sees the sentence that the organisation really wrote.

This law saves writing. Without it, an owner must write every pair of neighbours twice, and one day forgets one of the two lines. With it, one line is enough.

Do not confuse this with something that every relation allows. Take a relation with no law: `fatouma | runs | the spice stall`. It answers "Who runs the spice stall?". It also answers the question from the other end.

::: plate A plain relation, asked from its subject
```aicha
> aicha ask samples/market "What does Fatouma run?"
Kadi · market
Q: What does Fatouma run?
A: Fatouma runs the spice stall.
why:
  - fatouma | runs | the spice stall   (knowledge/market.zknw, line 15)
step: knowledge
exit: 0
```
In words: The agent is asked what Fatouma runs. It answers from the same fact that says who runs the spice stall.
:::

A fact has two ends, and a question may start from either end. That is true for every relation, and it needs no law.

The symmetric law says more. It says that the relation itself is true in both directions. Fatouma runs the stall, and the reverse is false. But if the stall is next to the bakery, the bakery is next to the stall.

## Unique: one value, or a refusal

Two lines of the ontology use the third law: `costs | unique` and `opens-at | unique`. A product has one price. The market has one opening hour. The price and the hour are values: a value is the third part of such a fact.

This law does not help the program to answer. It forbids something. Here are two lines from the file of a shop, which I wrote to show the refusal.

```file lessons/unsound/knowledge/shop.zknw 11-12
```

Tea has two prices. I ask the program to check the folder, with the command `check`. A command is a line that you type for the program.

::: plate A unique relation with two values
```aicha
> aicha check lessons/unsound
Aicha folder: lessons/unsound
…
  [zknw-unique @ knowledge/shop.zknw, line 12] 'tea' already has a value for 'costs' ('500 francs a box', knowledge/shop.zknw, line 11). The relation is unique, which allows one value: remove one of the two lines.
…
The folder is refused.
exit: 2
```
In words: The program checks a shop's folder in which tea has two prices. It refuses the second price, names the line of the first, and refuses the folder.
:::

The folder is refused. The two lines marked `…` stand for lines of the answer that I left out. Read the refusal. Between the brackets are a short code for this refusal, then the file and the line: line 12. After the brackets, the sentence says what is wrong, and what to do: tea already has a price, at line 11, and one of the two lines must go. The last line, `exit: 2`, is the number that means a refused folder.

Which price did the program keep? Neither. It does not keep the newer one, or the higher one, or the first one. Which price is true is a fact about the shop, and the program cannot know it. It stops, and the owner opens the file at those two lines.

A folder that contradicts itself answers no question at all. That is the purpose of the law. An agent that kept two prices for tea would give one of them to a customer, and it might be the wrong one.

One detail about the direction of this law. `costs | unique` says that tea has one price. It does not say that a price belongs to one product: coffee may cost 500 francs too.

## What a law cannot conclude

The program applies a law to one relation at a time. It never joins two different relations to reach a conclusion.

::: plate Two relations that the program does not join
```aicha
> aicha ask samples/market "Is the well part of the market?"
Kadi · market
Q: Is the well part of the market?
A: I have no fact that says so. What I know: The market is part of zindara village.
why:
  - the market | is-part-of | zindara village   (knowledge/market.zknw, line 10)
step: partial
exit: 0
```
In words: The agent is asked whether the well is part of the market. It says that no fact says so, and gives what it knows of the market under that relation.
:::

A person at the market would say yes. The well is next to the bakery, and the bakery is in the market. But that reasoning joins two relations: `is-next-to` and `is-part-of`. No law of the file says that what is next to a part is itself a part.

So the program gives what it has under `is-part-of`, and it stops. The word after `step:` is `partial`: a part of what was asked. If the well really is part of the market, the owner writes it. It takes one line.

This chapter gives something up, and gains something. With three laws, each on one relation, every question is decided quickly, and every answer can be checked by hand. In return, the owner writes down some things that a richer logic would have computed.

## What I chose not to do

**I refused to settle a contradiction.** Two prices for one product are refused, with both lines. A program that kept the later one would be deciding a fact of the organisation.

**I refused to guess a law from the facts.** Suppose that every pair of neighbours in a file is written in both directions. The relation still has no law until the ontology says `symmetric`. A law is a decision of the owner.

**I refused to print a computed sentence as if it were a fact.** A conclusion is shown as the chain of facts that leads to it. The file remains the only place where a fact is written.

**I refused a law that silently applies to nothing.** Suppose that the name of a relation is typed with one wrong letter in the ontology. Its law would be switched off, and no answer would say so. The check reports a law that no fact uses. Chapter 7 shows it, with the word `is-part-off`.

## The tests behind this chapter

A guard is a small program that tests Aicha. The guards of this chapter ask three questions.

1. A transitive question, from the part to the whole, and from the whole to its parts.
2. A symmetric question, from the side that is not written.
3. A check on a folder where a unique relation has two values.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here each law is switched off in turn: the symmetric relation is no longer read from its other side, the transitive relation is no longer followed, the unique law is no longer checked. On {{n:faults.day}}, a guard noticed each one.

## Where the usual way is better

Knowledge engineering, with its languages of logic, does two things better.

| | Knowledge engineering | Aicha |
|---|---|---|
| What a logic can say | It can join two relations, count how many keepers a stall has, and say that a keeper is never a product. With it, the well of this chapter would be inside the market. | It has three laws, each on one relation. |
| Rules | It keeps rules of the form "if this and this, then that", and applies them when the facts change. | The drought rule of chapter 5 is kept as a fact, and nobody applies it. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| Speed | Each law is applied by following facts. Chapter 8 measures the time of a whole question on files of {{n:graph.large.facts}} and {{n:graph.huge.facts}} facts. |
| Proof | The proof of an answer is the chain of facts, printed. |
| The owner | Three words, each understood after one example. |

## What is built, what is designed

The three laws are built. So is the refusal of a folder in which a unique relation has two values.

One thing is designed, which means that its plan is written and that it is not built: the unique law seen from the other end of a fact, to say that a stall has one keeper. The exercise below shows why it is needed.

## Try it yourself

The market's file gives a law to four relations, and leaves four without one: `runs`, `sells`, `is-a` and `closes-on`. For each of the four, decide whether it should have a law, and which one. Then read what the program holds. The command `graph` prints the relations of a folder.

::: plate For you: the relations and their laws
```aicha
> aicha graph samples/market
The knowledge compiles into a graph: 16 nodes, 18 edges, 8 relations, 4 laws.
  is-part-of              4 edges   transitive
  runs                    3 edges
  sells                   3 edges
  is-a                    3 edges
  costs                   1 edge   unique
  is-next-to              2 edges   symmetric
  opens-at                1 edge   unique
  closes-on               1 edge
exit: 0
```
In words: The program prints the market's relations, each with the number of its facts and its law where it has one.
:::

Read the first line. "Compiles into a graph" means: is checked, then turned into a graph. A graph is the form in which the program keeps the knowledge. In it, a node is a name, and an edge is a fact: the market has sixteen names and eighteen facts. "4 laws" means that four relations have a law. Chapter 8 explains the graph. Each following line gives one relation, the number of its facts, and its law if it has one.

Now compare with your answers.

`sells` has no law, and that is right: a stall sells several things.

`is-a` could be transitive if the organisation had categories inside categories: if ginger were a spice, and a spice were a product. Here it has none.

`closes-on` is the interesting one. Should it be unique? Then a market that closes on Friday and also on a feast day would be refused. A law is a statement about the organisation, and only its owner can make it.

Now `runs`. You want to say that a stall has one keeper. You write `runs | unique`. Read the law again: it says that Fatouma runs one stall. That is a different law. The law that you wanted starts from the other end of the fact, from the stall, and the file has no word for it today. This is the fourth law, the one that is designed.

The next chapter checks the file as a whole: what the program verifies before the first question, and what each refusal says.
