---
id: an-agent-part-by-part
part: 8
number: 29
title: "An agent, part by part"
subject: part
stage:
  built: "the program's own answer to each of thirteen parts of an agent built around a large AI model: declared acts, the folder as context, a memory of facts written after a yes, documents quoted whole, a graph with an index, answers computed on the organisation's computer, a declared language, a fixed order of steps, the owner's list, one computer, golden questions and a test of the model, a head with no model, a record; three ways to work with an agent built around a model"
  designed: "a large AI model on another computer, admitted to read free sentences for a folder under the same test as a small one; the agent's questions offered to other agents as tools"
  next: "the seconds and the name of the model printed under an answer that a model helped to read; a second agent declared to give the yes"
status: draft
research: research/ch29.md
---

An AI agent of the usual kind is built around a large AI model, and the people who build such agents name thirteen parts in it: tools, a context, a memory, prompts, a loop, and others. Aicha, the AI agent of this book, answered each of these parts in the chapter where the need appeared. In this chapter I put the two kinds of agent side by side, part by part. I begin with one question, to show what each of the two does with it. I say what an answer costs in each. And I show three ways in which the two kinds of agent work together.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry builds an AI agent around a large AI model, and here is how such an agent answers one question.

A large model most often runs on the computers of the company that made it, and an organisation pays for each use. A program is built around the model, and I call it the agent's program. This program prepares a text for the model, and this text is called a prompt. The prompt contains instructions, written in sentences. It contains the description of the tools that the model may ask for: a tool is a small program, such as a search in the list of the orders. It contains pieces of the documents of the organisation, chosen because they resemble the question. And it contains the conversation until now.

The model reads the prompt and writes a text. If that text asks for a tool, the agent's program runs the tool, adds the result to the prompt, and sends everything to the model once more. This repetition is called the loop, and it ends when the model judges that the task is done. Before and after the model, filters named guardrails remove what must not go in and what must not come out.

This is solid engineering. It gave one model many uses, and its words are now the words of the whole AI industry. It has one known weakness, which chapter 2 showed: the model writes the most likely text, and a likely text can be false.

## The principle of this chapter

**Every part of an AI agent as it is usually built, such as its tools, its memory and its instructions, has an answer written in the organisation's files, and the model is one part among the others.**

Another AYOUNI book, Refinement-Oriented Programming, gives the same rule in its ninth chapter, whose title is "The AI model comes last". The program does the work by default. An AI model is one helper among others, and it is called last.

## One question, in the agent of this book

Before the comparison, here is one question, put to the agent of a store. This store is a folder of chapter 28: its knowledge is nine facts about a manager, a refund, a receipt and a delivery. In this book, the place of its folder is `site/hero`, and this folder is not in the download of chapter 1. I ask with the command `data`, which gives the answer in the form that a program reads.

::: plate One line for another agent
```aicha
> aicha data site/hero "What does a refund need?"
{"who":"Aicha","step":"knowledge","words":"A refund needs a receipt.",…"why":[{"fact":"a refund | needs | a receipt","where":"knowledge/store.zknw, line 10","source":""}],…"notRead":[]}
exit: 0
```
In words: The store's agent is asked, as data, what a refund needs. It prints one line that holds the step, the sentence, and the fact the sentence rests on with its file and its line.
:::

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `data`, the place of the store's folder, and the question. The second line is the answer, in the form named JSON, which chapter 26 read name by name. The last line, `exit: 0`, is a number for programs. For the command `data`, 0 means that an answer was given, and 1 means that no fact was given.

Look for four things in the long line. After `step` comes the word `knowledge`: the answer comes from a fact. After `words` comes the sentence for a person. After `why` comes the fact itself, with the file and the line where the owner wrote it. And each sign `…` stands for names that I left out.

Now count what this answer did not need. No prompt was written. No piece of a document was searched. No model read anything. The program found a fact by its names, and it printed where that fact is written.

## Thirteen parts, side by side

Here are the thirteen parts. The middle column says what each part is in an agent built around a model. The right column gives the answer of this book, with the chapter that showed it.

