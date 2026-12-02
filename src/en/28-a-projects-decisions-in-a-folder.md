---
id: project-decisions-folder
part: 7
number: 28
title: "A project's decisions in a folder"
subject: decisions
stage:
  built: "a project's decisions written as facts, with their day, the people who took them and a record in the team's words; the facts of the design with their decision as source; the law retires, by which a replaced decision is said after the one in force, with what replaced it, and its record answers only when no record in force does; the plan as two acts, plan a step and mark a step done, with what is next and what is done; the program's own rulings kept in a folder of the same kind"
  designed: "an act that says who may do it, read from the knowledge, as chapter 18 presented it"
  next: "the passages of the records ranked by the rarer words of a question, a change that moves answers in every folder"
status: draft
research: research/ch28.md
---

A project's decisions are the choices that its people make while they build a program, and in this chapter they are kept in an Aicha folder. Aicha is the AI agent of this book, and an Aicha folder is the folder that contains one agent: the file that declares it, and the files of everything that it knows. The project is small and invented: a price board for the market of Zindara Village, built by two people. I ask the agent what was decided, when, and by whom. I show a new law, which keeps a replaced decision from answering as if it still held. A decision holds when it is in force, which means that the team follows it today. Then the two people plan their work in a conversation, one step at a time, and ask what is next. I end with the folder that keeps the decisions taken about Aicha itself.

## What is usually done

Programmers are the people who write programs. They write code, the text of instructions that a computer follows. A project is the work of a team that builds one program, over weeks or over years. A decision of a project is a choice that its people made on a given day, such as where the program keeps its data, and that the work must then follow. Together, the decisions give the design of the program, which is the way it is built.

Programmers keep a project's decisions, and its plan, in several places.

| What a team keeps | Where programmers usually keep it |
|---|---|
| A decision | A short document with a number, a title, the day, the reasons, and what the decision means for the code. When a later decision replaces it, the words "replaced by" are added at its top, and both documents are kept. |
| A decision, in other teams | A message, the notes of a meeting, or the memory of the person who took it |
| The plan, which is the list of the work still to do | Another tool, where each task has a person and a state |

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a large amount of text. A coding model is an AI model that writes code, and many programmers now work with one. Before it writes, a coding model reads the files of the project that it is given, and the documents of decisions are among them. For the model, the words "replaced by decision 5" are one sentence among many. It can follow the old decision as readily as the new one.

## The principle of this chapter

**A project's decisions are written as facts with their source, so that the agent answers what was decided, when and by whom, and never gives a replaced decision as if it still held.**

A knowledge file is a text file, whose name ends with `.zknw`, in which each fact is one line of three parts separated by bars: a name, a relation and a value, as in `decision 5 | replaces | decision 3`. The file has three sections: the ontology, where a law, which is a rule on one relation, is written beside that relation; the facts; and the provenance, where each line says where a fact comes from. The lexicon is another part of the folder, where the team lists the words that it uses for a name or a relation, such as "took" for the relation `was-decided-by`.

Each decision is written twice in the folder: as facts in the knowledge file, and as a record, which is a short text in the team's own words.

| | As facts | As a record |
|---|---|---|
| Where it is written | In the knowledge file, in the folder `knowledge/` | In a text of its own, in the folder `texts/` |
| What it contains | What the decision is about, its day, who took it, and which decision it replaces | The reasons, in the team's own words |
| What the agent does with it | It reasons with the facts | It quotes one paragraph of the record, whole |

A project needs no new command. Its folder has the same entries, which are the files and the folders inside it, as the folder of the market that the earlier chapters used, and you ask it with the same commands.

## A price board in one folder

The market of Zindara Village, which the earlier chapters used, writes its prices on a board. The price board of this chapter is a program that shows those prices on a page of a phone, the board page. It runs on the phone of Haoua, the keeper of the market, who is the person in charge of it. Moussa is the programmer who builds it. The two of them gave their agent a name: Sana.

On my computer, their folder is at the place `lessons/priceboard`. This folder is not in the download of Aicha, and the exercise at the end of this chapter uses the folder `market`, which the download contains. Each run of this chapter is a command typed in a command window, which is a window of Windows where you type commands. In a run, the command is the line after the sign `>`, and the lines under it are what Aicha answered. Here is what each entry of the price board's folder contains.

