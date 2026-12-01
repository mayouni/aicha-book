---
id: what-programmatic-intelligence-is
part: 1
number: 1
title: What Programmatic Intelligence is
subject: Programmatic Intelligence
stage:
  built: "one program of {{n:program.lines}} lines that answers from a folder of text files and gives the reason for each answer; {{n:guards.count}} guards, which are small programs that test it, and {{n:faults.count}} deliberate faults, which test the guards; every example of this chapter"
  designed: "an agent that calls the planning and optimising methods of the Softanza library; a second agent that a person authorises to say yes in their place"
  next: "the first agent of this kind at work in an organisation, judged by the people it serves"
status: draft
research: research/ch01.md
---

Programmatic Intelligence is a way of making a computer answer: a program computes the answer from knowledge that a person wrote down. In this chapter I explain the two words. I show one small program that answers in three ways: from a fact, from a rule, and by saying that it does not know. Then I give the three names that you will meet all through the book. I end with a question for you to answer before the program does.

Start with the two words. **Intelligence**, in this book, is the ability to compute new knowledge from knowledge that already exists. **Programmatic** means that a program does it, by following rules that a person can read.

Two more words come back on every page. **Knowledge** is what an organisation holds to be true, written as short sentences. The organisation can be a shop, a school, a ministry or a bank. And **Aicha** is the AI agent of this book: a program that answers questions for an organisation, from a folder of text files that the organisation wrote.

## What is usually done

Today, most companies that want an AI agent build it around a large AI model. An AI model is a program that nobody wrote rule by rule: it learned its behaviour from a very large amount of text. A large model needs the powerful computers of a specialised company, and a small one runs on an ordinary computer. A person asks a question in everyday words. The model reads it and writes an answer, one word after another. Each time, it chooses the word that is most likely to come next.

How does such an agent know what your organisation knows? The usual method is called retrieval. Your documents are cut into pieces. A program looks for the pieces whose words are closest to the words of the question, and gives them to the model with the question. The model then writes an answer in its own words.

This way of building has real strengths. A large model can speak about any subject, in almost any language, with no preparation. A small team has a working agent in one day.

It has one weakness, and this book starts from it. The answer is written by the model, and nobody can show the line that it came from. The next chapter looks at that weakness closely.

## The principle of this chapter

**Intelligence is computed from knowledge that a person wrote and a program checked; an AI model, where there is one, proposes and never decides.**

A person computes new knowledge all day. If the bakery is in the market, and the market is in the village, then the bakery is in the village. You did not need anyone to tell you the third sentence. You computed it from the first two.

A program can do the same, on one condition: the knowledge must be written in a form that the program can read. The rest of this chapter shows it.

And the AI model? When there is one, it proposes a reading of the question: "I think this person is asking who keeps the shelf." The program checks that reading against the knowledge, and it computes the answer itself. No example of this chapter uses an AI model. Chapter 15 shows where one is used.

## A fact, and its reason

Here is a market that I invented for this book. It has three stalls, a well and a village around it. Everything the market knows is written in one text file. The file holds eighteen short sentences, and each one is called a fact.

On my computer, the market's files are in a folder named `samples/market`. Its knowledge file is named `market.zknw`, inside a folder named `knowledge`. A file whose name ends with `.zknw` is a knowledge file. Here are its first sixteen lines.

```file samples/market/knowledge/market.zknw 1-16
```

The first line gives the knowledge a name. Under the word `ontology`, four lines give a rule to four relations, and I come back to them in a moment. Under the word `facts`, each line is one fact.

You can follow on your own computer. The download of Aicha, whose address is in the introduction, contains this market in a folder named `market`. On Windows, open the folder of the download in the File Explorer, type `cmd` in the address bar at the top, and press Enter. A window opens in which you can type commands. Type the line that follows the sign `>`, with `market` in place of `samples/market`.

I ask the agent of the market who runs the spice stall.

::: plate A question, and the fact that answers it
```aicha
> aicha ask samples/market "Who runs the spice stall?"
Kadi · market
Q: Who runs the spice stall?
A: Fatouma runs the spice stall.
why:
  - fatouma | runs | the spice stall   (knowledge/market.zknw, line 15)
step: knowledge
exit: 0
```
In words: The agent is asked who runs the spice stall. It answers with one fact, and names the file and the line where that fact is written.
:::

Read the answer line by line.

The first line after the command says who is speaking: the owner of the market named the agent Kadi, and its subject is the market.

The line `A:` is the answer, in one sentence.

Under `why:` stands the fact that the sentence was made from. A fact has three parts, separated by a bar: who, does what, to what. After the fact come the name of the file and the number of the line where it is written.

The line `step:` says how the answer was found. The word `knowledge` means that it was found in the facts.

The last line, `exit: 0`, is a number that the command gives back when it ends. Another program can read it. 0 means that the agent answered from its knowledge.

Now the important point. No AI model wrote this answer, because there is none here. The answer is the fact itself, said as a sentence. Look at the file above. The fact is its line 15, the line before the last.