Six words of the right column come from earlier chapters, and I recall each one before the table. A golden question is a question that the owner wrote in advance, with the exact answer that it must get. To compile a folder is to check it as a whole. A deliberate fault is a small change that breaks a copy of the program on purpose, to see whether a test notices. The head is the part of Aicha that chooses the folder that answers. A graph is the knowledge seen as points and lines, which a later section shows. And an index is a list that says where each name is, so that the program finds a name without reading all the others.

| The part | In an agent built around a model | In this book |
|---|---|---|
| Tools | Small programs that the model may ask for. Each one is described to the model in sentences, and the model decides when to use it. | An act is declared in a file of the folder: what it covers, and whether it can be undone. The check refuses an act that no file declares. Chapters 18 and 19. |
| Context | The text that the model can read at one time. It is sent again with every message, and it is cut when it is too long. | The folder is the context. A fact is found by its name, whatever the size of the knowledge. Chapter 8. |
| Memory | Summaries that the model writes for itself. | A file of facts. Each fact is written after the yes of a person, with the name of that person and the hour, and a second yes takes it back. Chapter 18. |
| Retrieved documents | The documents are cut into pieces of a fixed length. The pieces that resemble the question are added to the prompt. | The facts are tried first. When a document answers, a paragraph is quoted whole, with its title and its line. Chapter 10. |
| Vectors | Each piece of text is turned into a list of numbers, named a vector, so that a program can find the pieces that resemble a question. The vectors are kept in a separate place. | A graph with an index: a name is found directly, without reading the others. The index received {{n:index.insertions}} keys, which are the words by which a fact is found, in {{n:index.milliseconds}} milliseconds, as chapters 8 and 14 showed. |
| Tokens | A token is a piece of a word. Each question is priced by the tokens that the model reads and writes. | An answer is computed on the organisation's own computer. A small model, when a folder admits one, costs seconds of that computer. Chapter 33. |
| Prompts | Instructions in sentences. They are adjusted by trial, and adjusted again for each new model. | A declared language: the words that people use, the sentences that the agent says and the conversation of each act, each in a file that a command checks. Chapters 11 to 13, and 18. |
| The loop | The model plans, acts and observes, again and again, until it judges that the task is done. | A fixed order of steps for an answer, and the step is printed. An act is a conversation that ends in one of three ways: yes, no, or a change. Chapters 15 and 18. |
| Guardrails | Filters before and after the model, and instructions that the model is trusted to follow. | The owner's list of what the agent does not do, the yes before any act, and a model that only chooses among known meanings. Chapters 15, 18 and 19. |
| Security | The agent's program sends the data of the organisation over the network, to the company of the model. A secret key, which is a text that proves who is asking, protects that exchange. | One program and one folder on a computer of the organisation. The file of a model is verified before it is loaded. A program that asks the agent from outside must send a secret text that the organisation chose. Chapters 21 and 26. |
| Evaluation | Lists of questions, whose answers are often judged by another model. | Golden questions, compared with their written answers at every compilation. A test of the model on the organisation's own sentences. And deliberate faults for the program. Chapters 7, 16 and 31. |
| Several agents | A model above the agents decides which one speaks next. | A head with no model: each folder reads the question with its own words, and the question goes to the folder that reads the most of it. Chapters 17 and 27. |
| The trace | Files that keep the prompts and the texts that the model wrote. | A record of every exchange with its step, and under every answer the fact, its file and its line. Chapters 21 and 27. |

## The folder is the context

Take the second row of the table, where the two kinds of agent differ most. The context of a model has a size, and what does not fit is cut. A folder is compiled once, and then the whole of it is there. The command `graph` counts it.

::: plate A whole context, counted
```aicha
> aicha graph site/hero
The knowledge compiles into a graph: 10 nodes, 9 edges, 8 relations, 2 laws.
…
  costs                   1 edge   unique
…
  is-part-of              2 edges   transitive
exit: 0
```
In words: The program compiles the store's knowledge and prints its graph: ten nodes, nine edges, eight relations and two laws, with each relation, its edges and its law.
:::

