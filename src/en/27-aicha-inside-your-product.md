---
id: aicha-inside-your-product
part: 7
number: 27
title: Aicha inside your product
subject: product
stage:
  built: "three ways to put the agent in a product: a command that answers one question as one line of data, a chat page on the computer's own address, and a service for a product that holds the organisation's key; each fact given with its place and its source; a refusal given as data, with its number; no act started at the request of a program"
  designed: "the agent's questions and its acts offered to other AI agents as tools, in the form that the AI industry uses for tools; an act asked by another agent that the folder names and allows"
  next: "a product written by another team, in another programming language, that asks the agent and acts on its data alone"
status: draft
research: research/ch27.md
---

A product is the application that an organisation offers to its users: a web site, an application on a phone, a program at a counter. The last chapter was about the day when a project is built. This chapter is about the day when it runs, and it puts Aicha, the AI agent of this book, inside your product. I show three ways to do it: a command, a page and a service. A service is a program that waits for the questions of other programs, and that answers them. I read what the agent gives to your program beside its sentence: the fact, its place and its source. I show what your program can ask, and the one thing that it can never start. And I answer the question that chapter 4 left open: where the data of your product is kept, and who may write in it.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry puts an AI agent in a product through a service. The product sends the words of its user over the network to a large AI model, with instructions and with a list of tools. A tool is a small program that the model may ask for, such as a search in the list of the orders. Then the product shows what comes back. This way made agents easy to add to a product, and that is a real gain.

Two things come with it. The words of the user leave the organisation. And what comes back is a text that a model wrote. When your program passes that text to a second program, the sentence arrives, and what it rested on does not.

## The principle of this chapter

**Inside a product, Aicha gives your program each fact with its place and its source, and it starts no act at a program's request.**

A fact is a sentence of three parts that the organisation wrote, as chapter 5 showed. An act is something that the agent does and that changes what it knows, such as noting a price. The sentence of an answer is for the person at the end. The facts under it are for every program that passes the answer on, so that the last one can still say where the answer is written.

## Three ways in

A product is written in the programming language that its team chose. Aicha asks nothing of that language. There are three ways to put the agent in a product, from the lightest to the most complete.

| The way in | What your team does | When to choose it |
|---|---|---|
| A command | Your program runs the command `aicha data` with a question, and it reads one line. | For a short program, for the internal programs of the organisation, or for a first trial. |
| A page | The command `serve` makes the agent give a chat page on the computer's own address, and your application opens that page in a web browser. | When you want a conversation, typed or spoken, and no screen to build. |
| A service | The same command, started with the key of the organisation: your product sends its questions, and it receives the same line as the first way. | When your product has its own screens, and the agent answers behind them. |

Three terms of this table need an explanation. A chat page is a page on which a person and the agent write to each other. The computer's own address is an address that only this computer can open, in its web browser. And a key is a long secret text that the organisation chooses and gives to its product: a later section of this chapter presents it.

In none of the three ways does your team write a line in the language of Aicha, or install the Softanza library. Chapter 25 showed the page. This chapter reads the line that the two other ways give.

## One line of data

I ask the bakery the price of millet cake once more, this time as a program asks.

::: plate A question answered as data
```aicha
> aicha data samples/amina "What does millet cake cost?"
{"who":"Aicha","step":"knowledge","words":"Millet cake costs 250 francs.",…"why":[{"fact":"millet cake | costs | 250 francs","where":"knowledge/bakery.zknw, line 18","source":"Amina's price board"}],…"notRead":[]}
exit: 0
```
In words: The bakery's agent is asked the price of millet cake, as data. It prints one line that holds its name, the step that answered, the sentence, and the fact the sentence rests on with its file, its line and the source its owner gave: Amina's price board.
:::

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `data`, the place of the bakery's folder, and the question. The second line is the answer, and it is one long line. The last line, `exit: 0`, is a number for programs, where 0 means that an answer was given.

The long line is written in a form named JSON. JSON is a common way to write data as text: each value has a name before it, between quotation marks, and every programming language reads it. Here are the names of this line.

