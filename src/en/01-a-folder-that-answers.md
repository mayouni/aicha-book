---
number: 1
title: A folder that answers
status: draft
---

Here is a whole assistant. It is two text files.

```
my-shop/
  aicha.zpia
  knowledge/shop.zknw
```

The first file says who she is:

```
pia: 3
name: shop-guide
kind: pi
coverage: answers questions about my shop, from its knowledge base
reversibility: reversible
refuses:
  - sells nothing and holds no money
```

The second says what she knows:

```
knowledge "shop"

facts
    the shop | opens-at | 9 in the morning
    amina | runs | the shop
    the shop | sells | bread
```

Now ask her.

```
> aicha ask my-shop "Who runs the shop?"
Shop-guide · shop
Q: Who runs the shop?
A: Amina runs the shop.
why:
  - amina | runs | the shop   (knowledge/shop.zknw, line 5)
step: knowledge
```

Four things happened, and the rest of this book is those four things made deep.

She **judged the folder** before she spoke. Had the first file lacked the line that says what she refuses, she would have said so, named the file, and stopped. She **read the question** by rule: she found a name she knows, *the shop*, and a relation she knows, *runs*, as whole words. She **answered from a fact**, and printed that fact with its file and its line. And she **said which step** gave the answer: `knowledge`.

Ask her something else.

```
> aicha ask my-shop "What is the weather today?"
A: That is outside the 'shop' domain (I know 4 names and 3 relations).
step: outside
```

She did not try. That sentence is the most important one she says, and a large part of the work in this book went into the cases where she must say it, or something close to it, instead of a fluent guess.

## What Aicha is

Aicha is the assistant of the Softanza family. The definition the project works from has five parts. She ships with the foundation. Anyone can ship her in a product by giving her a knowledge base, and call her by another name. She is the conversational face of the library and of the applications built on it. She is programmable: her behaviour is written, not trained. And she is sovereign: text files, a folder, and one small program on the machine of the person who owns her.

The small program is real and it is small: the runtime that runs her is a single file of 6.4 MB, and she herself is one text file of source that the runtime reads. No library is loaded to answer a question from her facts. No model is loaded either, unless the folder names one and a court has judged it, which is the subject of chapter 9.

## The order of trust

She is built on one ordering, and every chapter leans on it:

1. **Rules** read the question.
2. **Knowledge** answers it, one fact at a time.
3. **Texts** of the house are quoted when no fact answers.
4. **A model** comes last, and only names a choice among things she already has.

A model that comes last and only names cannot invent a price, a person or a promise. What the person reads is always a line of the folder. The project's phrase for this is short: *a model proposes, a governed actor commits.* In Aicha the governed actor is a few thousand lines of readable program and a folder of text.

## Why a folder

A folder can be read by its owner. A shopkeeper can open `shop.zknw` and see that the opening hour is wrong, and correct it with the editor already on the machine. A folder can be copied, kept in version control, compared with last month's, sent to a colleague. A folder can be judged file by file, with a sentence for each fault. And a folder draws a clean line around what the assistant is: when she says "outside my domain" she means outside this folder, and anyone can check.

## Where it stands

**Built.** The two-file folder above runs as printed. Eight folders in four languages answer 49 of their 49 golden questions as written.

**Designed.** Packaging her so that a person who has only the folder and one download starts her with a double click.

**Next.** The first conversations with people who own a real shop, a real school, a real office.