The second line counts the graph of the store. A node is a name, such as "a refund". An edge is a fact, which joins two names. A relation is the middle part of a fact, such as `costs`. And a law is a rule on a relation, as chapter 6 showed. So the store has 10 names, 9 facts, 8 relations and 2 laws.

The lines that follow give each relation with its edges, and I kept two of them: each sign `…` stands for lines that I left out. The relation `costs` has the law `unique`: a thing has one price. The relation `is-part-of` has the law `transitive`: a part of a part is a part of the whole.

Everything that this agent can say about the store is in that count. No text is cut when a conversation becomes long, because no text is sent anywhere. A question finds its facts by their names, in a graph of ten names as in a graph of {{n:graph.large.facts}} facts.

## What an answer costs

In an agent built around a model, every question has a price in tokens: those that the model reads, and those that it writes. The whole context is paid again with each message. In Aicha, an answer that comes from the facts uses no token. Here is what it costs.

| What | Its cost |
|---|---|
| One answer, in a knowledge of {{n:graph.large.facts}} facts | {{n:graph.large.question.seconds}} seconds on a laptop |
| {{n:head.questions}} questions sent by the head among {{n:head.folders}} folders | {{n:head.milliseconds}} milliseconds |
| The runtime, which is the program that runs Aicha | One file of {{n:runtime.megabytes}} megabytes |
| One sentence read by a small model, when a folder admits one | {{n:court.seconds.a.line}} seconds of the organisation's own computer |

These measures were made on {{n:measures.day}}, on {{n:measures.machine}}. Chapter 33 gives each one with its limits.

## Three ways to work together

An agent built around a large model keeps all its uses. Aicha gives that agent an answer that was computed, with its fact and its line. The two kinds of agent work together in three ways.

| The way | What happens | Where this book showed it |
|---|---|---|
| Another agent asks Aicha | An agent built around any model asks one question, and it receives one line of data, as in the first run of this chapter. This line is built. Offering it in the common form of tools of the AI industry is designed, as chapter 26 said. A refusal comes back in the same form, with a word that says why. | Chapter 26 |
| Aicha as the judge of what a model writes | An agent that writes files can write a whole folder of knowledge. The commands `check`, `compile` and `goldens` check it, and the number after `exit:` says the result: 0 for accepted, 1 for a disagreement with a golden question, 2 for refused. | Chapter 25 |
| A small model inside Aicha, called last | People often ask in free words, which are sentences that they write as they wish. For such sentences, a folder can admit a small model on its own computer. The model says which known question a sentence means, and a test on the folder's own sentences decides whether the model stays. | Chapters 15 and 16 |

A fourth way is designed, which means that its plan is written and that it is not built: a large AI model on another computer, admitted to read free sentences for a folder, under the same test as a small one.

## What Aicha keeps from the AI industry

Four habits of the AI industry are in this agent, and each one has something added.

| A habit of the AI industry | What Aicha keeps | What Aicha adds |
|---|---|---|
| Tools with a declared form: a name, and the list of what the tool needs | The form | A declaration: what the act covers, and whether it can be undone |
| A person approves a step that carries a risk | The approval | The yes is the rule for every act, and an act can be taken back |
| The model cites the passage that it read | The citation | The answer is computed from the fact, and it prints the file and the line of that fact |
| Lists of questions that a system must answer correctly | The lists | They are asked at every compilation, and each answer is compared with the written one, letter by letter |

## What I chose not to do

**I refused the model at the centre.** A model at the centre reads everything and decides everything. Here the model comes last, it chooses among known meanings, and it stays only while its test admits it.

**I refused a context that is cut by its length.** What the agent can say is a folder, and the whole of it is there. A fact is found by its name.

**I refused a memory that the model writes for itself.** A memory is a fact in three parts, written after the yes of a person, with the name of that person and the hour.

**I refused a price by the token.** An answer from the facts is computed on the organisation's own computer, and it costs what that computer costs.

**I refused to oppose the two kinds of agent.** An organisation that needs both gives the free words to the model. It gives to Aicha what must be true, and what may be done.

