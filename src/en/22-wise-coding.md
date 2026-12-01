---
id: wise-coding
part: 6
number: 22
title: Wise Coding
subject: wise coding
stage:
  built: "the practice, as the program applies it: the check asks the person who writes a folder for what is missing, with the line and the repair; an act asks the person who speaks for each thing that it needs, gives the names that it accepts, and refuses the rest; a person can say everything at once, and nothing is accepted that the knowledge, the laws and the yes do not accept"
  designed: "a conversation that builds a folder: the program asks the owner for the file of the agent, the first facts and the first golden questions, and writes each one after a yes"
  next: "a person who is no programmer, building a first agent in this way, with what they found hard written down"
status: draft
research: research/ch22.md
---

Wise Coding is my name for a way of building with a program that asks before it accepts. Coding means writing programs. Here, to build is to fill the folder of an agent: its owner writes it, and people add facts to it by speaking. In this chapter I compare it with another way, called vibe coding, in which a person describes what they want to an AI model until the result seems right. I show one conversation with Aicha, the AI agent of this book, in which the agent does the three things that a program can do with the words of a person: accept them, ask which meaning is meant, or refuse with a reason. Then I show that the person who writes a folder is treated in the same way. I end with a question about a long list.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry has a name for building software with such a model: vibe coding. A person describes in ordinary words what they want. The model writes a program. The person runs it, and describes again, until the result seems right. The English word "vibe" means a feeling: the person judges by the feeling that the program works.

This way is fast, and it has given working programs to people who never wrote one line of a program.

What does it leave at the end? A program, and the list of the descriptions that the person typed. The decisions that shaped the program were taken by the model, each time it wrote the program again, and they are written nowhere.

## The principle of this chapter

**Wise Coding replaces guessing by asking: the program asks for what it needs and refuses what it cannot accept, the person is free in how they say a thing, and nothing they say is taken on a guess.**

The principle has two halves. The person is free in the way of saying. The program is strict in what it accepts. The conversation below shows both.

## One conversation, three outcomes

The agent of the market can note a price, when the owner of a stall says it. Chapter 18 showed this act: the agent asks, says the act back, and writes only after a yes. Fatouma runs the spice stall, and this time she speaks without care, on purpose.

The command is `talk`, followed by the folder, the word `as` and the name of the person. In the run, each line that begins with `>` after the first one is what Fatouma types, and each line that begins with `Kadi:` is what the agent answers. Kadi is the name of the market's agent.

::: plate One conversation, three outcomes
```aicha
> aicha talk samples/market as Fatouma
Kadi: Good morning. Ask me about the market.
> note a price for ginger or dried pepper
Kadi: Which product? ('ginger', 'dried pepper' and 'indigo cloth')
> ginger
Kadi: At which stall? ('the bakery', 'the spice stall' and 'the cloth stall')
> stall
Kadi: I need one of 'the bakery', 'the spice stall' and 'the cloth stall'. At which stall?
> the spice stall
Kadi: What is its price?
> 250 francs a bag
Kadi: I note that ginger costs 250 francs a bag at the spice stall. Shall I write it? (yes, no, or change and the part to change)
> yes
Kadi: Written: ginger | costs | 250 francs a bag (memory/told.zknw). Written: ginger | is-sold-at | the spice stall (memory/told.zknw).
> bye
Kadi: Goodbye.
exit: 0
```
In words: Fatouma asks the agent to note a price "for ginger or dried pepper", then answers "stall" when asked which stall. The agent asks which product, names the three stalls it accepts, takes her clear answers, says the act back, and writes on her yes.
:::

In this run the memory of the agent is empty: ginger has no price yet, so the agent replaces nothing. Read three of Fatouma's lines, and what the agent did with each.

| What Fatouma said | How many meanings the program found | What the agent did |
|---|---|---|
| "a price for ginger or dried pepper" | Several: she named two products | It did not choose one. It asked which product, as it does when no product is named, and it gave the names that it accepts. |
| "stall" | None: no stall has this word alone as its name | It refused the word, gave the three names that it accepts, and asked again. |
| "ginger", "the spice stall", "250 francs a bag" | One, each time | It took each of them. |

