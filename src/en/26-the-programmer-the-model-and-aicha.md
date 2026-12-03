---
id: programmer-model-aicha
part: 7
number: 26
title: "The programmer, the model and Aicha"
subject: acts of programming
stage:
  built: "eight acts of programming, from saying what to build to shipping and running, each with the programmer who decides, the coding model that proposes and writes, and a tool that is not a model; a project's decisions kept as facts in an Aicha folder, with an agent that answers from them and takes no decision; golden questions that judge that folder, with an exit code that another program reads"
  designed: "a hook inside the coding program, kept with Takamba, that asks for Aicha's checks when a session says that its work is done"
  next: "a programmer of another organisation who keeps a real project in an Aicha folder beside a coding model, and says which of the eight acts was slow"
status: draft
research: research/ch26.md
---

The acts of programming are the pieces of work that turn an idea into a program that runs, and in this chapter I give each act its owner. Programming is the writing of programs, and a programmer is a person who writes them. Today a programmer often works with a coding model, which is an AI model that writes code, the text of a program: an AI model is a program that learned its behaviour from a very large amount of text. In this part of the book, the programmer also works with Aicha, the AI agent of this book. Aicha is one program and one folder: the program reads the text files of a folder, and the agent is what answers questions from those files. In this chapter the folder holds a small invented project, the price board, a page that shows the prices of a market on a phone. The team of that project gave its agent a name, Sana, in the persona of the folder, which is the file that gives the agent its name and its tone. Chapter 18 used the word "act" for something that the agent does after a yes, and here an act of programming is one piece of a programmer's work. So three take part in the work, and here is my question to you: when a coding model has changed a program, which of the three should say that the work is done? I take a small project, let a program judge it, and then read the eight acts of programming from what the runs show.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. Programmers today write programs with AI models in two ways.

In the first way, the programmer still writes the program line by line. An AI model completes a line, proposes the next ones, and explains an error. The programmer has read every line of the program.

In the second way, the programmer describes what is wanted in a few sentences, and a coding model writes the whole program. The programmer runs the program, and keeps it if it behaves as wanted on the few tries that the programmer makes. The AI industry calls this way vibe coding, and chapter 22 presented it. The English word "vibe" means a feeling or an impression, and the name says that the programmer judges the program by the impression that it gives when it runs, not by reading its code. It is fast, and programmers use it to make a prototype, which is a first version made to try an idea.

The AI industry now gives its coding models a larger share of the work. A coding model reads the files of a project, changes several of them, runs the program, and reports what it did. At the end, the coding model itself says that the work is done.

The second way has four costs, and programmers see them only later.

1. Nobody read the program: the coding model wrote it, and the programmer only ran it.
2. The coding model invents names. A library is a collection of ready-made pieces of program, and each piece has a name. When the model uses a library that it has seen little of, it writes names that sound right and that the library does not contain.
3. A change made by the coding model is hard to review, which means hard to read before it is accepted. The programmer receives it as the difference between two texts, hundreds of lines at a time, and wrote none of them.
4. The decisions that shaped the program are written nowhere, and the coding model that did the work is the one that says whether it is right.

## The principle of this chapter

**Each act of programming belongs to one of three: the programmer decides, the coding model proposes and writes, and a program that is not a model judges the result.**

In this part of the book, "the programmer" means the people who are responsible for a program and who say what it must do. The coding model writes quickly, and it can be wrong without knowing it. So the result is judged by a third party: a program that is not a model, which computes its verdict from files. A verdict is the decision of a judge, and here it says whether the result is accepted, with the reason. Aicha is such a program, and so are the checkers of Softanza. Softanza is a set of tools for building software, and Aicha is used without it, as chapter 4 shows. A checker is a program that reads a file, and accepts it or refuses it. In each act, each of the three does its own part, and the coding model never gives the verdict on its own work.

## A project kept in a folder

