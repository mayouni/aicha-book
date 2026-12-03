---
id: change-affects
part: 7
number: 29
title: "What a change affects"
subject: change
stage:
  built: "a command, `reaches`, that compares an Aicha folder with a changed copy of it and prints what the change writes, every golden question and every known answer that the change moves, a count of each, and a last line that says which repair fits; its exit code, 0, 1 or 2; nothing written by the command, not even a transcript; the same command offered to a coding model as a tool"
  designed: "a change given to the program as one small step with its description, such as 'decision 6 replaces decision 5', which the program shows through what it affects before any file is changed"
  next: "a team of another organisation that runs the command before each change of its folder, and says which answer the command showed that the team had not thought of"
status: draft
research: research/ch29.md
---

A change, in this chapter, is an edit to the files of an Aicha folder: a fact added or taken out, a decision written down, a sentence of a text reworded. A fact is one short sentence of what the folder knows. In this chapter I take the folder of a small software project, the price board. The price board is an invented project, the price list of a market shown on the phone of the market's keeper, and its cache is the list of prices that the phone keeps for a time. Three of the project's decisions are about that cache: decision 5 replaced decision 3, and the new decision of this chapter, decision 6, replaces decision 5. Aicha, the AI agent of this book, is one program and one folder: here the program reads the price board's folder, and the agent that answers from it is called Sana, the name that the project's team gave it in the persona of the folder. The change is made in a copy of the folder, and one command of Aicha shows everything that the change affects. After reading that answer, the programmer puts the copy in the folder's place, or throws the copy away: that step is a move of files, done as with any other folder, and no command of Aicha does it.

We read the command's answer together, in three parts: what the change writes, the golden questions that it moves, and the other answers of the agent that it moves. A golden question is a question written in advance, with the exact answer that it must get. Can a change move an answer that it never names? The third part answers that question, and at the end we see what the programmer does with the command's answer.

## What is usually done

Programmers change their programs many times a day, and they have a habit for it. Before a change is kept, they look at the difference between the old text and the new one: the lines taken out and the lines added, one under the other. Programmers call this difference a diff, and a second programmer often reads it before the change is accepted. A diff shows what a change writes, line by line. It does not show what the change does to the parts of the program that it leaves untouched.

For that, programmers write tests. A test is a small program that runs one part of the program and compares what it gives with what is expected. Programmers run their tests after the change is written, and each test checks only what its author thought of. An editor is the program in which a programmer types a program, and some editors can list every place where a name is used, so that a programmer sees who uses a name before changing it.

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text, and an AI agent is a program that answers and acts for people. This industry now offers coding models, which are AI models that write code, the text of a program. A coding model changes many files in a few minutes. The programmer then receives a diff of several hundred lines that no person wrote, and either reads it all, or runs the tests and trusts them.

## The principle of this chapter

**A change is shown through everything it affects, each golden question and each answer the agent knows, before it is written.**

The owners of the folder wrote its golden questions, which are kept in the part of the folder named `goldens/`. The answers that the agent knows are many more, and this chapter calls each of them a known answer. Aicha keeps what a folder knows as facts, and a fact links a name, such as "the price board", to a name or a value, such as "one market day", through a relation, such as `keeps-prices-for`. A known answer is what the agent says of one name along one relation, read from either side of the relation: what the price board keeps its prices for, or what keeps its prices for one market day. The program finds these answers itself, in the folder's facts.

"Before it is written" means that the change is made in a copy, and the folder receives the change only after the verdict. A verdict is the decision of a judge, and here it comes from the command of this chapter, a program that is not a model, which compares the folder with its copy. Until the folder receives the change, it answers as it always did, and the copy can still be thrown away.

AYOUNI is the press that publishes this book, and Refinement-Oriented Programming is another of its books, about judging each change to a program by everything that it causes, before the change is applied. That book treats whole programs. This chapter shows the same idea at the size of one Aicha folder, with a command that you can run.

