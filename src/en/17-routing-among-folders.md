---
id: routing-among-folders
part: 4
number: 17
title: Routing among folders
subject: routing
stage:
  built: "several folders side by side and one head, which is the part of the program that chooses: each folder reads a question with its own names, relations, acts and documents, the folder that reads the most answers, and every count is printed; a tie between two folders is announced, a refused folder counts nothing, and a question that no folder reads is refused; the head is measured on every golden question of its folders"
  designed: "one question answered by two folders together; a folder that passes a question to another folder by name; a head that learns from the questions that it sent to the wrong folder"
  next: "the folders of one organisation, each kept by the department that owns its knowledge, behind one head"
status: draft
research: research/ch17.md
---

Routing is the choice of the folder that answers. An organisation of some size has several bodies of knowledge, each with its own owner, and a question must reach the right one. In this chapter I put several folders of Aicha, the AI agent of this book, side by side. I show how the program chooses among them, with the count that it prints. I show a question in Spanish, a question that no folder reads, and a folder that is refused. I give the measure of this choice on every prepared question of the folders, and beside it the measure of an AI model that was given the same task. I end with a question that two folders read equally well.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry builds systems of several agents, each with its speciality, and it has two usual ways to choose among them.

In the first way, a model stands above the agents. It reads each request, decides which agent must receive it, and passes it on.

In the second way, an AI model gives each request a list of numbers, and it gives one to the description of each agent. Two texts that mean nearly the same thing receive nearly the same numbers. So the request goes to the agent whose numbers are the most similar.

In both ways, the choice is made by something that was learned from examples.

## The principle of this chapter

**When an organisation keeps several folders, a question goes to the folder that reads the most of it, by each folder's own reading; every count is printed, and no model takes part in the choice.**

I use the word "reading" for what a folder understood of a question: the names and the relations that it found in it. And the program calls head the part that chooses the folder. I keep that word, because the program prints it.

## One question, six folders

The examples of this book are six folders, kept together in one folder named `samples`.

| The folder | What it is |
|---|---|
| `amina` | A village bakery |
| `broken` | A folder with faults, made to be refused |
| `depot` | The depot of building materials |
| `marche` | The market, in French |
| `market` | The market, in English |
| `softanza` | An agent that answers about the Softanza library, a collection of ready-made pieces of program that chapter 4 presented |

I ask one question to all of them. The command is `among`, followed by the folder that contains the others.

::: plate A line sent to the folder that reads it
```aicha
> aicha among samples "How much is white paint?"
head: amina 0, broken refused, depot 5, marche 0, market 2, softanza 0  ->  depot
Awa · depot
Q: How much is white paint?
A: White paint costs 9000 francs a tin.
why:
  - white paint | costs | 9000 francs a tin   (knowledge/depot.zknw, line 24)
step: knowledge
exit: 0
```
In words: A question on the price of white paint is put to six folders. The head prints how much of it each folder reads, sends it to the depot, and the depot's agent answers with its fact.
:::

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `among`, the folder `samples`, and my question.

The second line is the head at work, and it hides nothing. Each folder's name is followed by a number of points. The depot has 5 points, the market has 2, and three folders have none. The folder `broken` has the word `refused` in the place of a number. After the arrow comes the choice: the depot.

The lines that follow are the answer of the depot's agent, exactly as if I had asked it alone. Its name is Awa. It gives the fact, with its file and its line under `why:`. The word `knowledge` after `step:` means that the answer was found in the facts, and `exit: 0` means that the agent answered.

Where do the points come from? Each folder receives the question, and reads it with its own knowledge and its own words, as it reads any question. Four words of the table below need a line each. A name is a thing, a place or a person that the knowledge speaks of. A relation is the word that links two names in a fact. An act is something that the agent does for the organisation, such as noting a quantity. And the documents are the texts of the organisation, such as its rules, from which the agent quotes a passage when no fact answers.

| What a folder reads in the question | Points | An example |
|---|---|---|
| A name that it knows | 3 | "white paint", at the depot |
| A relation that it knows, or a word that its owner listed for a relation | 2 | "how much", which the depot's owner listed for `costs` |
| Words that begin one of its acts | 4 | "count the stock", at the depot |
| Words that would bring a passage of its documents | 2 | "a weight is short", in the rules of the market |

Now count for this question. The depot knows the name "white paint", which gives 3 points. Its owner listed "how much" for the relation `costs`, which gives 2 points. The total is 5. The market's owner also listed "how much", so the market has 2 points. But the market knows no paint.