To see the three at work, take a small software project: the price board of the market of Zindara Village. This market is an invented village market, with stalls such as a bakery and a spice stall, and the earlier chapters of this book put many of their questions to its agent. The price board is a program that shows the prices of the day on the phone of the market's keeper. The keeper is Haoua, the person who runs the market, and the board is made for her by Moussa, its programmer. The project, its two people and its decisions are invented for this book. Its folder, which is the place on a computer that holds its files, is `lessons/priceboard`.

The team writes each decision as a short text, in a file of its own, and here is the fifth decision, whole.

```file lessons/priceboard/texts/decision-5-cache-market-day.md
```

The decision is about the cache. A cache is a copy of some data that a program keeps on the computer where it runs, so that it does not fetch the same data again. Here the phone keeps a copy of the list of prices. Decision 3 had said twenty-four hours, and decision 5 says until the market closes. The text gives the people who decided, the day, the reason, and what the decision means for the code.

The same decisions are also written as facts, in the same folder. It is an Aicha folder, which means a folder that holds the files of one agent: the facts that it knows, the texts that it quotes, its golden questions, and its own file, `aicha.zpia`, which says who the agent is, what it answers and what it refuses. A golden question is a question written in advance, with the exact answer that it must get. A fact is a sentence of three parts, separated by bars: a name, a relation, and a name or a value, as chapter 5 showed. The facts are kept in the knowledge file of the folder, `knowledge/priceboard.zknw`, and the ending `.zknw` of its name marks a knowledge file. It is a text file that lists the relations, then the facts, one on each line.

One of these facts is `decision 5 | replaces | decision 3`, and its relation, `replaces`, carries a law. A law is a rule that the program applies to every fact of one relation, and it is written beside that relation in the knowledge file. This law is named `retires`: a decision that another one replaces no longer holds, so the agent never gives it as if it still held, and it says what replaced it each time that it names it. Chapter 28 asks Sana, the agent of this folder, what the team decided about the cache, then reads its answer line by line.

Who decided that decision 5 replaces decision 3? Haoua and Moussa did, on 20 November 2026, as its text says. Sana did not, and it cannot. Here are the last lines of the agent's file, `aicha.zpia`, which list what the agent refuses to do.

```file lessons/priceboard/aicha.zpia 9-12
```

The agent writes no code, changes no decision, and takes no decision in the place of the team. So the folder keeps what the people decided, and the agent answers from what they wrote. This is the first of the three parts, kept in files: the programmer decides.

## Who says the work is done

The team has written five decisions, as texts and as facts. Before you read on, choose who should say that the folder is right: Moussa, a coding model that he asked, or a program that compares the folder with what the team expects.

The team wrote down what its folder must answer, as golden questions. Programmers call a result golden when it was written in advance and is known to be right, so that every new result is compared with it. The first line of the team's file of golden questions calls these questions the project's acceptance: what must be true before the work is accepted. The command `goldens` asks each question, and it compares the answer with the written one, character by character; a command is the word, after the name of the program, that says what the program must do.

::: plate The project's own questions, asked by a program
```aicha
> aicha goldens lessons/priceboard
  [AS WRITTEN] What did we decide about the cache?
  [AS WRITTEN] When was decision 3 taken?
  [AS WRITTEN] Who took decision 4?
  [AS WRITTEN] Does the price board work without the network?
  [AS WRITTEN] How long does the price board keep the prices?
  [AS WRITTEN] How long does the phone keep the prices?
  [AS WRITTEN] What does the board page depend on?
  [AS WRITTEN] What is the weather today?
  [AS WRITTEN] What is next?
  [AS WRITTEN] Which steps serve decision 3?
Golden questions: 10, as written: 10, different: 0
exit: 0
```
In words: The program asks the ten golden questions of the price board. Each one gets the answer that the team wrote, and the run ends with exit code 0.
:::

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command, and the place of the folder. Each of the next ten lines gives a verdict on one question, and `[AS WRITTEN]` means that the folder gave the answer that the team wrote. The line after them counts the verdicts: ten questions, ten as written, none different.

