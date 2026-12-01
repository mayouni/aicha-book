---
id: a-language-of-the-domain
part: 3
number: 11
title: A language of the domain
subject: language of the domain
stage:
  built: "the language of one organisation, described by its folder: the names and the relations that can be spoken about, the words that people use, the sentences that the agent says, and the questions that test it; every question that the program reads has one meaning, and it refuses every other question"
  designed: "a small AI model that learns from sentences made out of the folder's own facts, and that is used only to write more freely"
  next: "the language of one organisation, used by its people for several months and judged by them"
status: draft
research: research/ch11.md
---

A language of the domain is the small language in which one organisation speaks about its own work: its names, its relations, and the words that its people use. A domain is the subject that an agent knows. Aicha, the AI agent of this book, answers in that language and in no other. Part II showed how an organisation writes what it knows in a folder of text files. In this chapter I show that the same folder describes a language, and I call that description the Domain Language Model of the organisation. I show where the language ends, why I use the word model, how the language is tested, and its two levels. I end with a count for you to make.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. What it learned is kept inside it as millions of numbers, which no person can read. The most common kind is called a language model. From its texts, it learned which word is likely to follow the words before it, and it writes an answer in that way, one word after another.

A large language model can write about every subject. To make it speak about one organisation, the usual practice is called fine-tuning. The model receives the documents of the organisation, and it learns again from them, for hours or for days, on a powerful computer. This learning is called training. Afterwards, the model writes more like the organisation.

What comes out is still a model of likely words. It is more likely to say what the organisation says. But it contains no list of what the organisation knows, and nobody can open it to read one.

## The principle of this chapter

**The Domain Language Model of an organisation is its own language, written down: its names, its relations, the words that its people use, the sentences that the agent says and the questions that test it; the organisation has it without training any AI model, and the agent refuses a question outside it.**

Read the three words of the name. The domain is the subject: for the agent of our market, it is the market. The language is what can be asked and said about that subject. And the word model has here one of its everyday senses, as in chapter 1: a description of a thing, as a plan describes a building. It is not an AI model.

An organisation that writes its folder has its Domain Language Model on the same day. It pays nothing more for it, because nothing is trained.

## Where the language ends

A description of a language must say where the language ends. I ask the agent of the market a question that is not about the market.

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

Read it line by line.

The first line, after the sign `>`, is what I typed: the name of the program, `aicha`, then the command `ask`, which asks one question, then the place of the market's folder, and my question between quotation marks. The second line gives the name of the agent, Kadi, and its domain, the market. The line `Q:` repeats the question, and the line `A:` is the answer.

The agent refuses, and it gives two numbers: 16 names and 8 relations. A name is a thing, a place or a person that the knowledge speaks of: the bakery, ginger, Fatouma. A relation is the word that links two names in a fact: `runs`, `sells`, `costs`. These two lists are everything that can be spoken about at this market. The question about the weather contains no name and no relation of the lists, so it is outside the language.

The line `step:` says how the answer was found, and here the word is `outside`. The last line, `exit: 1`, is a number for a program that uses Aicha, such as the website of an organisation: for every command, 0 says that all went well, and for the command `ask`, 1 means that the agent refused.

A person who receives this refusal learns two things: this agent speaks about one small subject, and the subject has sixteen names. The language describes itself in its own refusal.

Now a question inside the language. I type it carelessly, with three words in capitals and no question mark.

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

The answer is the one that the first question of this book received: the same sentence, from the same fact. The lines under `why:` give the reason for the answer, which is that fact, with its file and its line. The word `knowledge` after `step:` means that the answer was found in the facts, and `exit: 0` means that the agent answered.

I use the word "reading" for what the program understood of a question: the name and the relation that it found in it. The program reads a question without its capitals and without its marks of punctuation. One mark is an exception: the question mark at the end, which chapter 12 explains. So the way in which a question is typed does not change its reading.

## Why I call it a model

In the name Domain Language Model, the word model means a description. Why do I keep a word that the AI industry uses for its own programs? Because a language model does two things with a sentence: it takes the sentence, and it says something in return. The description in the folder is exact enough for the program to do these two things, for one small language. You have just seen it do them twice.

Two questions describe that work. Does the sentence belong to the language? And what does it mean, so that something can be said in return? Here is how the folder of the market answered them.

| | The question about the weather | The question about the spice stall |
|---|---|---|
| Does it belong to the language? | No. It contains no name and no relation of the market. | Yes. It contains the name "the spice stall" and the relation `runs`. |
| What does it mean? | Nothing, in this language. | One fact, at line 15 of the knowledge file. |
| What is said in return? | A refusal, which is one of the agent's own sentences. | The fact, said as a sentence. |

