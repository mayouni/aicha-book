---
id: texts-quoted-whole
part: 2
number: 10
title: Texts quoted whole
subject: texts
stage:
  built: "the organisation's documents read as passages, each kept with the title of its document, its file and its line; a passage quoted whole when no fact answers and the question contains two of its words; the word text after step, so that a quotation is never taken for a fact"
  designed: "a stricter rule for a question that names something the knowledge contains; a yes or a no said from a passage that states one clearly"
  next: "the procedures of an organisation, a hundred pages of them, quoted to the people who must follow them"
status: draft
research: research/ch10.md
---

Texts are the larger part of what an organisation knows: its rules, its procedures, its notices. This chapter shows what Aicha, the AI agent of this book, does with them. It shortens nothing, and it rewrites nothing. It finds the passage that contains the words of the question, and it quotes that passage whole, with the title of the document, its file and its line. I show how a passage is found, when it is not given, and why facts come first. I end with a rule of the market that answers a question, while the agent itself says neither yes nor no.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. Here is how this industry usually prepares documents for an agent.

1. Each document is cut into pieces of a fixed length.
2. Each piece is turned into a list of numbers that stands for its meaning. Another AI model computes these numbers, so that two texts with a similar meaning receive similar numbers.
3. When a question comes, a program takes the few pieces whose numbers are most similar to those of the question.
4. An AI model writes one answer from those pieces. It joins them, shortens them, and says them in other words.

To show where the answer comes from, the model is asked to name the pieces that it used.

## The principle of this chapter

**A passage of the organisation's texts is given whole, with its document and its line, when no fact answers; it is never rewritten, shortened or joined to another.**

## A text is made of paragraphs

In an Aicha folder, the entry named `texts/` contains plain text files. A plain text file contains only letters, with no layout, and any text editor opens it. Here is one of them, whole.

```file samples/market/texts/water-and-waste.md
```

It has a title and two paragraphs. A title is a line that begins with the sign `#`.

The program reads each paragraph as one passage. With each passage it keeps three things: the title of the document, the file, and the line where the paragraph begins. In chapter 3, the check counted the texts of the market: two files, six passages.

Why the paragraph? Because the person who wrote the document made it a unit. A rule of the market is one paragraph. If the program cut the text at a fixed length, a piece would begin in the middle of one rule and end in the middle of the next.

## Found by its words

When is a passage given? When the question contains at least two of its words. Small words, such as "the" or "when", do not count. If several passages qualify, the program takes the one that contains the most words of the question.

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

Read the answer.

It begins with "I found this in", then the title of the document, then the file and the line.

Then comes the whole passage, which has two sentences. The answer to the question is in the second one. Why does the program give the first one too? Because it does not cut a paragraph. It cannot know which sentence the person needs. The person reads the whole paragraph, as they would read it in the rules, and finds the sentence.

Notice also what the agent does not say. It does not say "the elders announce the feast days one week before". It says that the rules of the market say so, at line 7. A fact is something that the organisation wrote as knowledge. A passage is part of a document that the organisation keeps. The line `step:` marks the difference with the word `text`.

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

The word "pit" is in the text that you read above, and the passage is not given. The agent says that the question is outside its domain, which means outside the subject that it knows. The last line, `exit: 1`, is the number that means a refusal.

Why? One shared word is too little. A document of a hundred pages contains almost every common word somewhere. A passage given for one such word would answer another question.

There is one exception. A single word is enough when it also appears in the title of the document, or in a heading, which is a title inside the document, above the passage. A question made of the words of a heading asks for what is under that heading, and receives it.

## Facts first

The program looks in the texts only when the knowledge has no answer. A question about who runs a stall is answered from a fact, whatever the documents say about stalls. Chapter 15 gives the full order of the steps.

This order protects the organisation. A fact was written as knowledge. The program checked it against the laws and against the golden questions, which are the questions that the owner wrote in advance with their exact answers. A passage was written for people, as ordinary prose, and nothing checked it. So the fact comes first, and a passage is always marked as a passage.

## Text files, and nothing else

The entry `texts/` accepts files whose names end with `.txt` or `.md`: two usual marks of a plain text file. The folder with faults of chapter 3 has a PDF there, as the check of Appendix B shows: a document with a fixed layout, made to be printed. The check says: "texts/ holds files of these kinds: .txt .md. Rename this file, or move it out."

The documents of an organisation come in many forms, and turning them into plain text is real work. I kept that work outside Aicha, for one reason. A document becomes a text of the folder when a person has read the result and agrees that it says what the document says. A page turned into text by a machine may have a damaged table or a lost heading. The agent would quote it with the same assurance as a clean one.

## What I chose not to do

**I refused the summary.** A rule that is said in other words is another rule. The passage is given as it was written.

**I refused to join two passages.** Two paragraphs from two documents, placed together in one answer, read as one statement that nobody wrote. The program gives one passage.

**I refused to cut by length.** The paragraph is the unit that the author chose, and the program keeps it.

**I refused to say a passage as if it were a fact.** The sentence begins with the place where the passage was found, and the word after `step:` is `text`. Another program that uses the agent, a shop's website for example, can distinguish the two without reading the sentence.

## The tests behind this chapter

A golden question is a question that the owner wrote in advance, with the exact answer that it must get. Two golden questions of the market test the texts. So does one golden question of a second market, written in French, which chapter 13 presents. Each must be answered by the same passage, letter by letter, every time the folder is compiled.

These tests are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a test notices. Here are three of them.

1. A text is shown even when a fact answers.
2. A passage is given for a single shared word.
3. The passage that is shown is not the one that contains the most words of the question.

A test noticed each one.

## Where the usual way is better

Cutting documents into pieces and letting an AI model write does three things better.

| | The usual way | Aicha |
|---|---|---|
| Long documents | A model reads forty pages, and connects two pages that are far apart. | It quotes one paragraph. |
| Answers in two places | When half of the answer is in one document and half in another, the model joins them. | The person asks twice. |
| Forms of documents | Its tools read a scanned page, a table, a picture. | A text of the folder is a plain text file. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The quotation | What the person reads is what the organisation wrote, with the place where it can be verified. |
| The mark | A quotation is never presented as knowledge. |
| Respect for the text | It does not shorten, join or rephrase. A careful employee would not either. |

## What is built, what is designed

The texts are read as passages, and a passage is quoted whole when the question contains two of its words.

Two things are designed, which means that their plan is written and that they are not built. The first is a stricter rule: when a question names something that the knowledge contains, a fact was probably wanted, so the agent would refuse, and offer the passage only as a second choice. Chapter 9 ended with an example that asks for it. The second is the subject of the exercise below.

## Try it yourself

Here is a question that expects a yes or a no. Only the rules of the market can answer it. What do you expect the agent to say?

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

The passage says no, clearly: "cannot be asked". The agent does not say no. It quoted, and it left the no to the reader.

Is that right? For this question, a person would have liked "No", followed by the passage. Now think of another question: "Can a stall stay shut for two days?" The rules say: "A stall that stays shut for three market days in a row gives its place back to the market." A program that finds the word "shut" in that sentence might answer no. But two days are allowed, and that no would be false.

To say yes or no from a text, a program must understand the text. And in this book, no answer depends on a program understanding ordinary text.

So here is the exercise. Find a form of sentence, in the rules of an organisation that you know, from which a program could safely say no: a sentence with "cannot", or with "must". Then find a question that would make that same program say no wrongly, as the two days do. This is the second thing that is designed, and you now see why it is not built.

The next part is about language: what it means for an organisation to have its own language written down, as data.