The last line, `exit: 0`, gives the exit code: the number that a command ends with, which another program reads. It is 0 when the command did its work, 1 when an answer differs from what a golden question writes or when the agent has no answer, and 2 when the folder or the call is refused. Here 0 says that the folder gives every answer that the team expects.

One question, on the weather, is outside the subject of the folder. Its written answer is the sentence that the agent gives to such a question: it says that the question is outside its subject, and it counts the names and the relations that the folder knows.

So the verdict came from a program that is not a model. It read the files, compared each answer with the one that the team wrote, and ended with a number. The price board's folder holds no AI model, so the program gives the same verdict, in the same lines, each time that it is asked.

Now the team takes a sixth decision. On 1 December 2026, Haoua and Moussa decide that the phone will keep the prices for seven days, so that a keeper who misses a market day still sees the last prices. Someone writes decision 6, as a new text and new facts: Moussa, or a coding model that Moussa asked. The change is made in a copy, and the folder receives the change only after the verdict. The golden questions of the copy are left as they were, and the same command, given the copy, ends with 1: four of the ten questions now get another answer, such as seven days where one market day was written. Chapter 29 shows that change, and it reads the four questions one by one.

Which answer is right, one market day or seven days? The program does not know, and it does not choose. If decision 6 is what Haoua and Moussa want, they write the new answers into their golden questions, and the next run ends with 0. If it is not, the facts go back to decision 5. That choice is the programmer's.

So the three parts are in place, and the one that says the work is done is the third: a program that is not a model. The people decided, and their decisions are facts with a source. Someone wrote the change, and if a coding model wrote it, the model proposed it. A program that is not a model judged the change, and it would have judged it in the same way whoever had written it.

## Eight acts, read from the runs

What did the run of `goldens`, and the change after it, show of the work of programming? Read them again, and you find that each part of them belongs to one act. The table below holds the five acts that the runs showed, each with its number in the list of eight acts that follows the table. Acts 4, 7 and 8 are outside these runs, and the paragraph under the table says where this book shows each of them.

| What the runs showed | The act |
|---|---|
| The golden questions, written in advance: what the folder must answer | 1. Say what to build |
| Seven questions on decisions and on the design, such as the cache and who took decision 4 | 2. Design |
| "What is next?" and "Which steps serve decision 3?" | 3. Plan |
| The run of `goldens`, which ends with its exit code | 5. Check |
| Decision 6, written into a copy and judged by the same command | 6. Refine |

Three acts are outside these runs. The fourth, write, is the part of the coding model, and chapter 27 shows the help that a program gives it. The seventh, hand over, is the exercise at the end of this chapter. The eighth, ship and run, brings the program to the people who use it. Here are the eight acts, in the order in which a project usually meets them.

1. **Say what to build**: describe the program that is wanted, and what it must answer or do.
2. **Design**: choose how the program will work, such as where the prices are kept, and for how long.
3. **Plan**: cut the work into steps, and say who does each step.
4. **Write**: write the code.
5. **Check**: verify that what was written is correct.
6. **Refine**: improve the program by small changes, one at a time.
7. **Hand over**: pass a piece of work to the next person, or to the next coding model.
8. **Ship and run**: deliver the program to the people who will use it, and keep it working.

In each act, a program that is not a model judges the work or keeps it. Some of these programs are parts of Aicha, and the others are tools of Softanza. Here is what each of these tools does.