A language model of the AI industry answers the same two questions in another way. In the table below, and in the rest of the chapter, the owner is the person of the organisation who writes the folder.

| | A language model of the AI industry | The folder of an organisation |
|---|---|---|
| Does the sentence belong to the language? | It takes every sentence, in every language. Nothing in it marks where its knowledge ends. | A question belongs when the program finds in it a name, a relation, a word that the owner listed, or one word of a name. Every other question is outside. |
| What does the sentence mean? | It computes the words that are likely to follow. | It finds a fact in the graph. The graph is the form in which the program keeps the facts, and chapter 8 opened it. |
| What is said in return? | A text, written one word after another. | The fact, said as a sentence, or one of the agent's own sentences. |
| And when the same question is asked twice? | The text can change. | The reading and the answer are the same. |

So the description in the folder is exact enough to tell which sentences belong to the language, and what each one means. That is why I keep the word model. And it is not an AI model, because none of it was learned from examples.

## The five parts of the model

The principle of this chapter named five parts. The folder holds each one as text that a person can read. Two words of the table below come from earlier chapters. The lexicon is the part of the folder where the owner lists the words that people use, with what each one means. The persona is the part that says how the agent presents itself.

| The part | Where it is | Who writes it |
|---|---|---|
| 1. The names: what can be spoken about | The knowledge files, in `knowledge/` | The owner |
| 2. The relations: what can be said about a name | The same files | The owner |
| 3. The words that people use | The file `lexicon/says.txt` | The owner |
| 4. The sentences that the agent says | A fact is said as it is written. For English, the other sentences, such as a refusal, are inside the program itself. For another language, the owner writes them in the file `persona/sentences.txt`. | The owner, and the program for English |
| 5. The golden questions: the test of the language | The files of `goldens/` | The owner |

The program adds one thing to these five parts: its reading rules, by which it finds names and relations in a question. For English, these rules are inside the program itself. Chapter 12 lists them, and chapter 13 shows how a folder gives them the words of another language.

No row of this table is a number learned from examples. Each row is a text, and its owner can correct it with one line.

## The test of the language

An AI model is judged on a test set: a list of questions with the answers that are expected, kept apart for that purpose. The Domain Language Model has one too, and you know it already. It is the golden questions. A golden question is a question that the owner wrote in advance, with the exact answer that it must get.

Chapter 7 showed the command that checks a whole folder before it is used. That command asks every golden question, and one different answer is enough for the check to fail. Another command, `goldens`, asks the golden questions alone.

Chapter 7 asked the nine golden questions of the market. Here are those of another folder: a village bakery whose language is Arabic. Its folder is at the place `campaign/makhbaza`.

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

Each line begins with `[AS WRITTEN]`. It means that the program asked the question, and that the answer was the written one, letter by letter. The six questions ask who runs the bakery, what the bakery sells, what bread costs, whether the bakery is part of the village, what bread is, and when the bakery opens.

The line before the last one counts: six questions, six answered as written, none answered differently. And `exit: 0` means that the test is passed. Chapter 13 shows how a folder gives its agent a language such as Arabic.

The folders of this book contain {{n:golden.questions}} golden questions, in four languages. On {{n:measures.day}}, all {{n:golden.as-written}} were answered as written.

Compare this result with the result of a usual test.

| | A test set in the AI industry | The golden questions of a folder |
|---|---|---|
| The result | A score, such as 90 per cent | Every question is answered as written, or the check of the folder fails |
| What the result leaves unknown | With 90 per cent, one answer in ten is wrong, and the score does not say which one | Nothing: a question that gets another answer is named, with its file and its line |
| Its place | Outside the model, which it measures | Inside the folder: it is one of the five parts of the model |

## Two levels

The Domain Language Model has two levels.

The first level is the one of this chapter. Nothing in it is trained, and it uses no AI model. It reads the questions that its names, its relations and its listed words allow. It answers from the graph, it refuses the rest, and it says a fact plainly, in the words of the knowledge file.

The second level would add a small AI model for the same domain, and it would train that model. It is the one place where training would come in, and it would come after the folder, never in its place. The first level would produce the sentences from which the model learns. Each of them would be made from a fact of the folder, so each one would be true. Such a model would write more freely than the first level does: it would say the same fact in other words.