So the head keeps no description of the folders, and nothing has to be kept up to date. When a folder learns a new name, it begins to receive the questions that say this name. Each folder is chosen by its own language: its names, its relations and the words that its owner listed, all written by the people of the organisation. Part III called this the Domain Language Model. In spite of that name, nothing in it was learned from examples.

## Other organisations, other languages

The same head works on four other folders, kept in a folder named `campaign`: a school and a cooperative in English, a pharmacy in Spanish, and a bakery in Arabic. I ask a question in Spanish. It means: how much does the syrup cost?

::: plate A line in Spanish, among folders in three languages
```aicha
> aicha among campaign "¿Cuánto cuesta el jarabe?"
head: cooperative 0, farmacia 5, makhbaza 0, school 0  ->  farmacia
Aixa · farmacia
Q: ¿Cuánto cuesta el jarabe?
A: El jarabe cuesta 6 euros.
why:
  - el jarabe | cuesta | 6 euros   (knowledge/farmacia.zknw, línea 21; fuente: la lista de precios del mostrador)
step: knowledge
exit: 0
```
In words: A question in Spanish on the price of a syrup is put to four folders. Only the pharmacy reads it, and its agent answers in Spanish with the fact, its line and its source.
:::

The pharmacy, `farmacia`, has 5 points, and the three other folders have none. Its agent, named Aixa, answers in Spanish: the syrup costs 6 euros. Under `why:`, the Spanish words "línea" and "fuente" mean line and source.

The head did not detect a language. Each folder read the question with its own words, and three of them read nothing. A question in Spanish goes to the folder that speaks Spanish, because that folder is the one that understands it.

## A question that no folder reads

::: plate A line no folder reads
```aicha
> aicha among samples "What is the weather today?"
head: amina 0, broken refused, depot 0, marche 0, market 0, softanza 0  ->  none
None of the 6 folders reads this line.
step: outside
exit: 1
```
In words: A question on the weather is put to six folders. None reads it, and the head says so and refuses.
:::

Every folder has 0 points, and after the arrow the head writes `none`. This time the head itself refuses. The word after `step:` is `outside`: the question is outside what the folders know. And `exit: 1` means that no answer was given.

No folder is chosen by default. Some systems send every unknown request to a "general" agent, and that agent becomes a place where anything is answered.

Look at the folder `broken`, on each head line of this chapter. It is the folder with faults that chapter 3 showed. It receives no points, and the head says `refused`. A folder that the program refuses answers nobody, alone or among others.

The head has now finished, and it used no AI model: its choice is a count. One thing can still happen after it. If one of the folders has a small AI model that its test admitted, as chapter 16 showed, that model can be asked what the question means. It chooses among the relations of the names that its folder found in the question, as chapter 15 showed. For the question about the weather it changes nothing. No folder finds one of its names in that question, so the model has nothing to choose from, and the refusal stays.

## The measure of the head

The head can be measured, because each folder already contains the questions that belong to it. They are its golden questions: the questions that the owner wrote in advance, each with the exact answer that it must get. One command, `heads`, asks every golden question of every folder through the head, and counts the questions that went to the folder that wrote them.

::: plate The head, measured on the campaign's folders
```aicha
> aicha heads campaign
The head's reading: 25 of 25 questions sent to the folder they belong to, in … ms.
No model to set beside it: the folder holds no fabric.txt.
exit: 0
```
In words: The head is given the twenty-five golden questions of the campaign's four folders. It sends each to the folder it belongs to.
:::

The four folders of `campaign` have twenty-five golden questions together, and the head sent each one to its own folder. The sign `…` stands for a time in milliseconds, which changes a little at each run.

The second line says that no model is compared with the head here. A model can be compared with it. A file named `fabric.txt`, placed beside the folders, names that model, and the folder `samples` has such a file. The program calls a group of folders behind one head a fabric, and that is the reason for the name of the file. The command then gives the same questions to that model. The model receives one sentence for each folder, which says what the folder covers, with a letter before it, and it answers with the letter of its choice. On {{n:measures.day}} this model was {{n:head.model}}, which has three times as many learned numbers as the model of chapter 15.

Here is the result on the six folders of `samples`, which have {{n:head.questions}} golden questions.

| | Questions sent to the right folder | Time for all the questions |
|---|---|---|
| The head, by each folder's own reading | {{n:head.right}} of {{n:head.questions}} | {{n:head.milliseconds}} milliseconds |
| {{n:head.model}}, with a sentence about each folder | {{n:head.model.right}} of {{n:head.questions}} | {{n:head.model.seconds}} seconds |

The head sent one question to another folder, and the exercise of this chapter shows it.