The agent's first list has three names, although Fatouma named two: the agent always gives every name that it accepts.

Then the agent said the whole act back in one sentence. Its question ended with the three possible answers: yes, no, or the word "change" with what must change. After her yes, it wrote two facts, and after each one, between brackets, it named the file where it wrote. A fact is a sentence of three parts, as chapter 5 showed. The last line, `exit: 0`, is a number for a program that uses Aicha: 0 means that all went well.

This is the whole practice, in one minute of conversation. The agent guessed nothing. And it never asked Fatouma to say a thing in another way: it named only the names that it accepts.

## Free in the way of saying

The first half of the principle is a promise to the person who speaks.

| What Fatouma is free to do | An example |
|---|---|
| Give the act in several pieces, or in one sentence | Chapter 18 showed a product, a stall and a price in one sentence |
| Begin the act with several wordings | "note a price" or "new price" |
| Name a thing with her own word | "the bread stall" for the bakery |
| Speak the language of her folder | French, at the French market |

The owner of the folder can add new ways of saying on any day, in the lexicon: the file of the words that people use. The French market is the market of chapter 13, whose folder is written in French. The owner is the person of the organisation who writes the folder.

The agent never asks a person for a fixed form. There is no form to fill, no code to remember, and no order to follow. The reading rules of chapter 12, by which the program finds names and relations in a sentence, take what they can, and the agent asks for what is missing.

## Strict in what is accepted

The second half of the principle is a promise to the organisation. What Fatouma says must meet four conditions before it becomes a fact.

| The condition | What it requires | The chapter that shows it |
|---|---|---|
| The kind of each thing | A product must be a name that a fact calls a product, as the fact "ginger is a product" does. A price must contain a number. | This chapter |
| The laws, which are the rules on relations of chapter 6 | A product has one price. If the organisation's file already gives a price for a product, a second price is refused, and the agent shows the line of the first. Ginger had no price in that file, so its price was accepted. | 18 |
| The declaration | The act exists because a file of the folder declares it. If no file declares an act, the agent does not do it. | 19 |
| The yes | A person read the act in words, and accepted it. | 18 |

An AI model cannot go around these four conditions. If the owner allows a small AI model in the folder, the model only proposes which act the person wants, as chapter 15 showed. The four conditions then apply, as they do for any other sentence.

## The same practice for the owner of a folder

The person who writes a folder is treated as Fatouma is.

The free half: the owner writes the folder as ordinary text, in any order, with any tool for writing text.

The strict half: the program checks the folder, with the command `check`. Here is a shop's folder with faults, which chapter 7 examined, and three of its seven refusals. Two words first. The knowledge is the facts of the folder. And a source is a line of the knowledge that says where a fact comes from: it repeats the fact, then gives the word `source` and the place.

::: plate Three refusals, which are three questions to the owner
```aicha
> aicha check lessons/unsound
Aicha folder: lessons/unsound
…
  [zknw-source @ knowledge/shop.zknw, line 19] a line of provenance has six parts: name | relation | value | source | text | where the fact comes from. The words 'source' and 'text' are written as they are.
…
  [says-target @ lexicon/says.txt, line 1] 'cost' is neither a name nor a relation of the knowledge: words are read only as something the knowledge holds.
  [act-undeclared @ dialogues/note-a-price.txt] an act is declared before it is done: write skills/note-a-price.zpia, an agent file that names the act, says what it covers and whether it can be undone.
…
The folder is refused.
exit: 2
```
In words: The program checks a shop's folder that has faults. Among its refusals, it says that a source lacks a part, that a word of the lexicon is read as something the knowledge does not contain, and that an act has no file that declares it. The folder is refused.
:::

Each refusal begins, between square brackets, with the name of the fault, the file and the line. Then comes a sentence that says what is wrong, or what to write. Each line `…` stands for lines that I left out, and `exit: 2` is the number of a refused folder.

Read these three refusals as questions that the program asks the owner.

