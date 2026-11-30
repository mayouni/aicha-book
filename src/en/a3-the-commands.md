---
id: the-commands
appendix: C
number: 103
title: The commands
subject: commands
status: draft
---

This appendix lists the commands of the program, each with what it does and the chapter that shows it. The program is one file, run by one runtime, and every command takes a folder. In the plates of this book the two are written as one word, `aicha`.

| Command | What it does | Chapter |
|---|---|---|
| `aicha check <folder>` | judges every entry of the folder, and accepts or refuses it | 3 |
| `aicha compile <folder>` | judges the folder, builds the graph, and asks the golden questions | 7 |
| `aicha graph <folder>` | prints the relations of the graph, each with its edges and its law | 6 |
| `aicha graph <folder> "<name>"` | prints one node, with the edges that leave it and those that reach it | 8 |
| `aicha ask <folder> "<question>"` | answers one question, with its reason and its step | 1 |
| `aicha data <folder> "<question>"` | answers one question as one line of data, with each fact, its place and its source | 26 |
| `aicha talk <folder> [as <name>]` | holds a conversation at the keyboard, in which acts may be done | 18 |
| `aicha goldens <folder>` | asks every golden question and compares each answer letter by letter | 7 |
| `aicha court <folder>` | hears the folder's model on the folder's lines, and writes the verdict | 16 |
| `aicha among <folder of folders> "<question>"` | sends one line to the folder that reads the most of it | 17 |
| `aicha heads <folder of folders>` | measures the head on every golden question of the folders | 17 |
| `aicha hear <folder> <recording>` | turns a recording into a line, shows it, and answers it | 24 |
| `aicha read <folder> <picture>` | reads the text of a picture into a line, shows it, and answers it | 24 |
| `aicha say <folder> "<question>" <sound file>` | answers a question and says the answer into a sound file | 24 |
| `aicha serve <folder> [port <number>] [as <name>]` | serves the chat page on the machine's own address | 21, 24 |

## What a command reads from the machine

Four variables, and nothing else. One names the folders where models are kept. One names the folder of the library's engine, through which the ear, the eye and the voice are called. One names the folder of the Softanza library's door, for an agent that answers on the library. One holds the key of a product, and makes `serve` a service for that product. A folder that needs none of the four is run with none set, and every plate of this book that is not marked otherwise was run so.

## The smallest session

A folder is checked, compiled, and asked.

::: plate Three commands on the smallest folder
```aicha
> aicha compile samples/amina
Aicha folder: samples/amina
…
The folder is accepted.
The knowledge compiles into a graph: 19 nodes, 17 edges, 10 relations, 3 laws.
The folder compiles. It holds no golden question to hold its answers to.
exit: 0
```
In words: The program compiles the smallest folder: two entries accepted, a graph of nineteen nodes, and a folder that compiles.
:::

::: plate A question, answered with its source
```aicha
> aicha ask samples/amina "What does millet cake cost?"
Aicha · bakery
Q: What does millet cake cost?
A: Millet cake costs 250 francs.
why:
  - millet cake | costs | 250 francs   (knowledge/bakery.zknw, line 18; source: Amina's price board)
step: knowledge
exit: 0
```
In words: The smallest agent is asked the price of millet cake. It answers with the fact, its line, and the source its owner gave.
:::
