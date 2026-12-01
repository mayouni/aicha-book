---
id: a-semantic-layer
part: 2
number: 9
title: A semantic layer replaces retrieval
subject: semantic layer
stage:
  built: "the meaning of an organisation's words, decided in files: the names and the relations of the knowledge, the lexicon that reads people's words as one of them, the passages of the organisation's texts quoted with their place; each line of the lexicon checked against the knowledge"
  designed: "a list of the words that people used and that the folder did not read, taken from the record of the exchanges, so that the owner can add them to the lexicon"
  next: "the lexicon of a working organisation, grown for some months from what its people really asked"
says: "An organisation decides once, in files, what its words mean, and this is called a semantic layer; every answer is then a fact or a passage found by one of those words and given as it was written, where the usual way, called retrieval, searches for texts that resemble the question."
status: draft
research: research/ch9.md
---

A semantic layer is a place where an organisation decides, once, what its words mean. Semantic means "about meaning". And it is called a layer because it stands between two things: the questions of people, and the knowledge. In this chapter I show that the folder of Aicha, the AI agent of this book, is such a layer. I show the lexicon: the file that reads the words of people as the words of the organisation. I compare this way with the usual one, which is called retrieval, and I give the cost of each. I end with an answer that does not say what was asked, and I repair it with one word.

## What is usually done

The words "semantic layer" come from the world of business reports. A company keeps its figures in tables. For years, each team computed "the sales of the month" in its own way, and two reports did not agree. A semantic layer puts the definitions in one place, between the tables and the people. After that, the same word means the same thing in every report.

AI agents are usually built around an AI model: a program that learned its behaviour from a very large amount of text. With such agents, the usual practice is called retrieval. To retrieve is to go and fetch. The documents of the organisation are cut into pieces. Each piece is turned into a list of numbers that stands for its meaning. When a question comes, a program fetches the pieces that are closest to it, and an AI model writes an answer from them. How can numbers stand for a meaning? Another AI model computes them, in such a way that two texts with a similar meaning receive similar numbers. So "closest" means: with the most similar numbers.

Take the market. With retrieval, the question "When is the market shut?" would fetch the pieces of the market's documents that speak of shutting. A model would then write a sentence from them. The sentence might be right. But nobody could say which line it came from.

In that practice, nobody decides what a word means. The model decides, at the moment of each answer. This is why some teams now add a semantic layer to their agents.

## The principle of this chapter

**An organisation decides once, in files, what its words mean; every answer is then a fact or a passage found by one of those words, and given as it was written.**

I can say it in another way. The knowledge in an Aicha folder is a semantic layer. It replaces the uncertain practice of retrieval with an organised practice: the knowledge engineering of chapter 5, which Aicha reduces to one simple file. The people who build the agent first write down what the organisation knows.

## Three places for meaning

A folder decides the meaning of words in three places. You already know two of them.

**The names.** "The bakery" is one thing. Chapter 8 showed that it is one node of the graph, and that every fact about it is an edge at that node.

**The relations.** `runs`, `costs`, `is-part-of`: the organisation chose each of these words, and the ontology says how each one behaves.

**The lexicon.** This is the new one. People do not ask with the words that the organisation chose. They say "price" or "how much", where the knowledge says `costs`. They say "the bread stall", where the knowledge says "the bakery". The lexicon is the file where the owner writes those words, with what each one means.

Here are four lines of the market's lexicon.

```file samples/market/lexicon/says.txt 2-5
```

Each line has an equals sign. On its left are the words that people use, with a bar between two ways of saying the same thing. On its right is one name or one relation of the knowledge. So `price | how much = costs` reads: when a person says "price" or "how much", understand the relation `costs`.

## People's words, the organisation's meaning

I ask a question with a word that the knowledge does not contain.

