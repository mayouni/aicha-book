---
id: the-campaign-in-four-languages
part: 9
number: 32
title: The campaign in four languages
subject: campaign
stage:
  built: "four folders written for organisations the program was not built on: a school, a cooperative, a pharmacy in Spanish, a bakery in Arabic; a whole sitting held with each, and held again by a guard; eleven findings, each of which changed the program or its guards"
  designed: "a campaign written by people of four real organisations, in their own words"
  next: "the first organisation that uses the agent for a month, and its own list of findings"
status: draft
research: research/ch32.md
---

The campaign was the day this agent left the folders it had grown up with. Guards test what their author thought of. In this chapter I tell what happened when four new folders were written, for a school, a farmers' cooperative, a pharmacy and a bakery, in English, Spanish and Arabic, and a whole conversation was held with each. It found eleven things. I show six of them on the program as it now stands, and I say what each one changed.

## What is usually done

The AI industry calls this step by several names: acceptance, piloting, evaluation in the wild. A system that passed its own tests is given to cases its builders did not write, and what breaks is recorded. For an agent built on a model, the AI industry also watches for drift: the same case, tried again next month, may go differently.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**A campaign gives the agent organisations it was not built on, here a school, a cooperative, a pharmacy in Spanish and a bakery in Arabic, after English and French; what its guards had not foreseen is sought there, recorded, and turned into guards.**

## Four organisations

Each folder was written from nothing, by the stages of chapter 23, and each was chosen to press on something.

The school, in English, has rules with headings, an act that takes a sentence of free words, and questions typed with shouting, stray spaces and markup.

The cooperative, in English, has two acts in one folder, a weight with its unit, a price told that replaces a price told, and a price that the organisation's knowledge fixes.

The pharmacy is in Spanish: a third language after English and French, with its opening question marks.

The bakery is in Arabic: a script written from right to left, an article joined to its noun, and a verb that changes with who acts.

Then a sitting was held with each: a scripted conversation of eleven to forty lines, typed as one person would type it across a morning. {{n:campaign.lines}} lines in all. Every answer was read, and what was wrong was written down before anything was repaired.

Here is the school's folder today.

::: plate One of the four folders, compiled
```aicha
> aicha compile campaign/school
Aicha folder: campaign/school
  aicha.zpia     accepted  school-guide, kind pi, refuses 2 things
  knowledge/     accepted  files: 1, facts: 22, laws: 4, sources: 1
…
The folder is accepted.
The knowledge compiles into a graph: 25 nodes, 22 edges, 10 relations, 4 laws.
The golden questions are asked: 6, as written: 6, different: 0.
The folder compiles.
exit: 0
```
In words: The program compiles the school's folder: twenty-two facts become a graph of twenty-five nodes, the six golden questions are answered as written, and the folder compiles.
:::

## What it found

The campaign gave {{n:campaign.findings}} findings. Each is a place where the program did something its author had not meant, on a line no guard held. Six of them follow, on five plates, each with the answer the program gives now.

**A heading was not read as a heading.** The school's rules have a part called "The uniform". A parent asked what the uniform is, and the agent said the question was outside its domain: the word stood only in a heading, and a heading was a line like any other. A line that opens with `#` is now the heading of what follows, and a question whose every word stands in a heading is answered with what is under it.

::: plate A question that is a heading's words
```aicha
> aicha ask campaign/school "What is the uniform?"
Nima · school
Q: What is the uniform?
A: I found this in "The rules of the school" (texts/rules.md, line 11): The uniform is a blue shirt and brown shorts or a brown skirt. Sandals are allowed.
step: text
exit: 0
```
In words: The school's agent is asked what the uniform is. It quotes the passage under the heading "The uniform" in the school's rules, with its file and its line.
:::

**A text was shown beside the question.** "When does school finish?" brought back the rule on pupils who are ill, because the word "school" stood in that passage and in the file's title. The answer was a true sentence of the organisation and no answer to the question. A question in which the program read a relation asks for a fact, and one shared word is now too little to show a text in a fact's place.

::: plate A question the texts no longer answer beside
```aicha
> aicha ask campaign/school "When does school finish?"
Nima · school
Q: When does school finish?
A: I have no fact that answers this. Close to your words, I also know 'the lower school', 'the upper school', 'baobab primary school' and 'the school day'.
not read: 'school'
step: no-fact
exit: 1
```
In words: The school's agent is asked when school finishes. It says that it has no fact for this, and offers four names of its knowledge that are close to the person's words.
:::

Refused, where it had answered. I count that as the campaign's best result. An answer was replaced by a refusal, and the agent became more useful: a parent who is told "I have no fact that answers this" asks someone else, and a parent who is told the rule on ill pupils goes away puzzled.

**The agent did not say what it does not do.** A member of the cooperative typed "Lend me 5000 francs". The agent answered with the prices it knew, because it had read the figure and the word "francs". Its file says that it lends no money. When no fact, no text and no model answers, and the line names the act of one of the owner's refusals, the agent now gives that refusal.

::: plate A request for an act the owner excluded
```aicha
> aicha ask campaign/cooperative "Lend me 5000 francs"
Dado · cooperative
Q: Lend me 5000 francs
A: That is something I do not do: lends no money.
step: not-mine
exit: 1
```
In words: The cooperative's agent is asked for a loan. It answers that lending money is something it does not do, in its owner's words.
:::

The first repair of this finding was itself wrong, and the campaign caught it on the next sitting. It matched any word of a refusal, and a member who asked a price was told that the agent sets no price. The rule now matches the act of the refusal alone. This is the step named `not-mine` throughout this book, and it exists because of one line typed in a cooperative that does not exist.

