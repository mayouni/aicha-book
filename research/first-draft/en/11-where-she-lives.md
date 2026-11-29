---
number: 11
title: Where she lives
status: draft
---

The folder is the same everywhere. What changes is the door through which people reach it. There are six.

## The command line

`ask` for one question, `talk` for a conversation, `check`, `goldens`, `court`. This is where a folder is written and corrected. Her exit code says what happened: 0 when she answered, 1 when she had no answer, 2 when the folder or the call was refused, so that a script can use her.

## A page on your own machine

```
> aicha serve samples/market as Amina
Kadi is at http://127.0.0.1:8377/  -- open it in a browser on this machine.
```

The page is one file with no outside request. It shows her answers as bubbles, her sources under each, a quotation card for a text, a sheet card for an act with its *Write it* and *Leave it* buttons.

She listens on this machine only, and three checks stand between her and any other page open in the same browser. A request must carry a word that only her page was given; it must come for her address; and it must come from her page. That word has a story. It must be impossible to guess, and the first version drew it from a source of chance that turned out to give the same numbers at every run: every page in the world would have carried the same word. It was found by reading the word on a running page; the guard had checked only its length. The word is now drawn by the operating system, and without it she declines to listen.

## A service a product calls

A product that wants her inside its own screens starts her with a key held in a variable of the machine:

```
> aicha serve samples/depot port 8393
Awa is a service at http://127.0.0.1:8393/ask  -- for the product that holds the key of
AICHA_SERVICE_KEY.
```

The product sends a question with the key and receives her answer as data: the words, the step, the facts with their places, the passage, the words she did not read. One process is a person's page or a product's service, never both. A request that carries a browser's origin is refused, since a page is not a product. And a product's line never starts an act, so nothing is ever written at a product's word.

She prints the name of the variable that holds the key; the key itself stays in the variable.

This is also the chapter's plainest demonstration of *another name, the same program*: the guard for this door starts two of her side by side, Kadi on the market and Awa on the depot, asks each the other's question, and checks that each says it is outside her domain.

## Several folders, one head

Put folders side by side and ask one question of all of them.

```
> aicha among samples "What does cement cost?"
head: amina 2, broken refused, depot 5, marche 0, market 2, softanza 0  ->  depot
Awa · depot
A: Cement costs 5500 francs a bag.
```

Each folder reads the question with her own reading: 3 for each name it knows, 2 for each relation, 4 for a line that starts one of its acts, 2 for a passage that counts. The folder that reads the most answers. Every score is printed. A folder with a fault is named and never chosen, and a tie is said.

On the 24 golden questions of six folders, this head sent 23 to the folder they belong to. The one other question is read equally by two folders that describe the same village. The head is her own reading reused, which is why it costs half a second for all 24 and needs no training. A model can be set beside it and measured on the same questions with one command.

## The library's door

One folder is about the Softanza library itself. The library has a door for programming agents: a search over its 45,572 definitions and 13,488 narrated examples, and a runner. A folder that carries the skill `library-door` passes a question nothing else answered to that search, as plain words, and then does something a search page does not: she **runs the example before she gives it**.

```
> How do I trim the spaces of a text?
Aicha: In the Softanza library, Q("  hi  ").Trimmed() gives "hi". I ran it now. It rests on
stzString def Trim(): Removes the spaces and other whitespace surrounding the text, at both
ends, in place. (and the definition's file and line)
step: library
```

She runs only code the library gave her as its own example. She runs no words of a person.

Twenty questions a beginner asks were put to her. Two were answered with an example she ran, both right. Sixteen were answered with the fitting definition, its file and its line. Two were left as outside her domain. The reason for the small first number is known and concrete: most of the library's narrated examples continue from a variable set earlier in their file, and she gives only examples that stand alone. More stand-alone examples in the library's index raise it directly.

## A declared machine

The last door is a whole machine. Harobanda, the declared operating system of the family, describes a machine in one file, and its court refuses any part that does not say why it is there. Hers reads:

```
DEFINE SERVICE aicha AS (
  RUN ["/app/haro", "/app/aicha.haro", "talk", "/aicha"],
  RESTART always,
  NEEDS [filesystem, inference],
  MEMORY 2048,
  CPU 200
) RATIONALE "she talks with the person at the box; with no network block there is no network at all"
```

One disk for her folder, two permissions, one service, and no network block, which on such a machine means no network exists. The court judged the file with no refusal, and its plan prints the limits she would start under. Booting that machine is the Harobanda team's part, and the file is ready for them.

## Where it stands

**Built.** The command line, the page, the service, the head among folders, the library's door, and a declared machine judged by its court.

**Designed.** A phone as a door: her ear and her page on a handset, the folder on the handset too.

**Next.** A product of another team calling the service, and the first boot of her declared machine.
