---
id: a-language-of-the-domain
part: 3
number: 11
title: A language of the domain
subject: language of the domain
stage:
  built: "the Domain Language Model of a folder at its first rung: a closed vocabulary of names and relations, the words people use, the sentences the agent says, the golden questions that test it; every sentence it reads has one meaning, and every other is refused"
  designed: "the second rung: a small neural model taught from the folder's own sentences, each one valid by construction, for fluency only"
  next: "the Domain Language Model of one organisation, used by its people for a season and judged by them"
status: draft
research: research/ch11.md
---

A language of the domain is what a folder becomes once it compiles: a closed set of names, relations and words, in which every sentence the agent reads has one meaning. I call it the Domain Language Model of the organisation. In this chapter I say why a folder of text deserves the name of a model, and what it has that a model trained on text has not. I show its border, its test set, and its two rungs. I end on a count for you to make.

## What is usually done

A language model, in the AI industry, is a program that has learned from a great body of text how words follow each other. A large one covers every subject. A small one, of a few billion learned numbers or fewer, runs on one machine. To make a model speak of one organisation, the AI industry tunes it: the model is trained further on the organisation's documents, and it then writes more like them.

Tuning needs data, a machine with a graphics card, and a way to tell whether the tuned model is better. What comes out is still a model of how words follow each other. It is more likely to say the organisation's things, and it has no list of them.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**The language model of an organisation is its own language written down, its names, its relations, its words, its sentences and its questions: nothing in it was learned by training, and outside its language it refuses.**

My ruling of 13 July 2026, in the library's architecture of intelligence, named it and made a promise: "Any Softanza project that supplies a knowledgebase can ship its DLM FREE to the users of its knowledge-based domain -- the domain gains its own governed voice at zero cost." DLM stands for Domain Language Model.

## Why call it a model

A language model answers two questions about a sentence. Does it belong to the language? And what does it mean, so that something can be said in return?

A model trained on text answers both by likelihood, for every sentence of every language. It never says "this is no sentence of mine".

A folder answers both exactly, for one small language. A question belongs to the market's language when the program reads in it a name of the knowledge, a relation, or a word the lexicon gives a meaning to. Its meaning is a lookup on the graph. And what is said in return is a sentence made from an edge, or one of the agent's own sentences. Every other question is outside, and the agent says so.

That is a model in the full sense: a thing that decides membership and meaning. It is deterministic, which here means that the same question always gets the same reading. The same document of July 2026 describes this first rung in its own words: "A usable, governed domain language model with ZERO training, ZERO cost".

## The parts of the model

The library's ruling lists what a Domain Language Model is made of: a grammar of the domain, a lexicon, templates, and golden sets. A folder holds each as a file that a person reads.

| Part of the model | In the folder | Who writes it |
|---|---|---|
| the vocabulary: what can be named | the names and the relations of `knowledge/` | the owner |
| the grammar: how a question is read | the reading rules of the program, and `lexicon/reading.txt` for a language other than English | the program, and the owner |
| the lexicon: people's words | `lexicon/says.txt` | the owner |
| the templates: what the agent says | the facts themselves, and `persona/sentences.txt` | the owner |
| the golden set: what must be answered | `goldens/` | the owner |

Nothing in that table is a number learned from data. Each line is a text, and the last four chapters compiled three of them.

## The border, said aloud

A model of a language must know where the language ends. The agent says it in figures.

::: plate The size of the language, in the refusal itself
```aicha
> aicha ask samples/market "What is the weather today?"
Kadi · market
Q: What is the weather today?
A: That is outside the 'market' domain (I know 16 names and 8 relations).
step: outside
exit: 1
```
In words: The agent is asked about the weather. It says that the question is outside its domain, and gives the number of names and relations it knows.
:::

Sixteen names and eight relations: that is the vocabulary. The sentence is the model describing itself. A person who meets it knows that this agent speaks of a small world and nothing else.

Inside the border, the reading does not depend on how the question is dressed.

::: plate A question with no capital where one belongs, and no question mark
```aicha
> aicha ask samples/market "who RUNS the SPICE STALL"
Kadi · market
Q: who RUNS the SPICE STALL
A: Fatouma runs the spice stall.
why:
  - fatouma | runs | the spice stall   (knowledge/market.zknw, line 15)
step: knowledge
exit: 0
```
In words: The agent is asked who runs the spice stall, in capitals and with no question mark. It gives the same answer as in chapter 1, from the same fact.
:::

The same answer as the first plate of this book, letter by letter. The sentence belongs to the language whatever its capitals, and its meaning is the same edge.

## The test set

A model is judged on a test set. The Domain Language Model of a folder carries its own: the golden questions. Chapter 7 asked the market's nine. Here are those of a bakery whose language is Arabic.

