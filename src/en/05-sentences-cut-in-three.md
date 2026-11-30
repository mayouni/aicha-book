---
id: sentences-cut-in-three
part: 2
number: 5
title: Sentences cut in three
subject: sentences cut in three
stage:
  built: "the knowledge file: three sections, a fact of three parts, a law of two, a source of six; every fact kept with its file and its line; several files read as one knowledge; the runs of this page"
  designed: "rules of derivation written in the same file, beside the three laws"
  next: "the first hundred facts of an organisation, written by its own people and compiled without help"
status: draft
research: research/ch5.md
---

Sentences cut in three are how an organisation writes what it knows: a subject, a relation and an object, with a bar between them. In this chapter I read one knowledge file from its first line to its last. I show what a fact is, what the program says from it, and what the two other sections add: the ontology, which says what a relation means, and the provenance, which says who said so. I end on a rule that the file can hold and the program cannot yet apply.

## What is usually done

Knowledge engineering is the discipline that writes down what people know so that a machine can reason on it. Its expert systems of the 1980s held rules taken from specialists, one interview at a time, and its own people named the obstacle they met: the knowledge acquisition bottleneck. Its later standards write knowledge as triples, a subject, a predicate and an object, and describe the classes and the properties of a domain in an ontology, with a language of logic to state what follows from what. Large companies hold graphs of billions of such triples. The work asks for specialists, the ontologists, and for tools made for them.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**An organisation writes what it knows as sentences of three parts, a subject, a relation and an object, in one file of three sections, and a person who knows the organisation can write it.**

On 29 November 2026 I described what this does to knowledge engineering, as typed: knowledge engineering "is turned to a simple file and strcture that asks you to fill your domain knowledge on a list of sentences cut in three : ontlogy, facts, and provenance."

## The file, whole

Here is the knowledge of the market, every line of it.

```file samples/market/knowledge/market.zknw
```

The first line names the domain: `market`. That name is the one the agent prints after its own, and the one it gives when a question is outside: "That is outside the 'market' domain". Then come three sections, each opened by its name alone on a line: `ontology`, `facts`, `provenance`. A line that begins with `#` is a comment. The indentation is for the eye.

A folder may hold several such files, one for the stalls and one for the prices. The program reads them as one knowledge.

## A fact has three parts

A fact is one line under `facts`: a subject, a relation, an object. `fatouma | runs | the spice stall`. The subject and the object are names, written as the organisation says them. The relation is a word of the organisation too, with hyphens where it has several words: `is-part-of`, `opens-at`.

The object is sometimes a name of the knowledge and sometimes a value: `4000 francs a length`, `7 in the morning`. The program does not tell them apart and does not need to. It keeps what was written.

Now a question that two facts answer.

::: plate Two facts for one question
```aicha
> aicha ask samples/market "What does the spice stall sell?"
Kadi · market
Q: What does the spice stall sell?
A: The spice stall sells ginger. The spice stall sells dried pepper.
why:
  - the spice stall | sells | ginger   (knowledge/market.zknw, line 17)
  - the spice stall | sells | dried pepper   (knowledge/market.zknw, line 18)
step: knowledge
exit: 0
```
In words: The agent is asked what the spice stall sells. It answers with two sentences, one for each fact, and shows both facts with their lines.
:::

Compare each sentence with its fact. The bars are gone, the first letter is a capital, a full stop closes it. Nothing else changed. The agent's sentence is the organisation's sentence, said back. That is why a fact is written as a person would say it: `the spice stall | sells | ginger` reads aloud.

A name is found whatever its capitals, and it is said as it was first written. A fact written twice is held once.

## What a thing is

One relation has a reading of its own: `is-a`. It says what a thing is.

::: plate The relation that says what a thing is
```aicha
> aicha ask samples/market "What is ginger?"
Kadi · market
Q: What is ginger?
A: Ginger is a product.
why:
  - ginger | is-a | product   (knowledge/market.zknw, line 20)
step: knowledge
exit: 0
```
In words: The agent is asked what ginger is. It answers that ginger is a product, from the fact that says so.
:::

`is-a` gives the organisation its kinds: products, stalls, keepers. Nothing declares a kind in advance. A kind exists when a fact names it. Chapter 18 uses it: an act that asks "which product?" accepts the names that some fact calls a product, and no other.

And a person may ask for everything about one name.

::: plate Everything the knowledge holds on one name
```aicha
> aicha ask samples/market "Tell me about the spice stall"
Kadi · market
Q: Tell me about the spice stall
A: The spice stall is part of the market. Fatouma runs the spice stall. The spice stall sells ginger. The spice stall sells dried pepper. The spice stall is next to the bakery.
why:
  - the spice stall | is-part-of | the market   (knowledge/market.zknw, line 12)
  - fatouma | runs | the spice stall   (knowledge/market.zknw, line 15)
  - the spice stall | sells | ginger   (knowledge/market.zknw, line 17)
  - the spice stall | sells | dried pepper   (knowledge/market.zknw, line 18)
  - the spice stall | is-next-to | the bakery   (knowledge/market.zknw, line 25)
step: knowledge
exit: 0
```
In words: The agent is asked about the spice stall. It gives the five facts in which the stall stands, as subject or as object.
:::