- The door of the Softanza library is a small program that answers an AI agent's questions about the names that the library holds, and runs the library's examples. I call it the door because it is the way in to the library for an AI agent.
- Zayn is a small language for the screens of a program: a file says what a person does on a page, and Zayn's checker compares that file with numbered rules before the page is drawn.
- Prosa is a small language for the texts that an organisation publishes: the organisation writes its style in a file, and Prosa's checker refuses each sentence that breaks that style.
- Minwel is a small language for lessons: a file says who a lesson is for and what its readers will be able to do, and Minwel's checker compares the lesson with rules that come from what is known about learning.
- Takamba is a set of rules and files that one programmer and the sessions of coding models follow to work on one project, and it keeps a record of each piece of work.
- Harobanda is the operating system of Softanza, which means the program that runs a whole computer: everything that the computer holds and may do is written in one short file, which a checker reads.
- The Foundry is the part of Softanza that delivers a group of agents, watches over them while they work, and keeps a record of what they do.

A row of the table below gives the act, what the programmer does in it, what the coding model does, the program that is not a model and that judges or keeps the work, and the chapter of this book about it. In row 2, for example, the programmer decides the design, the coding model proposes one, and Aicha keeps each decision as facts.

| The act | The programmer | The coding model | A program that is not a model | Chapter |
|---|---|---|---|---|
| 1. Say what to build | Decides | Drafts the description | Aicha checks the folder; golden questions say what it must answer | 23 |
| 2. Design | Decides | Proposes | Aicha keeps each decision as facts, with who and when | 28 |
| 3. Plan | Says yes to each step | Proposes the steps | Aicha writes a step after a yes, and offers only decisions that hold today | 28 |
| 4. Write | Reads the code | Writes the code | The door of the Softanza library gives the names that exist and runs examples | 27 |
| 5. Check | Reads the verdict | Repairs what is refused | Aicha's checks end with an exit code; Zayn, Prosa and Minwel check screens, texts and lessons | 20 and 27 |
| 6. Refine | Decides | Proposes the change | Aicha shows what a change made in a copy moves, before the folder receives the change | 29 |
| 7. Hand over | Decides who takes the work | Starts from what was left | Aicha answers what was decided; Takamba records each piece of work | 28 and 30 |
| 8. Ship and run | Approves | No part | A folder that fails its check answers nobody; Harobanda describes the computer; the Foundry delivers the agents | 20 and 32 |

In which column is the verdict on the coding model's work? Look down each column for the answer. The column of the programmer holds a decision in each row, or a reading that comes before one. The column of the coding model holds the verbs to draft, to propose, to write, to repair and to start, and its last row has no part, because a program reaches the people who use it when the programmer approves. The fourth column holds no tool that judges with an AI model. So no row gives the coding model the verdict on its own work.

Aicha works without any of the tools of Softanza. Alone, it keeps a project's decisions and its plan, judges the folder against its golden questions, and shows what a change moves. Softanza adds real names and examples for a program written with its library, checkers for screens, texts and lessons, a record for a team, and a way to deliver many agents.

## Five changes in your work

What changes for you, then, if you program in this way? Your work changes in five ways, and the table gives each one with the place where this book shows it.

| | The usual work | The work with Aicha | Where this book shows it |
|---|---|---|---|
| 1 | You write a program that computes each answer. | You write what the organisation knows, as facts of three parts in a text file, and the program finds the answers. | Part II |
| 2 | You write one condition after another: if this is true, do that. | You state a rule once, as a law on a relation or as a golden question. | Chapters 6 and 7 |
| 3 | The decisions of the project are kept in messages, and in the memory of the people who took them. | Each decision has a text and a few facts, with who took it and when. | Chapter 28 |
| 4 | The coding model says that the work is done. | A program that is not a model says it, with an exit code. | Chapter 27 |
| 5 | You review a change as the difference between two texts. | The change is made in a copy, and the folder receives the change only after the verdict. | Chapter 29 |

The price board showed the last three changes in this chapter. Decision 5 has a text, a day and the names of the people who took it. The word "done" was the number 0, given by a program after it asked the golden questions. And decision 6 was written into a copy, and the folder receives the change only after the verdict; chapter 29 shows everything that this change affects before the folder receives it.

The first change has a name among programmers: knowledge engineering. It is the work of writing down what an organisation knows, in a form that a program can use. The price board shows it twice: its decision 2 puts every price in one file of facts, and the team writes its own decisions in the same form.

