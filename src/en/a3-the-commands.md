---
id: the-commands
appendix: C
number: 103
title: The commands
subject: commands
status: draft
---

A command is a line that you type in the command window, and that makes the program do one thing. The command window is the window of Windows in which commands are typed, and chapter 1 says how to open it. This appendix lists the commands of Aicha, each with what it does and the chapter that showed it. Every command begins with the word `aicha`, and nearly every command names a folder.

In the table, a word between the signs `<` and `>` is replaced by yours: for `<folder>`, you type the place of your folder. A part between the signs `[` and `]` can be left out. You type none of these four signs. The quotation marks around a question are typed.

| The command | What it does | Chapter |
|---|---|---|
| `aicha check <folder>` | It examines every entry of the folder, and it accepts or refuses the folder. | 3 |
| `aicha compile <folder>` | It examines the folder, builds the graph of its knowledge, and asks its golden questions. | 7 |
| `aicha graph <folder>` | It prints the relations of the graph, each with the count of its facts and its law. | 6 |
| `aicha graph <folder> "<name>"` | It prints one name of the graph, with the facts that begin with it and the facts that end with it. | 8 |
| `aicha ask <folder> "<question>"` | It answers one question, with the facts under the answer and the step. | 1 |
| `aicha data <folder> "<question>"` | It answers one question as one line of data, for a program. | 31 |
| `aicha talk <folder> [as <name>]` | It opens a conversation, in which acts can be done. The words `as` and a name say who is speaking. | 18 |
| `aicha turns <folder> [as <name>]` | It opens the same conversation, and it prints each answer as the line of data that a page receives. | 24 |
| `aicha goldens <folder>` | It asks every golden question, and it compares each answer letter by letter. | 7 |
| `aicha reaches <folder> <changed copy>` | It compares a folder with a changed copy of it, and it shows every golden question and every known answer that the change affects, before the change is made. | 29 |
| `aicha serve-tools <folder>` | It offers the commands check, compile, goldens, ask and reaches to a coding model, as tools that the model calls. | 27 |
| `aicha court <folder>` | It tests the small AI model of the folder on the test sentences of the folder, and it writes the result. | 16 |
| `aicha among <folder of folders> "<question>"` | It sends one question to the folder that knows the most names and relations of it. | 17 |
| `aicha heads <folder of folders>` | It counts the golden questions that the head sends to the right folder. | 17 |
| `aicha hear <folder> <recording>` | It turns a recording into a sentence, shows the sentence, and answers it. | 25 |
| `aicha read <folder> <picture>` | It reads the text of a picture, shows the sentence, and answers it. | 25 |
| `aicha say <folder> "<question>" <sound file>` | It answers a question, and it says the answer into a sound file. | 25 |
| `aicha serve <folder> [port <number>] [as <name>]` | It gives the chat page of the folder. The command prints the address of the page, which begins with `http://127.0.0.1`, and you open that address in a web browser of the same computer. | 25 |

## Four settings of the computer

A command reads four settings of the computer, and nothing else. On Windows, such a setting is called an environment variable: a name and a value that the computer keeps for its programs. A person gives it its value in the settings of Windows, in the window named "Environment Variables", as chapter 31 said.

| The setting | What it gives |
|---|---|
| `STZ_MODELS_DIR` | The folders where the files of the AI models are kept |
| `STZ_ENGINE_DIR` | The folder of the engine of the Softanza library. The engine is the part through which the ear, the eye and the voice work. |
| `STZ_DOOR_DIR` | The folder of the door of the Softanza library, for an agent that answers questions about that library |
| `AICHA_SERVICE_KEY` | The secret key of a product. With it, the command `serve` gives a service, and no page. |

A folder that uses no AI model, no ear and no door needs none of the four. The folder of the download of chapter 1 is in that case.

## The smallest session

Here are two commands on the smallest folder of this book, the bakery. This folder is not in the download of chapter 1: the end of this page gives the same two commands for the folder of the download. The first command compiles the bakery's folder.

::: plate The smallest folder, compiled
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

The folder is accepted. Its graph has 19 nodes, which are names, and 17 edges, which are facts. The last sentence says that this folder has no golden question, so no answer is compared. The number `exit: 0` means that everything is in order.

The second command asks a question.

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

The answer is after `A:`. Under `why:` comes the fact that the answer rests on, with its file, its line and its source. The line `step: knowledge` says that the answer comes from a fact, and `exit: 0` says that an answer was given.

With the download of chapter 1, the same two commands work on the market's folder: type `aicha compile market`, then `aicha ask market "Who runs the spice stall?"`.
