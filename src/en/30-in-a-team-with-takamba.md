---
id: team-takamba
part: 7
number: 30
title: "In a team, with Takamba"
subject: team
stage:
  built: "a register of the work and a memo at the end of each session, kept as plain files in the forms that Takamba describes; a tool of Aicha's, tools/takamba.haro, that writes an Aicha folder from those two files, each fact with the line or the memo that it comes from; an agent that answers from that folder what is done, what it was checked against, and what was handed over to whom; a git hook that lets a commit be made only when the command compile ends with 0, tested on the price board's files and on the download's market"
  designed: "a hook inside the coding program, kept in Takamba's own files, that asks for Aicha's checks when a session says that its work is done; the tool reading more of the files that Takamba describes, such as the ledger of rulings"
  next: "a programmer of another organisation who keeps a register and memos with Takamba beside an Aicha folder, and says which handover the agent answered wrongly"
status: draft
research: research/ch30.md
---

A team, in this chapter, is a programmer and the sessions of a coding model that work for that programmer on one project, with the person who decides what the project must do, and the chapter is about how the work passes from one of them to the next. A coding model is an AI model that writes code, the text of a program, and a session is the time in which it works on one task. In this chapter I show where a team writes what it did and what it leaves, how Aicha answers "who has this piece of work now?", and how a program keeps a piece of work out of the project until a check of that work ends with the number 0. The project is the price board of chapters 26 to 29, a program that shows the prices of a market on the phone of the market's keeper. Haoua runs the market of Zindara Village, and she decides what the board must do. Moussa writes the board's program on his computer, and a coding model works for him there, in sessions. Here is my question to you: when the work passes from one session to the next, where should the next session find what was done and what is left?

## What is usually done

Programmers who work in a team keep the record of their work in several places at once.

Most teams use a ticket service, a program on the internet in which each piece of work is a ticket: a title, a person in charge, and a state, such as open or closed. Programmers also talk about the work in a chat service, and they show each change in a code service, where a change waits for a colleague's approval before it joins the program.

The AI industry, which is made of the companies and laboratories that build AI models and AI agents, adds coding programs. An AI model is a program that learned its behaviour from a large amount of text. A coding program is the program in which a coding model works: it gives the model the files of the project, and it lets the model run commands. When a session ends, what the model knew of the task ends with it. So when a session becomes long, the coding program asks the model to write a summary, and the next session starts from that summary.

This way has three costs.

1. The record lives in services. When a team leaves a service, the record stays in it, where the team can no longer reach it.
2. The model that did the work writes the summary of its own work. The summary says that the work is done, and only the model has checked it.
3. A question such as "who has this piece of work now?" is answered by a person who reads tickets and messages, one after the other.

## The principle of this chapter

**In a team, every passing of work is written in a plain file that a program checks, and the agent answers from those files with the place where each answer is written.**

A plain file is a file of text that any program for text opens, such as Notepad. The files of this chapter are kept with git, a program that keeps every version of the files of a project. Each version that git keeps is a commit: a set of changes, with a message that says what they are, named by a short code such as `c2f9e64`. The folder that git keeps is called a repository. The record of the work is then in the same place as the work.

Takamba is the way of working that Softanza offers to one person who works with many sessions of coding models on one project, on one computer: a set of rules, and plain files in which each piece of work and each handover is written. Softanza is a set of tools for building software, made by Softanza Labs. Aicha, the AI agent of this book, is one program and one folder, and it works without Softanza and without Takamba. An AI agent is a program that answers questions and does tasks for people. Aicha computes its answers from the files of its folder, and the folders of this chapter hold no AI model. The download of Aicha is the archive that you take from the Aicha site: it holds the program, the runtime that runs it, and a folder named `market`.

## A register of the work

Takamba begins a project with one file, the register. It writes its first rule in six words: "the record is not the outcome". In plain words: a row of the register says that an item of work is done only after someone checked the outcome where the work happened, such as in a commit, never in another note. Here is the register of the price board.

```file lessons/team/REGISTER.md 7-12
```