The second change has two kinds of rule. A law, such as "a product has one price", is stated once beside its relation, and the program applies it to every fact of that relation, as chapter 6 showed. A golden question is written once, and the program asks it at every check, as the run of `goldens` did.

So five things changed: what you write, how you state a rule, where a decision is written, who says "done", and how a change is seen. Your own part did not change, because you still design and you still decide.

## What I chose not to do

**I refused to let the coding model judge its own work.** A model that wrote a change and then says that the change is right has judged itself. The verdict comes from a program that reads the files, and it is the same whoever wrote the change.

**I refused an agent that decides in the place of the team.** Sana's file says it: the agent changes no decision and takes none. A decision carries the names of the people who took it and its day, in a text that the team wrote.

**I refused to make Aicha a coding model.** Aicha writes no code. It keeps the decisions, answers from them and judges the folder, and the code is written by the programmer, or by the coding model that the programmer chose.

**I refused a judge whose verdict can change from one run to the next.** The program compares each answer with the written one, character by character, and no AI model takes part in that comparison. The price board's folder holds no model at all, and it gets the same verdict each time that it is asked.

**I refused to remove a replaced decision.** Decision 3 stays in the folder, and every answer that names it says what replaced it. A person who joins the team later can follow each decision back to the one that it replaced.

## The tests behind this chapter

A guard is a small program that tests Aicha, and an assertion is one comparison that a guard makes. Three guards hold what this chapter shows of the program. The guard of questions asks the price board's folder, and it verifies that an answer gives the decision that holds today first, and the replaced decision with what replaced it. The guard of the commands runs `goldens` as a person does, on a folder whose answers agree with its golden questions and on one whose answers differ, and it compares the printed lines and the exit code. The guard of the conversation writes a step of the plan in a copy of the folder, and it verifies that a replaced decision is not offered. Together, the guards of the program make {{n:guards.assertions}} assertions.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. The program has {{n:faults.count}} deliberate faults, each noticed by a guard (on {{n:faults.day}}), and here are seven of them, each applied alone to its own copy.

1. In the first copy, the command `goldens` says that every golden question got its written answer.
2. In the second copy, the command `compile` accepts a folder whose answers differ from its golden questions. This command judges each file of a folder, then asks its golden questions, and it accepts the folder only when every answer is the written one.
3. In the third copy, the check of a refused folder ends with exit code 0.
4. In the fourth copy, the replaced decision comes first in an answer.
5. In the fifth copy, an answer about decision 3 does not say that decision 5 replaces it.
6. In the sixth copy, the text of a replaced decision is quoted before the text of the decision that holds today.
7. In the seventh copy, a replaced decision is offered as a choice when a step of the plan is written.

The golden questions of the price board are tests of the project itself: the command `compile` asks them each time that it judges the folder. And chapter 27 gives a measure, named M1, of coding models that built and changed Aicha folders with Aicha's checks and without them.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Programming with Aicha |
|---|---|---|
| The first hour | A programmer and a coding model have a program that runs before any decision is written down. | The first hour is spent writing decisions and golden questions. |
| What is judged | A coding model writes the code, runs it and tests it, in one piece of work. | Aicha judges the folder: the decisions, the facts and the golden questions. The code of a program is judged by the tests that its programmers write for it. |
| A change | The coding model changes the program, and the work continues. | A change whose answers differ waits for a person, who decides which answer is right. |

And here is where programming with Aicha does more.

| | Programming with Aicha |
|---|---|
| The word "done" | It comes from a program that is not a model, as a number. |
| The decisions | Each one has a text, a day and the names of the people who took it, and a replaced decision is not given as if it still held. |
| A change | What it does to each golden question is printed before anyone accepts it. |

## What is built, what is designed

Each act of the table has a tool that is built, in Aicha or in Softanza. What the runs of this chapter show is built: a project's decisions kept as facts in an Aicha folder, an agent that answers from them and takes no decision, and golden questions that judge the folder with an exit code that another program reads.