## A project and its new decision

The folder `lessons/priceboard` holds the price board's project, and chapter 28 presented it. The market is the market of Zindara Village, and the board is a page that shows its prices on the phone of the market's keeper. Haoua keeps the market, and Moussa writes the program of the board. Each of their decisions is a text of the folder. What each decision settles is also written as facts, which are sentences of three parts: a name, a relation that links it to something, and a name or a value, as chapter 5 showed.

Look first at the laws of this folder. A law is a rule that the program applies to every fact of one relation, and it is written beside that relation in the knowledge file. The knowledge file is the text file of the folder that holds its facts, one on each line, and its name ends with `.zknw`, the ending that marks a knowledge file. Here are the lines that hold its laws.

```file lessons/priceboard/knowledge/priceboard.zknw 3-10
```

Three laws appear in these lines. The law `unique` says that a thing has this relation once only: the price board keeps its prices for one duration, never for two. The law `transitive` says that the program follows the relation from one fact to the next. If the board page depends on the price file, and the price file depends on the keeper's phone, then the board page depends on the keeper's phone, and the program says so with no fact that states it. Chapter 6 presented these two laws.

The third law is `retires`, written beside the relation `replaces`, and chapter 28 presented it. It says that what the relation points to no longer holds. Decision 5 replaces decision 3, so decision 3 no longer holds, and each time the agent speaks of decision 3, it adds that decision 5 replaces it.

The folder also holds a plan, and a step is one piece of work that the plan says must be done. A step of this plan was written by an act, which is something that the agent does and writes after a person's yes, as chapter 18 showed. The step is in the agent's memory, the part of the folder where the agent keeps what people told it.

```file lessons/priceboard/memory/told.zknw 6-9
```

Moussa planned the closing-time cache, for decision 5, and the step is still to do. Decision 5 says that the phone keeps its list of prices, the cache, until the market closes.

Now Haoua and Moussa take a new decision. Here is its text.

```file lessons/priceboard-change/texts/decision-6-cache-seven-days.md 1-5
```

The change is made in a copy of the folder, as the principle of this chapter says. A copy of a folder is a second folder that holds the same files, made by copying the first one whole, and until the verdict the folder that people ask stays as it was. This copy is `lessons/priceboard-change`. It holds the text above, and these four lines of its knowledge file.

```file lessons/priceboard-change/knowledge/priceboard.zknw 25-28
```

Decision 6 is about the cache, and it replaces decision 5. Line 18 of the same file changed too: the price board now keeps its prices for seven days, where it kept them for one market day. The golden questions of the copy were left exactly as they were.

Before you read on, make a guess. Which answers of the agent will this change affect? Write down the questions whose answers will move.

## What the change writes

The command is `reaches`. It takes the folder first, then its changed copy. Near its end, one line counts what the change moves: the golden questions whose answer moved, among all the golden questions, and the known answers that moved, among all the known answers that the program compared.

::: plate What the change writes, and the last line
```aicha
> aicha reaches lessons/priceboard lessons/priceboard-change
Sana · priceboard
The folder:       lessons/priceboard
Its changed copy: lessons/priceboard-change
What the change writes (+ added, - taken out, ~ reworded):
  - the price board | keeps-prices-for | one market day   (knowledge/priceboard.zknw, line 18)
  + the price board | keeps-prices-for | seven days   (knowledge/priceboard.zknw, line 18)
  + decision 6 | is-about | the cache   (knowledge/priceboard.zknw, line 27)
  + decision 6 | replaces | decision 5   (knowledge/priceboard.zknw, line 28)
  + decision 6 | was-taken-on | 1 December 2026   (knowledge/priceboard.zknw, line 34)
  + decision 6 | was-decided-by | Haoua   (knowledge/priceboard.zknw, line 42)
  + decision 6 | was-decided-by | Moussa   (knowledge/priceboard.zknw, line 43)
  + decision 6 | is-a | decision   (knowledge/priceboard.zknw, line 49)
  + text: texts/decision-6-cache-seven-days.md, line 3: Taken on 1 December 2026 by Haoua and Moussa.
  + text: texts/decision-6-cache-seven-days.md, line 5: The phone keeps the list of prices for seven days, ...
…
The change moves 4 golden questions of 10, and 23 known answers of 79.
The copy answers 4 golden questions differently from the answers written in its goldens/: if the change is right, write the new answers there; if it is not, change the knowledge again.
exit: 1
```
In words: The program compares the price board's folder with its changed copy. It lists each fact and each passage of text that the change adds or takes out, with its place, then counts what the change moves, four golden questions and twenty-three known answers, and says which repair fits.
:::

