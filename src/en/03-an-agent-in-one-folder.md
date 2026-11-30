---
id: an-agent-in-one-folder
part: 1
number: 3
title: An agent in one folder
subject: agent in one folder
stage:
  built: "the folder of twelve entries, two of them required; the check that accepts or refuses a folder before any question, each refusal with its code, its place and its repair; the persona that renames the agent; one program run by one runtime file"
  designed: "the program and its runtime delivered as one file that bears the organisation's name for its agent; a folder signed by its owner"
  next: "an organisation that writes its first folder with no help from this desk"
status: draft
research: research/ch03.md
---

An agent in one folder is the whole of Aicha's design: one program, one folder of text, and nothing else on the machine. In this chapter I open that folder. I show the smallest agent that the program accepts, then a full one with its twelve entries. I show how an organisation gives the agent its own name. And I show the check that judges a folder before the first question is asked.

## What is usually done

The AI industry assembles an agent from services. A model is called over a network, or served on the organisation's machine by a server with a graphics card. A framework chains the calls. A vector database stores the pieces of documents, and a second model turns text into the vectors it holds. The prompts live in code. Connectors reach mail, files and databases. A harness evaluates, and a service records what happened. Each part has its version, its account and its configuration, and a team keeps them working together.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**Everything an agent is stands in one folder of text that a person can read: what the organisation knows, the words its people use and what the agent may do; one program runs any such folder.**

On 29 November 2026 I wrote what this gives an organisation, as typed: "start use it without any dependency, icluding Softanza itself!"

## The smallest agent

Here is the smallest folder the program accepts. It holds two things: a file that says who the agent is, and a folder of knowledge. The file first.

```file samples/amina/aicha.zpia 2-10
```

Nine lines. `pia` is the version of the format. `name` names the agent in files, in small letters. `kind` says which agent this is: `pi`, for Programmatic Intelligence, an agent that answers from its knowledge. `coverage` is one sentence on what it answers. `reversibility` says whether what it does can be undone. `speaks` names its language. And under `refuses` stands each thing it does not do, in the owner's words. Chapter 19 reads this file as a contract. Now the check.

::: plate The smallest folder, checked
```aicha
> aicha check samples/amina
Aicha folder: samples/amina
  aicha.zpia     accepted  aicha, kind pi, refuses 2 things
  knowledge/     accepted  files: 1, facts: 17, laws: 3, sources: 3
  memory/        absent
  persona/       absent
  lexicon/       absent
  texts/         absent
  skills/        absent
  charter.pset   absent
  goldens/       absent
  models/        absent
  dialogues/     absent
  transcripts/   absent
Refusals: 0
Notices: 0
The folder is accepted.
exit: 0
```
In words: The program checks the smallest folder. It accepts the agent's file and the knowledge, lists ten entries as absent, and accepts the folder.
:::

Accepted. Two entries are there and ten are absent, and absent is a lawful state. An agent with a file and seventeen facts answers questions. Everything else is added when the organisation needs it.

Take either of the two away and the folder is refused. With no `aicha.zpia`, the check says: "an agent must say who it is". With no `knowledge/`, it says: "the agent has nothing to answer from".

## Twelve entries

The market's folder uses ten of the twelve.

::: plate A full folder, checked
```aicha
> aicha check samples/market
Aicha folder: samples/market
  aicha.zpia     accepted  market-guide, kind pi, refuses 3 things
  knowledge/     accepted  files: 1, facts: 18, laws: 4, sources: 1
  memory/        absent
  persona/       accepted  called Kadi
  lexicon/       accepted  files: 2, words for the ear: 5, words read as others: 9
  texts/         accepted  files: 2, passages: 6
  skills/        accepted  files: 1, acts declared: 1
  charter.pset   kept      read and kept with the folder
  goldens/       accepted  files: 1, questions: 9
  models/        absent
  dialogues/     accepted  acts: 1
  transcripts/   absent
Refusals: 0
Notices: 1
  [charter-kept @ charter.pset] the charter is read and kept with the folder. What binds the agent is the list under 'refuses:' in aicha.zpia.
The folder is accepted.
exit: 0
```
In words: The program checks the market's folder. It accepts nine entries, keeps the charter, finds two absent, gives one notice about the charter, and accepts the folder.
:::