| The entry | What it contains in the price board |
|---|---|
| `aicha.zpia` | The file that declares the agent, since a file whose name ends with `.zpia` declares an agent. This one has three refusals: it writes no code, it changes no decision, and it takes no decision in the place of the team |
| `knowledge/` | The knowledge file, with the decisions as facts: what each one is about, its day, who took it, and which one replaces another. Also the facts of the design, each with the decision that it comes from, and the steps of the work that are already done |
| `texts/` | One record for each decision, in the team's own words |
| `lexicon/` | The team's own words, such as "took" for the relation `was-decided-by` |
| `dialogues/` and `skills/` | The two conversations that write the plan of the work, which this chapter shows later |
| `memory/` | The steps of the work that were planned in a conversation, each with the person who said it and the hour |
| `goldens/` | The golden questions: questions written in advance, each with the exact answer that it must get |

The decisions have numbers, from decision 1 to decision 5, and they were taken between 2 and 20 November 2026. Two of them are about the cache. A cache is a copy of data that a program keeps, so that it can show the data again without fetching it. Here the cache is the list of prices that the phone keeps. Before you read on, ask yourself: when a person asks what was decided about the cache, what must the agent say?

::: plate Two decisions about the cache, and the one that holds
```aicha
> aicha ask lessons/priceboard "What did we decide about the cache?"
Sana · priceboard
Q: What did we decide about the cache?
A: Decision 5 is about the cache. Decision 3 is about the cache, and decision 5 replaces decision 3.
why:
  - decision 5 | replaces | decision 3   (knowledge/priceboard.zknw, line 26)
  - decision 3 | is-about | the cache   (knowledge/priceboard.zknw, line 23)
  - decision 5 | is-about | the cache   (knowledge/priceboard.zknw, line 25)
step: knowledge
exit: 0
```
In words: The agent of the price board is asked what was decided about the cache. It names decision 5, which is in force, then decision 3, and says in the same sentence that decision 5 replaces decision 3.
:::

Two decisions are about the cache, and the agent names both. It names decision 5 first, because decision 5 is in force. Then it names decision 3, and in the same sentence it says that decision 5 replaces decision 3. A replaced decision is said after the decisions in force.

Read the lines under `why:`, which give the reason for the answer: three facts of the knowledge file, each with its line. The first one is the fact that decides the order: `decision 5 | replaces | decision 3`. The word `knowledge` after `step:` means that facts gave the answer, and `exit: 0` means that all went well.

Why this order, and why this sentence? Because the relation `replaces` has a law.

## A law for replaced decisions

Chapter 6 presented three laws on relations. With the law transitive, a part of a part is a part of the whole. With the law symmetric, what is true in one direction is true in the other. With the law unique, a thing has the relation one time only. A law is written once beside its relation, in the ontology, which is the first section of a knowledge file. The price board uses a fourth law. Here is its ontology.

```file lessons/priceboard/knowledge/priceboard.zknw 3-10
```

Look at the line `replaces | retires`. The law `retires` says that what the relation points to no longer holds. Decision 5 replaces decision 3, so decision 3 no longer holds: the team no longer follows it. The law has two effects on an answer:

1. What holds is said first, and what no longer holds comes after it.
2. A sentence about a replaced name always says what replaced it.

The other laws of this ontology are the three above. A decision was taken on one day, so `was-taken-on` is unique. The board keeps its prices for one length of time, so `keeps-prices-for` is unique too. A step of the plan has one mark, "to do" or "done", so `is-marked` is unique. These three come back later in the chapter.

Is the second effect true for every question about decision 3, even a question about its day? Moussa opens a conversation and asks three questions. The command `talk` opens a conversation: after the folder come the word `as` and the name of the person who speaks. Each line that begins with `>` is what Moussa types, and each line that begins with `Sana:` is what the agent answers. Under an answer, each line that begins with `why:` gives one fact of its reason.

