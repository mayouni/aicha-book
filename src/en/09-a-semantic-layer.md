---
id: a-semantic-layer
part: 2
number: 9
title: "A semantic layer, where retrieval was"
subject: semantic layer
stage:
  built: "the meaning of an organisation's words fixed in files: the names and the relations of the knowledge, the lexicon that reads people's words as one of them, the passages of the organisation's texts quoted with their place; each lexicon line compiled against the knowledge"
  designed: "a report of the words that people asked and the folder did not read, taken from the transcripts, for the owner to add to the lexicon"
  next: "the lexicon of an organisation at work, grown for a season from what its people asked"
status: draft
research: research/ch9.md
---

A semantic layer is a place where the meaning of an organisation's words is decided once, for every question that will be asked. In this chapter I show that an Aicha folder is such a layer, and that it stands where the AI industry puts retrieval. I show the lexicon, the file that reads people's words as the organisation's own. I set the two approaches side by side, with the cost of each. I end on an answer of the program that I am not satisfied with, and its repair.

## What is usually done

The term "semantic layer" comes from business reporting. A company's data sits in tables, and each team once computed "revenue" or "active customer" in its own way. A semantic layer puts the definitions in one place, between the tables and the people, so that every report means the same thing by the same word.

For agents, the AI industry's common practice is retrieval-augmented generation. The documents are cut into pieces and stored as vectors. A question pulls the pieces closest to it, and a model writes an answer from them. What a word means is left to the model, at the moment of each answer. Some teams now put a semantic layer or a knowledge graph under their agents for that reason.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**A semantic layer is what an organisation's words mean, decided once, in files, before any question; the answer is then the fact or the passage found by a name or a word, as written, where most AI systems retrieve the nearest pieces of text and let a model write.**

On 29 November 2026 I named what this makes of a folder, as typed: "knwledge orientation in Aicha represents a defacto semantic layer, turns the RAG chaotic practic to a disciplined knowled engeneering that AI solutions builders must deal with before".

## Three places for meaning

A folder fixes meaning in three places, and the last three chapters built two of them.

The names are the nodes of the graph. "The bakery" is one thing, and every fact about it is an edge at one node.

The relations are the labels of the edges. `runs`, `costs`, `is-part-of`: each is a word the organisation chose, and the ontology says how it behaves.

The third place is the lexicon. People do not ask in the organisation's chosen words. They say "price" and "how much" where the knowledge says `costs`. They say "the bread stall" where it says "the bakery". The lexicon is the file where the owner writes those words, each line ending on what it means.

```file samples/market/lexicon/says.txt 2-5
```

Four lines. On the left of the equals sign, the words people use, with a bar between two ways of saying. On the right, one name or one relation of the knowledge. `price | how much = costs` reads: when a person says "price" or "how much", read the relation `costs`.

## People's words, the organisation's meaning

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

The knowledge has no word "price". The lexicon turned it into `costs`, the graph gave the edge, and the answer is the fact, in the organisation's words. Now a question in which neither the name nor the relation is the organisation's.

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

Answered! "Keeps" was read as `runs`, "the bread stall" as "the bakery". The person asked in their words and was answered in the organisation's: Amina runs the bakery. Nobody is left to wonder whether the bread stall and the bakery are two places. The answer teaches the organisation's vocabulary to whoever asks.

This is what a semantic layer does. The meaning of "keeps" at this market was decided by its owner, in one line that anyone can read, and it is the same for every question on every day.

A lexicon line is compiled like the rest. Chapter 7 showed a line that read "price" as `cost`, a relation the knowledge does not hold: the folder was refused. A word can only mean something that exists.

## A passage, where no fact answers

An organisation also has documents: rules, procedures, notices. The folder keeps them in `texts/`, and the program reads them as passages, each with its file and its line. A passage is given when no fact answers.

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

The passage is quoted, never rewritten. The answer says "I found this in", names the document, and gives the line. The step is `text`, so that a product knows the answer is a quotation and no derivation. Chapter 10 reads how a passage is chosen.

