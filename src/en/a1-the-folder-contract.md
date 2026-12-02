---
id: the-folder-contract
appendix: A
number: 101
title: The folder contract
subject: folder contract
status: draft
---

The folder of an agent can contain twelve things, and this book calls each of them an entry. The folder contract is the list of the rules that a folder must respect. This appendix gives these rules entry by entry: what each entry is, the form of its files, and one real file of each sort, taken from the folders of this book. Two entries are required: the agent's file, and the knowledge. A file that is none of the twelve entries is refused by name.

| The entry | What it contains | Who writes it | The chapters that showed it |
|---|---|---|---|
| `aicha.zpia` | The agent's file: who the agent is, and what it does not do | The owner | 3 and 19 |
| `knowledge/` | The facts, the laws on their relations, and their sources | The owner | 5 and 6 |
| `texts/` | The documents of the organisation, as plain text | The owner | 10 |
| `lexicon/` | The words that people use, and the words of the folder's language | The owner | 9, 12, 13 and 25 |
| `persona/` | The name that people read, the greeting, and the sentences of the agent | The owner | 3 and 13 |
| `skills/` | One file for each act that the agent may do | The owner | 19 |
| `dialogues/` | One file for each act: its questions, and what it writes | The owner | 18 |
| `goldens/` | The golden questions, each with its answer | The owner | 7 and 16 |
| `models/` | The AI models that the folder admits, and the result of their test | The owner, and the test | 15, 16 and 25 |
| `charter.pset` | What the agent must never become, in the owner's words | The owner | 3 |
| `memory/` | What the agent was told: one fact for each yes | The agent | 18 |
| `transcripts/` | The record of every exchange, one file for each day | The agent | 21 and 28 |

The owner is the person of the organisation who writes the folder and who is responsible for the agent. A name that ends with the sign `/` is a folder inside the folder.

## The agent's file

The agent's file has the name `aicha.zpia`. Here is the file of the market.

```file samples/market/aicha.zpia 2-11
```

In most files of this appendix, line 1 is a comment, which is a text for a person, so the page prints the file from its line 2. Each line begins with one of seven words, followed by a colon.

| The word | What it says |
|---|---|
| `pia` | A number that says which form of this file is used. Today it is 3. |
| `name` | The name of the agent for files and programs: small letters, digits and hyphens, with no space. |
| `kind` | Which agent this is. `pi` stands for Programmatic Intelligence: an agent that answers from its knowledge. |
| `coverage` | One sentence on what the agent answers about. |
| `reversibility` | Whether what the agent does can be undone. |
| `speaks` | The language of the agent. Here `en` is English. |
| `refuses` | Each thing that the agent does not do, in the owner's own words, one line for each. Each of these lines begins with a hyphen. |

## A knowledge file

A knowledge file has a name that ends with `.zknw`. Here is the whole knowledge of the depot.

```file samples/depot/knowledge/depot.zknw
```

The first line gives the name of the domain, which is the subject that the agent knows. Three sections follow, and each one begins with its name alone on a line.

**The section `ontology` gives the laws.** A law is a rule on a relation. Its line has two parts, with the sign `|` between them: the relation, then the law. This sign is called a bar. There are three laws.

| The law | What it means | An example |
|---|---|---|
| `transitive` | A part of a part is a part of the whole. | The shelf is part of the depot, and the depot is part of the town: so the shelf is part of the town. |
| `symmetric` | What is true in one direction is true in the other. | The bakery is next to the well: so the well is next to the bakery. |
| `unique` | A thing has this relation one time only. | Cement has one price. A second price for cement is refused. |

**The section `facts` gives the facts.** A fact is a sentence of three parts, with a bar between them: a name, a relation, and a name or a value. In the file above, line 23 says that cement costs 5500 francs a bag.

**The section `provenance` gives the sources.** A source says where a fact comes from. Its line has six parts. The first three repeat the fact. Then come the word `source`, the word `text`, and the place where the fact comes from: here, the price board.

One detail remains. When a part of a fact must itself contain a bar, the bar is written `\p` inside that part.