| Name | What it holds |
|---|---|
| `who` | The name that the owner gave the agent. |
| `step` | How the answer was made. Here it is `knowledge`: the answer comes from a fact. |
| `words` | The sentence that a person would have read. |
| `why` | The facts that the answer rests on. |
| `notRead` | The words of the question that the agent did not read. |

The name `why` is the reason for this chapter. It holds a list, between the signs `[` and `]`, with one entry for each fact of the answer. Each entry gives three things. The first is the fact, in its three parts. The second is its place: the file and the line where it is written. The third is its source, which says where the organisation took the fact from: here, the board on which Amina writes her prices.

What can your program do with that? It shows the sentence to the customer, and it keeps the rest. It can pass the fact to another program, whole. And on the day when someone asks for a proof, it can open the file `bakery.zknw` at line 18.

The name `notRead` holds nothing here: the two signs `[]` are an empty list. When it holds a word, your program knows that only a part of its question was understood.

Each sign `…` in the line stands for names that I left out. They serve the chat page of chapter 25, chapter 24 read them one by one, and one of them, `written`, comes back below.

Nothing in this line was made for programs alone. The sentence, the facts and the step are the ones that a person reads in the command window. A program and a person receive the same answer.

## A refusal that your program can use

What happens when the agent has no answer? It says so, in a line of the same form.

::: plate A refusal, given as data
```aicha
> aicha data samples/market "What is the weather tomorrow?"
{"who":"Kadi","step":"outside","words":"That is outside the 'market' domain (I know 16 names and 8 relations).",…"why":[],…"notRead":[]}
exit: 1
```
In words: The market's agent is asked for tomorrow's weather, as data. It prints a line whose step is "outside", whose sentence says that the question is outside its domain, and whose list of reasons is empty. The run ends with exit code 1.
:::

The agent of the market is named Kadi. Its sentence says that the question is outside its domain, which is the subject that the agent knows. It adds what it knows: 16 names, and 8 relations. A name is a thing that the facts speak about, and a relation is the middle part of a fact, such as `costs`.

Your program does not need to read that sentence. Two signals are enough. The command ended with `exit: 1`, which means that no answer was given. And the step is `outside`: this agent is the wrong one to ask.

There is a second refusal, and it means something else.

::: plate What the owner excluded, as data
```aicha
> aicha data samples/softanza "Can you write a program for me?"
{"who":"Aicha","step":"not-mine","words":"That is something I do not do: writes no program for a person.",…"why":[],…"notRead":[]}
exit: 1
```
In words: The agent that knows Softanza is asked, as data, to write a program. Its line has the step "not-mine" and the sentence of its owner's list, and the run ends with exit code 1.
:::

This folder is the one of chapter 26, whose agent answers questions about a library. Its owner wrote a list of what the agent does not do, and one line of that list is "writes no program for a person". The agent answers with that line.

The two refusals end with the same number, and they have two different steps. The difference matters to a product.

| The step | What the agent says | What your program does |
|---|---|---|
| `outside` | I do not know this subject. | It sends the question to another agent, or to a person. |
| `not-mine` | My owner decided that I do not do this. | It respects the decision, and it tells the user. |

After `not-mine`, a program that asks the same thing again in other words tries to go around the decision of a person.

## No act at a program's request

Until here the agent answered. It can also do something, and this book calls that an act. The market's agent has one act, which is to note a price, and chapter 18 showed it. In a conversation, the agent asks three questions, says the whole act back, and writes after a person said yes.

Now I send the line that begins that act, as a program sends it.

::: plate A line that opens an act in a conversation, sent as data
```aicha
> aicha data samples/market "note a price"
{"who":"Kadi","step":"no-fact","words":"I have no fact that answers this.",…"written":[],…"why":[],…"notRead":["note"]}
exit: 1
```
In words: The market's agent is sent, as data, the line that opens the act of noting a price in a conversation. It reads it as a question, finds no fact that answers it, writes nothing, and the run ends with exit code 1.
:::

Nothing began. The agent took the line for a question, and it found no fact that answers it: the step is `no-fact`. Look at the name `written`. It lists the facts that the agent wrote during the exchange, and it is empty. The name `notRead` holds the word "note": the agent read the word "price" as the relation `costs`, and it did not read "note".