Read it from the top. The first line gives the name of the agent and its domain, which is the subject that the folder covers: the team named its agent Sana, and its domain is `priceboard`, the price board. The next two lines name the folder and its changed copy.

Then comes the first list: what the change writes. A sign begins each line. The sign `+` marks what the copy adds, and the sign `-` marks what it takes out. A fact that is replaced appears twice: line 18 lost "one market day", and it gained "seven days". Each line ends with its file and its line, in the copy for what is added and in the folder for what is taken out. Below the two lines of line 18, six lines begin with decision 6, and each is a fact about it: what it is about, what it replaces, its day, the two people who took it, and its kind. Then come two passages of the new text, each shown by ten words at most. A passage is a part of a text, here one paragraph, as chapter 10 showed. A third sign, `~`, marks a passage reworded in place, and this change has none.

The line made of the sign `…` alone marks lines left out of this page: the next two sections print them.

So far, this list is a diff, and a programmer would recognise it. The last two lines say more. The change moves four golden questions out of ten, and 23 known answers out of 79. The last line says what the program cannot decide alone: four golden questions now get another answer than the one written for them, and either the change or those answers must be corrected. The number after `exit:` is the exit code: the number that a command ends with, which another program reads. It is 0 when the command did its work, 1 when an answer differs from what a golden question writes or when the agent has no answer, and 2 when the folder or the call is refused. A later section shows the three values for this command.

## The golden questions it moves

Which four questions moved, and was your guess right? We run the same command again, and this time we keep its second list.

::: plate The golden questions that the change moves
```aicha
> aicha reaches lessons/priceboard lessons/priceboard-change
…
The golden questions it moves (the questions of goldens/, each with the answer written for it):
  [DIFFERENT] What did we decide about the cache?   (goldens/priceboard.txt, line 2)
       before: Decision 5 is about the cache. Decision 3 is about the cache, and decision 5 replaces decision 3.
       after:  Decision 6 is about the cache. Decision 3 is about the cache, and decision 5 replaces decision 3. Decision 5 is about the cache, and decision 6 replaces decision 5.
       written: Decision 5 is about the cache. Decision 3 is about the cache, and decision 5 replaces decision 3.
  [DIFFERENT] How long does the price board keep the prices?   (goldens/priceboard.txt, line 14)
       before: The price board keeps prices for one market day.
       after:  The price board keeps prices for seven days.
       written: The price board keeps prices for one market day.
  [DIFFERENT] How long does the phone keep the prices?   (goldens/priceboard.txt, line 17)
       before: I found this in "Decision 5: the phone keeps the prices for one market day" (texts/decision-5-cache-market-day.md, line 5): …
       after:  I found this in "Decision 6: the phone keeps the prices for seven days" (texts/decision-6-cache-seven-days.md, line 5): …
       written: I found this in "Decision 5: the phone keeps the prices for one market day" (texts/decision-5-cache-market-day.md, line 5): …
  [DIFFERENT] What is the weather today?   (goldens/priceboard.txt, line 23)
       before: That is outside the 'priceboard' domain (I know 29 names and 15 relations).
       after:  That is outside the 'priceboard' domain (I know 31 names and 15 relations).
       written: That is outside the 'priceboard' domain (I know 29 names and 15 relations).
…
exit: 1
```
In words: The program lists the four golden questions whose answer moves. Under each one, it prints the folder's answer, the copy's answer, and the answer written in the copy's golden questions, which is still the old one.
:::