Each line is one entry, its state, and what the program counted in it. The table says what each entry holds and who writes it.

| Entry | What it holds | Who writes it |
|---|---|---|
| `aicha.zpia` | who the agent is, what it covers, what it does not do | the owner |
| `knowledge/` | the facts, the laws on relations, the sources | the owner |
| `texts/` | the organisation's documents, quoted whole when a passage answers | the owner |
| `lexicon/` | the words people use for what the knowledge holds | the owner |
| `persona/` | the name people read, the greeting, the agent's sentences | the owner |
| `skills/` | one file for each thing the agent may do | the owner |
| `dialogues/` | what the agent asks before an act, and what the act writes | the owner |
| `goldens/` | the questions the agent must answer, with their answers | the owner |
| `models/` | the small model the agent may ask, and the court's verdict on it | the owner and the court |
| `charter.pset` | what the agent must never become | the owner |
| `memory/` | what the agent was told, one fact for each yes | the agent |
| `transcripts/` | every exchange, as it happened | the agent |

Ten entries are the owner's. While it answers, the program reads them and never writes them; the court's verdict is written by a command that the owner runs. Two entries are the agent's: its memory and its transcripts. That division is the first rule of governance in this book. What the organisation decided and what the agent recorded never share a file.

The check gave one notice. A notice refuses nothing: it tells the owner something true that could be misread. Here it says that the charter is kept with the folder, and that the lines which bind the agent are those under `refuses` in its file. The check says where the rule is.

## A name of its own

The market's owner did not call the agent Aicha. The folder holds a persona.

```file samples/market/persona/persona.txt 2-5
```

Four lines: the name people read, the language, a tone, a greeting. I greet the agent.

::: plate The agent answers under its owner's name
```aicha
> aicha ask samples/market "Hello"
Kadi · market
Q: Hello
A: Good morning. Ask me about the market.
step: hello
exit: 0
```
In words: The agent is greeted. It answers with the greeting its owner wrote, under the name its owner gave it.
:::

Kadi. The name on the first line and the greeting are the owner's. In a folder that speaks French, Spanish or Arabic, every sentence the agent says is the owner's too, in a file of the persona, and chapter 13 shows it. On 29 November 2026 I wrote what an organisation can do with this, as typed: "rename it and convey it a genuine persona and style". The depot of chapter 2 named its agent Awa. Nothing in the program knows either name.

The file's name and the persona's name are two things on purpose. `market-guide` names the agent where files and programs need a name that never changes. Kadi is what a person reads, and the owner may change it on any morning.

## One program, one runtime

The program is one file of text: {{n:program.lines}} lines, {{n:program.bytes}} bytes. It is written in Haro, the declared language of the Softanza platform, and run by Haro's runtime: one file of {{n:runtime.megabytes}} megabytes, version {{n:runtime.version}}. To install an agent is to copy three things: the runtime, the program, the folder.

No database is started. No service listens unless the owner asks for the chat page, and then on the machine's own address only. No account is opened anywhere. A folder that names no model loads none, and the agent of this chapter answered every plate that way.

## What I refused

**I refused a database for the knowledge.** A fact in a text file can be read by its owner, compared between two days by any tool that compares text, and carried on a key. Chapter 8 shows that this costs nothing in speed: the program compiles the files into a graph when it starts.

**I refused a file the program does not know.** A note left in the folder is refused by name, with the sentence "Move it out." Everything in the folder is something the agent is. A folder where files lie around is a folder nobody can audit.

**I refused the half-loaded agent.** One malformed entry refuses the whole folder, and a refused folder answers no question. An agent that started without its lexicon, or with half its facts, would answer wrongly in a confident voice.

**I refused to let the agent write in the owner's entries.** What the agent learns goes to `memory/`, with who told it and when. The knowledge the organisation wrote stays as the organisation wrote it.

## How this chapter is checked

The check is held by two guards of its own. One calls the program's judging step on folders built for the purpose, each with one fault, and compares the refusal word for word. The other runs the command as a person does and reads the exit code: 0 for an accepted folder, 2 for a refused one. Together the program's {{n:guards.count}} guards make {{n:guards.assertions}} assertions.

The deliberate faults then break the check itself: a refused entry is listed as sound, the verdict line says accepted on a refused folder, a question is answered from a folder that is refused. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in connectors. A stack of services reads mail, calendars and live databases. The agent of this page knows what is in its folder, and a fact that changes in a database reaches it when someone writes it down.

