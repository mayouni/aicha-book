---
number: 4
title: What she knows
status: draft
---

Her knowledge is a list of sentences cut in three.

```
knowledge "market"

ontology
    is-part-of | transitive
    is-next-to | symmetric
    opens-at | unique
    costs | unique

facts
    the market | is-part-of | zindara village
    the bakery | is-part-of | the market
    amina | runs | the bakery
    the spice stall | sells | ginger
    indigo cloth | costs | 4000 francs a length
    the bakery | is-next-to | the well
    the market | opens-at | 7 in the morning

provenance
    the market | opens-at | 7 in the morning | source | text | the market's board
```

A fact is a **subject**, a **relation** and an **object**, with a bar between them. The relation is written with hyphens and read as words: `is-part-of` is said "is part of". When she answers she puts the three parts back together and adds a capital and a full stop: *The bakery is part of the market.*

That is the whole of her grammar for speaking facts, and it is enough because the owner chose the words. Write the relation as you would say it, and her sentences sound like yours.

## Three laws

The `ontology` part gives a relation a law. There are three, and each changes what a question can find.

**Transitive.** *Is the bakery part of Zindara Village?* No fact says so. Two facts chain to it, and she follows the chain:

```
A: Yes. The bakery is part of the market. The market is part of zindara village.
why:
  - the bakery | is-part-of | the market   (knowledge/market.zknw, line 11)
  - the market | is-part-of | zindara village   (knowledge/market.zknw, line 10)
```

She gives the yes *and the chain*. A yes without its facts would ask to be believed.

**Symmetric.** *What is next to the well?* The fact has the well on the right. A symmetric relation is read from both sides, so the bakery is found.

**Unique.** `costs` holds one value for a subject. Two facts that give two prices for the cloth make the folder refused, with both lines named. And later, when a person tells her a new price for something the house's knowledge already prices, she refuses to write it. Chapter 7 shows that.

## A yes is earned

The hardest rule in this chapter is when to say yes. She says it when every word of the question that carries meaning was read, the question has the shape of a yes-or-no question, and a complete chain of facts links the names in the direction asked.

When the facts run the other way she says so. *Is the market part of the bakery?*

```
A: I have no fact that says so. What I know: The bakery is part of the market.
step: partial
```

An early version said "Yes" here: it found the two names and a relation between them and did not look at the direction. The guard that now holds this case has 103 assertions, and that one was the first written after a person read three of her answers and found one beside the question.

## The source of a fact

The `provenance` part says where a fact comes from. It is printed with the answer:

```
why:
  - cement | costs | 5500 francs a bag   (knowledge/depot.zknw, line 23; source: the price board)
```

A fact she was told in conversation carries a source too, written by her: who said it, the day, the hour.

## Names

The names she knows are the subjects and objects of her facts. She finds a name in a question as it is written, without its article (*bakery* for *the bakery*), and with a final *s*. A name inside a longer name is one find, the longer.

Capitals are lowered for reading and kept for writing: `Zindara Village` in a fact is found when a person types `zindara village`, and an object is printed as the owner wrote it.

## How much she can hold

On the laptop used for this book: a question on a folder of 1,000 facts takes 0.2 seconds. On 5,000 facts, 1.7 seconds. At 20,000 facts she takes 25 seconds, because she searches her lists of names from end to end; an index is the plain remedy, and it is the kind of change her guards make safe.

Most houses that want an assistant of this kind have hundreds of facts. A folder with twenty thousand is a database, and the better design there is a folder per department and a head that chooses among them, which is chapter 11.

## Where it stands

**Built.** Facts, three laws, sources, the yes with its chain, the honest "what I know" when the chain does not close.

**Designed.** Rules inside the knowledge file (*if a stall sells food, it closes at noon on Friday*), read by the library's own engine.

**Next.** An index of names, for folders past five thousand facts.