## The texts

The entry `texts/` contains the documents of the organisation. A document is a file of plain text, whose name ends with `.txt` or `.md`. Here are the first lines of the rules of the market.

```file samples/market/texts/market-rules.txt 1-5
```

The first line of a document is its title. Each paragraph is separated from the next by an empty line. Inside a document, a line that begins with the sign `#` is the title of the paragraphs that follow it. When no fact answers a question, the agent quotes one paragraph whole, with the title of its document and its line.

## The lexicon

The entry `lexicon/` can contain three files.

**The file `says.txt` gives the words that people use.** On the left of the sign `=` come the words of the people, with a bar between two ways of saying. On the right comes one name or one relation of the knowledge.

```file samples/market/lexicon/says.txt 2-5
```

The first line says that the words "price" and "how much" both mean the relation `costs`.

**The file `words.txt` gives names to the ear.** The ear is the speech model that turns a recording into a sentence. This file lists the names of the organisation, one on each line, so that the ear hears them correctly.

```file samples/depot/lexicon/words.txt 2-5
```

**The file `reading.txt` gives the words of a language other than English.** Each line begins with a key, which is a word that the program knows, followed by a colon. After the key come the words of the language. Here is the file of the French market.

```file samples/marche/lexicon/reading.txt 2-15
```

| The key | What its words are |
|---|---|
| `small` | The small words that the program sets aside when it reads a question |
| `what-is` | The ways to ask what a thing is |
| `about` | The ways to ask for everything about a name |
| `articles` | The small words that can stand before a name, such as "the". An article that is joined to its noun, as in Arabic, is written with a hyphen after it. |
| `ask-first` | The words that begin a question that wants a yes or a no |
| `ask-open` | The words that ask who, what, where, when or how. This file does not give them. |
| `yes` and `no` | What counts as a yes, and as a no, when the agent asks a person to confirm |
| `cancel` | The words that stop an act |
| `change` | The word that changes one part of an act before the yes |
| `undo` | The words that take back what the last yes wrote |
| `bye` | The words that end a conversation |
| `is-a` and `is` | The forms of "is a" and of "is" in the language |
| `hello` | The greetings |

## The persona

The persona is what people meet of the agent: its name, its greeting and its sentences. The file `persona.txt` has four lines.

```file samples/market/persona/persona.txt 2-5
```

The program uses two of these lines. The line `called:` gives the name that people read, and the line `greeting:` is the sentence with which the agent begins a conversation. The lines `languages:` and `tone:` are notes for the people who read the file. The language of the agent is decided elsewhere: by the line `speaks:` of the agent's file.

For a language other than English, a second file, `sentences.txt`, gives each sentence that the agent says. Here is the file of the French market.

```file samples/marche/persona/sentences.txt 2-14
```

Each line begins with the name of one sentence of the program, and then gives that sentence in French. The signs `{1}`, `{2}` and `{3}` are the places where the program puts what it knows. Here are the thirteen names of these lines. The file has others, for the conversation.

| The name | When the agent says this sentence | What the places receive |
|---|---|---|
| `outside` | The question is outside the domain. | `{1}` the domain, `{2}` the count of names, `{3}` the count of relations |
| `no-fact` | No fact answers. | |
| `know-no-fact` | The agent knows a name of the question, and no fact answers. | `{1}` the name |
| `near` and `near-also` | The agent offers names that are close to the words of the person. | `{1}` the names |
| `no-link` | No fact joins two names by a relation. | `{1}` and `{2}` the two names, `{3}` the relation |
| `not-so` | A question wanted a yes, and no fact says so. The agent then gives what it knows. | |
| `yes` | A fact says yes. | |
| `and` | The word that joins the last two things of a list. | |
| `line` | The word for a line of a file, printed with each fact. | |
| `text` | The agent quotes a paragraph of a document. | `{1}` the title of the document |
| `cancelled` and `nothing` | An act was stopped, and nothing is written. | |

## An act, and its declaration

An act is something that the agent does and that changes what it knows. Each act has one file in the entry `dialogues/`. Here is the act of the market: noting a price.

