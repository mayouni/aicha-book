---
id: sovereignty-in-six-megabytes
part: 5
number: 21
title: Sovereignty in six megabytes
subject: sovereignty
stage:
  built: "an agent made of three things that an organisation holds: a runtime of one file, a program of one file of text, and a folder of text; a chat page that the program gives on the computer's own address, to that page only; a program of the organisation admitted by a key that the organisation holds, to ask questions and never to act; an AI model that is a file on the organisation's disk, named in the folder and verified by its digest; an agent that answers when its model is absent"
  designed: "the runtime and the program delivered as one file that carries the organisation's name; a folder marked by its owner, so that any later change is seen; the key of a program that uses the agent, declared in the folder with what that program may ask"
  next: "an organisation that has run its agent for a year and changed nothing but its own files"
status: draft
research: research/ch21.md
---

Sovereignty, for an organisation, means that it decides alone about its agent. I give the word a simple test: every piece of the agent is a file that the organisation holds, can read and can move, and nobody else can stop a piece from working. In this chapter I apply that test to Aicha, the AI agent of this book, piece by piece. I show what the agent does when an AI model that its folder names is absent from the computer. I count the files and their sizes. I show who can speak to the agent, and who cannot. I end with a list for you to write.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry sells intelligence as a service. An organisation sends its question to the computers of another company, and it pays for each answer according to its length.

Three things follow. The model behind the service changes when its owner decides. An older model is withdrawn on a date that the organisation did not choose. And the question, with the documents that go with it, leaves the organisation, and often its country.

The industry has an answer to this worry, which it calls sovereign AI: large models, and the computers that run them, placed inside one country or one company. This answer requires hundreds of processors made for AI models, the people who operate them, and the electricity that they use.

## The principle of this chapter

**An organisation is sovereign over its agent when every piece is a file that it holds, can read and can move, and nobody else can stop a piece from working; the runtime, the one file that runs everything, weighs six megabytes.**

Three words need a line each. Haro is the programming language in which Aicha is written. The runtime is the file that the computer starts: it reads the text of the program and carries it out. And a megabyte is a unit for the size of a file: about one million bytes, where a byte is the smallest piece of a file. One photograph taken with a telephone is often two or three megabytes.

## An agent with a piece missing

I begin with the hardest case for the test: a piece that comes from outside the organisation, and that is missing.

The folder of the depot, the shop of building materials of Part IV, names two AI models. The first is the small language model of chapter 15, which reads sentences in free words. The second is a model for speech, with which the agent hears a voice. Take a computer that has neither of them. The command `check` examines a folder, and here is what it says.

::: plate A folder that names two models, on a machine that has neither
```aicha
> aicha check samples/depot
Aicha folder: samples/depot
…
  models/        accepted  model files: 0; the model granite-4.0-1b-Q8_0.gguf is not on this machine: the agent answers without it; the speech model ggml-small.bin is not on this machine: the agent hears nothing
…
Notices: 2
  [ear-absent @ models/use.txt] the speech model ggml-small.bin is not on this machine: the agent hears nothing.
  [model-absent @ models/use.txt] the model granite-4.0-1b-Q8_0.gguf is not on this machine: the agent answers without it.
The folder is accepted.
exit: 0
```
In words: The program checks the depot's folder on a machine that holds neither of the two models it names. It accepts the folder, and gives two notices: the agent answers without the language model, and hears nothing without the speech model.
:::

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `check`, and the place of the depot's folder. The second line names the folder that is examined, and each line `…` stands for lines that I left out.

The line that begins with `models/` concerns the part of the folder that names the models. The word `accepted` says that this part is correct. Then the program says what it found on this computer: no model file. The first model is absent, and the agent answers without it. The speech model is absent, and the agent hears nothing. The two long names, `granite-4.0-1b-Q8_0.gguf` and `ggml-small.bin`, are the names of the files of these models.

The program repeats these two things as notices, after the line `Notices: 2`. A notice is a remark that does not stop the agent. Each one begins, between square brackets, with its name and the file that it concerns. The line before the last says that the folder is accepted, and `exit: 0` is a number for a program that uses Aicha: 0 means that all went well.