Each question is printed with its place in the file of golden questions, and with three answers under it.

| The line | What it holds |
|---|---|
| `before:` | What the folder answers today |
| `after:` | What the copy answers |
| `written:` | The answer written for this question in the copy's `goldens/` |

The word in brackets, before the question, says how the copy stands with its own golden questions. Here all four say `[DIFFERENT]`: the copy answers differently from what is written. Two other words can stand in that place. `[AS WRITTEN]` marks a question whose answer moves while the copy already holds the new answer, because someone wrote it with the change. `[TAKEN OUT]` marks a question that the folder asks and that the copy no longer asks.

Now read the four questions, one at a time.

The first asks what was decided about the cache. After the change, the answer begins with decision 6, the decision in force. Then it gives decision 3 and decision 5, and after each one it says what replaced it. This is the law `retires`, now applied to decision 5, which was in force before the change. It is what the team wants.

The second asks how long the board keeps the prices: seven days, in the place of one market day. This is what decision 6 is for.

The third asks how long the phone keeps the prices. No fact gives the phone a duration, so the agent quotes the passage of a text that matches the question best, as chapter 10 showed. Before the change, the passage came from decision 5. After it, the passage comes from decision 6, because the text of a replaced decision answers only when no text in force matches the question. At the end of these three lines, the sign `…` stands for the rest of the line: the two passages, which you read above in their files.

The fourth is a surprise: the weather. It is a question outside the folder's domain, the price board, so its written answer is a refusal. But the refusal counts what the agent knows: 29 names before the change, 31 after it. Two names are new, decision 6 and its day, 1 December 2026, while "seven days" took the place of "one market day" and left the count as it was: 29 and 2 make 31. This question therefore moves with every change that adds a name, although its answer is still the same refusal.

Six questions did not move. One of them is "What is next?", which the copy still answers with "The closing-time cache is marked to do." No golden question sees that this step serves a decision that no longer holds.

## The known answers it moves

A golden question checks what its owner thought of. The third list, the known answers, checks the rest. For every fact of the folder and of the copy, the program asks two questions of its own, one from each side of the fact. From the side of the name: what does the agent say of the price board, along the relation `keeps-prices-for`? From the side of the value: what does the agent say of "one market day", along the same relation? The program asks each question once, of the folder and of the copy, even when several facts give the same question, and it prints those whose answer moved. Here it asked 79 questions, as the count of the first run said, and the count depends on the facts of the two folders compared.

::: plate The answers of the agent that the change moves
```aicha
> aicha reaches lessons/priceboard lessons/priceboard-change
…
The known answers it moves (what the agent says of one name along one relation, from either side):
  [MOVES] the price board keeps prices for ...
       before: The price board keeps prices for one market day.
       after:  The price board keeps prices for seven days.
  [MOVES] ... keeps prices for one market day
       before: The price board keeps prices for one market day.
       after:  (the agent says nothing of it)
…
  [MOVES] decision 5 replaces ...
       before: Decision 5 replaces decision 3.
       after:  Decision 5 replaces decision 3, and decision 6 replaces decision 5.
…
  [MOVES] the closing-time cache serves ...
       before: The closing-time cache serves decision 5.
       after:  The closing-time cache serves decision 5, and decision 6 replaces decision 5.
…
  [MOVES] decision 6 is about ...
       before: (the agent says nothing of it)
       after:  Decision 6 is about the cache.
…
exit: 1
```
In words: The program lists known answers that the change moves, with the folder's answer and the copy's answer. Among them are the fact that was replaced, read from both of its sides, a fact of decision 5 that the change did not touch, the step of the plan, and a fact of the new decision.
:::

