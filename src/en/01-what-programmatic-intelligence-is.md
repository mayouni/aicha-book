---
id: what-programmatic-intelligence-is
part: 1
number: 1
title: What Programmatic Intelligence is
subject: Programmatic Intelligence
stage:
  built: "one program of {{n:program.lines}} lines that answers from a folder of text and gives the reason of each answer; {{n:guards.count}} guards and {{n:faults.count}} deliberate faults that hold it; the runs of this page"
  designed: "an agent that calls the planner and the optimiser of the Softanza library; a second agent declared and authorised to act where today a person says yes"
  next: "the first agent of this kind at work in a house, heard and judged by the people it serves"
status: draft
research: research/ch01.md
---

Programmatic Intelligence is intelligence that a program computes from knowledge a person wrote down. In this chapter I say what the two words mean and why I hold them against the practice of the day. I show one small program answer in three ways: from a fact, from a law, and by a refusal. Then I set out the three terms of this book, and I end on a question for you to answer before the program does.

[AUTHOR: the opening. Is there a day, a customer's question or a failure you witnessed that made you write the doctrine of 13 July 2026, quoted below in "The principle"? It would be this book's first scene.]

Aicha is the vehicle of this book: an AI agent made of one program and one folder of text. Five words carry the book. **Knowledge** is what a house holds to be true, written as sentences of three parts. A **house** is whoever owns that knowledge: a shop, a school, a ministry, a bank. An **AI model** is a program whose behaviour was learned from text and never written line by line. An **AI agent** is a program that answers and acts for someone. And a **refusal** is an answer too: the agent says what it does not answer, and why.

## The field

The field builds an AI agent around a large language model. The model reads a request, chooses a tool, reads what the tool returns and goes on, until it writes an answer. What a house knows reaches the model by retrieval: the house's documents are cut into pieces, each piece is turned into a list of numbers, and the pieces closest to the question are pasted in front of it. The model then writes the answer in its own words. Safeguards filter what goes in and what comes out, and a second model is often asked to judge the first.

This is general knowledge of the field, set down as I hold it and read at no dated source for this page. The field's strength is plain. A large model speaks of anything, in any language, with no preparation, and a team has a working agent in a day.

## The principle

**Intelligence is computed from knowledge that a person wrote and a program checked; a model, where there is one, proposes and never decides.**

On 13 July 2026 the Softanza library, the platform this agent belongs to, recorded my definition in its architecture of intelligence: "INTELLIGENCE is the computational ability to DERIVE NEW KNOWLEDGE from EXISTING KNOWLEDGE. And KNOWLEDGE is the modeling of information in GRAPH-BASED form, obeying DOMAIN-SPECIFIC SEMANTICS." The same document states the doctrine in one sentence: "LLMs are ONE TIER of the ladder, never its definition." An LLM is a large language model. The capitals are the document's own.

## A fact, and its reason

Here is a market, invented for this book: three stalls, a well, a village. Its knowledge is one file of eighteen sentences. I ask who runs the spice stall.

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

Read the answer line by line. The first line says who speaks and on what: the market's owner named the agent Kadi, and its domain is the market. The answer is a sentence. Under `why` stands the fact the sentence was made from, cut in its three parts, with its file and its line. The `step` says which of the program's steps answered: here, the knowledge. And the exit code, the number a command returns, is 0: the question was answered.

No part of that answer was generated. The sentence is the fact, said in order. Open the file at line 15 and the fact is there.

## A law derives new knowledge

A list of facts is a register. My definition asks for more: new knowledge from existing knowledge. I ask a question that no line of the file answers.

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

Derived! The file says that the bakery is part of the market, and that the market is part of the village. It also says, once, that the relation `is-part-of` is transitive: what is part of a part is part of the whole. The program followed the two facts along that law and said yes, with the chain as its reason. Part II reads the three laws a relation may bear, and the graph the program walks to apply them.

This is the smallest case of the definition. Two sentences and one law went in, and a third sentence came out that nobody wrote. The owner can check it with a finger on the file.

## A refusal is an answer

Now a question the market's folder holds nothing about.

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

Refused. The exit code is 1, and the sentence says where the border is: sixteen names, eight relations. The second refusal is finer. The file says that the spice stall is next to the bakery, and the bakery next to the well.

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

A reader in a hurry would say yes. The program does not: `is-next-to` is declared symmetric, never transitive, and the neighbour of a neighbour may stand across the square. So it gives what it holds and leaves the conclusion to the person. The library's third law, written the same July, is the rule behind this plate: "every ambiguity refuses rather than guesses".

## Three terms, one book

**Programmatic Intelligence** is the approach, and Parts I, II and IV carry it. Knowledge is written and compiled, the program derives, and a small AI model is admitted last, under a court that measures it on the house's own questions.