## A rule computes new knowledge

A list of facts is useful, and it is only a list. My definition asks for more: new knowledge from existing knowledge. So I ask a question that no line of the file answers.

::: plate An answer that no single fact holds
```aicha
> aicha ask samples/market "Is the bakery part of Zindara Village?"
Kadi · market
Q: Is the bakery part of Zindara Village?
A: Yes. The bakery is part of the market. The market is part of zindara village.
why:
  - the bakery | is-part-of | the market   (knowledge/market.zknw, line 11)
  - the market | is-part-of | zindara village   (knowledge/market.zknw, line 10)
step: knowledge
exit: 0
```
In words: The agent is asked whether the bakery is part of the village. It says yes, and shows the two facts that, one after the other, make the answer.
:::

The program computed it! No line of the file says that the bakery is part of the village. Line 11 says that the bakery is part of the market. Line 10 says that the market is part of the village.

How did the program know that it may join the two? The file says it, once. A relation is the middle of a fact, the "does what": here, `is-part-of`. In the file above, the first line under `ontology` gives this relation a rule, with the word `transitive`. It means: what is part of a part is part of the whole.

In this book, such a rule is called a law. It applies to every fact that uses the relation. Part II presents the three laws that a relation can have.

This is the smallest example of my definition. Two sentences and one law went in. An answer came out that nobody wrote: a yes, with the two facts that prove it. And the owner can check it by reading two lines of the file.

## A refusal is an answer

Now I ask a question about something that the market's file does not speak of.

::: plate A question outside the domain
```aicha
> aicha ask samples/market "What is the weather today?"
Kadi · market
Q: What is the weather today?
A: That is outside the 'market' domain (I know 16 names and 8 relations).
step: outside
exit: 1
```
In words: The agent is asked about the weather. It answers that the question is outside what it knows, and says how much it knows.
:::

The agent refused, and it said why. A refusal is a reply too: the agent tells you that it has no answer, and for what reason. Here the weather is outside its domain. A domain is the subject that an agent knows: for Kadi, the market. The agent even says how large its knowledge is: sixteen names and eight relations. A name is a thing, a place or a person that the knowledge speaks of: the bakery, ginger, Fatouma.

Look at the last two lines. After `step:` the word is `outside`. And the number is `exit: 1`: 1 means that the agent refused.

The next case is more delicate. The file says that the spice stall is next to the bakery, and that the bakery is next to the well. Is the spice stall next to the well?

::: plate A conclusion the knowledge does not allow
```aicha
> aicha ask samples/market "Is the spice stall next to the well?"
Kadi · market
Q: Is the spice stall next to the well?
A: I have no fact that says so. What I know: The spice stall is next to the bakery. The bakery is next to the well.
why:
  - the spice stall | is-next-to | the bakery   (knowledge/market.zknw, line 25)
  - the bakery | is-next-to | the well   (knowledge/market.zknw, line 24)
step: partial
exit: 0
```
In words: The agent is asked whether the spice stall is next to the well. It says that no fact says so, and gives the two facts it has.
:::

A person who answers quickly would say yes. The program does not, and it is right. Think of a real market: the neighbour of your neighbour may stand on the other side of the square. The relation `is-next-to` does not have the transitive law, so the program may not join the two facts.

What does it do? It gives the two facts that it has, and it leaves the conclusion to the person. After `step:` the word is `partial`: the program gave a part of what was asked. And the number is `exit: 0`, because the person did receive something true.

This is a rule of the whole book: when the knowledge does not decide, the agent does not guess.

You may have noticed line 25, in a file of eighteen facts. The file has more lines than facts. You saw why: the facts begin at line 10, after the laws.

## Three names to remember

You will meet three names again and again in this book. Here is what each one means.

**Programmatic Intelligence** is the method. Knowledge is written down by people. A program checks it and computes the answers. An AI model can be added to help understand a question. It is used last, when the program has tried everything that it can do alone.

**The Domain Language Model** is what the method produces for one organisation. Here the word model has its everyday sense: a description. It is not an AI model. The market's folder, which you just used, contains one. The Domain Language Model of a market is the language of that market, written down. It holds five things: the names, the relations between them, the words that people use, the sentences that the agent says, and the questions that test it. Part III explains it.

**Wise Coding** is the way a person builds such an agent. The person writes the files. The program checks them, says exactly what is missing or wrong, and accepts nothing that it cannot verify. Chapter 3 shows a first example, with a folder that the program refuses, and Part VI explains the whole practice.

## What I chose not to do

**I refused to define an agent by its model.** An agent of this book answers with no AI model on the computer. When a model is present, it only helps to understand the questions that the program could not read alone.

**I refused the guess.** A wrong answer that seems correct costs an organisation more than a refusal. You saw the rule at work with the spice stall and the well: the agent gives what it knows, and it stops where the knowledge stops.