::: plate When, by whom, and from which decision
```aicha
> aicha talk lessons/priceboard as Moussa
Sana: Ask me what was decided about the price board, when, by whom, and where it is written.
> When was decision 3 taken?
Sana: Decision 3 was taken on 9 November 2026, and decision 5 replaces decision 3.
    why: decision 5 | replaces | decision 3   (knowledge/priceboard.zknw, line 26)
    why: decision 3 | was-taken-on | 9 November 2026   (knowledge/priceboard.zknw, line 29)
> Who took decision 5?
Sana: Decision 5 was decided by Haoua. Decision 5 was decided by Moussa.
    why: decision 5 | was-decided-by | Haoua   (knowledge/priceboard.zknw, line 37)
    why: decision 5 | was-decided-by | Moussa   (knowledge/priceboard.zknw, line 38)
> What does the price board run on?
Sana: The price board runs on the keeper's phone.
    why: the price board | runs-on | the keeper's phone   (knowledge/priceboard.zknw, line 16; source: decision 1)
> bye
Sana: Goodbye.
exit: 0
```
In words: Moussa asks when decision 3 was taken, who took decision 5, and what the price board runs on. The agent gives the day of decision 3 with what replaced it, the two people who took decision 5, and a fact of the design whose source is decision 1.
:::

The first answer gives the day of decision 3: 9 November 2026. Moussa asked only for a day, and the agent added that decision 5 replaces decision 3. A person who reads this day cannot believe that decision 3 is still in force.

The second answer gives two facts, because two people took decision 5: Haoua and Moussa. The question said "took", and the knowledge says `was-decided-by`. The lexicon of the team joins the two, since one of its lines says that "took" means `was-decided-by`.

The third answer is a fact of the design, and its source is a decision. Read the end of the line under `why:`: `source: decision 1`. For each fact of its design, the team wrote the decision that the fact comes from, in the section of the knowledge file named `provenance`. Here is that section.

```file lessons/priceboard/knowledge/priceboard.zknw 55-59
```

Four facts of the design, each with its decision. A person who doubts that the board must run on the keeper's phone, or work without the network, which here means the connection to the internet, knows where to read the reasons: in the record of decision 1.

## The record of a replaced decision

A fact is short, and the reasons of a decision need sentences. So the team wrote a record for each decision, one text in the folder `texts/`. Here is the record of decision 3, whole.

```file lessons/priceboard/texts/decision-3-cache-one-day.md 1-5
```

Its first line is its title, and the title begins with the name of the decision and a colon: "Decision 3:". Aicha reads that name, and so it knows which decision the record belongs to. Its second paragraph says "Replaced by decision 5", for a person who opens the file.

Now suppose that Moussa finds, in old code, a list of prices that is kept for twenty-four hours, and asks why. His question uses the words of decision 3. Which record will answer?

::: plate A question in the words of the old decision
```aicha
> aicha ask lessons/priceboard "Why do we keep the last list for twenty-four hours?"
Sana · priceboard
Q: Why do we keep the last list for twenty-four hours?
A: I found this in "Decision 5: the phone keeps the prices for one market day" (texts/decision-5-cache-market-day.md, line 5): The phone keeps the list of prices until the market closes, and not for twenty-four hours. A price from an earlier market day is shown with that day's date, because the keeper reads the board in the morning, before the stalls give their new prices.
not read: 'last'
step: text
exit: 0
```
In words: Moussa asks why the last list of prices is kept for twenty-four hours. The agent quotes the record of decision 5, which says that the phone keeps the prices until the market closes, and not for twenty-four hours.
:::

The record of decision 5 answers. A passage is one paragraph of a text. Aicha gives a passage when the question contains at least two of its words, without counting small words such as "the" or "when". When several passages contain two words of the question or more, it gives the one that contains the most. The line `not read: 'last'` names the one word of the question that this passage does not contain. The word `text` after `step:` means that a passage gave the answer, and not a fact.

Now look at what did not happen. The record of decision 3 contains every word of the question that this passage contains, and "last" besides. It contains more words of the question, and still it did not answer. A record whose title begins with the name of a replaced decision answers only when no record in force can answer. And the record in force answers Moussa directly: "not for twenty-four hours".

What happens, then, when only the old record contains the words?

::: plate A question that only the old record answers
```aicha
> aicha ask lessons/priceboard "What about the last list when it is older?"
Sana · priceboard
Q: What about the last list when it is older?
A: Decision 5 replaces decision 3, so this record no longer holds. I found this in "Decision 3: the phone keeps the prices for one day" (texts/decision-3-cache-one-day.md, line 5): The phone keeps the last list of prices for twenty-four hours, and a price older than that is shown with its date.
why:
  - decision 5 | replaces | decision 3   (knowledge/priceboard.zknw, line 26)
step: text
exit: 0
```
In words: The agent is asked about the last list when it is older. Only the record of decision 3 contains those words, so the agent quotes it, after a sentence that says that decision 5 replaces decision 3 and that this record is no longer in force.
:::