One rule would bind it. A sentence that the model writes is a proposal. The program compares it with the facts of the graph, and accepts it only when it says a fact that the graph contains. Here is what that rule would give for one fact of the market.

| | The sentence | What the program decides |
|---|---|---|
| The first level | "Fatouma runs the spice stall." | It is the fact itself. |
| A proposal of the second level | "The spice stall? Fatouma is the person who runs it." | Accepted: it says the same fact in other words. |
| Another proposal | "Fatouma has run the spice stall for many years." | Refused: no fact of the market speaks of years. |

The last sentence of the table is well written, and it is refused all the same, because the graph does not contain what it says.

In Aicha, the first level is built, and every answer of this book comes from it. The second level is designed, which means that its plan is written and that it is not built.

Part IV presents another use of a small AI model, which exists today. When the program cannot read the words of a person, it asks a small model to choose among a few readings, and only after the model has passed a test. The model never gives a fact, and this use is not the second level.

## What I chose not to do

**I refused to begin with training.** An organisation that writes its knowledge has its model on the same day, on any computer, with nothing to buy. The model changes only when a file changes, and that change is a line that a person can read. Training, at the second level, would come afterwards, and only for the manner of writing.

**I refused to keep the knowledge inside an AI model.** In a fine-tuned model, what the organisation knows is spread over millions of numbers, and no person can read them. Here the knowledge is a folder of text, and the program reads the folder again each time it starts.

**I refused to put free writing first.** The first level says a fact plainly. An organisation that wants a more courteous manner writes more courteous sentences in its persona. Free writing, which could say an untrue thing, comes second, and only after the check of the graph.

**I refused the score.** A golden question is answered as written, or the check of the folder fails. No folder passes with ninety per cent.

## The tests behind this chapter

A guard is a small program that tests Aicha. The guards of this chapter test the place where the language ends: a question outside the domain must get the refusal with its two numbers, and the number 1 after `exit:`. The golden questions are asked each time a folder is checked.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are two of them, each in its own broken copy.

1. In the first copy, a question outside the domain is refused, but the line `step:` says `knowledge`.
2. In the second copy, every golden question is counted as answered as written, whatever its answer.

A guard noticed each one.

## Where the usual way is better

A language model of the AI industry does three things better.

| | A language model of the AI industry | Aicha |
|---|---|---|
| Free writing | A fine-tuned model writes a paragraph in the manner of the organisation, and says it again in other words when it is asked to. | The first level says the fact, in one plain sentence. |
| What nobody wrote | A model answers a question that nobody prepared, from the texts that it learned from. | The folder answers what its language contains. |
| Reading | A model understands a long sentence with many parts. | The program reads names, relations and listed words, and it prints the words that it did not read. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| Cost | The cost is the writing of the folder, and nothing else. |
| Ownership | The model is a set of text files. The organisation can read, correct and copy each one. |
| The end of the language | The agent itself says where its language ends, with two numbers. |

## What is built, what is designed

The first level is built. A folder that passes the check is a Domain Language Model, and its golden questions test it each time the folder is checked.

One thing is designed, which means that its plan is written and that it is not built: the second level, a small AI model taught from the folder's own checked sentences.

## Try it yourself

How large is the language of the market? The refusal gave two numbers: sixteen names and eight relations. One could think that they give 16 times 8, which is 128 questions. They do not, because most pairs of a name and a relation have no fact. The well, which stands next to the bakery, sells nothing, and ginger runs no stall. The questions that receive a fact are those that reach one of the eighteen facts of the knowledge file.

So count by name. The words "tell me about" ask the agent for everything that it knows about one name.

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

One fact. Fatouma stands in one line of the knowledge file, line 15, and that line is everything that this language can say about her. Does she sell the spices herself? Does she keep another stall? The language does not say, because the file does not.

Now it is your turn. Open the knowledge file of the market, which chapter 5 printed. Count the facts in which the spice stall stands, either as the first part of the fact or as the last. Write your number, then read the answer.

::: plate For you: everything the language says of the spice stall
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
In words: The agent is asked about the spice stall. It gives the five facts in which the stall stands, each with its line.
:::

Five facts, at lines 12, 15, 17, 18 and 25. If you counted four, look at line 15 again: there the stall is the last part of the fact, after `runs`.

You can go on with each of the sixteen names. Every fact will appear twice, once under the name that begins it and once under the name that ends it: eighteen facts, thirty-six appearances. That list is the language of the market written in full, and it fits on one page.

The next chapter shows how the words of a question reach those names and relations: the small words that the program sets aside, the forms of a name, and the words that it leaves unread.