The AI industry is ahead in volume. A vector database holds millions of pieces of documents. The folders of this book hold tens of facts; chapter 8 measures the program at {{n:graph.huge.facts}}.

The AI industry is ahead in many users at once. A service answers a thousand people together. The program answers one conversation at a time on one machine.

Aicha is ahead in installation: three things to copy. It is ahead in reading: the folder is the agent, and whoever reads the folder knows everything the agent knows and does. It is ahead in the audit, which is a comparison of text. And it is ahead in duration: a folder of text files is readable in twenty years.

## What is built, what is designed

The folder has twelve entries and the check judges each. The persona renames the agent. The program and its runtime are two files. Delivering them as one file that bears the organisation's own name for its agent is designed, and so is a folder signed by its owner.

## Try it yourself

Here is the agent's file of a folder made to be refused. Five lines. Before you read the check, write the refusals you expect from these five lines alone.

```file samples/broken/aicha.zpia 2-6
```

::: plate For you: a folder with ten planted faults
```aicha
> aicha check samples/broken
Aicha folder: samples/broken
  aicha.zpia     refused   Market Guide, kind pi, refuses 0 things
…
Refusals: 10
  [zpia-word @ aicha.zpia, line 6] 'mood' is not a word of an agent file. Its words: pia, name, kind, coverage, reversibility, speaks, refuses.
  [zpia-name @ name] the name 'Market Guide' must be small letters, digits and hyphens, with no space: it names files. The name people read is 'called:' in persona/persona.txt.
  [pia-coverage @ coverage] an agent must say WHAT IT COVERS.
  [zpia-refuses @ refuses] an agent must say WHAT IT DOES NOT DO: a line 'refuses:' and under it one line '- ...' for each thing.
…
  [folder-unknown @ notes.md] 'notes.md' is not an entry of an Aicha folder. Its entries: aicha.zpia, knowledge/, texts/, lexicon/, skills/, dialogues/, persona/, charter.pset, goldens/, models/, memory/, transcripts/. Move it out.
Notices: 0
The folder is refused.
exit: 2
```
In words: The program checks a folder with ten planted faults. It refuses the agent's file for four reasons, refuses a stray note by name, and refuses the folder.
:::

Four refusals came from the five lines. Did you find all four? A word that is no word of the format. A name with a capital and a space. No coverage. And nothing under `refuses`: an agent that does not say what it does not do is refused, because an agent with no stated limit is the kind this book is written against.

Each refusal has three parts: a code, a place, and a sentence that says what to do. Now the unfinished part. Six refusals are left behind the two lines marked `…`, in the knowledge, the persona, the texts and the golden questions. In which order would you repair the ten? The program lists them entry by entry. A person repairing a folder may want the one that hides others first. Ordering the refusals that way is designed; today their order is the order of the entries, and where to begin is yours to choose.

Two more exercises close this part.

The folder. Cover the table of the twelve entries, and take the four things that a generated answer lacks, from chapter 2: an address, a border, a repetition, a place. For each, name the entry of the folder that supplies it, and say who writes that entry.

The address is `knowledge/`: each fact is kept with its file and its line. The border is drawn by two entries, `knowledge/` for what the agent knows and `aicha.zpia` for what it does not do. The repetition is held by `goldens/`: the questions and the answers they must get. And the place is the folder itself. The owner writes all four. The agent writes only its memory and its transcripts.

The smallest folder. It knows a bakery, and its knowledge has no relation `runs`. Write the step and the unread word you expect for the question below.

::: plate For you: a question the smallest folder cannot read
```aicha
> aicha ask samples/amina "Who runs the bakery?"
Aicha · bakery
Q: Who runs the bakery?
A: I know 'the bakery', and I have no fact that answers this.
not read: 'runs'
step: no-fact
exit: 1
```
In words: The smallest agent is asked who runs the bakery. It knows the bakery, does not read "runs", and holds no fact for the answer.
:::

The same question was answered in chapter 2's market, where a fact says who runs the bakery. Here the word is no relation of the knowledge, so it is printed as unread. One folder's answer is another folder's refusal, and the program is the same.

The next chapter draws the whole picture: what Aicha is, and what Softanza is around it.