Five facts, and in one of them the stall is the object: Fatouma runs it. The program gathered every fact that touches the name, from either side. Chapter 8 shows why that costs one lookup.

## The ontology

The first section is short: four lines in the market's file. Each gives a relation and a law. `is-part-of | transitive`. `is-next-to | symmetric`. `opens-at | unique`. `costs | unique`.

A law says how a relation behaves, and the program applies it to every fact of that relation. There are three laws and no more. Transitive: what holds from a first name to a second and from the second to a third holds from the first to the third. Symmetric: what holds in one direction holds in the other. Unique: a name bears the relation once.

In knowledge engineering, an ontology is a large construction. Here it is a list of relations with one word beside each. A relation with no line in the ontology is a plain relation: it holds where it is written, and nowhere else. `runs` and `sells` are plain. The next chapter reads the three laws one by one.

## The provenance

The third section says where a fact comes from. A line of it repeats the fact and adds three parts: the word `source`, a kind, and the source itself.

::: plate A fact with its source
```aicha
> aicha ask samples/market "When does the market open?"
Kadi · market
Q: When does the market open?
A: The market opens at 7 in the morning.
why:
  - the market | opens-at | 7 in the morning   (knowledge/market.zknw, line 26; source: the market's board)
step: knowledge
exit: 0
```
In words: The agent is asked when the market opens. It answers from one fact, and gives the line of the fact and the source its owner wrote for it.
:::

The reason now has two addresses. The line says where the fact is written in the folder. The source says where the organisation took it from: the market's board. A person who doubts the answer goes to the board.

Not every fact needs a source. Who runs a stall is known to everyone at the market. An opening hour, a price, a rule are the facts a visitor may contest, and those are the ones an owner gives a source to. In the bakery's folder, the two prices cite the baker's price board and the drought rule cites the elders' meeting.

A source is the source of a fact. A line of provenance that names a fact the file does not hold is refused, and chapter 7 shows the refusal.

## What I refused

**I refused a language of classes and types.** The ontologies of knowledge engineering declare classes, properties, domains and ranges before the first fact. A shop's owner does not think in those words. A kind appears when a fact names it, and a relation gets a law when it needs one.

**I refused free text as knowledge.** A paragraph of the organisation's rules is not a fact, and the program does not reason on it. It can be quoted whole, with its place, and chapter 10 shows how. What the program derives from is written in three parts.

**I refused to compute on values.** `4000 francs a length` is kept and said as written. The program does not add two prices or compare two hours, because nothing in a sentence of three parts says what the unit is. A total is the work of an engine made for numbers.

**I refused a fact with no place.** Every fact is kept with its file and its line from the moment it is read, and every answer prints them.

## How this chapter is checked

The reading of the knowledge is held by the guard that owns it, with its assertions on what a file may hold and what each question gets from it. A fact of two parts is refused with its line. A bar written inside a part is read back as a bar. A fact written three times is held once. A source is shown for its own fact only.

The deliberate faults break the reading one line at a time: a fact of two parts is accepted, a source that has not six parts is passed over, the reason of an answer is never kept. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

Knowledge engineering is ahead in what can be stated. Its languages say that every stall has exactly one keeper, that a keeper is a person, that two classes share no member, and a reasoner draws the consequences. The three laws of this file say three things about a relation.

Knowledge engineering is ahead in exchange. A graph written in its standards is read by many tools. This file is read by this program, and it is plain enough for any other to read.

Knowledge engineering is ahead in numbers and in time. A fact here has no date and its values are words.

Aicha is ahead in who can write it. The file asks for sentences, and whoever knows the organisation has them. It is ahead in the place of each fact. And it is ahead in what happens next: the file is compiled, and a fault in it is refused with its line.

## What is built, what is designed

The file has three sections, and the program reads every line of each or refuses it. Rules of derivation written in the same file, beside the three laws, are designed.

## Try it yourself

Here is a fact from the bakery's folder that is a rule. The elders of the village decided it, and the baker wrote it down with its source.

```file samples/amina/knowledge/bakery.zknw 26-27
```

Ask the agent what the rule says, and it answers.

::: plate For you: a rule kept as a fact
```aicha
> aicha ask samples/amina "What does the drought rule say?"
Aicha · bakery
Q: What does the drought rule say?
A: The drought rule says no family buys more than two loaves a day in a drought.
why:
  - the drought rule | says | no family buys more than two loaves a day in a drought   (knowledge/bakery.zknw, line 27; source: the elders' meeting)
step: knowledge
exit: 0
```
In words: The agent is asked what the drought rule says. It quotes the rule from the fact, with the elders' meeting as its source.
:::

The agent can say the rule and name who set it. Now ask yourself what it answers to "May a family buy three loaves today?". It knows the rule as an object of three parts. It does not know what a loaf is to a family, or whether today is a drought. The rule is kept. It is not applied.

That is the unfinished part, and it is real. How would you write this rule so that a program could apply it? Try it in sentences of three parts. You will need a count, a day and a condition, and you will see why I have kept derivation rules as a design until the three laws have served an organisation for a season.

The next chapter reads those three laws, one relation at a time.
