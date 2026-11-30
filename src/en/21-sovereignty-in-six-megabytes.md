---
id: sovereignty-in-six-megabytes
part: 5
number: 21
title: Sovereignty in six megabytes
subject: sovereignty
stage:
  built: "an agent that is three things an organisation holds: a runtime of one file, a program of one file of text, a folder of text; a chat page served on the machine's own address and to that page only; a product admitted by a key the organisation holds, to ask and never to act; a model that is a file on the organisation's disk, named in the folder and pinned by its digest; an agent that answers without a model that is absent"
  designed: "the runtime and the program delivered as one file that bears the organisation's name; a folder signed by its owner; the key of a product declared in the folder with what that product may ask"
  next: "an organisation that has run its agent for a year and changed nothing but its own files"
status: draft
research: research/ch21.md
---

Sovereignty, for an organisation and its agent, is a plain test: every piece is a file the organisation holds, can read and can move, and nobody else can switch a piece off. In this chapter I apply the test to Aicha, piece by piece. I count the files and their bytes. I show what the agent does when a model it names is absent from the machine. I show who can speak to it and who cannot. I end on an inventory for you to write.

## What is usually done

The AI industry delivers intelligence as a service. An organisation sends its question to another company's machines and pays for each answer by its length. The model behind the address changes when its owner decides, and an old one is withdrawn on a date the organisation did not choose. The question, and the documents pasted beside it, cross a border.

The AI industry's answer to the worry is called sovereign AI: large models and the machines to run them, placed inside a country or a company. It asks for graphics cards by the hundred, the people to run them, and the power to feed them.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**An organisation is sovereign over its agent when every piece is a file it holds, can read and can move, and no one else can switch a piece off; the program that runs them all is one file of six megabytes.**

The Softanza site says it of the whole platform in four words: "nothing anyone else can withdraw." And it says what the phrase about data really requires: "'The data stays here' is not a sentence in a contract; it is a property of a system whose every piece you can read, build and move."

## Three things to hold

On 29 November 2026 I described the agent by its weight, as typed: "made simply of a few MB executable running on a text folder containing all the necessary knowledge".

The runtime is one file of {{n:runtime.bytes}} bytes: {{n:runtime.megabytes}} megabytes. It is the Haro runtime at version {{n:runtime.version}}, and it runs any Haro program.

The program is one file of text: {{n:program.bytes}} bytes, {{n:program.lines}} lines. It is the whole of Aicha.

The folder is the organisation's: the market's is eleven small text files.

To move an agent to another machine is to copy those three. Nothing is installed, registered or activated. The copy answers the same questions with the same sentences, because nothing in an answer depends on the machine.

## A model that is absent

The depot's folder names two models: a small language model for free words, and a speech model for hearing. Neither is on the machine where this book is built, which is run without them on purpose. Here is the check.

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

Accepted. The folder is sound, and two notices say what this machine lacks. The program did not fetch a model. It has no step that reaches another machine for anything. A model is a file: the folder names it, the organisation puts it on the disk, and the folder may pin it by its digest, a number computed from the file's every byte, so that a different file under the same name is refused.

And the agent answers.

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

The library's second law, from the first chapter, is this plate: every capability has a floor that needs nothing, and a model sharpens it when one is present. An organisation whose model is withdrawn, corrupted or forbidden keeps its agent. It loses the reading of free words, which Part IV measures, and nothing else.

## Who can speak to it

The agent can be reached in three ways, and each is closed by default.

At the command line, by whoever sits at the machine. That is every plate of this book.

Through a chat page, which the program serves itself when asked. It listens on the machine's own address, the one no other machine can reach, and for one conversation at a time. The page is given a word when it opens, and a request without that word is refused. So is a request for another address, and a request from another page: a second page open in the same browser cannot make the agent write.