::: plate A question in a word the knowledge does not hold
```aicha
> aicha ask samples/market "What is the price of indigo cloth?"
Kadi · market
Q: What is the price of indigo cloth?
A: Indigo cloth costs 4000 francs a length.
why:
  - indigo cloth | costs | 4000 francs a length   (knowledge/market.zknw, line 23)
step: knowledge
exit: 0
```
In words: The agent is asked the price of indigo cloth. It reads "price" as the relation "costs", and answers from the fact.
:::

The knowledge has no word "price". The lexicon turned it into `costs`. The graph gave the fact. And the answer is the fact, in the organisation's own words.

Now a question where neither the name nor the relation is the organisation's word.

::: plate Two lexicon lines at work in one question
```aicha
> aicha ask samples/market "Who keeps the bread stall?"
Kadi · market
Q: Who keeps the bread stall?
A: Amina runs the bakery.
why:
  - amina | runs | the bakery   (knowledge/market.zknw, line 14)
step: knowledge
exit: 0
```
In words: The agent is asked who keeps the bread stall. It reads "keeps" as "runs" and "the bread stall" as "the bakery", and answers from the fact.
:::

It answered! "Keeps" was read as `runs`, and "the bread stall" as "the bakery".

Look at what the person received. They asked in their own words, and they were answered in the organisation's words: Amina runs the bakery. They do not have to wonder whether the bread stall and the bakery are two places. The answer teaches them the vocabulary of the market.

This is what a semantic layer does. The owner decided what "keeps" means at this market, in one line that anyone can read. It means the same thing for every question, on every day.

A line of the lexicon is checked like everything else in the folder. Chapter 7 showed a line that read "price" as `cost`, a relation that the knowledge did not contain. The folder was refused. A word can only mean something that exists in the knowledge.

## A passage, when no fact answers

An organisation also has documents: rules, procedures, notices. The folder keeps them in an entry named `texts/`. The program reads each document as passages. A passage is one paragraph, kept with its file and its line.

The program gives a passage when no fact answers the question.

::: plate A passage of the organisation's rules, quoted with its place
```aicha
> aicha ask samples/market "What happens when a weight is short?"
Kadi · market
Q: What happens when a weight is short?
A: I found this in "The rules of the market of Zindara Village" (texts/market-rules.txt, line 9): A buyer who finds a weight short brings it to the market's keeper the same day. The keeper weighs it again in front of both.
not read: 'happens'
step: text
exit: 0
```
In words: The agent is asked what happens when a weight is short. It finds a passage of the market's rules and quotes it whole, with the document's title, its file and its line.
:::

Read the answer. It begins with "I found this in", then the title of the document, then the file and the line. Then comes the passage, exactly as it was written. The program never rewrites a passage. The line `not read:` shows the word "happens": the program did not understand it, and it says so.

Look at the line `step:`. The word is `text`. An agent is often used by another program, a shop's website for example. This word tells that program that the answer is a quotation, and that it was not computed from facts. Chapter 10 shows how a passage is chosen.

Here Aicha does something that resembles retrieval: it looks for a text. The next section compares the two ways.

## The two ways, side by side

| | Retrieval, then an AI model | The semantic layer of this book |
|---|---|---|
| What is kept | Pieces of documents, each as a list of numbers | Facts, words with their meaning, and passages with their place |
| How an answer is found | By resemblance to the question | By a name or a word that the folder contains |
| What the person receives | A text written by a model from the pieces | The fact, or the passage, as it was written |
| What a word means | What the model makes of it, each time | What one line of a file says |
| Where a wrong answer is corrected | Someone changes the text given to the model, or the pieces, and tries again | In the fact or in the line of the lexicon, by its owner |
| What the organisation does first | Nothing | It writes its knowledge |

The last row is the cost of this way. Retrieval asks nothing of an organisation before the first question: the documents are loaded as they are. The semantic layer asks the organisation to write what it knows, one sentence at a time, and to say what its words mean.