Each entry is one known answer. The program writes three dots, `...`, where the question is open: `the price board keeps prices for ...` asks what follows the relation, and `... keeps prices for one market day` asks what comes before it. Do not confuse these three dots with the sign `…` alone on a line, which marks entries left out of this page.

The first two entries are the fact that the change replaced, read from its two sides. From the side of the price board, the answer moves to seven days. From the side of "one market day", the agent now says nothing at all. Nothing here is new: the first list already showed this fact.

The third entry is different. The change did not touch the fact "decision 5 replaces decision 3": it is at line 26 in both files, with the same words. Yet its answer moved, because the agent now adds that decision 6 replaces decision 5. The reason is the law `retires`. Decision 5 is now replaced, so whenever the agent speaks of decision 5, it says what replaced it: with its day, with the people who took it, with what it is about. Each of those answers is in the full list, and most of them are among the entries left out of this page.

The fourth entry is the step of the plan. It is not in the knowledge file: it is in the agent's memory, where an act wrote it after Moussa's yes. The change never names it. The command found it because the step points at decision 5, and decision 5 is now replaced. A team that keeps the copy will read this sentence each time it asks about the step: the step was planned for a decision that no longer holds, and it needs to be looked at again.

The last entry is a new name. Before the change, the agent said nothing of decision 6.

A transitive relation affects answers in the same way, by following its facts. Suppose a copy that adds one fact: the price file depends on the keeper's phone. The known answer "the board page depends on ..." then moves, though that change never names the board page, because `depends-on` is transitive. You will see the same thing yourself, on the market, at the end of this chapter.

The first list had ten lines. Twenty-three answers moved, and one of them is a step of the plan.

## The copy, checked alone

The copy can also be checked alone, with the command `compile`, which chapter 7 presented. That command judges the files of one folder, builds its knowledge, and asks its golden questions.

::: plate The changed copy, compiled alone
```aicha
> aicha compile lessons/priceboard-change
…
The folder is accepted.
…
The golden questions are asked: 10, as written: 6, different: 4.
The folder does not compile: the knowledge and the golden questions disagree.
exit: 1
```
In words: The program checks the changed copy by itself. Every file is accepted, six golden questions get their written answer and four do not, and the run ends with exit code 1.
:::

The command `compile` finds the same four questions. Its last line says that the folder "does not compile", and in plain words this means that the command ends with 1, because at least one answer differs from the answer written for its golden question. That is all it can say. It judges one folder, so it does not know what the change was. It asks the golden questions only, and no golden question asks which decision the step of the plan serves, so it cannot see that the step now serves a replaced decision. The command `reaches` judges the change itself: it sets two folders side by side, and it asks every known answer of both.

## Three exit codes

The command `reaches` can end with each of the three exit codes, which this book prints after the word `exit:`. The value 1 is the one above: the copy answers a golden question differently from what is written. Here is 0.

::: plate A folder compared with itself
```aicha
> aicha reaches lessons/priceboard lessons/priceboard
…
What the change writes (+ added, - taken out, ~ reworded):
  nothing in knowledge/, memory/ or texts/: the two folders hold the same facts, laws and texts.
The golden questions it moves (the questions of goldens/, each with the answer written for it):
  none: each is answered as before.
The known answers it moves (what the agent says of one name along one relation, from either side):
  none: each is answered as before.
The change moves 0 golden questions of 10, and 0 known answers of 71.
The copy answers each of its golden questions as written.
exit: 0
```
In words: The program compares the price board's folder with itself. Nothing is written and nothing moves, each golden question gets its written answer, and the run ends with exit code 0.
:::

The simplest copy is the folder itself, and it shows the three lists when they are empty. The count of known answers is 71 here, where the first run said 79. The program takes its questions from the facts of the two folders that it compares, and it asks each question once. The facts of the price board's folder give 71 questions. In the first run, the copy's new facts gave eight more questions that no fact of the folder gives, such as "decision 6 is about ...", so the program asked 79. Here the two folders are the same folder, and only its own 71 questions are asked.