**Two marks were not read as marks.** A Spanish question opens with `¿`, and the first word of the pharmacy's questions was read with the mark attached: "¿el" is no word of any folder. An Arabic question ends with its own mark. The program now reads past the marks of both.

::: plate A question in Spanish that wants a yes
```aicha
> aicha ask campaign/farmacia "¿El mostrador forma parte del barrio del Olivo?"
Aixa · farmacia
Q: ¿El mostrador forma parte del barrio del Olivo?
A: Sí. El mostrador forma parte de la farmacia. La farmacia forma parte de el barrio del Olivo.
why:
  - el mostrador | forma-parte-de | la farmacia   (knowledge/farmacia.zknw, línea 11)
  - la farmacia | forma-parte-de | el barrio del Olivo   (knowledge/farmacia.zknw, línea 10)
step: knowledge
exit: 0
```
In words: The pharmacy's agent is asked in Spanish whether the counter is part of the district. It says yes and gives the two facts of the chain, in Spanish.
:::

This plate holds a second finding. The question has no word that opens a question wanting a yes: Spanish asks it with the marks and the voice alone. A line that ends with a question mark and holds none of the words that ask who, what or where now wants a yes or a no, and those words are a line of the folder's reading file.

**A name had to be written in Latin letters.** An act's file names each thing it asks for, and the name is said to the person: "change price". The Arabic bakery's folder was refused at its first check, because the names of its slots were in Arabic. A slot's name may now be written in any script, and the bakery holds a whole act in Arabic, with the refusal to write over the organisation's knowledge said in Arabic.

::: plate A question in Arabic, with its source
```aicha
> aicha ask campaign/makhbaza "كم ثمن الخبز؟"
عائشة · المخبزة
Q: كم ثمن الخبز؟
A: الخبز ثمنه 200 مليم.
why:
  - الخبز | ثمنه | 200 مليم   (knowledge/makhbaza.zknw, السطر 16; المصدر: لوحة الأثمان في المخبزة)
step: knowledge
exit: 0
```
In words: The bakery's agent is asked in Arabic the price of bread. It answers with the fact, its line, and its source, the price board of the bakery, all in Arabic.
:::

The five others, in a line each. A stray file in a folder is refused, as the contract says: the campaign's own scripts were first put inside the folders. A weight said its unit twice, and a figure alone is now asked for by its own word. An amount typed whole lost its last words. A verb written in the past was not read in its plain form. And the agent's page did not turn for a script written from right to left.

## From finding to guard

Every finding ended the same way. The program was changed, and a guard was written that holds the change: the campaign has a guard of its own, which holds the four sittings again, line by line, against what was read and accepted. Deliberate faults were then written for the new rules, and chapter 31's run includes them.

So the campaign's eleven findings are eleven things an organisation will not meet, and a guard that says so at every run.

## What I refused

**I refused to repair before recording.** Each sitting was held to its end and read whole. A fault repaired the moment it is seen leaves no trace of how it looked to the person who met it.

**I refused the repair that pleases the case.** The first repair of the lending question answered that question and broke another. A finding is closed when its guard passes and the sittings before it still do.

**I refused to change the program for a language.** Spanish and Arabic changed how marks are read and how a yes is asked, for every language. Neither has a line of its own in the program.

**I refused to hide what the campaign left.** Three things stand as they were, and the last section of this chapter gives them to you.

## How this chapter is checked

The campaign's guard holds the four sittings again at every run, and compares each line with the answer that was read and accepted. The golden questions of the four folders are asked at every compilation: six, seven, six and six. The deliberate faults of the campaign's rules were each noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in who tests. Its pilots put a system in front of real users, hundreds of them, for weeks. Every line of this campaign was typed at the desk that built the program, and every recording was made by a voice of the machine.

The AI industry is ahead in the unexpected. Real users do what no script foresees. A script, however varied, is its author's idea of variety.

The AI industry is ahead in time. A pilot shows what happens in the second month.

Aicha is ahead in what a finding becomes: a rule in the program, a guard, a fault, on the same day. It is ahead in the record: each finding is written with the line that showed it and the change that closed it. And it is ahead in the sameness that follows: the four sittings give the same answers on every run since.

## What is built, what is designed

Four folders, {{n:campaign.lines}} lines, {{n:campaign.findings}} findings, each closed by a change and held by a guard. A campaign written by the people of four real organisations is the next one, and its findings will be theirs.

## Try it yourself

Three things the campaign met and left as they are. For each, decide whether you would change the program, the folder, or nothing.

A plural with "is". The cooperative's knowledge says `onions | is-stored-in | the cold room`, and the agent says: "Onions is stored in the cold room." It says a fact in the order of its three parts.

A verb that changes with who acts. In Arabic and in Spanish, the verb of a question may differ from the verb of the fact. The owner writes the other form in the lexicon, one line each.

A relation said in another order. "Since when is Lamine a member?" where the fact reads `lamine | is-a-member-since | 2021`. The same file, one more line.

My answers: nothing, the folder, the folder. The first is the French "de le" of chapter 13 in English clothes, and I gave my reasons there. The other two are the organisation's own words, and the lexicon is where they belong.

Yours may differ, and the first one should trouble you as it troubles me. An agent that says "onions is" has told the truth in bad grammar. In an organisation where the agent's voice is part of how the organisation is seen, that is a real cost, and the design that would pay it, a sentence for each relation, is chapter 13's open question still.

The last chapter sets every figure of this book on one page, with what each one says and where it stops.