```file samples/market/dialogues/note-a-price.txt 2-8
```

| The line | What it gives |
|---|---|
| `when:` | The words that begin the act, with a bar between two ways of saying |
| `ask` | One thing that the agent asks for. After `ask` comes the name of that thing, then the question, then a bar and the sort of answer that is accepted. |
| `say:` | The sentence that the agent says back before it writes. A name between the signs `{` and `}` is replaced by what the person answered. |
| `write:` | One fact that the agent writes after a yes |

After the bar of a line `ask`, six sorts of answer are possible.

| The sort | What the person must give |
|---|---|
| `text` | A sentence, as the person wishes |
| `amount` | A number with its unit, such as "350 francs a bag" |
| `number` | A number alone |
| `known` | A name of the knowledge |
| `known:` with a relation and a name | A name of the knowledge that has this fact. In the file above, `known: is-a product` accepts only a name that is a product. |
| `one of:` with a list | One of the choices of the list |

An act must also be declared. The entry `skills/` contains one file for each act, with the same name as the act. This file says what the act covers, and whether it can be undone.

```file samples/market/skills/note-a-price.zpia
```

## Golden questions

A golden question is a question that the owner writes in advance, with the exact answer that it must get. In a file of the entry `goldens/`, a line that begins with `Q:` is a question, and the line `A:` under it is its answer. The command `goldens` compares each answer of the agent with that line, letter by letter.

```file samples/depot/goldens/depot.txt
```

The same entry can contain a second file, `intents.txt`, for a folder that admits a small AI model. It gives the test sentences of that model: sentences in a person's own words, each with what it means. Here are two of them.

```file samples/depot/goldens/intents.txt 3-6
```

Under each sentence, the line `A:` gives its meaning: `ask keeps` says that the sentence is a question about the relation `keeps`.

## A model, an ear and an eye

The file `models/use.txt` names the AI models that the folder admits. Here are four lines of the depot's file.

```file samples/depot/models/use.txt 3-6
```

The line `file:` gives the name of the file of a small AI model, and the line `form:` tells the program how to write a question for that model. The line that begins with `#` is a comment: a text for a person, which the program does not read. The line `ear:` names the speech model that hears a recording.

A folder can also name an eye, which reads the text of a picture. Here is the file of the French market.

```file samples/marche/models/use.txt
```

Its two comments are in French. The line `eye: platform` says that the agent reads a picture with the reader of the computer itself.

A small AI model is asked only after a test. The command `court` makes that test, and it writes the result in the file `models/court.txt`.

```file samples/depot/models/court.txt 2-12
```

| The line | What it gives |
|---|---|
| `model:` | The file of the model that was tested |
| `intents:` | A mark of the file `intents.txt`, which contains the test sentences. When these sentences change, the mark changes, and the test must be made again. |
| `lines:` | The count of test sentences |
| `floor right:` | The sentences that the program read right with no model |
| `model right:` | The sentences that were read right with the model |
| `gained:` and `lost:` | The sentences that the model read right where the program alone did not, and the sentences that the model read wrong |
| `chance:` | The probability that such a result comes by luck |
| `milliseconds a line:` | The time that the model takes for one sentence |
| `date:` | The day of the test |
| `verdict:` | The result. The word `upheld` means that the model is admitted. |

## The charter

The file `charter.pset` says what the agent must never become, in the words of the owner.

```file samples/market/charter.pset
```

The charter is a text for the people of the organisation: it says in general words what they never want from their agent. The program reads this file, keeps it with the folder, and does nothing else with it. What the agent refuses in an answer comes from another place: the list under `refuses:` in the agent's file.

## What the agent writes

Two entries belong to the agent, and the owner does not write them.

The entry `memory/` contains one file, `told.zknw`. The agent writes one fact in it for each yes that a person gave, with the name of that person and the hour. Chapter 18 showed it.

The entry `transcripts/` contains one file for each day. The agent adds every exchange to it: the hour, the question, the answer, and the facts under the answer. Chapter 32 printed the lines of such a file.