| What the program says | The question behind it |
|---|---|
| "a source has six parts" | Which part did you leave out? |
| "'cost' is neither a name nor a relation of the knowledge" | Did you mean `costs`? |
| "an act is declared before it is done" | Will you declare this act? |

An owner who answers each question has a correct folder at the end. And that owner took every decision of the folder knowingly.

Now compare with the other way. A person asks a model for "an agent for my market", and receives something that works. Does a product have one price in it, or several? At the market of this book, the owner decided that "keeps" means `runs`: what does "keeps" mean in the agent that the model wrote? And what does that agent refuse to do? In this way of working, the model usually decides such things itself, and it asks none of them.

## What remains at the end

| | After a day of Wise Coding | After a day of vibe coding |
|---|---|---|
| What exists | A folder of text | A program, and the list of the descriptions that were typed |
| Who decided | Each fact was written or accepted by a named person, and each law was chosen | The model decided alone, each time it wrote the program again |
| What a new person can do | Read the folder, and know what the agent knows, and why | Read the program, if they can read programs |

## What I chose not to do

**I refused the fixed form.** A person speaks as they speak. To fit their words to what the organisation wrote is the work of the program.

**I refused the choice that is made in silence.** When two products are named, the agent asks. A program that took the first one would be right one time in two, and it would not know which time.

**I refused the refusal with no help.** The word "stall" is refused with the three names that are accepted. A refusal that does not say what is accepted sends the person away.

**I refused the easier way.** It would be easier for an owner if the check accepted a folder with a warning. A warning would let a folder with a fault pass. A notice of the check is another thing: it comes with a folder that has no fault, and it tells the owner something true. The decision would wait, and it would cost the organisation more later.

## The tests behind this chapter

A guard is a small program that tests Aicha. The guard of the conversation verifies the three outcomes: a thing with one meaning is taken, a sentence in which two names fit receives a question, and a word that fits no name is refused with the choices. Other guards test the check of a folder, with one prepared fault for each refusal.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are three of them, each in its own broken copy.

1. In the first copy, the agent takes one of two names that fit, and asks nothing.
2. In the second copy, the agent accepts a name that no fact gives.
3. In the third copy, any word counts as a yes.

A guard noticed each one.

## Where the usual way is better

Vibe coding does three things better.

| | Vibe coding | Wise Coding with Aicha |
|---|---|---|
| The first hour | A person with an idea and a model has something that works before the first file of a folder is written. | The first hour is spent writing. |
| What can be built | Whole applications, with their screens and the places where they keep their information. | An agent that answers and notes. |
| Tolerance | A model takes a vague request, and does something with it. | The agent asks, and the check refuses. |

And here is where Wise Coding does more.

| | Wise Coding with Aicha |
|---|---|
| What is known at the end | Every decision of the folder was put to a person. |
| The second month | When something must change, the folder says where. |
| Who can build | A person who knows the organisation, and who can write a sentence in three parts. |

## What is built, what is designed

The practice is built on both sides of the agent: the check asks the owner of a folder, and an act asks the person who speaks.

One thing is designed, which means that its plan is written and that it is not built: a conversation that builds a folder. The program would ask the owner for the file of the agent, for the first facts and for the first golden questions, which are the questions that an owner prepares with their answers. It would write each one after a yes.

## Try it yourself

Look again at the first run of chapter 18. There Fatouma says "note a price", and the first question of the agent is "Which product?", with a list: the three products of the market. Fatouma had named no product yet. Before you read on, say which of the three outcomes this is: one meaning, several, or none.

I read it as the second outcome, used before the person speaks. Nothing was said, so every product fits, and the agent gives all the names that it accepts.

Now a question with no answer in this book. The agent gives the list of names when there are eight names at most. With more names, it asks its question with no list. A depot has two thousand products. What must an agent say then? "Which product?" with no list helps nobody, and a list of two thousand names helps less. My own answer is that the agent must first ask a question that makes the list shorter: which shelf, or which category of product. What would you ask?

The next chapter follows this practice through one day: a folder, from its first file to its last stage.