Look at what the program did not do. It did not fetch a model from another computer. It has no step that reaches another computer for anything. A model is a file: the folder names it, and the organisation puts it on the disk. The folder can also record the digest of the file. A digest is a number computed from every byte of a file. A different file gives a different digest, so the program refuses another file that has the same name.

And the agent answers. I ask it a question with the command `ask`.

::: plate The same folder, asked a question with no model present
```aicha
> aicha ask samples/depot "What does cement cost?"
Awa · depot
Q: What does cement cost?
A: Cement costs 5500 francs a bag.
why:
  - cement | costs | 5500 francs a bag   (knowledge/depot.zknw, line 23; source: the price board)
step: knowledge
exit: 0
```
In words: The depot's agent is asked the price of cement with no model on the machine. It answers from its knowledge, with the fact, its line and its source.
:::

The agent, named Awa, gives the price. Under `why:` it gives the fact, with its file, its line and its source: the owner wrote that this price comes from the price board. The word `knowledge` after `step:` means that the answer was found in the facts.

So an organisation whose model is withdrawn, damaged or forbidden keeps its agent. It loses the reading of sentences in free words, which chapter 15 showed. Without its speech model, the agent also stops hearing a voice. And it keeps every answer that comes from a fact.

## Three things to hold

What does an organisation hold, when it has Aicha? Three things, and a fourth when its folder names a model: the file of that model. The folder of the market names none.

| The piece | What it is | Its size |
|---|---|---|
| The runtime | One file, which runs any program written in the language Haro. It is the Haro runtime, in its version {{n:runtime.version}}. | {{n:runtime.bytes}} bytes, which is {{n:runtime.megabytes}} megabytes: a little more than six |
| The program | One file of text, of {{n:program.lines}} lines. It is the whole of Aicha. | {{n:program.bytes}} bytes |
| The folder | The text files of the organisation. The folder of the market has eleven of them. | A few thousand bytes |

To move an agent to another computer, the organisation copies these three things. Nothing is installed, nothing is registered with another company, and no secret word from another company is needed to start. The copy answers the same questions with the same sentences, when the files of the models are copied too.

Does every piece pass my test? The program and the folder pass all of it: the organisation holds them, reads them and moves them. The runtime passes two parts of it: the organisation holds it, and moves it. It cannot read it as a text, and the exercise at the end of this chapter says why.

## Who can speak to the agent

The agent can be reached in three ways, and each one is closed unless the organisation opens it. Three words first. An address is a number by which programs find a computer, and one address is reserved: only the programs of the same computer can use it. A request is a message that asks a program for something. And a key is a long secret word, which a program shows to be accepted.

| The way | Who can use it | What protects it |
|---|---|---|
| The command window, in which commands are typed | The person who sits at the computer. Every run of this book is made in this way. | The computer itself |
| The chat page | A person, in a web browser on the same computer. The program gives this page itself, when it is started with the command `serve`. | The program waits for requests only on the computer's own address. The page receives a secret word when it opens, and a request without this word is refused. A page of another website, open in the same browser, could send questions to the agent without the person knowing: such a request is refused too. |
| A program of the organisation | Another program, such as the website of the organisation, which holds a key | The organisation puts the key in a value that the computer keeps for its programs, and never in a file, because a file would be copied with the folder. A key of less than twenty-four characters is refused. |

A program that presents the key can do two things: ask who the agent is, and ask a question. It begins no act, so nothing is written at the request of a program. Chapter 18 gave that rule.

One more piece belongs to the organisation: the record of the exchanges. The agent adds every question and every answer to a text file of the folder, with the hour and the word after `step:`. Nobody else has a copy, because no copy is sent.

## What changes the agent

An agent that is bought as a service changes when the company that sells it changes the model. The organisation learns it when the answers are different.

Aicha changes when a file changes, and only then.

| What changes | What follows |
|---|---|
| A fact is added to the knowledge | The answers that use this fact change. The command `compile` of chapter 7 says whether the golden questions still receive their written answers. |
| A new version of the program arrives | It is a new file. The organisation copies it in the place of the old one on the day that it chooses, after it has asked the same prepared questions. |
| No file changes | The agent gives the same answers every morning. |