The words "last" and "older" are in the record of decision 3, and in no record in force. So the old record answers, and its quotation does not come alone. The agent first says: "Decision 5 replaces decision 3, so this record no longer holds." Then it quotes. The line under `why:` gives the fact of the replacement.

So a replaced decision can still be read, and it is never read as if it held. Here are the four places where it can appear, and what the agent does in each.

| Where a replaced decision appears | What the agent does |
|---|---|
| In a fact about it | It says what replaced it, in the same sentence |
| In an answer of several facts | It says what holds first, and what no longer holds after it |
| In its record | It quotes the record only when no record in force answers, after the sentence that says what replaced it |
| Among the choices that the agent offers | It leaves it out, as the next section shows |

## The plan, one step at a time

A team also needs to know what it must still do. The plan is the list of the steps of the work, and each step serves a decision. In this folder, the plan is made of acts. An act is a change that the agent proposes and writes only after a person's yes, such as a new step of the plan. Before it writes, the agent says the act back: it repeats in one sentence what it will write, and asks whether to write it.

The price board has two acts: "plan a step" and "mark a step done". Here is the file that describes the first one.

```file lessons/priceboard/dialogues/plan-a-step.txt 2-10
```

Chapter 18 read a file of this kind line by line. The line `when` gives the words that begin the act. Each line `ask` is a question, with the rule for its answer after the bar: `text` accepts any words, and `known: is-a decision` accepts a name that the knowledge calls a decision. The line `say` is the sentence said back, and the four lines `write` are the facts that a yes writes. The last of them marks the step "to do".

The knowledge calls five names a decision, decision 3 among them. Will the agent offer it? Haoua opens a conversation and plans a step: the date shown beside a price of an earlier market day, which the record of decision 5 asks for.

::: plate A step planned for a decision in force
```aicha
> aicha talk lessons/priceboard as Haoua
Sana: Ask me what was decided about the price board, when, by whom, and where it is written.
> plan a step
Sana: What is the step?
> the date of an old price
Sana: Which decision does it serve? ('decision 1', 'decision 2', 'decision 4' and 'decision 5')
> decision 3
Sana: I need one of 'decision 1', 'decision 2', 'decision 4' and 'decision 5'. Which decision does it serve?
> decision 5
Sana: Who does it? ('Haoua' and 'Moussa')
> Moussa
Sana: I note the step the date of an old price, for decision 5, done by Moussa. Shall I write it? (yes, no, or change and the part to change)
> yes
Sana: Written: the date of an old price | is-a | step (memory/told.zknw). Written: the date of an old price | serves | decision 5 (memory/told.zknw). Written: the date of an old price | is-done-by | Moussa (memory/told.zknw). Written: the date of an old price | is-marked | to do (memory/told.zknw).
> What is next?
Sana: The closing-time cache is marked to do. The date of an old price is marked to do.
    why: the closing-time cache | is-marked | to do   (memory/told.zknw, line 9; source: told by Moussa, 2026-12-02 14:36)
    why: the date of an old price | is-marked | to do   (memory/told.zknw, line 13; source: told by Haoua, …)
> bye
Sana: Goodbye.
exit: 0
```
In words: Haoua plans a step. The agent offers four decisions and leaves decision 3 out; when she types it, the agent asks again. It says the step back, writes four facts in its memory after her yes, and then gives the two steps that are still to do.
:::

Read the conversation with me, one part at a time.

The agent asks three questions, one for each line `ask` of the file. For the decision, it offers four names, and decision 3 is not among them. The file of the act says nothing about decision 3: Aicha left it out, because the law says that it no longer holds. Haoua types "decision 3" all the same, and the agent does not take it. It asks again, with the four names. An act is never written for a decision that no longer holds.

Then the agent says the step back: "I note the step the date of an old price, for decision 5, done by Moussa." After Haoua's yes, it writes four facts in its memory, and it names the file: `memory/told.zknw`. The memory is the part of the folder where the agent keeps what people told it, each fact with the person who said it and the hour.

Last, Haoua asks "What is next?" In the team's lexicon, "next" means "to do", so the agent answers with the steps marked "to do". There are two. The first was planned before this conversation: read its source, "told by Moussa, 2026-12-02 14:36". The second is Haoua's step. The sign `…` stands for the day and the hour of this conversation, which are different at each run.

Notice two names in this act. Haoua planned the step, and Moussa does it. The memory keeps both: the fact `is-done-by | Moussa`, and the source "told by Haoua".