The register is a table, and each row is one item of work.

| The column | What it holds |
|---|---|
| `id` | A short name for the row, such as BOARD-03, which a person can quote in a message |
| `item` | The item of work, in a few words |
| `outcome` | `done` or `open` |
| `checked against` | Where the outcome was checked: here, the commit that holds the work. The sign `--` says that nothing was checked yet |

The codes of the commits in this register are invented, like the project. Three items are done: the confirmed price, the one-day cache and the closing-time cache, which chapter 28 planned. The cache is the copy of the list of prices that the phone keeps, and decision 5, the fifth decision of the team, says that the phone keeps it until the market closes. The fourth item, the date shown beside an old price, is open.

Takamba adds its other files one at a time, each one when the team meets a problem that the file solves. A programmer who works alone with a coding model may never need more than the register and git.

## A memo at each handover

A handover is the moment when one session passes a piece of work to another session, or to a person. At that moment, Takamba asks for a memo: a short text, always in the same form, in which a session says what it did and what it leaves, and to whom. The memos of the price board are kept in the file `memos.md`, and here is the first of them.

```file lessons/team/memos.md 7-21
```

The memo is written between two lines of three backquotes, the sign that opens and closes a block of text. The word `yaml` after the first three backquotes names the form of the block, a common form in which each line begins with a key. A key is a word followed by a colon, and a line that begins with a dash is one item of a list under the key above it. Here is what each key holds.

| The key | What it holds |
|---|---|
| `by` | Who wrote the memo and when: the name of the session, the name of the coding model that it used, and the day and the hour at which the memo was written |
| `subject` | What the memo is about |
| `why` | Why the work was done now |
| `did` | What the session did, one line for each act |
| `next` | What it hands over: on each line, who receives the piece of work, then the piece of work |

So the cache session, a session of the coding model named `claude-sonnet-5-5`, ended on 2 December 2026 at 16:10. Its second line under `did` says that it ran `compile` on the folder of the team's decisions, and that the command ended with 0. An Aicha folder is a folder of text files from which the program Aicha answers, and the command `compile` checks every file of such a folder and asks the folder's golden questions. A golden question is a question written in advance, with the exact answer that it must get. Every command of Aicha ends with a number, its exit code, which another program reads: 0 when the folder compiles, which means that every file is correctly written and every golden question gets its written answer; 1 when an answer differs from the answer written for a golden question; 2 when the folder is refused.

The memo hands two pieces of work over. Moussa receives the test of the closing-time cache on his phone, and the date session, the next session of the coding model, receives the date of an old price. Here is the memo that the date session wrote the next morning.

```file lessons/team/memos.md 23-37
```

Its first line under `next` hands the choice of how the date is written to Haoua. Its last line begins with `me`, which names the session that wrote the memo: the date session keeps the test of the dates on the board page for itself.

Takamba describes this form in a page of its own, and it gives a checker, a program that says whether a file follows the form. The checker is written in Haro, the programming language in which Aicha is written too, and `haro` is the name of the small program that runs a program written in Haro. Here is what the checker printed about the price board's memos on 3 December 2026, typed in Takamba's own folder.

```text
> haro formats/check.haro memo --notes ../aicha/lessons/team/memos.md
memo: files 1, records 2, failures 0, notes 0, skipped 0
```

The checker read one file and counted each memo in it as a record: two memos, no failure. A note is a remark that the checker prints when it is asked with `--notes`, on a point that the form leaves open, and there was none. Nothing was skipped.

## From the memos to an agent

Now the team has two kinds of file, the register and the memos. A person can read them, and they are short. But in a month there will be forty memos, and the question "who has the date of an old price?" will mean reading all of them.

So Aicha has a small tool, `tools/takamba.haro`, written in Haro and kept with Aicha's source files, which reads the register and the memos and writes an Aicha folder from them: a knowledge file, whose name ends with `.zknw`, which holds the facts; a lexicon, which lists the words that people use for each relation; and a file of golden questions. A fact is one line of three parts: a name, a relation, and a name or a value. The tool writes the folder `records` beside the register and the memos, and here is a part of the knowledge file that it wrote.