Why? The command `data` answers one question and ends, so it holds no conversation. Without a conversation, a person has no place to say yes. And in Aicha, an act without a yes does not exist.

## The service, and its key

The third way in follows the same rule. I show it with the market's folder.

The organisation chooses a key: a secret text of 24 characters at least. It stores the key in a setting of the computer, named `AICHA_SERVICE_KEY`. On Windows, such a setting is called an environment variable: a name and a value that the computer keeps for its programs. It is created in the settings of Windows, in the window named "Environment Variables". The key is never typed in a command, because the command window keeps a list of the commands that were typed, where another person could read the key.

When the command `serve` finds that setting, the agent gives no page. It becomes a service for one product, and it prints one line.

```
> aicha serve samples/market port 8394
Kadi is a service at http://127.0.0.1:8394/ask  -- for the product that holds the key of AICHA_SERVICE_KEY. Ctrl+C ends.
```

The line gives an address. Its beginning, `127.0.0.1`, is the computer's own address, and `8394` is a port, which I chose with the word `port`. A port is a number that tells apart the programs of one computer that wait for requests. The ending `/ask` is the place of the service where a question is sent. The line names the setting, and it does not print the key.

Now a program sends a question to that address. I use `curl`, a common program that sends a request to an address and prints what comes back.

```
> curl -s -X POST -H "X-Aicha-Key: %AICHA_SERVICE_KEY%" --data "Who runs the cloth stall?" http://127.0.0.1:8394/ask
{"who":"Kadi","step":"knowledge","words":"Idrissa runs the cloth stall.",…"why":[{"fact":"idrissa | runs | the cloth stall","where":"knowledge/market.zknw, line 16","source":""}],…"notRead":[]}
```

Read the command first. A request is what one program sends to another. The signs `-s` and `-X POST` are copied as they are: the first asks `curl` to print the answer and nothing else, and the second says that the request carries a text. After `-H` comes the key, under the name `X-Aicha-Key`. The signs `%` tell the command window to read the key in the setting, so the key itself is not on the line. After `--data` comes the question. The answer is the line of data that this chapter read, with the same names. The owner gave no source for this fact, so the value after `source` is empty.

I send the same question without the key.

```
> curl -s -X POST --data "Who runs the cloth stall?" http://127.0.0.1:8394/ask
{"error":"the service key is missing or wrong"}
```

The service refuses, in a line with one name, `error`. It refuses three things in all.

| What arrives | What the service does |
|---|---|
| A question with no key, or with a wrong key | It refuses the question. |
| A question that a page sends from a web browser, even with the key | It refuses the question. A key that is put in a page can be read by anyone who opens the page. |
| A line that begins an act | It answers the line as a question, and it writes nothing. |

So a product that holds the key gets answers, and it starts no act. A service gives no number at the end, as a command does. The product reads the name `step`, which tells an answer from a refusal.

Which part of your product asks? The address is the computer's own, so that part must run on the same computer as the agent. A web site, or an application on a phone, is made of two parts. One part is what the person sees, in a browser or on the phone. The other part is a program of the product that runs on a computer of the organisation, and the first part reaches it through the internet. The agent is on that same computer. So a question follows this path: the phone, then the program of the product, then the agent. The phone itself never reaches the agent.

## Where your data is kept

Chapter 4 drew a product as a building of five floors, and it left you with a question. The picture has no floor for the cash register of the bakery, where every sale is recorded. Where would you draw it? And should the agent be allowed to write in it?

Here is my answer. The cash register is on floor 5, in your product, and it stays there. The agent never opens it.

When your product needs the agent, it asks a question and it receives a line. When something must be written in the cash register, your product writes it, after its own checks, as it always did.

The agent writes in its own folder, and nowhere else. It writes two things there. In its memory, it writes one fact for each yes that a person gave, with the name of the person and the hour. And in its record, it writes each exchange: the question, the answer and the facts under the answer.

| | Your product | The agent |
|---|---|---|
| What it keeps | Your data: the sales, the customers, the stock | Its folder: the knowledge, the memory, the record |
| Who writes in it | Your product, after its own checks | The owner of the folder, and the agent after a yes |
| What passes between the two | A question, in one direction | A line of data, in the other |