A step that was planned before decision 5 can serve decision 3. What does the agent say of such a step?

::: plate A step that serves a replaced decision
```aicha
> aicha ask lessons/priceboard "Which steps serve decision 3?"
Sana · priceboard
Q: Which steps serve decision 3?
A: The one-day cache serves decision 3, and decision 5 replaces decision 3.
why:
  - decision 5 | replaces | decision 3   (knowledge/priceboard.zknw, line 26)
  - the one-day cache | serves | decision 3   (knowledge/priceboard.zknw, line 51)
step: knowledge
exit: 0
```
In words: The agent is asked which steps serve decision 3. It names the one-day cache, and says in the same sentence that decision 5 replaces decision 3.
:::

The one-day cache is a step written in the knowledge file, marked done, that serves decision 3. The fact `the one-day cache | serves | decision 3` points at a replaced decision, and the agent says what replaced it, in the same sentence. A team that reads this answer knows that the step must be looked at again: the phone now keeps its prices until the market closes, and no longer for one day.

The second act marks a step done. Moussa has finished the closing-time cache, the step that ends the cache when the market closes.

::: plate A step marked done, and the plan after it
```aicha
> aicha talk lessons/priceboard as Moussa
Sana: Ask me what was decided about the price board, when, by whom, and where it is written.
> mark a step done
Sana: Which step? ('the closing-time cache' and 'the date of an old price')
> the closing-time cache
Sana: I mark the step the closing-time cache as done. This replaces what I was told: The closing-time cache is marked to do. Shall I write it? (yes, no, or change and the part to change)
> yes
Sana: Written: the closing-time cache | is-marked | done (memory/told.zknw).
> What is next?
Sana: The date of an old price is marked to do.
    why: the date of an old price | is-marked | to do   (memory/told.zknw, line 12; source: told by Haoua, …)
> What is done?
Sana: The confirmed price is marked done. The one-day cache is marked done. The closing-time cache is marked done.
    why: the confirmed price | is-marked | done   (knowledge/priceboard.zknw, line 49)
    why: the one-day cache | is-marked | done   (knowledge/priceboard.zknw, line 53)
    why: the closing-time cache | is-marked | done   (memory/told.zknw, line 13; source: told by Moussa, …)
> bye
Sana: Goodbye.
exit: 0
```
In words: Moussa marks the closing-time cache done. The agent offers the two steps still to do, says that the new mark replaces the old one, and writes it after his yes. Then one step is still to do, and three are done.
:::

The agent offers the two steps marked "to do", and no other, because the file of this act accepts only a name that is marked "to do". It says the act back, and it adds a sentence: "This replaces what I was told: The closing-time cache is marked to do." The relation `is-marked` is unique, as you saw in the ontology, so the new mark replaces the old one. The agent says so before the yes, as chapter 18 showed for a price.

After the yes, "What is next?" gives one step, Haoua's. "What is done?" gives three, and their lines under `why:` come from two places. The first two are in the knowledge file, at lines 49 and 53, where the team wrote them. The third is in the memory, with Moussa's name and the hour. An act never changes the knowledge files, so the plan is kept in two places.

| | The knowledge | The memory |
|---|---|---|
| Who writes it | The team, in its files | The agent, after a yes |
| What it contains of the plan | The steps that the team decided and wrote itself | The steps planned and marked in a conversation |
| What each fact carries | Its file and its line | Its file, its line, and who said it, with the hour |

## Aicha keeps its own decisions

Aicha itself is a project too, and I take decisions about it. Each one is a ruling: a decision with a number, such as AICHA-D04, its day, my words, and what it changes. The rulings are kept in a folder of the same kind as the price board's, named `project`. A small program writes this folder from one document, the list of the rulings, so that the list stays the only place where a ruling is written. Only the folder's golden questions are written by hand.

AICHA-D04 is the ruling that each stage of Aicha is tested in depth before the next stage begins. When was it taken?

::: plate Aicha's own folder, asked about one ruling
```aicha
> aicha ask project "When was AICHA-D04 ruled?"
Aicha · aicha-project
Q: When was AICHA-D04 ruled?
A: AICHA-D04 was ruled on 29 November 2026.
why:
  - AICHA-D04 | was-ruled-on | 29 November 2026   (knowledge/rulings.zknw, line 11)
step: knowledge
exit: 0
```
In words: The folder of Aicha's own rulings is asked when the ruling AICHA-D04 was taken. Its agent answers 29 November 2026, from one fact of its knowledge file.
:::

