---
id: three-laws-on-relations
part: 2
number: 6
title: Three laws on relations
subject: laws on relations
stage:
  built: "the three laws, transitive, symmetric and unique, each applied by a walk on the graph; a derived answer printed with its chain; a contradiction of the unique law refused with both lines; the runs of this page"
  designed: "a fourth law, the unique law read from the object's side: one keeper for each stall"
  next: "the laws that an organisation at work asks for, taken from its refusals"
status: draft
research: research/ch6.md
---

The laws on relations are the whole logic of a knowledge file: three words, transitive, symmetric and unique, each written once beside a relation. In this chapter I take them one at a time. For each I show the line that declares it, a question whose answer depends on it, and what the program does where the law stops. I end on a fourth law that the file has no word for.

## What is usually done

The logics that knowledge engineering uses are rich. They state that a relation is the inverse of another, that it holds between exactly two classes, that a thing has at most one or at least two of something, that two relations chained give a third. A program called a reasoner draws what follows, and for the richest of these logics research has shown that some questions take a time that grows beyond use, or have no procedure that always ends. So each standard is a chosen trade between what can be said and what can be decided.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**A relation bears one of three laws, transitive, symmetric or unique, or none; each law is applied by following the facts one after another, and every derived answer shows the facts it followed.**

The library's architecture of intelligence, in its third law of July 2026, asks it of every verdict: "Every verdict explains itself".

## Transitive: a chain is followed

`is-part-of | transitive`. One line in the ontology, and every fact of that relation can now be chained. The first chapter asked whether the bakery is part of the village, and the program went up: bakery, market, village. Here I ask the question from the other end.

::: plate A transitive relation, followed downward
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

Four facts for one question. One of them names the village. The three others name the market, and the program reached them because the market is itself part of the village. It did not say "the bakery is part of zindara village" as a sentence of its own: no line of the file says so. It said the two things that are written, in the order that makes the conclusion.

That choice is deliberate. A derived sentence printed like a fact would look like one, and the owner would search the file for a line that is not there. The chain is the answer.

Remove the law from the ontology and the same question gets one fact: the market. The stalls are no longer reached. One word in one line carries that difference.

## Symmetric: read from either side

`is-next-to | symmetric`. The file says that the spice stall is next to the bakery. It does not say that the bakery is next to the spice stall.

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

Yes, from a fact written the other way round. The answer keeps the fact's own order: the spice stall is next to the bakery. The person sees which sentence the organisation wrote, and reads the law in the gap between the question and the answer.

A symmetric law halves the writing. Without it, an owner writes every neighbour twice and one day forgets one side. With it, the forgotten side cannot exist.

A plain relation is also read from both ends, in a different sense. `fatouma | runs | the spice stall` answers "Who runs the spice stall?" and it answers this too.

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

The fact is one edge with two ends, and a question may hold either end. That is true of every relation and needs no law. Symmetry says more: that the relation itself holds in both directions, so that the bakery is next to whatever is next to it.

## Unique: one, or a refusal

`costs | unique`. A product has one price, the market has one opening hour. The unique law does not help to answer. It forbids. Here are two lines of a shop's file, written to be refused.

```file lessons/unsound/knowledge/shop.zknw 11-12
```

::: plate A unique relation borne twice
```aicha
> aicha check lessons/unsound
Aicha folder: lessons/unsound
…
  [zknw-unique @ knowledge/shop.zknw, line 12] 'tea' already bears 'costs' (to '500 francs a box', knowledge/shop.zknw, line 11); the relation is unique.
…
The folder is refused.
exit: 2
```
In words: The program checks a shop's folder in which tea has two prices. It refuses the second price, names the line of the first, and refuses the folder.
:::

Refused, with both lines named. The program does not keep the newer price, or the higher, or the first. Which of the two is true is a fact about the shop, and the program has no way to know it. It stops, and the owner opens the file at line 11 and line 12.

A folder with a contradiction answers no question at all. The whole folder is refused, and that is the point of the law: an agent that held two prices for tea would give one of them to a customer.

The unique law reads from the subject. `costs | unique` says that tea has one price. It does not say that one price belongs to one product: coffee may cost 500 francs too.

## Where a law stops

The laws are applied one relation at a time, and the program never joins two of them into a conclusion. The first chapter showed it: the spice stall is next to the bakery, the bakery is next to the well, and the program did not say that the spice stall is next to the well. Here is the same border between two relations.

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

A person at the market would say yes: the well is next to the bakery, and the bakery is in the market. The program has no law that turns "next to a part" into "a part". Nobody wrote one, so it gives what it holds under `is-part-of` and stops. If the well is part of the market, the owner writes it: one line.

This is the trade of the chapter. With three laws, each on one relation, every question is decided by a short walk and every answer can be checked by hand. The price is that the owner writes down some things a richer logic would have derived.

## What I refused

**I refused to settle a contradiction.** Two prices for one product are refused with both lines. A program that picked the later one would be deciding a fact of the organisation.

**I refused to infer a law from the facts.** If every neighbour in a file happens to be written from both sides, the relation is still plain until the ontology says symmetric. A law is a decision of the owner, and the facts of one morning do not make it.

**I refused the derived fact printed as a fact.** A conclusion is shown as its chain. The file stays the only place where a fact is written.

**I refused a law that applies to nothing, in silence.** A relation's name typed with one letter wrong in the ontology would switch its law off, and no answer would say so. The check gives a notice for a law that no fact bears and no act writes. Chapter 7 shows it on the word `is-part-off`.

## How this chapter is checked

The laws are held by the guards of the answering step and of the graph. They ask a transitive question upward and downward, a symmetric question from the unwritten side, and they plant a second edge of a unique relation before and after the first.

The deliberate faults then switch each law off in turn: a symmetric relation is no longer read from its other side, a transitive relation is no longer followed, the unique law is not checked, a second edge is accepted when it comes after the first. Each was noticed, on {{n:measures.day}}.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

Knowledge engineering is ahead in what a logic can say. A relation chained with another, a count of how many, a class that excludes another: its standards state them and its reasoners draw the consequences. The well of this chapter would have been inside the market.

Knowledge engineering is ahead in rules. A rule engine holds "if this and this, then that" and fires it when the facts change. The drought rule of chapter 5 is kept here as a fact and applied by nobody.

Aicha is ahead in the walk. Each law is decided along the facts in a time I measure in chapter 8, on files of {{n:graph.large.facts}} and {{n:graph.huge.facts}} facts. It is ahead in the proof, which is the chain, printed. And it is ahead in the owner: three words, each understood after one example.

## What is built, what is designed

The three laws are applied, and a contradiction of the unique law refuses the folder. The unique law read from the object's side is designed: one keeper for each stall.

## Try it yourself

The market's file gives a law to four relations and leaves four plain. Go through the plain ones, `runs`, `sells`, `is-a`, `closes-on`, and decide for each whether it should bear a law. Then read what the program holds.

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

`sells` stays plain: a stall sells several things. `is-a` could be transitive if the organisation had kinds of kinds, and here it has none. `closes-on` is the interesting one. Should it be unique? A market that closes on Friday and on a feast day would then be refused. The law is a statement about the organisation, and only its owner can make it.

Now `runs`. You want to say that a stall has one keeper. Write `runs | unique` and read the law again: it says that Fatouma runs one stall, which is another promise. The promise you wanted reads from the object's side, and the file has no word for it. It is the first candidate for a fourth law, and it is unfinished: I have not decided its name.

The next chapter compiles the file: what is checked before the first question, and what each refusal says.