## The tests behind this chapter

Each row of the table has its tests in the chapter that showed it, and Part IX presents them together. A guard is a small program that tests Aicha, and the two commands of this chapter have their guards.

The guards are tested too, with deliberate faults. Here are four of them, each in its own broken copy.

1. In the first copy, a fact such as "a refund needs a receipt" is not counted among the facts of the name "a refund".
2. In the second copy, the laws are lost when the graph is built a second time.
3. In the third copy, the command `data` prints the answer as a person reads it, and not as data.
4. In the fourth copy, a refusal that is given as data ends with the number 0.

A guard noticed each one.

The table of the thirteen parts describes, and it measures nothing. Its middle column says how AI agents are usually built, as the AI industry itself describes them. Its right column is what the program of this book does today. So the table puts a whole family of agents beside one agent, row by row. This book has one measure in which a large AI model does a task, and it is in chapter 25. There, a model wrote programs four times, each time with a different help: from what it remembers, with the text of the library, and twice with the door of the Softanza library, a small program that gives the names and the examples of that library.

## Where the usual way is better

The AI industry does three things better.

| | An agent built around a large model | Aicha |
|---|---|---|
| Words | The model writes, summarises, translates and converses on any subject. | Aicha answers about what one organisation wrote down. |
| A task whose steps are not known in advance | The loop plans over many steps and many tools. | Aicha answers one question at a time, and an act is a conversation that ends in one of three ways. |
| The first day | The model answers about a set of documents on the day when it receives them. | A folder is written, sentence by sentence. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| An answer that a person can be responsible for | It is computed, with its fact and its line, and it is the same at every run. |
| The cost | An answer from the facts uses no token. |
| What stays | The folder belongs to the organisation, whichever model works beside it. |

## What is built, what is designed

The program has an answer to each of the thirteen parts, and each answer was built in the chapter that needed it. Three ways to work with an agent built around a model are built: the line of data, the three commands that check a folder, and the small model under its test.

One thing is designed, which means that its plan is written and that it is not built: a large AI model on another computer, admitted as one more reader of free sentences, under the same test.

## Try it yourself

Take an AI agent that you know, or one that your organisation is building. Write its parts in a column on paper: its tools, its context, its memory, its documents, its prompts, its loop, its guardrails.

Beside each part, write the file of your organisation that would answer it. Who would write that file? And for which part is the knowledge of your organisation only in the heads of its people?

Then try the first way of working together. Imagine that you are an agent built around a large model. A customer asks you about the weather at the store, and you pass the question to the store's agent. This comes back.

::: plate For you: a refusal to act on
```aicha
> aicha data site/hero "What is the weather today?"
{"who":"Aicha","step":"outside","words":"That is outside the 'store' domain (I know 10 names and 8 relations).",…"why":[],…"notRead":[]}
exit: 1
```
In words: The store's agent is asked, as data, what the weather is today. Its line has the step "outside", says that the question is outside its domain, holds no reason, and the run ends with exit code 1.
:::

Before you read on, decide what you tell the customer, from the word after `step` and from the last line alone.

The word after `step` is `outside`: the store's agent knows nothing about the weather, and it says so in one word. The last line, `exit: 1`, says that no fact was given: for the command `data`, the number 1 has that meaning. So you do not invent an answer. You tell the customer that the store's agent does not know the weather, or you ask another agent. A model alone can write a likely answer, and that answer can be false.

The store's folder is not in the download of chapter 1. If you typed it in chapter 28, put the question to it: type `aicha data store "What is the weather today?"`. If not, put it to the market, whose folder is in the download: type `aicha data market "What is the weather today?"`. For the market, the line that comes back has the same step, `outside`, and it names the market's agent, Kadi, with the 16 names and the 8 relations that it knows.

Here is a last question, about the fourth way, which is designed. If a large AI model read free words for your folder, which sentences would you give to it? And which would you keep for the rules?

The next chapter gives these ideas their dates: the day when each one first existed as a program, beside the dates of the AI industry.