**I refused to depend on anything paid or distant.** Aicha does not need a subscription or a connection to another company's computers. It runs on one ordinary laptop, connected to nothing.

**I refused to present a talking assistant.** Many products are presented by how pleasantly they talk. This book is about something else: where an answer comes from, and who can check it.

## The tests behind this chapter

How do you know that the program does what this chapter says? Three tests answer, and you will meet them in every chapter.

A guard is a small program that tests Aicha. There are {{n:guards.count}} guards, and together they make {{n:guards.assertions}} checks.

A deliberate fault tests the guards. It is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. There are {{n:faults.count}} of them. On {{n:measures.day}}, a guard noticed every one.

A golden question is a question that the owner of a folder wrote in advance, with the exact answer that it must get. The example folders of this book hold {{n:golden.questions}} golden questions, and each one gets the answer that was written.

And the examples that you read are tested too. Each time this book is produced, every example is given to Aicha again, in its version numbered {{n:pin.short}}. If an answer differs from the page by one word, the book is not produced until the page is corrected.

## Where the usual way is better

An agent built around a large AI model does three things better than Aicha.

| | An agent built around a large AI model | Aicha |
|---|---|---|
| Subjects | It answers about anything, with no preparation. | It answers about what its folder contains, and it says so when a question is outside. |
| Writing | It writes a paragraph in the tone that you ask for. | It says the fact in a plain sentence, or in a sentence that its owner wrote. |
| A person's own words | It understands words that are not in the folder. | It needs a file of the words that people use, and then a small AI model for the rest. Parts III and IV show both. |

And here is where Aicha does more.

| | An agent built around a large AI model | Aicha |
|---|---|---|
| The reason | The answer has no source that you can open. | Every answer gives its reason: a file and a line. |
| The limit | It answers everything in the same way. | Every refusal says where the knowledge stops. |
| The place | The question goes to another company's computers. | The program and the folder are on the organisation's own computer, and no question leaves it. |

## What is built, what is designed

Aicha is one program, written as a text of {{n:program.lines}} lines. It answers from a folder of text files. It computes new facts with three laws. It refuses a question outside its knowledge, and it gives the reason for every answer.

A second, small program is needed to run it. It is called the runtime, it takes {{n:runtime.megabytes}} megabytes, and chapter 3 presents it.

One thing is designed, which means that its plan is written and that it is not built. Softanza, the set of tools with which Aicha was first built, has methods for planning and for finding the best choice among many. An agent that uses those methods is designed.

## Try it yourself

You have now seen three words after `step:`.

| The word after `step:` | What it means | The number after `exit:` |
|---|---|---|
| `knowledge` | The answer was found in the facts. | 0: the agent answered |
| `partial` | The agent gave the facts that it has, without the conclusion. | 0: the agent answered |
| `outside` | The question is outside the agent's subject. | 1: the agent refused |

Here is a question about ginger. The market's file knows the name: the spice stall sells ginger. But the file gives no price for it. Before you read on, write the answer that you expect. Will the word after `step:` be one of the three above, or a new one?

::: plate For you: a name with no price
```aicha
> aicha ask samples/market "How much is ginger?"
Kadi · market
Q: How much is ginger?
A: I know 'ginger', and I have no fact that answers this.
step: no-fact
exit: 1
```
In words: The agent is asked the price of ginger. It says that it knows ginger and holds no fact for the answer.
:::

It is a new word, `no-fact`, and it is the most useful refusal for an owner. The name is known, and the fact is missing. One sentence of three parts would complete the knowledge. Which sentence would you write? And who has the right to write it: you, the owner of the stall, or the agent itself when the owner says the price? Part V answers that question.

Two more exercises, before you turn the page.

**The law.** The cloth stall is part of the market. Is it part of Zindara Village? Write the two facts that you expect under `why:`, in the order that you expect them.

::: plate For you: a chain to predict
```aicha
> aicha ask samples/market "Is the cloth stall part of Zindara Village?"
Kadi · market
Q: Is the cloth stall part of Zindara Village?
A: Yes. The cloth stall is part of the market. The market is part of zindara village.
why:
  - the cloth stall | is-part-of | the market   (knowledge/market.zknw, line 13)
  - the market | is-part-of | zindara village   (knowledge/market.zknw, line 10)
step: knowledge
exit: 0
```
In words: The agent is asked whether the cloth stall is part of the village. It says yes, with the two facts of the chain in the order it followed them.
:::

Two facts, and the stall's fact comes first. The program starts from the name that the question asks about, and it goes up from there. If you wrote the village's fact first, read the two lines again as a path from the stall to the village.

**The principle.** Close the book for one minute. Write, in one sentence of your own, what an AI model is allowed to do in this method. Then compare your sentence with the sentence in bold under "The principle of this chapter". Yours is right if it says two things: the answer is computed from written knowledge, and a model, when there is one, proposes and does not decide.

The next chapter looks at the other way: what happens when a model writes the answer, where a guess comes from, and what it costs an organisation.