The agent of this folder is also named Aicha, and its subject is `aicha-project`. It answers from one fact of the knowledge file `rulings.zknw`, at line 11. Here are the first lines of that file.

```file project/knowledge/rulings.zknw 1-11
```

The ontology has one law: a ruling was taken on one day, so `was-ruled-on` is unique. Under `facts`, each ruling has one fact, its day. The question said "ruled", and the lexicon of this folder joins that word to the relation `was-ruled-on`. So the price board is not an exception: the decisions of any program, Aicha included, can be written as facts with their day.

## What I chose not to do

**I refused to delete a replaced decision.** Decision 3 stays in the folder, as facts and as a record. A team needs to know what it decided before, and why it later decided otherwise.

**I refused to let the dates decide which decision holds.** A later decision can be about another subject. Aicha does not compare the dates of two decisions: a replacement is a fact that a person writes, `decision 5 | replaces | decision 3`.

**I refused to offer a replaced decision as a choice.** A step planned for a replaced decision would be work done for a choice that the team no longer follows.

**I refused to write the plan into the team's knowledge.** The steps that a conversation plans go into the memory, with who said them and when, and the knowledge files stay as the team wrote them.

**I refused a new command for a project.** A project is a folder like the market's, and you ask it with the same commands. What a project adds is one law, `retires`.

## The tests behind this chapter

A golden question is a question that the team wrote in advance, with the exact answer that it must get. Here are the price board's golden questions, asked after the conversations of this chapter.

::: plate The golden questions, after two yeses
```aicha
> aicha goldens lessons/priceboard
  [AS WRITTEN] What did we decide about the cache?
  [AS WRITTEN] When was decision 3 taken?
  [AS WRITTEN] Who took decision 4?
  [AS WRITTEN] Does the price board work without the network?
  [AS WRITTEN] How long does the price board keep the prices?
  [AS WRITTEN] How long does the phone keep the prices?
  [AS WRITTEN] What does the board page depend on?
  [DIFFERENT]  What is the weather today?   (goldens/priceboard.txt, line 23)
       written: That is outside the 'priceboard' domain (I know 29 names and 15 relations).
       answered: That is outside the 'priceboard' domain (I know 30 names and 15 relations).
  [DIFFERENT]  What is next?   (goldens/priceboard.txt, line 26)
       written: The closing-time cache is marked to do.
       answered: The date of an old price is marked to do.
  [AS WRITTEN] Which steps serve decision 3?
Golden questions: 10, as written: 8, different: 2
exit: 1
```
In words: The price board's golden questions are asked after Haoua's step and Moussa's mark. Eight get the answer that was written, and two get another: the question on the weather, whose answer counts the names, and "What is next?".
:::

Each line of this list begins with a mark. The mark `[AS WRITTEN]` means that the question got exactly the answer that was written for it. The mark `[DIFFERENT]` means that the question got another answer: the line `written:` under it gives the answer that was written, and the line `answered:` the answer that came.

Eight are answered as written, and two differently, so the command ends with 1, the number that means that a golden question got another answer. Each new answer is right for the folder as it is now. The question on the weather is outside the subject, and its written answer counts the names that the agent knows: Haoua's step brought a new name, and 29 became 30. The question "What is next?" was written when the plan contained one step to do, and two yeses changed the plan.

A guard is a small program that tests Aicha. One guard opens the price board's folder and asks it the questions of this chapter: the cache, the day of decision 3, the day of decision 5, and how long the phone keeps the prices. It also opens a small folder of rules, in which only a replaced record contains the words of a question, and it verifies the sentence that comes before the quotation. Another guard copies the folder and has a conversation with the copy: what is next, the steps of decision 3, a step planned with "decision 3" typed and refused, a step marked done, and what is next after it.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha's program on purpose, to see whether a guard notices. Here are nine of them, each in its own broken copy.

| The copy | What it does wrong |
|---|---|
| 1 | The check, which is the command that examines a folder, refuses the law `retires`. |
| 2 | A fact about a replaced decision does not say what replaced it. |
| 3 | What no longer holds is said before what holds. |
| 4 | A replaced record answers before a record in force. |
| 5 | A replaced record is quoted without the sentence that says what replaced it. |
| 6 | The word "was" at the head of the relation `was-taken-on` is read as a word of its own, so that every question that contains "was" finds that relation. |
| 7 | A replaced decision is offered as a choice. |
| 8 | A name is offered in small letters, "haoua", and not as the knowledge writes it. |
| 9 | A step that serves a replaced decision does not say what replaced it. |