Do not read more in this table than it says. It is one model, with one way of writing the task, on six small folders. The model failed in one way: it answered "none of these" to nearly every question. A larger model, or another way of asking, would do better. What the table shows is smaller, and it is enough: on this task, the folders' own reading was right {{n:head.right}} times of {{n:head.questions}} in a quarter of a second, and no model was needed for that result.

## What I chose not to do

**I refused a model as the head.** Each folder contains its names and its relations, so it can say itself what it reads in a question. The measure above shows the result of that choice.

**I refused to choose by a description.** A head that chooses from one sentence about each agent chooses wrongly when that sentence is no longer true. Each folder is read through its knowledge, which is what it will answer from.

**I refused a folder by default.** A question that no folder reads is refused.

**I refused to hide the count.** Each head line prints the points of every folder. A person who thinks that a question went to the wrong folder can see why, and which name or which word would have changed the choice.

## The tests behind this chapter

A guard is a small program that tests Aicha. The guard of the head verifies five things: a question goes to the folder that reads the most of it; a tie, which is the case of two folders with the same points, is announced; a refused folder receives no points; a sentence that begins an act goes to its folder, and the act is not carried out, because an act is done in a conversation, where the agent waits for a yes; and a question that no folder reads is refused. The measure of this chapter is a second test: every golden question of every folder, through the head.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are five of them, each in its own broken copy.

1. In the first copy, a refused folder can be chosen.
2. In the second copy, among the folders that read a question equally, the last one is chosen.
3. In the third copy, a tie is not announced.
4. In the fourth copy, a name counts no more than a relation.
5. In the fifth copy, the measure of the head always says that the head is right.

A guard noticed each one.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha |
|---|---|---|
| A question that shares no word with a folder | A model above the agents sends "my screen is frozen" to the agent of technical support, although no word is shared. | The head chooses by names, relations and listed words. |
| A question that needs two agents | Some systems cut a request in two, and join the two answers. | One folder answers. |
| Many agents | Some systems choose among hundreds of agents whose specialities overlap. | The measure of this chapter is on six folders and on four. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The reason for a choice | It is printed with every answer. |
| The cost | Counting points takes almost no time, and no model works. |
| The upkeep | When the knowledge of a folder grows, no description has to be written again, and no model has to learn again from new examples. |

## What is built, what is designed

Several folders answer behind one head, which reads each question through the language of every folder. The head is measured on the golden questions of its folders.

Three things are designed, which means that their plan is written and that they are not built: one question answered by two folders together, a folder that passes a question to another folder by name, and a head that learns from the questions that it sent to the wrong folder.

## Try it yourself

Here is the one question of {{n:head.questions}} that the head sent to another folder. The command `heads` prints a line for each such question.

::: plate For you: the line that went to another folder
```aicha
> aicha heads samples
  [HEAD WRONG] Is the bakery part of Zindara Village?   belongs to: market   head: amina 8, broken refused, depot 2, marche 0, market 8, softanza 2  ->  amina (the first of 2 that read it equally)
The head's reading: 23 of 24 questions sent to the folder they belong to, in … ms.
…
exit: 1
```
In words: The head is given the twenty-four golden questions of the six sample folders. It sends twenty-three to the folder they belong to. One, on whether the bakery is part of the village, is read equally by two folders and goes to the first of them by name.
:::

Before you read on, count the points yourself. The question contains two names, the bakery and Zindara Village, and one relation, "is part of". How many points does a folder receive when it knows all three?

It receives 3, 3 and 2, which is 8. Now read the first line of the run. It begins with `[HEAD WRONG]`: the head sent this question to another folder than the one that wrote it. The words `belongs to: market` name the folder that wrote it. Two folders have 8 points: `amina`, the bakery, and `market`. Both know the bakery and the village, and both have the relation. The folders `depot` and `softanza` have 2 points: they know the relation, and neither of the two names. The head says that two folders read the question equally, and it takes the first in alphabetical order: `amina` comes before `market`. The line `…` stands for the lines about the model, which I left out. And `exit: 1` means here that at least one question went to another folder: for every command, 0 says that all went well.

Was the head wrong? The question is written in the golden questions of the market, so the measure counts it for the market. But ask the bakery's folder, and it gives the same answer from the same two facts: its knowledge contains them too. Two bodies of knowledge contain the same truth.

So what must a head do with a tie? Here are three ways.

| The way | What it gives |
|---|---|
| Take the first folder, and say that there was a tie | It is what the head does today. |
| Ask the person which organisation they mean | One more question for the person |
| Let the two folders answer, and verify that they agree | A tie becomes a test of the two folders, one against the other |

The third way is the one that is designed. Which would you choose for your organisation? The count that makes a tie visible is the part that exists today.

The next part, The Governance, comes back to the agent that acts: what it may write, who must say yes, and what the organisation declares around it.