This is the nearest the program comes to retrieval, and the differences are the subject of the next section.

## Where retrieval was

| | Retrieval and generation | The layer of this book |
|---|---|---|
| What is stored | pieces of documents, as vectors | facts as edges, words as keys, passages with their place |
| How an answer is found | by closeness to the question | by a name or a word that the folder holds |
| What is answered | a text written by a model from the pieces | the fact, or the passage, as written |
| What a word means | what the model makes of it, each time | what one line of a file says |
| Where a wrong answer is corrected | in the prompt, the pieces or the model, by trial | in the fact or the lexicon line, by its owner |
| What the organisation does first | nothing | it writes its knowledge |

The last row is the cost, and I do not hide it. Retrieval asks nothing of an organisation before the first question: the documents are loaded as they are. The layer asks the organisation to write what it knows, a sentence at a time, and to say what its words mean.

I hold that this work was always owed. An organisation that cannot say what "keeps" means at its own market has that problem with or without an agent. Retrieval postpones the work and hands it to a model at each question. The folder asks for it once, and what is written serves people as much as the program: a new clerk reads the file and knows the market.

## What I refused

**I refused to find by likeness.** A question reaches a fact through a name or a word that the folder holds. A fact that merely resembles the question is not offered as its answer.

**I refused the synonym the program would guess.** "Looks after" means `keeps` to any reader, and the program does not read it until a lexicon line says so. Chapter 2 showed that refusal. The meaning of a word in an organisation is the organisation's decision.

**I refused to rewrite a passage.** A rule of the organisation quoted in other words is another rule. The passage is given as written, with its line.

**I refused a word with two meanings.** One line gives a word one target, and a word that two lines read as two different things refuses the folder, with both lines named. If "keeps" should mean two things at one market, the owner has two words to find.

## How this chapter is checked

Two of the market's golden questions hold the lexicon: the price of indigo cloth, and the keeper of the bread stall. Two hold the texts. Each is compared letter by letter at every compilation.

The deliberate faults break the layer: the words people use are not read, a text is shown even when a fact answers, a word is read as something the knowledge does not hold, a word is read as two things by two lines. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in the first day. Retrieval gives answers from a thousand documents the afternoon they are loaded. The folder gives answers when its knowledge is written.

The AI industry is ahead in paraphrase. A vector finds a paragraph that says the thing in words nobody listed. The lexicon reads the words its owner wrote.

The AI industry is ahead in long documents. A model reads a contract of forty pages and answers on a clause. The program quotes a passage that shares words with the question.

Aicha is ahead in what a word means, which is written. It is ahead in the correction: one line, by the owner, with the same result ever after. And it is ahead in what remains when the agent is switched off: a folder in which an organisation has said what it knows and what its words mean.

## What is built, what is designed

The folder fixes the meaning of names, relations and people's words, and compiles each against the others. A report of the words that people asked and the folder did not read is designed: the transcripts hold them already.

## Try it yourself

Here is an answer of the program that I am not satisfied with. The market closes on Friday, and the knowledge says so. A person asks when it is shut.

::: plate For you: an answer beside the question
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

A true sentence of the organisation, quoted with its place, and it is not the answer. The fact was one word away. Look at the lexicon above: it reads "shut on" and "closed on" as `closes-on`. The person said "shut", alone. No relation was read, so the program went to the texts, and a passage with the words "market" and "shut" was there.

The repair is one word. Add `shut` to that line of the lexicon, and the same question is answered: the market closes on Friday. It was run so, on a copy of the folder. The layer was corrected where it was wrong, by one edit that a person can read, and the correction holds for every later question.

The unfinished part is the rule behind the plate. Should a passage be given when the question names something the knowledge holds and one word was left over? The program gave it, and marked the step as `text` so that nobody takes it for a fact. A stricter rule would have refused and offered the passage as a second choice. I have not ruled on it.

The next chapter turns from facts to the organisation's documents: how a passage is found, and why it is quoted whole or not at all.