On {{n:faults.day}}, each of Aicha's {{n:faults.caught}} deliberate faults was applied alone, and a guard noticed every one, these nine among them.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha |
|---|---|---|
| Writing a decision | The team writes it once, as a document in its own words. | The team writes it twice: as facts, and as a record. |
| The plan | A tool of tasks gives each task a date, an order and comments. | A step has a decision, a person and a mark: to do, or done. |
| A long record | A coding model reads a whole document and explains its reasons in its own words. | The agent quotes one passage, found by the words of the question, and each word counts the same. A common word weighs as much as the word that names the subject. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| A replaced decision | It is said after the one in force, with what replaced it, in every answer. |
| A step | It is written after a yes, with who said it and when, and never for a decision that no longer holds. |
| An answer | It names its fact, its file and its line, or its record and its line. |

## What is built, what is designed

A project's decisions are written as facts, with their day and the people who took them, and each one has a record in the team's words. The facts of the design carry their decision as source. The law `retires` puts a replaced decision after the one in force, says what replaced it, and lets its record answer only when no record in force does. The plan is two acts, "plan a step" and "mark a step done", and the agent answers what is next and what is done. Aicha's own rulings are kept in a folder of the same kind.

One thing is designed, which means that its plan is written and its code is not: an act that says who may do it, read from the knowledge, as chapter 18 presented it. In the price board, such an act would let the folder say who may mark a step done.

Next comes a change in the way a passage is chosen. The words of a question will be ranked by how rare they are, so that the word that names the subject weighs more than a common word. This change alters answers in every folder, so it is a stage of its own.

## Try it yourself

You need the download of Aicha, whose address is in the introduction, and the folder `market` that it contains. Open a command window in the folder of your download: in the File Explorer of Windows, open that folder, type `cmd` in the address bar at the top, and press Enter. Suppose that the market took two decisions about the day on which it closes, and that the second replaced the first.

1. Copy the folder `market`, with everything in it, and name the copy `decisions`. You work in the copy, so that the market stays as the other chapters print it.
2. In the copy, open `knowledge\market.zknw` with a program for plain text, such as Notepad. Under `ontology`, after the line `costs | unique`, add the line `replaces | retires`.
3. Under `facts`, after the line `the market | closes-on | friday`, add these three facts.

```
    decision 1 | is-about | the closing day
    decision 2 | is-about | the closing day
    decision 2 | replaces | decision 1
```

4. Under `provenance`, add one line after the line that is already there, and save the file. A line of provenance has six parts: the three parts of a fact, then the words `source` and `text`, written as they are, then the place where the fact comes from. Here the fact is the day on which the market closes, and it comes from decision 1.

```
    the market | closes-on | friday | source | text | decision 1
```

5. Type `aicha check decisions`, and read its last line, which must say that the folder is accepted. Then type `aicha ask decisions "What is decision 1 about?"`. Before you read the answer, say where the words "decision 2 replaces decision 1" will appear.
6. Now type `aicha ask decisions "When does the market close?"`, and read the line under `why:`.

The first answer says that decision 1 is about the closing day, and that decision 2 replaces decision 1. The second answer gives the day, friday, with the source `decision 1`, and it says nothing of decision 2.

This is real, and it is unfinished. The law `retires` acts on the names that `replaces` points to: decision 1 itself, the facts about it, and its record. A fact whose source is decision 1 is another fact, and Aicha does not read its source against the law. The price board avoids this case through the law `unique`. The board keeps its prices for one length of time, so the fact of decision 3 and the fact of decision 5 cannot both be written in the file. The file contains only the one whose source is decision 5.

Two repairs are possible. The first is in your folder: change the fact to the day that decision 2 chose, with the source `decision 2`. The second would be in Aicha: a fact whose source is a replaced decision would say what replaced it, as a fact about the decision already does. Which would you choose? And with the second, what exact sentence should the agent say about Friday?

In this chapter, two yeses changed the answers of two golden questions, and you saw it only when the golden questions were asked again. The next chapter shows a change through everything that it affects, each golden question and each answer that the agent knows, before the change is written.
