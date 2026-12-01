---
id: sentences-cut-in-three
part: 2
number: 5
title: Sentences cut in three
subject: sentences cut in three
stage:
  built: "the knowledge file, with its three sections: a fact has three parts, a law has two, a source has six; every fact is kept with its file and its line; several files are read as one knowledge; every example of this chapter"
  designed: "rules that compute a new fact from several others, written in the same file beside the three laws"
  next: "the first hundred facts of an organisation, written by its own people"
status: draft
research: research/ch5.md
---

Sentences cut in three: that is how an organisation writes what it knows for Aicha, the AI agent of this book. Each sentence has a subject, a relation and an object, with a bar, the sign `|`, between them. In this chapter I read one knowledge file from its first line to its last. I show what a fact is, and what the program says from it. Then I show the two other sections of the file: one says how a relation behaves, and the other says where a fact comes from. I end with a rule that the file can keep and that the program cannot apply.

## What is usually done

Writing down what people know, so that a computer can reason with it, is an old discipline. It is called knowledge engineering.

In the 1980s, its programs were called expert systems. An engineer interviewed a specialist, a doctor for example, and wrote the specialist's rules into a program. It worked, and it was slow: one interview at a time.

Today the discipline writes knowledge as triples: a subject, a link, and an object. It also writes a description of the whole domain, which is called an ontology. A domain is the subject that the knowledge covers: a market, a hospital. An ontology lists the categories of things that exist in the domain, and what may be said about each. Large companies keep billions of triples this way.

This work is done by specialists, with tools made for specialists.

## The principle of this chapter

**An organisation writes what it knows as sentences of three parts, a subject, a relation and an object, in one file of three sections, and a person who knows the organisation can write it.**

The last words matter most: knowledge engineering becomes one simple file, which you fill with sentences about your own organisation. You do not need a specialist to write "Fatouma runs the spice stall".

## The file, whole

Here is the knowledge of the market, every line of it. A file whose name ends with `.zknw` is a knowledge file.

```file samples/market/knowledge/market.zknw
```

Read it from the top.

The first line gives the knowledge a name: `market`. The agent prints this name after its own. It also uses it when a question is outside its domain: "That is outside the 'market' domain".

Then come three sections, each of which begins with its name, alone on a line.

| The section | What it contains |
|---|---|
| `ontology` | In Aicha, a short list: how some relations behave |
| `facts` | What the organisation knows, one sentence on each line |
| `provenance` | Where some facts come from |

A line that begins with the sign `#` is a comment: a note for people, which the program does not read. The spaces at the beginning of a line are there to make the file easy to read.

A folder may contain several knowledge files, for example one for the stalls and one for the prices. The program reads them together, as if they were one file.

## A fact has three parts

A fact is one line under the word `facts`. Take this one: `fatouma | runs | the spice stall`. It has three parts, separated by a bar.

| The part | What it is | In the example |
|---|---|---|
| The subject | Who or what the sentence is about | `fatouma` |
| The relation | What links the subject to the object | `runs` |
| The object | The other end of the sentence | `the spice stall` |

The subject and the object are names, written as the people of the organisation say them. The relation is one of their words too. When it has several words, they are joined by hyphens: `is-part-of`, `opens-at`.

The object is sometimes a name, and sometimes a value: `4000 francs a length`, which is the price of a length of cloth, or `7 in the morning`. The program does not distinguish them: it keeps what was written. So when it counts the names of a folder, it counts the values too.

Now I ask a question that two facts answer.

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

First the lines that you know from chapter 1. Kadi is the name that the market's owner gave to the agent, `step: knowledge` says that the answer was found in the facts, and `exit: 0` says that the agent answered.

Now compare each sentence of the answer with its fact, under `why:`. The bars are gone, the first letter is a capital, and a full stop ends the sentence. Where a relation has hyphens, as in `is-part-of`, they become spaces. That is all.

So the agent's sentence is the organisation's own sentence, said back, and this is why a fact is written as a person would say it. Read `the spice stall | sells | ginger` aloud: it is already a sentence.

Two details: the program finds a name whether you type it with capital letters or without, and a fact that is written twice is kept once.

## What a thing is

One relation has a special role: `is-a`, which says what a thing is.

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

With `is-a`, the organisation names its categories: products, stalls, people. You do not announce a category in advance: it exists as soon as one fact names it.

A person may also ask for everything about one name.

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

The agent gave five facts. The agent is the program at work, so I use both words. Look at the second fact: Fatouma runs the spice stall. There the stall is the object, at the end of the sentence. The program collected every fact that contains the name, whether the name is at the beginning or at the end. Chapter 8 shows how it finds them immediately.

## The ontology

The first section of the file is short: in the market's file it has four lines. Each line gives a relation, and one word that says how this relation behaves. That word is called a law.

There are three laws, and no more.