```file lessons/team/records/knowledge/team.zknw 17-22
```

For each row of the register, the tool writes one fact for its `id`, one for its outcome, and one for what it was checked against, when that cell is filled. Lines 17 and 18 come from the last row of the register: the item is recorded as BOARD-04, and it is marked open. It also writes one fact for each line of a memo's `next` key: lines 19 to 22 say who receives each piece of work, in the relation `is-handed-to`. The exercise of chapter 26 asked you to write such a fact by hand, for the closing-time cache; here the tool writes it from the memos.

Every fact also says where it comes from, in the last section of the same file, which chapter 28 called the provenance. Here are the lines for the same six facts.

```file lessons/team/records/knowledge/team.zknw 34-39
```

Each line repeats the fact, then the word `source`, then the word `text`, which says that the source is written in words, then the source itself. A fact from the register names the register's line, and a fact from a memo names the memo by its session, its day and its hour.

The register and the memos stay the one source. When they change, the tool is run again, and it writes the folder again. The golden questions of the folder are written by hand, by Moussa, with Haoua. One of them is outside the team's subject, "What is the weather today?": its written answer is the agent's refusal, which counts the names and the relations that the agent knows, so that every new name shows in the check.

## Asking who has the work

The team gives this folder's agent the name that it gave its agent in chapter 28, Sana, in the folder's persona, a file that gives an agent its name and its way of speaking. A name is all that the persona adds: Sana is the program Aicha, answering from the folder `records`. Before you read the run, guess: what has been handed to the date session, and from which memo?

::: plate Two pieces of work, from two memos
```aicha
> aicha ask lessons/team/records "What is handed to the date session?"
Sana · team
Q: What is handed to the date session?
A: The date of an old price is handed to the date session. The test of the dates on the board page is handed to the date session.
why:
  - the date of an old price | is-handed-to | the date session   (knowledge/team.zknw, line 20; source: the memo of the cache session, 2 December 2026 at 16:10)
  - the test of the dates on the board page | is-handed-to | the date session   (knowledge/team.zknw, line 22; source: the memo of the date session, 3 December 2026 at 09:20)
step: knowledge
exit: 0
```
In words: The agent of the team's folder names the two pieces of work that were handed to the date session. Under each, it gives the line of the knowledge file and the memo that the fact comes from, with its session, its day and its hour.
:::

The first line after the command gives the agent's name and the subject of its folder, `team`. The line `A:` is the answer. Each line under `why:` gives one fact of the answer, with its place. The first piece of work came from the cache session, on 2 December at 16:10. The second came from the date session itself, the next morning at 09:20, from the line of its memo that begins with `me`. The line `step: knowledge` says how the answer was made: from facts. And the exit code is 0, because the agent answered.

So one answer says what was handed over, to whom, by whom, and when. Chapter 26 listed eight acts of programming, and the seventh was to hand over. That act now has its record and its agent. The next session of the coding model can ask the same question when it starts, and it gets the same answer, with the memo to read.

What is done, and checked against what?

::: plate Three items done, each with its line of the register
```aicha
> aicha ask lessons/team/records "What is done?"
Sana · team
Q: What is done?
A: The confirmed price is marked done. The one-day cache is marked done. The closing-time cache is marked done.
why:
  - the confirmed price | is-marked | done   (knowledge/team.zknw, line 9; source: REGISTER.md, line 9)
  - the one-day cache | is-marked | done   (knowledge/team.zknw, line 12; source: REGISTER.md, line 10)
  - the closing-time cache | is-marked | done   (knowledge/team.zknw, line 15; source: REGISTER.md, line 11)
step: knowledge
exit: 0
```
In words: The agent names the three items that the register marks done. Under each, it gives the line of the knowledge file and the line of the register that the fact comes from.
:::

Each item comes with two places: the line of the knowledge file, which the tool wrote, and the line of the register, which a session or Moussa wrote. And what was the work checked against?