So the separation is simple. Your data is yours, on your floor. The knowledge of the agent is its folder, on its floors. Only a question and a line of data cross.

## What I chose not to do

**I refused the sentence alone.** A program that receives only a sentence must trust it, or cut it into pieces to find what it says. The line gives the step, the facts and the number at the end, so the program does neither.

**I refused the act at a program's request.** The yes of a person makes an act happen. A line that a program sends is a question, at the command and at the service.

**I refused to answer programs differently.** One part of Aicha answers, for everybody. A product receives what a person receives in the command window, with the same facts under it.

**I refused to hide what was not read.** A program that sent six words, and was understood on four, is told which two were not read.

## The tests behind this chapter

A guard is a small program that tests Aicha. One guard tests the line of data, name by name. Another guard starts the agent as a service, with a key that the computer chooses at random for the test. It verifies the three refusals of the table above. It also verifies that a key shorter than 24 characters is refused, and that a question of the product is written in the record of the folder.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are four of them, each in its own broken copy.

1. In the first copy, the service answers a question that has no key.
2. In the second copy, the service answers a page in a web browser.
3. In the third copy, a line that a product sends begins an act.
4. In the fourth copy, a refusal that is given as data ends with the number 0.

A guard noticed each one.

## Where the usual way is better

The AI industry does two things better.

| | The AI industry | Aicha |
|---|---|---|
| A common form for tools | It has a common way to offer tools to AI agents. Many programs use it, and an agent that uses it reaches all of them. | Aicha is reached by a command, a page, or a service with a key. |
| Long tasks | Its agents choose among many tools, and they work for hours on a task of many steps. | The agent of this book answers one question at a time. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| What an answer carries | The fact, its place, its source, the step, and the words that were not read. |
| A refusal | A program can act on it: one word says "I do not know", and another says "I do not do this". |
| The words of the user | They stay on the computer of the organisation. |

## What is built, what is designed

The three ways in are built. A command gives an answer as one line of data. A page gives a conversation. A service gives the same line to a product that holds the key of the organisation. And a line that a program sends begins no act.

Two things are designed, which means that their plan is written and that they are not built. The first is to offer the questions of the agent to other AI agents as tools, in the common form of the AI industry. The second is an act that another agent asks for, when the folder names that agent and allows it.

## Try it yourself

You are a program that keeps the prices of a shop, and you want the market's agent to record a price. You send it a sentence, and this comes back.

::: plate For you: what a program learns from one line
```aicha
> aicha data samples/market "ginger is 900 francs"
{"who":"Kadi","step":"no-fact","words":"I know 'ginger', and I have no fact that answers this. Close to your words, I also know '4000 francs a length'.",…"written":[],…"why":[],…"notRead":["900","francs"]}
exit: 1
```
In words: The market's agent is sent, as data, the sentence "ginger is 900 francs". Its line has the step "no-fact", says that it knows ginger and has no fact that answers, lists "900" and "francs" as not read, and shows that nothing was written.
:::

What do you, the program, know now? Before you read on, write it from the names alone, without the sentence after `words`.

You know four things.

1. The command ended with 1, so you have no answer.
2. The step is `no-fact`. The agent has no fact that answers your sentence, and it was not the wrong agent to ask. Its sentence even offers a near name, the price of a cloth, because that name also contains the word "francs".
3. The name `notRead` holds "900" and "francs". The agent took your sentence for a question, and it did not read the price.
4. The name `written` is empty. No price was recorded, whatever you intended.

A program that reads these four names does not tell its user "price recorded". It tells the user that recording a price is an act, and that an act needs a conversation and a yes. Today, a person holds that conversation on the chat page of the agent, which chapter 25 showed, or in the command window. No act can be asked from the screens of your own product.

You can try this run on your own computer. The market's folder is in the download of chapter 1, where its place is `market`: type `aicha data market "ginger is 900 francs"`.

One thing is left for you to decide, and no chapter can decide it for you. In your shop, which person is asked to say that yes?

The next chapter goes from one agent in your product to several agents, and to what protects them.