That last row is the simplest form of sovereignty, and people speak about it the least. An organisation that cannot say what its agent will answer tomorrow does not own that agent, wherever the computer stands.

## What I chose not to do

**I refused the activation.** Activation is the moment when a program asks the computer of its seller for permission to start. Aicha asks nobody for permission, and no account exists.

**I refused a model that is fetched while the program runs.** A program that downloads its model has a supplier, who can change the model or keep it back. Here the model is a file that the organisation placed, with a digest that the organisation recorded.

**I refused the report to the author.** The program sends nothing: no count of questions, no error, no version. What an organisation wants to know about its agent is in the record of the exchanges, on its own disk.

**I refused a way in that is open to any program.** A program needs the key of the organisation. It receives answers, and it begins no act. And a request that comes from a page of a browser is refused, because a page is not a program of the organisation.

## The tests behind this chapter

A guard is a small program that tests Aicha. Two guards start the agent as a server, which is a program that waits for requests, on the computer's own address. They try each wrong request: a request without the word of the page, a request for another address, a request from another page, a key that is missing, wrong or too short, and an act that a program asks for. Another guard tests the absent model: a folder that names a model which the computer does not have is accepted, says so, and answers.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are four of them, each in its own broken copy.

1. In the first copy, the page is given at every address of the computer.
2. In the second copy, a request from another page is answered.
3. In the third copy, a sentence sent by a program can begin an act.
4. In the fourth copy, the key is printed on the screen when the agent starts for a program.

A guard noticed each one.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha |
|---|---|---|
| What the agent can do | The largest models write, summarise and reason about any subject. | The agent answers about one organisation, from what the organisation wrote. |
| The daily work | The company that sells the service repairs it, enlarges it and watches it. | The organisation copies a file when it wants a new version. |
| Access from anywhere | A service answers on any device, in any place. | The agent answers at its computer. Access from other computers is designed and not built: chapter 20 presents it. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The cost | A question costs what the computer costs while it is switched on. |
| The border | Nothing leaves the computer. |
| Tomorrow | The same files give the same answers. |
| Leaving | An organisation that stops using the program keeps its knowledge, as text that needs no program to be read. |

## What is built, what is designed

The agent is a runtime, a program and a folder. It is reached in three ways, each one closed unless the organisation opens it, and it answers with or without an AI model.

Three things are designed, which means that their plan is written and that they are not built. The first is the runtime and the program delivered as one file, which carries the name of the organisation. The second is a folder marked by its owner, so that any later change is seen. The third is the key of a program that uses the agent, declared in the folder with what that program may ask.

## Try it yourself

Write the list of everything that makes the agent of the market, as an organisation would hold it. Put each file in one of three groups: what the organisation wrote, what the agent wrote, and what came from outside the organisation. Write your three groups before you read mine.

| The group | What it contains |
|---|---|
| What the organisation wrote | The files of the folder that the owner writes: the knowledge, the documents, the words that people use, the file of the agent, its acts, its prepared questions |
| What the agent wrote | The memory, which keeps what people told it, and the record of the exchanges |
| What came from outside | Two files: the runtime and the program. A folder that names a model has a third: the file of that model. |

Now take the third group. Beside each of its two files, write who could change it without the organisation knowing. If your answer is "nobody", say why. Here is mine: nobody outside the organisation. The program reaches no other computer, so a file changes only when a person of the organisation copies a new file in its place.

One thing must be said: the organisation cannot read the runtime as it reads the program. The two files of the third group come from outside the organisation: from the authors of Haro and of Aicha. The program is a text, and the organisation can read it from its first line to its last. The runtime is not a text that a person can read: its authors made it from their own texts, with a tool. The organisation holds it as a file that it can keep and copy. To make the runtime again from those texts is the work of the people who make Haro.

The next part goes from what the agent is to how it is made: the practice that I call Wise Coding, and one day spent building an agent. Its last chapter gives the agent an ear, an eye, a voice and a page.