::: plate The commit that an item was checked against
```aicha
> aicha ask lessons/team/records "What is the closing-time cache checked against?"
Sana · team
Q: What is the closing-time cache checked against?
A: The closing-time cache is checked against commit c2f9e64.
why:
  - the closing-time cache | is-checked-against | commit c2f9e64   (knowledge/team.zknw, line 16; source: REGISTER.md, line 11)
step: knowledge
exit: 0
```
In words: The agent gives the commit that the closing-time cache was checked against, with the line of the knowledge file and the line of the register.
:::

The answer names the commit, and the commit holds the work itself. A person who doubts the register reads the commit.

## A session says done

The date session continues. On the afternoon of 3 December, Haoua chooses how the date is written: a day and a month, such as 2 December. The session writes the date that way, marks BOARD-04 done in the register, and writes its second memo, the third of the file. This book keeps the files as they are after that work in a copy of the price board's files, `lessons/team-done`, and here is the new memo.

```file lessons/team-done/memos.md 39-52
```

Is the date of an old price done? The session says so. In chapter 26, the principle was that a program that is not a model gives the verdict on the model's work, and here that program is Aicha. The register and the memos changed, so the tool writes the folder `records` of the copy again. Its golden questions are the team's, as they were. The command `reaches`, which chapter 29 presented, compares a folder with a changed copy of it.

::: plate What the session's work changes
```aicha
> aicha reaches lessons/team/records lessons/team-done/records
Sana · team
The folder:       lessons/team/records
Its changed copy: lessons/team-done/records
What the change writes (+ added, - taken out, ~ reworded):
  - the date of an old price | is-marked | open   (knowledge/team.zknw, line 18)
  + the date of an old price | is-marked | done   (knowledge/team.zknw, line 18)
  + the date of an old price | is-checked-against | commit 9b3e5d0   (knowledge/team.zknw, line 19)
  + the test of the date of an old price on his phone | is-handed-to | Moussa   (knowledge/team.zknw, line 24)
The golden questions it moves (the questions of goldens/, each with the answer written for it):
  [DIFFERENT] What is done?   (goldens/team.txt, line 11)
…
  [DIFFERENT] What is still open?   (goldens/team.txt, line 14)
…
  [DIFFERENT] What is the weather today?   (goldens/team.txt, line 20)
…
The change moves 3 golden questions of 7, and 7 known answers of 30.
The copy answers 3 golden questions differently from the answers written in its goldens/: if the change is right, write the new answers there; if it is not, change the knowledge again.
exit: 1
```
In words: The program compares the team's folder with the folder written after the date session's work. The register's row changed, and the new memo hands a piece of work to Moussa. Three of the seven golden questions now get another answer than the one written, and the run ends with exit code 1.
:::

The first list is what the session's work writes. The row of BOARD-04 changed: `open` is taken out and `done` is added, with the commit that the work was checked against. The new memo hands the test of the date to Moussa. The sign `…` alone on a line marks lines that this page leaves out: under each golden question, the program prints its answer before, after, and as written.

Three golden questions now get another answer.

1. "What is done?" now names four items, and the team wrote three.
2. "What is still open?" gets the answer that the question is outside what the agent knows. No item is marked open any more, so the knowledge no longer holds the word "open".
3. "What is the weather today?" is a question outside the team's subject, and its written answer is the agent's refusal, which counts the names that the agent knows. The new memo adds a name, so the count moves from 19 to 20.

The count near the end also gives 7 known answers of 30. A known answer is the sentence that the agent gives when one part of a fact is left open: for the fact `the date of an old price | is-marked | done`, what the date of an old price is marked, and what is marked done. The program asked 30 such questions of both folders, and seven answers changed.

The session said done. The team's own questions disagree.

## A commit made only at zero

A rule that a person must remember is broken on the day that the person is tired. So Takamba puts some rules where nobody needs to remember them: in a hook. A hook is a small program that another program runs at a fixed moment. Git runs a hook named `pre-commit` before each commit, and when that hook ends with a number other than 0, git does not make the commit. Here is the hook of the price board's repository.