| The law | What it means | In the market |
|---|---|---|
| `transitive` | If A is linked to B, and B to C, then A is linked to C. | The bakery is part of the market, and the market is part of the village. So the bakery is part of the village. |
| `symmetric` | If A is linked to B, then B is linked to A. | The spice stall is next to the bakery. So the bakery is next to the spice stall. |
| `unique` | A subject has this relation once. | The market opens at one hour, and a product has one price. |

The program applies a law to every fact that uses the relation.

In knowledge engineering, an ontology is a large construction. Here it is a list of relations, with one word beside each. And a relation that has no line in the ontology has no law. The program concludes nothing from it beyond the line itself. `runs` and `sells` are such relations.

The next chapter studies the three laws, one by one.

## The provenance

The third section says where a fact comes from. Provenance means origin. A line of this section has six parts. Here is the one of the market, cut into its parts.

| The part | In the market's file |
|---|---|
| 1. The subject | `the market` |
| 2. The relation | `opens-at` |
| 3. The object | `7 in the morning` |
| 4. The word `source` | `source` |
| 5. What the source is | `text`, for something written |
| 6. The source itself | `the market's board` |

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

Look at the line under `why:`. It now gives two things. The line number says where the fact is written in the folder. The source says where the organisation took the fact from: the notice board of the market. A person who doubts the answer can go and read the board.

Does every fact need a source? No: everyone at the market knows who runs a stall. But a visitor may dispute an opening hour, a price or a rule. Those are the facts to which an owner gives a source.

One rule protects this section. A source must be the source of a fact that the file contains. If a line of provenance names a fact that is not in the file, the program refuses it. Chapter 7 shows that refusal.

## What I chose not to do

**I refused to make the owner announce everything in advance.** In knowledge engineering, an ontology must list every category and every relation before the first fact is written. The owner of a shop does not think that way. Here a category appears when a fact names it, and a relation receives a law when it needs one.

**I refused ordinary paragraphs as knowledge.** A paragraph of the organisation's rules is not a fact, and the program does not reason with it. The program can quote the paragraph whole, with its place, and chapter 10 shows how. But it computes only from sentences of three parts.

**I refused to compute with values.** `4000 francs a length` is kept and said as it was written. The program does not add two prices or compare two hours. Nothing in a sentence of three parts tells it what the unit is.

**I refused a fact without a place.** From the moment a fact is read, it is kept with its file and its line. Every answer shows them.

## The tests behind this chapter

A guard is a small program that tests Aicha. One guard tests how the knowledge file is read. Here are four of the things that it verifies.

1. A fact with two parts is refused, and the refusal gives its line.
2. A name is found whether it is typed with capital letters or without.
3. A fact written twice is kept once.
4. A source is shown only for its own fact.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Three of them concern this chapter. Each one makes the copy do something wrong.

1. The copy accepts a fact with two parts.
2. The copy silently skips a source that does not have six parts.
3. The copy does not keep the reason for an answer.

A guard noticed each one.

## Where the usual way is better

Knowledge engineering, with its specialists and its tools, does three things better.

| | Knowledge engineering | Aicha |
|---|---|---|
| What can be said | It has special languages, which can say that every stall has exactly one keeper, or that a keeper is a person. A program then computes what follows. | The three laws say three things about a relation. |
| Exchange | A file written in its standard forms is read by many tools. | The file is read by Aicha. It is plain enough for another program to read. |
| Numbers and dates | It computes with numbers, and it knows when a fact was true. | A fact has no date, and its values are words. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| Who can write it | The file asks for sentences. Whoever knows the organisation has them. |
| The place of each fact | Every fact is kept with its file and its line. |
| What happens next | The file is checked as a whole, and a fault is refused with its line. Chapter 7 shows it. |

## What is built, what is designed

The file has three sections. The program reads every line of each section, or refuses it.

One thing is designed, which means that its plan is written and that it is not built: a way to write, in the same file, a rule that computes a new fact from several others. For example: if there is a drought, and a family already bought two loaves today, then that family may not buy a third. The exercise below starts from that rule.

## Try it yourself

Here is a fact from the bakery's folder. It is a rule: the elders of the village decided it, and the baker wrote it down, with its source.

```file samples/amina/knowledge/bakery.zknw 26-27
```

Ask the agent what the rule says.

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

The agent of the bakery kept the name Aicha. It can say the rule, and it can name who decided it.

Now a question for you. What does the agent answer to "May a family buy three loaves today?" Think before you read on.

It cannot answer, because for the agent the rule is the object of a fact: a group of words. It does not know what a loaf is for a family, or whether there is a drought today. The rule is kept, and it is not applied.

Here is the exercise. Write this rule so that a program could apply it, in sentences of three parts. You will need a number, a day, and a condition: something that must be true for the rule to apply, which here is the drought. You can begin with `the drought rule | allows | two loaves a day`, and then try to say when the rule applies. I give no solution, because there are several. You will see why such rules are still a design in Aicha, and why the three laws come first.

The next chapter studies those three laws, one relation at a time.