By a product, another program of the organisation. The organisation sets a key, in a variable of the machine and never in a file, and a key under twenty-four characters is refused. A product that presents the key may ask who the agent is and ask a question. It starts no act. A request that comes from a page in a browser is refused there too, because a page is not a product.

The transcripts are the last piece. Every exchange is appended to a text file of the folder, with its hour and its step. No one else holds a copy, because no copy is sent.

## What changes the agent

An agent of the AI industry changes when its provider updates the model. An organisation learns of it when the answers shift.

This agent changes when a file changes, and only then. A fact is added: the answers that rest on it change, and the compilation of chapter 7 says whether the golden questions still hold. A new version of the program is a new file, which the organisation installs on the day it chooses, after running the same golden questions on it. Between two changes of a file, the agent is the same on every morning.

That sameness is the plainest form of sovereignty, and the least discussed. An organisation that cannot say what its agent will answer tomorrow does not own it, wherever the machine stands.

## What I refused

**I refused the activation.** The program asks no one's permission to start. No licence is checked against another machine, and no account exists.

**I refused the model fetched at run time.** A program that downloads its model has a supplier who can change it or withhold it. The model is a file the organisation placed, under a digest the organisation recorded.

**I refused the report home.** The program sends nothing: no count of questions, no error, no version. What an organisation wants to know of its agent is in the transcripts, on its disk.

**I refused the open door for products.** A product needs the organisation's key, gets answers and no acts, and is refused when it comes from a browser. Each of the three was a line to write, and a fault to plant in chapter 31.

## How this chapter is checked

The page and the service are held by the two guards that start the agent as a server on the machine's own address: a request without the page's word, a request for another address, a request from another page, a key that is missing, wrong or too short, an act asked by a product. The model's absence is held by the guard of the model: a folder that names a model the machine lacks is accepted, says so, and answers.

The deliberate faults open each door: the page is given at every address, a request from another page is answered, a product's line may start an act, the product's key is printed when the service starts. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}, on a machine with no model.

## Where the usual way is better

The AI industry is ahead in capability. Its largest models write, summarise and reason across any subject. The agent of this chapter answers on one organisation, from what the organisation wrote.

The AI industry is ahead in operations. A service is patched, scaled and watched by its provider. Here the organisation copies a file when it wants a new version.

The AI industry is ahead in reach. A service answers from any device, anywhere. This agent answers at its machine, and reaching it from elsewhere is a declaration the last chapter left to be written.

Aicha is ahead in the bill: a question costs what the machine costs to stay on. It is ahead in the border, which nothing crosses. It is ahead in tomorrow: the same files give the same answers. And it is ahead in the exit, since an organisation that stops using the program still holds its knowledge, in text that needs no program to be read.

## What is built, what is designed

The agent is a runtime, a program and a folder, reached by three doors that are each closed by default, and it answers with or without a model. Delivering the runtime and the program as one file under the organisation's own name is designed. So are a folder signed by its owner and a product's key declared with what that product may ask.

## Try it yourself

Write the inventory of the market's agent as an organisation would hold it: every file, in three groups. What the organisation wrote. What the agent wrote. What came from outside the organisation.

The first group is the ten entries of chapter 3's table that belong to the owner. The second is the memory and the transcripts. The third has two lines: the runtime and the program. Now mark, beside each line of the third group, who could change it without the organisation knowing. If your answer is "nobody", say what makes it so: a file changes only when someone copies a new one over it.

Then the unfinished part, and it is the honest end of this chapter. Two lines in your third group came from me. An organisation that takes this agent trusts those two files as it trusts any program it runs, and it can read one of them, the program, from its first line to its last. The runtime it holds as a file it can keep and copy. Rebuilding that one from its sources is the work of Haro's own project, and it is what the Softanza site means by "read, build and move". Of the pieces of this agent, the runtime is the one an organisation takes as built, and I would rather say so than leave it uncounted.

The next part turns from what the agent is to how it is made: the practice I call Wise Coding, and a day spent building an agent.