::: plate The golden questions of a folder in Arabic
```aicha
> aicha goldens campaign/makhbaza
  [AS WRITTEN] من يدير المخبزة؟
  [AS WRITTEN] ماذا تبيع المخبزة؟
  [AS WRITTEN] كم ثمن الخبز؟
  [AS WRITTEN] هل المخبزة جزء من قرية الزيتونة؟
  [AS WRITTEN] ما هو الخبز؟
  [AS WRITTEN] متى تفتح المخبزة؟
Golden questions: 6, as written: 6, different: 0
exit: 0
```
In words: The program asks the six golden questions of a bakery's folder written in Arabic: who runs the bakery, what it sells, the price of bread, whether it is part of the village, what bread is, and when it opens. Each is answered as written.
:::

Six of six. The folders of this book hold {{n:golden.questions}} golden questions in four languages, and on {{n:measures.day}} all {{n:golden.as-written}} were answered as written.

Read what that figure is. A trained model scores a percentage on its test set, and a score of ninety leaves one answer in ten unknown. Here the comparison is letter by letter, and anything under the whole is a folder that does not compile. The golden set does not measure the model. It is a part of it.

## Two rungs

The library's design gives a Domain Language Model two rungs, and says which is which: "Rung 1 is EVERY DLM's floor; rung 2 is optional fluency."

The first rung is this chapter. It has no neural network. It reads what its vocabulary allows, answers from the graph, and refuses the rest.

The second rung is a small neural model for the same domain, taught from sentences that the first rung has checked one by one. It would write more freely. The design holds it to one rule, stated in the same document: "generations are proposals, the graph and its rules decide admission." A fluent sentence that says something the graph does not hold is refused like any other.

In Aicha the first rung is built and is the whole of what answers. Where a folder admits a small model today, it is a general one, used for a single task under a court, and Part IV reads it. A model taught from the folder itself is designed.

## What I refused

**I refused to train.** An organisation that writes its knowledge has its model the same day, on any machine, with nothing to buy. Nothing drifts, because nothing was learned: the model changes when a file changes, and the change is a line that can be read.

**I refused a model as the place of the knowledge.** In a tuned model, what the organisation knows is spread over numbers that nobody can open. Here it is a folder, and the model is what the program makes of the folder at each start.

**I refused fluency as the first goal.** The first rung speaks in the organisation's sentences, plainly. An organisation that needs a warmer voice writes warmer sentences in its persona. Fluency that could say an untrue thing waits behind the gate.

**I refused the score.** A golden question is answered as written or the folder does not compile. There is no ninety per cent.

## How this chapter is checked

The golden questions are the court of this chapter, and they are run at every compilation of every folder. The guards hold the border: a question outside the domain gets the sentence with its two counts and the exit code 1. The deliberate faults break both: a question outside the domain is marked answered, a golden question answered differently is passed as written. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in fluency. A tuned model writes a paragraph in the organisation's tone, and rephrases on request. The first rung says the fact.

The AI industry is ahead in what was never written. A model answers a question nobody foresaw, from what it absorbed. The folder answers what its language holds.

The AI industry is ahead in reading. A model understands a long, tangled sentence. The program reads names, relations and listed words, and prints what is left over.

Aicha is ahead in the cost, which is the writing of the folder and nothing else. It is ahead in ownership: the model is a set of files, and the organisation can read, correct and carry every one. And it is ahead in the border, which the model itself states in figures.

## What is built, what is designed

The first rung is built: a folder that compiles is a Domain Language Model, tested by its golden set at every compilation. The second rung, a small model taught from the folder's own checked sentences, is designed.

## Try it yourself

Measure the market's language yourself. It has sixteen names and eight relations, and its lexicon adds nine ways of saying. How many different questions can it answer with a fact?

Do not multiply sixteen by eight. Most pairs of a name and a relation have no edge: the well sells nothing. Count from the file of chapter 5 instead: each of the eighteen facts answers a question from its subject and another from its object. Then add what the laws derive, and the questions that begin with "is".

Now the unfinished part. The program prints the graph. Printing the language is the step after: the list of the questions it would answer with a fact, and those it would answer with a refusal. An owner would read that list in five minutes and see what is missing. It would be the truest description of the model, and it is designed.

Here is one line of that list, to check your reading of the border.

::: plate For you: everything the language says of one name
```aicha
> aicha ask samples/market "Tell me about Fatouma"
Kadi · market
Q: Tell me about Fatouma
A: Fatouma runs the spice stall.
why:
  - fatouma | runs | the spice stall   (knowledge/market.zknw, line 15)
step: knowledge
exit: 0
```
In words: The agent is asked about Fatouma. It gives the one fact in which she stands.
:::

One fact. That is the whole of Fatouma in this language. Whether she is a product seller, a person, or the owner of anything else, the model does not say, because the file does not.

The next chapter reads how a question's words reach those names and relations: the small words, the forms of a name, and the words the program leaves unread.