Chapter 30 shows two more tools that are built, for a programmer and the sessions of a coding model that work with Takamba, a way of working kept in files. Aicha reads the register and the memos that Takamba keeps of a team's work, and answers what was handed over, when and to whom. And a hook that git runs before each commit waits for Aicha's verdict. One thing is designed, which means that its plan is written and that it is not built: a hook inside the coding program, kept with Takamba, that asks for Aicha's checks when a session says that its work is done.

## Try it yourself

The price board's folder holds the decisions and the plan, and the seventh act, the hand-over, is the part that you add to it here. The download of Aicha, whose address is in the introduction, holds the program and the market's folder, and the price board's folder is not in it. So this exercise needs no folder and no command: read the run below, then write your answers in a text file or on a sheet of paper.

Suppose that Moussa leaves the project tomorrow, and that a coding model takes his part of the work. The coding model asks Sana what Moussa handed over.

::: plate A question on the hand-over
```aicha
> aicha ask lessons/priceboard "What did Moussa hand over?"
Sana · priceboard
Q: What did Moussa hand over?
A: I know 'moussa', and I have no fact that answers this.
not read: 'hand' and 'over'
step: no-fact
exit: 1
```
In words: Sana is asked what Moussa handed over. It knows the name, holds no fact that answers, names the two words of the question that it did not read, and the run ends with exit code 1.
:::

The line `Sana · priceboard` gives the name of the agent and the subject of its folder, and the line `A:` is its answer. Sana knows the name Moussa, and it has no fact that answers. The line `not read:` names the words of the question that the program could not read. The line `step: no-fact` means that the agent knows a name of the question, and that no fact answers it. The exit code is 1, because the agent has no answer: it is a verdict, not an error. The folder holds the decisions and the steps of the plan, and nothing in it says what passed from one person to the next.

A step of the plan, which is a different thing from the line `step:` of an answer, is one piece of work that the team planned. One step that Moussa planned is still to do: the closing-time cache, the work that makes the phone keep the prices until the market closes, as decision 5 asks. Chapter 28 shows this step, and here you suppose that Moussa hands it over to the coding model.

Your answers go into three parts of the folder: the fact into the knowledge file, a line into the lexicon, and the golden question into the file of golden questions. The lexicon is the part of the folder, the entry `lexicon/`, whose files list the words that people use, each with the relation or the name that it means. One line of the price board's lexicon is `about | decide about | decided about = is-about`. In such a line, a bar separates two wordings and means "or", so this line says: when a person writes "about", "decide about" or "decided about", read the relation `is-about`. Now write your three lines, one for each part.

1. The fact, in three parts, that records the hand-over, with a relation that you name.
2. The line of the lexicon that lets Sana read the words "hand over" as your relation, in the form of the line above.
3. A golden question for the hand-over, with its exact answer.

My own fact is `the closing-time cache | was-handed-over-by | Moussa`, with the line `hand over | handed over = was-handed-over-by` in the lexicon. With the fact among the facts of the knowledge file and the line in the lexicon of a copy of the folder, Sana answers: "The closing-time cache was handed over by Moussa."

Two questions remain for you. My fact names who handed the step over: which fact would name who received it, and which would give the day? And when the command `compile` judges the copy, one golden question gets another answer than the written one, and it is not your new question. Before you read on, say which one it is.

For the first question, two more facts of the same form are enough. The fact `the closing-time cache | was-handed-over-to | the coding model` names who received the step. A fact with the relation `was-handed-over-on` gives the day, with the day in its third part, as `decision 5 | was-taken-on | 20 November 2026` gives the day of decision 5.

The answer to the second question is the golden question on the weather. Its written answer counts the relations that the folder knows, and your fact added one.

The next chapter gives Aicha's checks to any coding model, as tools that the model can call, so that the model asks a program that is not a model for its verdict before it says that its work is done.