**The Domain Language Model** is what the approach produces, and Part III carries it. It is the language of one house: its names, its relations, the words its people use, the sentences the agent says, and the questions it must answer. My ruling of 13 July 2026 gave it its name and its promise: "the domain gains its own governed voice at zero cost."

**Wise Coding** is what the person practises, and Part VI carries it. The same document sets it against the practice of prompting a model until something works: "Guessing is replaced by asking; vibes are replaced by governance. WISE CODING, not vibe coding."

Part V reads how an agent of this kind is governed, from its first act to the machine that hosts it. Part VII sets the agent among other agents: the ones that write programs on the Softanza library, the programs that ask it for data, and the fleets that a house runs. Part VIII goes back to where the agent comes from: the three real projects that set its rules, the agents of the field it stands beside, and the research behind it, with its dates. Part IX is the evidence: the guards, the deliberate faults, a campaign in four languages, and the measures at their true size.

## What I refused

**I refused to define an agent by its model.** The doctrine of 13 July 2026 opens on the verb: "Softanza REVOKES the full-LLM thesis." An agent of this book answers with no model on the machine. Where a model is present, it reads the lines the program could not read, and chapter 13 shows the order.

**I refused the guess.** A wrong answer said well costs a house more than a refusal. The partial answer above is the rule at work: what is known is given, and the conclusion is left where the knowledge stops.

**I refused anything paid or remote as a condition.** The library's second law says that every capability "NEVER requires anything paid or remote." The runtime of this page is a file of {{n:runtime.megabytes}} megabytes, and every plate here was run on one laptop, with no call to another machine.

**I refused the word "assistant" for this book.** On 29 November 2026 I read a first draft that presented Aicha as an assistant, and I wrote, as typed: "wat shoud ne focused on is not the assiatnt aspect but the Programmatic Intelligence approach and DLM Domain-language Model alternative Aicha proposes". The draft was withdrawn, and this book began again from that sentence.

[AUTHOR: the stake of this chapter, in your words: what an enterprise or a critical information system loses with the practice of the day, and what you want its architect to hold after this page.]

## The court

The court of a chapter is what proves it. Here it is the program's own: {{n:guards.count}} guards that make {{n:guards.assertions}} assertions, and {{n:faults.count}} deliberate faults, each a small break made in a copy of the program to see whether a guard notices. On {{n:measures.day}} every fault was noticed. The folders of this book carry {{n:golden.questions}} golden questions, each a question kept with the answer it must get, and all were answered as written.

Every plate of this page was run by the build of the book against the program at commit {{n:pin.short}}. A plate whose answer differed by one word would have stopped the build.

## Where the field leads

The field leads on breadth. A large model answers on any subject with no preparation. The agent of this page answers on what its folder holds, and says so at the border.

The field leads on fluency. A model writes a paragraph in the tone asked for. The agent says the fact in a plain sentence, or a sentence its owner wrote.

The field leads on free words. A person who asks in words the folder does not hold is understood by a large model at once. Here that reading is the work of the lexicon, and then of a small model under a court, in Parts III and IV.

Aicha leads on the reason. Every answer names its file and its line. It leads on the refusal, which says where the knowledge stops. And it leads on the place: the program and the folder sit on the house's own machine, and nothing of a question leaves it.

## Where it stands

Built means that it ran on this page or runs in Aicha's repository at the commit named under the title. Designed means that it is specified and that its build comes after. Next names the direction.

The program answers from a folder of text, derives along three laws, refuses outside its knowledge and gives the reason of every answer. It is one file of {{n:program.lines}} lines, run by a runtime of {{n:runtime.megabytes}} megabytes. The Softanza library holds a planner, an optimiser and classic learners of its own, and an agent that calls them is designed.

## In your hands

Here is a question the market's folder half knows. Ginger is a name of the knowledge: the spice stall sells it. The file holds no price for it. Write the answer you expect, with its step, then read the program's.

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

A third refusal, and the most useful to an owner: the name is known, the fact is missing. One sentence of three parts would close it. Which sentence? And who has the right to write it: you, the stall's owner, or the agent itself when the owner says the price aloud? That question is unfinished on purpose, and Part V answers it.

Two more, before you turn the page.

The law. The cloth stall is part of the market. Is it part of Zindara Village? Write the facts you expect under `why`, in the order you expect them.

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

Two facts, the stall's first: the walk starts from the name the question asks about. If you wrote the village's fact first, read the chain again as a path from the stall upward.

The principle. Close the page for a minute and write, in one sentence of your own, where an AI model stands in this approach. Then set your sentence against the bold one under "The principle". Yours is right if it says two things: that the answer is computed from written knowledge, and that a model, where there is one, proposes and does not decide.

The next chapter reads what happens when the answer is generated instead: where a guess comes from, and what it costs a house.
