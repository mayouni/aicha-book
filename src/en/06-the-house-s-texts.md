---
number: 6
title: The house's own texts
status: draft
---

Some of what a house knows is prose: the rules of the market on a board, the school's rules for parents, a page on water and waste. Cutting such a page into facts would lose its wording, and the wording is often the point. So she keeps texts as texts, in `texts/`, and **quotes** them.

```
> Can a pupil keep a phone in a lesson?
Nima: I found this in "The rules of the school" (texts/rules.md, line 7): Phones stay in the
bag during lessons. A phone seen in a lesson is kept at the office until the end of the day.
not read: 'pupil' and 'keep'
step: text
```

Three properties of that answer are deliberate.

**The passage is shown whole and unchanged.** She does not summarise, shorten or rephrase. A guard checks that what she shows stands, character for character, in the file. A summary can be wrong in a way its reader cannot see; a quotation can only be beside the point, and the reader sees that at once.

**It says where it stands.** The title of the text, the file, the line. On the chat page the passage is drawn as a quotation card with its source under it.

**It says what it did not cover.** The words of the question that are neither in the passage nor in its title are printed, as with facts.

## Passages and headings

A text is cut into passages at its empty lines. The first line of the file is its title. A line that begins with `#` is the heading of what follows it.

```
# The rules of the school

A pupil who arrives after the bell waits at the gate until a teacher lets them in.

## The uniform

The uniform is a blue shirt and brown shorts or a brown skirt. Sandals are allowed.
```

The passage shown is the one that holds the most of the question's words that carry meaning, a word counting with or without its final *s*.

## When a text counts

One word in common is not enough to show a text; nearly every question shares one word with some page. The rule is in three parts.

1. A passage counts from **two** of the question's words in it.
2. Or from one word in the passage and one in its title or heading, **when she read no relation in the question**.
3. Or when **every** word of the question stands in the heading above it: *What is the uniform?* asks for what is under "The uniform".

The second part has a history. In its first form it had no condition, and the test campaign found this:

```
> When does school finish?
Nima: I found this in "The rules of the school" (texts/rules.md, line 5): A pupil who is
ill stays at home, and a parent tells the school the same morning.
```

The word *school* stood in the passage and in the file's title, and that was enough. The answer is a true quotation and it has nothing to do with the question. What the person asked for was a fact: the folder's words file reads *finish* as the relation `ends-at`. So the condition was added: a question in which she read a relation asks for a fact, and one shared word is then too little to put a text in a fact's place. She now says she has no such fact and names what she knows that is close, *the school day* among them.

The third part came from the same sitting. *What is the uniform?* was answered "outside my domain" while the rules had a part with that very heading.

Both corrections were made the same hour and are held by the campaign's expected conversations, so they cannot quietly come back.

## Facts first

A fact is preferred to a text. If the knowledge file answers, no passage is shown, even when a passage holds every word of the question. The order of trust from chapter 1 is at work: a fact was written to be an answer; a passage happens to share words.

## What she does not do with texts

She finds a passage by its **words**. *What happens if my child is sick?* shares no word with "A pupil who is ill stays at home", and that passage is passed over. The remedy today is the owner's: the words people use, in `says.txt`, work for texts' own words as they do for names. Finding by meaning needs a small embedding model, the library has one of 24 MB, and joining it here under the same kind of court is designed.

## Where it stands

**Built.** Passages cut at empty lines, headings read, the best passage quoted whole with its place, the three-part rule for when a text counts.

**Designed.** Finding a passage by meaning with a small local embedding model, judged against the word rule on the folder's golden questions.

**Next.** Texts in other formats the library already reads, turned to plain passages when the folder is judged.