The run ends with 0 because the copy answers each of its golden questions as written. A copy whose golden questions were written again with its change ends with 0 as well. And here is 2.

::: plate A copy that was never made
```aicha
> aicha reaches lessons/priceboard lessons/priceboard-copy
The folder is refused:
  [folder-missing @ lessons/priceboard-copy] there is no such folder.
exit: 2
```
In words: The program is given a copy that does not exist. It refuses it, names the reason and the place, and the run ends with exit code 2.
:::

A copy that does not exist is refused, with its reason between brackets and its place after the sign `@`. A copy with a fault in one of its files is refused in the same way, and a refused folder is never compared.

| Exit code | What it means | What the programmer does |
|---|---|---|
| 0 | The copy answers each of its golden questions as written. | Reads the known answers that moved, then puts the copy in the folder's place. |
| 1 | The copy answers a golden question differently. | Decides whether the change is right. |
| 2 | A folder is refused. | Repairs what the refusal names, at its place. |

A coding model can call this command too, as a tool, which is a command that the model calls by itself: chapter 27 showed the five tools that Aicha offers to any coding model, and this command is one of them. The model reads the exit code, and the lines tell it where to look.

## What the programmer does next

The command wrote nothing. It read the two folders, and it answered. Now a person decides whether the change is right, and the last line of the first run names the two repairs: "if the change is right, write the new answers there; if it is not, change the knowledge again."

The command cannot choose between the two, because nothing in the folder says which answer is right. Haoua and Moussa took decision 6, and only they know whether seven days is what they meant.

Suppose that the change is right. Two kinds of work follow. The first is the four golden questions. Each line `after:` holds a new answer, and the programmer reads it, then writes it into the copy's file of golden questions, under the question whose line the command named. The second is the step of the plan. The known answer showed a step that serves a replaced decision, so the team looks at it again. Chapter 28 showed the act "plan a step", with which the team can plan a new step for decision 6. Then the command is run again, and when it ends with 0, the programmer puts the copy in the folder's place.

If the change is wrong, for example because the decision meant seven market days and not seven days, the programmer corrects the copy's knowledge file and runs the command again. The golden questions stay as they are, since they still hold the answers that the team wants.

## What I chose not to do

**I refused a change that is shown as a list of lines alone.** A diff says what a change writes. The command says it too, in its first list, and then it says what the change affects, which is what a person needs to judge it.

**I refused a command that writes into the folders it compares.** The command `reaches` reads the folder and the copy, and it writes nothing. When a person asks a folder a question with the command `ask`, the program keeps a transcript in that folder, which is a record of the questions and their answers. The command `reaches` writes no file and no answer, and not even a transcript. A person puts the copy in the place of the folder, or throws it away.

**I refused to write the new answers in the programmer's place.** The command prints each new answer after `after:`, and it leaves the file of golden questions as it is. A golden question holds the answer that the folder's owner requires. If the program wrote the new answers there itself, it would then check its work against answers that it wrote, and that check would always pass.

**I refused to let the change name what it affects.** The programmer does not list the answers that a change will move. The program finds them, through the laws and through the facts of both folders. A change that named its own effects would name only what its author thought of, and the step of the plan would be missing from that list.

**I refused to compare only what the golden questions ask.** The owners of a folder write questions about what matters to them. The known answers cover every fact of both folders, each fact from both of its sides.

## The tests behind this chapter

A guard is a small program that tests Aicha. One guard prepares several copies of the price board's folder, and it runs the command on each one. In one copy, a fact is added on a transitive relation, a passage is reworded, and the golden questions are written again with the change: the run must end with 0, and the known answer of the board page must move. In another copy, decision 6 replaces decision 5: the run must end with 1, and the step of the plan must move. The guard also compares the folder with itself, with a copy that holds no golden question, with a copy that is refused, and with a copy that does not exist. And it checks that the command wrote no transcript in any of them.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of the program on purpose, to see whether a guard notices. The program has {{n:faults.count}} deliberate faults, each noticed by a guard (on {{n:faults.day}}). Here are seven of them, each in its own broken program.