My view is that this work was always necessary. Suppose that an organisation cannot say what "keeps" means at its own market. It has that problem with an agent, and without one. Retrieval delays the work, and gives it to a model at each question. The folder asks for the work once. And what is written serves people as much as the program: a new employee reads the file, and knows the market.

## What I chose not to do

**I refused to find by resemblance.** A question reaches a fact through a name or a word that the folder contains. A fact that only looks like the question is not offered as its answer.

**I refused the meaning that the program would guess.** Any reader understands "looks after" as "keeps". The program does not, until a line of the lexicon says so. Chapter 2 showed that refusal. What a word means in an organisation is decided by the organisation.

**I refused to rewrite a passage.** A rule that is quoted in other words is another rule. The passage is given as it was written, with its line.

**I refused a word with two meanings.** One line gives a word one meaning. If two lines read the same word as two different things, the folder is refused, and both lines are named. If "keeps" must mean two things at one market, the owner has to find two words.

## The tests behind this chapter

A golden question is a question that the owner wrote in advance, with the exact answer that it must get. Four golden questions of the market test this chapter. Two use the lexicon: the price of indigo cloth, and the keeper of the bread stall. Two use the texts. Each time the folder is compiled, every answer is compared with the written one, letter by letter.

These tests are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a test notices. Here are four of them.

1. The words that people use are not read.
2. A text is shown even when a fact answers.
3. A word is read as something that the knowledge does not contain.
4. A word is read as two things, by two lines.

A test noticed each one.

## Where the usual way is better

Retrieval does three things better.

| | Retrieval, then an AI model | Aicha |
|---|---|---|
| The first day | It answers from a thousand documents on the afternoon when they are loaded. | It answers when its knowledge is written. |
| Other words | It finds a paragraph that says the thing in words that nobody listed. | The lexicon reads the words that its owner wrote. |
| Long documents | A model reads a contract of forty pages and answers about one clause. | It quotes a passage that shares words with the question. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| What a word means | It is written, in one line. |
| A correction | The owner changes one line, and the result is the same from then on. |
| What remains | When the agent is switched off, the organisation still has a folder in which it said what it knows and what its words mean. |

## What is built, what is designed

The folder decides the meaning of names, of relations and of people's words, and the program checks each of them against the others.

One thing is designed, which means that its plan is written and that it is not built. Aicha keeps a record of every exchange. From that record, it would give the owner a list of the words that people used and that the folder did not read.

## Try it yourself

Here is an answer that does not say what was asked. The market closes on Friday, and the knowledge says so. A person asks when it is shut. What do you expect?

::: plate For you: an answer that does not say what was asked
```aicha
> aicha ask samples/market "When is the market shut?"
Kadi · market
Q: When is the market shut?
A: I found this in "The rules of the market of Zindara Village" (texts/market-rules.txt, line 3): A stall opens when the market opens and closes when the market closes. A stall that stays shut for three market days in a row gives its place back to the market.
step: text
exit: 0
```
In words: The agent is asked when the market is shut. It quotes a passage of the rules about stalls that stay shut, and does not give the day the market closes.
:::

The agent quoted a true sentence of the organisation, with its place. But it is not the answer: the person wanted the day.

Why did this happen? Look at the four lines of the lexicon again. One of them reads "shut on" and "closed on" as the relation `closes-on`. The person said "shut", without "on". So the program read no relation. It went to the texts, and it found a passage with the words "market" and "shut".

The repair is one word. Add `shut` to that line of the lexicon, and the same question is answered with the fact: the market closes on Friday. The meaning was corrected where it was wrong, by one change that a person can read, and the correction holds for every later question.

One question remains, and it is for you. The program read no relation in the question, and it still quoted a passage. It marked the answer with `step: text`, so that nobody takes it for a fact. A stricter agent would refuse, and offer the passage as a second choice. Which would you want for your organisation?

The next chapter turns from facts to the organisation's documents: how a passage is found, and why it is quoted whole or not at all.