```file lessons/team/hooks/pre-commit
```

Read it line by line.

1. The first line says which program reads the file: `sh`, a program that runs commands.
2. Lines 2 to 4, which begin with `#`, are notes for a person.
3. Line 5 runs the command `compile` on the folder `records`. In the runs of this book, `aicha` is the short form of that command line: the download holds `haro.exe`, the runtime that runs Aicha's program, `aicha.haro`, the program itself, and a small file that lets you type `aicha` for both. A hook uses the long form. `$AICHA` stands for the place of the folder that holds the two files, which the programmer sets once, and the sign `>` sends what the command prints to `/dev/null`, a name that means nowhere, so that you read only the hook's own sentence.
4. Line 6 keeps the exit code of the command, and lines 7 to 10 stop the commit, with one sentence, when that number is not 0.

Here is the command that the hook runs, on the folder of the copy.

::: plate The command that the hook runs
```aicha
> aicha compile lessons/team-done/records
Aicha folder: lessons/team-done/records
…
The folder is accepted.
…
The golden questions are asked: 7, as written: 4, different: 3.
The folder does not compile: the knowledge and the golden questions disagree.
exit: 1
```
In words: The program checks the folder written after the date session's work. Every file is accepted, four golden questions get their written answer and three do not, and the run ends with exit code 1.
:::

The hook reads this 1. When the date session commits its work, which means that it asks git to make a commit, git prints the hook's sentence, and no commit is made:

```text
The commit is not made: Aicha's compile of records ended with 1.
```

Then Moussa reads the three answers with Haoua, and she decides that the date of an old price is done. Moussa writes the three new answers into the golden questions, the session commits again, and this time the commit is made. So the session wrote "done" in the register, and its work joined the project when a person had written what the project must now answer.

The hook works with any coding model and any coding program, because git runs it: a session that commits through git meets it. A change that is never committed does not meet it.

## What I chose not to do

**I refused to keep the team's record in a service.** The register, the memos and the folder `records` are plain files in the team's repository. Takamba states this property in five words: "The artifacts outlive the tooling." In plain words, if every program of this chapter were deleted, the files would still be there, and any program for text would open them.

**I refused to let the agent give work or change the register.** The agent's own file, `aicha.zpia`, the file of the folder that says what the agent covers and what it refuses, which the tool writes into the folder `records`, says that the agent changes no record and takes no decision in the place of the team. Sessions and Moussa write the register and the memos, and the agent answers from them.

**I refused to let the session that did the work give the verdict on it.** The session writes "done" in the register. The verdict comes from the command `compile`, which the hook runs, and a person writes the new answers.

**I refused to make the tool read all thirteen kinds of file that Takamba describes.** It reads the register, which a project writes on its first day, and the memo, which comes with the first handover. A kind is added when a team needs it, as Takamba adds its own files.

**I refused to write the golden questions of the folder `records` with the tool.** The tool writes the facts, and the team writes the questions and their answers, by hand. If the tool wrote both, the check would compare the tool's work with itself, and it would always pass, as chapter 29 said of the new answers of a change.

## The tests behind this chapter

The folder `records` of the price board has seven golden questions, and on 3 December 2026 the command `compile` gave each one its written answer and ended with 0. The tool `tools/takamba.haro` is judged through what it writes: the folder that it writes from the register and the memos must compile against the questions that the team wrote by hand, and the folder of the copy must not.

Takamba's checker accepts the two memos of the price board, as you read above. It has a self-test, a set of sixteen records that it must each accept or refuse, and on 3 December 2026 it gave each one its expected verdict.

