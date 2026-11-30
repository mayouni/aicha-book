---
id: routing-among-folders
part: 4
number: 17
title: Routing among folders
subject: routing
stage:
  built: "several folders side by side and one head: each folder reads a line by its own names, relations, acts and texts, the one that reads the most answers, and every count is printed; a tie is said, a refused folder scores nothing, a line no folder reads is refused; the head measured on every golden question of the folders it stands over"
  designed: "one line answered by two folders together; a folder that passes a question to another by name; a head that learns from the lines it sent wrongly"
  next: "the folders of one organisation, each kept by the department that owns its knowledge, behind one head"
status: draft
research: research/ch17.md
---

Routing is the choice of who answers. An organisation of any size has several bodies of knowledge, each with its owner, and a line has to reach the right one. In this chapter I put several folders side by side under one head. I show how the head chooses, with the count it prints. I show a tie, a refused folder and a line that belongs to none. I give the measure of the head on every golden question of the folders, and beside it the measure of a model given the same task.

## What is usually done

The AI industry builds systems of several agents, each with a speciality, and sets a model above them. That model reads each request, decides which agent should have it, and passes it on. Another common design turns every request and every agent's description into vectors, and sends the request to the nearest. In both, the choice is made by something learned.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**When an organisation keeps several folders, a question goes to the folder that reads the most of it, by each folder's own reading; every count is printed, and no model takes part in the choice.**

On 29 November 2026 I described the agent's models in three words, as typed: "curated and aut-routed". Curated is the court of the last chapter. Routed by itself is this one, and the routing needs no model.

## One head, several folders

Put folders in one folder. The samples of this book are six: a bakery, a market in English, the same market in French, a depot, an agent that answers on the Softanza library, and the folder made to be refused. I ask one question of all of them.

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

The first line is the head at work, and it hides nothing. Each folder's name is followed by its count. The depot scored 5, the market 2, the others nothing, and the arrow gives the choice.

The count is a reading. Each folder is given the line and reads it with its own knowledge and its own words, as it would read a question. A name it knows counts 3. A relation it knows, or a word its lexicon gives to one, counts 2. Words that start one of its acts count 4. A passage of its texts that the line would call up counts 2. The depot knows "white paint" and reads "how much" as `costs`: 3 and 2. The market's lexicon also reads "how much", and it knows no paint: 2.

So the head has no description of the folders and nothing to keep up to date. A folder that learns a new name starts to attract the lines that say it. Each folder is routed by its own language, the Domain Language Model of Part III doing one more job.

Then the chosen folder answers, exactly as if it had been asked alone: under its own persona, with its fact, its line and its step.

## Other organisations, other languages

The same head stands over the four folders of chapter 32's campaign: a school and a cooperative in English, a pharmacy in Spanish, a bakery in Arabic.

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

The head did not detect a language. Each folder read the line with its own words, and three of them read nothing. A line in Spanish goes to the folder that speaks Spanish because that folder understands it.

## A line that belongs to none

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

Refused, by the head this time. No folder is chosen by default. A system that sends an unknown line to its "general" agent has made a place where anything is answered.

Look at the folder marked `refused` on every head line of this chapter. The folder made to be refused in chapter 3 stands among the six, and it scores nothing and is said. A folder that does not pass its check answers nobody, alone or among others.

When no folder reads a line and one of them has a model that its court upheld, that folder's model is asked to name the line, as in chapter 15. This is the gate, and it is the only place where a model takes part in the routing: after every folder's own reading has given nothing.

## The measure

A head can be measured, because each folder already holds the questions that belong to it: its golden questions. One command asks every golden question of every folder through the head, and counts those sent to the folder that wrote them.

::: plate The head, measured on the campaign's folders
```aicha
> aicha heads campaign
The head's reading: 25 of 25 questions sent to the folder they belong to, in … ms.
No model to set beside it: the folder holds no fabric.txt.
exit: 0
```
In words: The head is given the twenty-five golden questions of the campaign's four folders. It sends each to the folder it belongs to.
:::

On the six sample folders the count is {{n:head.right}} of {{n:head.questions}}, in {{n:head.milliseconds}} milliseconds for all of them. The one that went elsewhere is the subject of this chapter's exercise.

The second line of the plate says that a model can be set beside the head. A file in the folder of folders names a model, and the command then gives the same questions to that model: it is shown what each folder covers, in the sentence of its own agent file, and it writes one letter. On {{n:measures.day}} the model was {{n:head.model}}, three times the size of the one a folder uses for reading.

| On the six sample folders, {{n:head.questions}} questions | Sent to the right folder | Time for all |
|---|---|---|
| the head, by each folder's own reading | {{n:head.right}} | {{n:head.milliseconds}} ms |
| {{n:head.model}}, shown what each folder covers | {{n:head.model.right}} | {{n:head.model.seconds}} s |

I give this figure at its true size. It is one model, on one way of putting the task, on six small folders, and the model's failure had one form: it answered "none of these" to nearly every question. A larger model, or another way of asking, would do better. What the table shows is narrower and sufficient: on this task the folders' own reading was right {{n:head.right}} times in {{n:head.questions}} and cost a quarter of a second, and no model was needed to beat that.

## What I refused

**I refused a model as the head.** The measure above is the reason, and the principle came before the measure: the folders already know what they know.

**I refused the description as the key.** A head that routes on a sentence about each agent routes wrongly when the sentence grows stale. Each folder is read through its knowledge, which is what it will answer from.

**I refused the default folder.** A line that no folder reads is refused.

**I refused to hide the count.** Every head line prints every folder's score. A person who thinks a line went to the wrong place can see why, and which fact or word would have changed it.

## How this chapter is checked

The head is held by its own guard: a line sent to the folder that reads the most of it, a tie said, a refused folder that scores nothing, a line that starts an act not acted on, a line that belongs to none. The measure of this chapter is the second court: every golden question of every folder, through the head.

The deliberate faults break the head: a refused folder may be chosen, the last of the folders that read a line equally is chosen, a tie is not said, a name counts no more than a relation, the head's measure always says it is right. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in lines no folder holds a word of. A model set above agents routes "my screen is frozen" to the support agent with no shared word. The head routes on names, relations and listed words.

The AI industry is ahead in lines that need two agents. Its systems split a request and join the answers. Here one folder answers.

The AI industry is ahead in scale of another kind: hundreds of agents with overlapping specialities. The measure of this chapter is on six folders and on four.

Aicha is ahead in the reason of a choice, printed with every answer. It is ahead in cost: the head is a count. And it is ahead in upkeep: there is no router to retrain and no description to rewrite when a folder's knowledge grows.

## What is built, what is designed

Several folders answer behind one head that reads each line through every folder's own language, and the head is measured on their golden questions. One line answered by two folders together is designed, and so is a folder that passes a question to another by name.

## Try it yourself

Here is the one question of twenty-four that the head sent elsewhere.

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

Read the head line. Two folders scored 8: the bakery's and the market's. Both know the bakery and the village, and both hold the relation. The head says that two read it equally, and takes the first by name.

Was it wrong? The question was written in the market's golden questions, so the measure counts it as the market's. But ask the bakery's folder, and it gives the same answer from the same two facts: its knowledge holds both lines. Two bodies of knowledge hold the same truth.

So what should a head do with a real tie? Take the first, as it does, and say so. Ask the person which organisation they mean. Or let both answer and check that they agree, which would turn a tie into a test of the two folders against each other. I find the third the most interesting and it is the furthest from built. The count that makes the tie visible is the part that exists.

The next part goes back to the agent as a thing that acts: what it may write, on whose word, and what stands around it.
