---
id: texts-quoted-whole
part: 2
number: 10
title: Texts quoted whole
subject: texts
stage:
  built: "the organisation's documents read as passages, each with its document's title, its file and its line; a passage given whole when no fact answers and the question holds two of its words; the step named text, so that a quotation is never taken for a fact"
  designed: "a stricter rule for a question that names something the knowledge holds; a yes or a no said from a passage that states one"
  next: "the procedures of an organisation, a hundred pages of them, quoted to the people who must follow them"
status: draft
research: research/ch10.md
---

Texts are the larger part of what an organisation knows: its rules, its procedures, its notices. This chapter reads what the program does with them. It cuts nothing and rewrites nothing. It finds the passage that holds the question's words and gives it whole, with the document's title, its file and its line. I show how a passage is found, when it is refused, and why facts come first. I end on a rule of the market that answers a question without the agent saying yes or no.

## What is usually done

The AI industry prepares documents for an agent by cutting them into pieces of a set length, often with an overlap so that a sentence cut in two survives in one of them. Each piece is stored as a vector. A question pulls the closest few, and a model writes one answer from them, joining, shortening and rephrasing. To show sources, the model is asked to cite the pieces it used.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**A passage of the organisation's texts is given whole, with its document and its line, when no fact answers; it is never rewritten, shortened or joined to another.**

## A text is paragraphs

The folder's `texts/` holds plain text files. Here is one, whole.

```file samples/market/texts/water-and-waste.md
```

A title and two paragraphs. The program reads each paragraph as one passage, and keeps with it the document's title, the file, and the line where the paragraph begins. A title is a line that opens with `#`, or the first line of a file that has none. The check of chapter 3 counted the market's texts: two files, six passages.

The paragraph is the unit because the person who wrote the document made it one. A rule of the market is a paragraph. Cut at a set length, it would begin in the middle of one rule and end in the middle of the next.

## Found by its words

A passage is offered when the question holds at least two of its words, small words aside. Among several, the program takes the one that holds the most, and the first among equals.

::: plate A passage found by two of its words
```aicha
> aicha ask samples/market "When do the elders announce the feast days?"
Kadi · market
Q: When do the elders announce the feast days?
A: I found this in "The rules of the market of Zindara Village" (texts/market-rules.txt, line 7): On the day before a feast the market stays open until sunset. The elders announce the feast days at the well, one week before.
step: text
exit: 0
```
In words: The agent is asked when the elders announce the feast days. It quotes the passage of the market's rules that holds those words, with the document's title, its file and its line.
:::

Quoted whole. The answer to the question is the second sentence, and the program gives the first too: it does not cut a paragraph, because it cannot know which sentence the person needs. The reader of the answer does what a reader of the rules would do.

The sentence opens with "I found this in". The agent does not say that the elders announce the feast days one week before. It says that the market's rules say so, at line 7. The difference is the difference between a fact the organisation wrote as knowledge and a document the organisation keeps. The step says it too: `text`.

A word of the question is found in a passage as a whole word, with or without a final s, as a name is.

## One word is not enough

::: plate A question that shares one word with a passage
```aicha
> aicha ask samples/market "What about the pit?"
Kadi · market
Q: What about the pit?
A: That is outside the 'market' domain (I know 16 names and 8 relations).
step: outside
exit: 1
```
In words: The agent is asked about the pit. One passage of the texts holds that word, and the agent answers that the question is outside its domain.
:::

The word "pit" stands in the text above, and the passage is not given. One shared word is too little: a document of a hundred pages holds almost every common word somewhere, and a passage offered for one of them would be an answer to another question.

There is one case where a single word counts: when the same word also stands in the document's title or in the heading above the passage, and the program read no relation in the question. A question whose every word stands in a heading asks for what is under that heading, and gets it.

## Facts first

The program goes to the texts only when the knowledge has no answer. A question about who runs a stall is answered from an edge, whatever the documents say about stalls. Chapter 15 gives the whole order of the steps, and this is the second of them.

The order is a rule of governance. A fact was written as knowledge, compiled, held to the laws and to the golden questions. A passage was written as prose, for people, and nothing checked it against the rest. So the fact wins, and the passage is marked for what it is.

A question in which the program read a relation asks for a fact, and one word shared with a passage and its title is then too little to show a text in a fact's place.

## Text files, and nothing else

`texts/` holds files that end in `.txt` or `.md`. The folder made to be refused in chapter 3 holds a PDF there, and the check says: "texts/ holds files of these kinds: .txt .md. Rename this file, or move it out."

An organisation's documents are in many formats, and turning them into text is real work. I have kept it outside this program. A document becomes a text of the folder when a person has read the result and agrees that it says what the document says. A page turned into text by a machine, with a table gone wrong and a heading lost, would be quoted with the same confidence as a clean one.

## What I refused

**I refused the summary.** A rule of the organisation said in other words is another rule. The passage is given as written.

**I refused to join two passages.** Two paragraphs from two documents, set side by side in one answer, read as one statement that nobody wrote. The program gives one passage.

**I refused to cut by length.** The paragraph is the author's unit, and the program keeps it.

**I refused to say a passage as a fact.** The sentence opens with where it was found, and the step is `text`. A product that must act only on knowledge can tell the two apart without reading a word.

## How this chapter is checked

Two golden questions of the market hold its texts, and one of the French market holds its own: each must be answered by the same passage, letter by letter, at every compilation. The guards hold the rule of two words, the title, and the order. The deliberate faults break them: a text is shown even when a fact answers, a passage counts from a single word, the passage shown is not the one that holds the most words. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in long documents. A model reads forty pages and answers on what page thirty says of page three. The program quotes one paragraph.

The AI industry is ahead in answers that span. A question whose answer is half in one document and half in another is joined by a model. Here the person asks twice.

The AI industry is ahead in formats. Its tools read a scanned page, a table, a figure. A text of the folder is a text.

Aicha is ahead in the quotation. What the person reads is what the organisation wrote, with the place to check it. It is ahead in the mark: a quotation is never dressed as knowledge. And it is ahead in what it does not do to a text, which is everything a careful clerk would not do either.

## What is built, what is designed

The texts are read as passages and quoted whole under the rule of two words. A stricter rule for a question that names something the knowledge holds is designed: chapter 9 ended on the plate that asks for it.

## Try it yourself

Here is a question that wants a yes or a no, and that only the rules of the market can answer.

::: plate For you: a rule that answers, and an agent that does not conclude
```aicha
> aicha ask samples/market "Can a price be asked that is not on the board?"
Kadi · market
Q: Can a price be asked that is not on the board?
A: I found this in "The rules of the market of Zindara Village" (texts/market-rules.txt, line 5): Every price is written on a board that a buyer can read from the path. A price that is not on the board cannot be asked.
step: text
exit: 0
```
In words: The agent is asked whether a price that is not on the board can be asked. It quotes the passage of the rules that says such a price cannot be asked, and does not itself say no.
:::

The passage says no in so many words: "cannot be asked". The agent does not. It quoted, and left the no to the reader.

Is that right? For this question, a person would have liked "No", then the passage. Think of another: "Can a stall stay shut for two days?" The rules speak of three days in a row, and a no drawn from that passage would be false. To say yes or no from a text, a program must understand the text, and the understanding of prose is exactly what this book has kept out of the path of an answer.

So the unfinished part is a narrow one. Where a passage states a rule in a form the program can check, a "cannot" or a "must", should the agent say the no and then quote? I have designed it and held it back, because the two-days case must be kept out of it first. Until then the agent quotes, and the person reads.

The next part reads the folder as a language: what it means to say that an organisation has a language model of its own, with no neural network in it.