Two tests run the hook in a test repository, each on 3 December 2026. The first runs it on the price board's files: the commit of the team's folder is made, the commit of the copy's folder is not, and the commit after the new answers is made. The second runs it on the download's market, with the steps of the exercise below, typed in a command window, and with the hook saved with the line ends that Notepad writes: the price that changed alone is not committed, and the price with its new answer is.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha with Takamba |
|---|---|---|
| Telling a person | A ticket service sends a message to the person who receives a piece of work. | The agent answers when it is asked. |
| Many people on many computers | A ticket service has screens for hundreds of people, each on a computer of their own. | Takamba keeps the work of one person and many sessions of coding models, on one computer, in files that one person reads in an afternoon. |
| Every kind of file | A code service shows a change in any file of a project. | The tool of this chapter reads two of the kinds of file that Takamba describes, the register and the memo. |

And here is where Aicha with Takamba does more.

| | Aicha with Takamba |
|---|---|
| Where an answer is written | Each answer names the line of the register, or the memo with its session, its day and its hour. |
| Who says done | A program that is not a model, through a hook that git runs before each commit. |
| What stays | Plain files in the team's repository, which any program for text opens. |

## What is built, what is designed

The register and the memos are built, as plain files in the forms that Takamba describes, and Takamba's checker reads the memos. The tool `tools/takamba.haro` is built: it writes an Aicha folder from the register and the memos, each fact with its source, and the agent of that folder answers what is done, what it was checked against, and what was handed over to whom. The git hook is built, and it runs on the price board's files and on the download's market.

Two things are designed, which means that their plans are written. The first is a hook inside the coding program, kept in Takamba's own files, which asks for Aicha's checks when a session says that its work is done, before any commit. The second is the tool reading more of the files that Takamba describes, such as the ledger of rulings, in which the people in charge of a project write each of their decisions, with their own words.

## Try it yourself

You need the download of Aicha, from the Aicha site, at `https://mayouni.github.io/aicha-site/`, and git, which is free, from `https://git-scm.com/`. The download holds the program and the folder `market`, the knowledge of the same village market, whose agent is named Kadi. Open a command window in the folder where you unpacked the download: in the window that shows that folder, type `cmd` in the bar that shows the folder's place, and press Enter.

1. Make that folder a repository, and commit the market. Type `git init`, then `git add market`, then `git commit -m "the market"`. If git asks who you are, it shows two commands, one for your name and one for your address: type each of them with your own name and address in the place of the examples, then type the last command again. Git may also print warnings about line ends, the invisible signs that end each line of a file, which Windows writes differently from other systems; they change nothing here.
2. With Notepad, write the hook. Type these seven lines:

```text
#!/bin/sh
./haro.exe aicha.haro compile market > /dev/null
code=$?
if [ "$code" -ne 0 ]; then
  echo "The commit is not made: Aicha's compile of market ended with $code."
  exit 1
fi
```

Save it: in the window of Notepad that saves, go to the folder where you unpacked the download, choose "All files" as the type, and type `.git\hooks\pre-commit` as the name of the file. The folder `.git` is the one that git made at step 1, and the name of the file has no ending such as `.txt`. The line ends that Notepad writes do not stop the hook.

3. Open `market\knowledge\market.zknw` with Notepad. Line 23 says `indigo cloth | costs | 4000 francs a length`: write 4500 in the place of 4000, and save. Then type `git add market`, then `git commit -m "a new price"`. Before you press the last key, guess what you will read.
4. Open `market\goldens\market.txt` with Notepad. Line 15 says `A: Indigo cloth costs 4000 francs a length.`: write 4500 there too, and save. Type the two commands of step 3 again.

At step 3 no commit is made, and you read the hook's sentence with the number 1. At step 4 the commit is made.

Now a part that is unfinished. The hook of the price board trusts that the folder `records` follows the register and the memos. A session that changes the register and skips the tool `tools/takamba.haro` passes the hook, because the folder that the hook compiles is the old one. Write, in two or three sentences, how you would make the hook notice that the folder no longer follows the register and the memos. Here is one way to start. The tool's command is `haro tools/takamba.haro`, followed by the project's folder. The hook could run the tool into a second folder, and compare the two folders with the command `reaches`, which ends with 0 and lists no change when the two folders agree, as chapter 29 showed for a folder compared with itself.

This chapter closes the part on programming. The next part is about the day the program runs: how an organisation puts Aicha inside the products that its people and its customers use.