1. In the first, the folder is not read again before it answers, so that `before:` and `after:` both give the answers of the changed copy.
2. In the second, a fact that the change takes out is left out of the first list.
3. In the third, a golden question that the changed copy answers differently is not counted as different.
4. In the fourth, a known answer is read from the side of the name only.
5. In the fifth, a passage reworded in place is shown as a passage taken out.
6. In the sixth, a folder that is refused is compared all the same.
7. In the seventh, a fact that points at a replaced name does not say what replaced it.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha |
|---|---|---|
| What is read | A diff shows a change in any file, in any programming language. | The command reads two Aicha folders. Its first list shows the knowledge file, the memory and the texts. A change to the words that people use shows through the golden questions that it moves. |
| What a test can check | A programmer's test can check anything that a program does: a screen, a delay, a message sent. | The known answers follow the facts, one name along one relation at a time. An answer that quotes a passage of a text is checked when a golden question asks it. |
| A test that holds through a change | A programmer's test can look for a few words in an answer. | A golden question compares the whole answer, so the question on the weather moves with every new name. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The moment | What a change affects is shown before the programmer puts the copy in the folder's place. |
| What is found | Answers that the change never names are found, through a law or along a transitive relation. |
| The repair | The last line says which repair fits, and the exit code says it to a program. |

## What is built, what is designed

The command `reaches` is built, with its three lists, its counts, its last line and its three exit codes. It writes nothing. A coding model can call it as a tool, as chapter 27 showed.

One thing is designed, which means that its plan is written and that it is not built. Today, a person or a coding model makes the change in a copy, and the command compares the two folders. In the design, you give the change to the program as one small step with its description, such as "decision 6 replaces decision 5". The program then shows what the step affects, before any file is changed. The command of this chapter already computes what such a step affects; the design adds the step itself.

## Try it yourself

You need the download of Aicha, from the Aicha site, at `https://mayouni.github.io/aicha-site/`: it holds the program, with the command `reaches`, and the folder `market`, an invented village market whose agent is named Kadi. Open a command window, the window in which you type commands, in the folder where you unpacked the download.

1. Copy the folder `market`, with everything in it, and name the copy `market-change`.
2. In the copy, open `knowledge\market.zknw` with a program for plain text, such as Notepad. Line 27 holds the fact `the market | closes-on | friday`, the day on which the market closes. Change `friday` into `sunday`, and save the file.
3. Before you run anything, answer: which golden question will move? Then type `aicha reaches market market-change`, and read the three lists and the exit code.

No golden question moves, because none of the market's golden questions asks the day on which the market closes. But the known answers show the change: the market now closes on Sunday. And the exit code is 0, because the exit code counts the golden questions only, and the known answers are printed for a person to read.

4. Put `friday` back. Under line 10, add the line `zindara village | is-part-of | the river valley`, save, and run the command again. Your new fact names Zindara Village and the river valley. Look for the known answers that moved, whose question names neither of them: you will find the market and its three stalls. Line 4 of the file gives the reason: `is-part-of` is transitive. The weather question moves too, as it did for the price board, because your fact adds a name, and this run ends with 1.

This part of the program is unfinished: the exit code counts the golden questions, and not the known answers. The rule for the known answers is left to you. Should a known answer that moves change the exit code? Every change that adds or replaces a fact moves at least the known answers of that fact, so a rule that gave 1 for every known answer that moves would give 1 for almost every change, and a program would learn nothing from it. Write in one sentence the rule that you would choose. Perhaps a known answer should count when the change does not name it. Then test your rule on your two runs: what does it say of the closing day, and what of the three stalls?

In this chapter one programmer read one change, and the next chapter is about a programmer and the sessions of a coding model that work together with Takamba, a way of working kept in files.
