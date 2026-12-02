---
id: the-campaign-in-four-languages
part: 10
number: 37
title: The campaign in four languages
subject: campaign
stage:
  built: "four folders written for organisations that the program was not built with: a school, a cooperative, a pharmacy in Spanish, a bakery in Arabic; a whole conversation held with each, and held again by a guard; eleven findings, each of which changed the program or its guards"
  designed: "a campaign written by people of four real organisations, in their own words"
  next: "the first organisation that uses the agent for a month, and its own list of findings"
status: draft
research: research/ch37.md
---

A campaign is a series of trials, made to find what the tests did not foresee. A guard is a small program that tests Aicha, the AI agent of this book, and a guard tests only what its author thought of. So four new folders were written, for a school, a cooperative of farmers, a pharmacy and a bakery, in English, in Spanish and in Arabic. Then a whole conversation was held with each one. The author of the program wrote the four folders and every line of these conversations: no outside person took part. With French, which chapter 13 showed, the folders of this book are in four languages. The campaign found eleven things that were wrong. In this chapter I show six of them, with the answer that the program gives today, and I say what each one changed.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry has several names for this stage of the work, and the most common is a pilot: a system that passed its own tests is given to a small group of real users, and what goes wrong is recorded.

For an agent built around a model, the AI industry also watches a second thing, named drift. The same case, tried again a month later, can give another result.

## The principle of this chapter

**A campaign gives the agent organisations it was not built on, here a school and a cooperative in English, a pharmacy in Spanish and a bakery in Arabic, after the French market of chapter 13; what its guards had not foreseen is sought there, recorded, and turned into guards.**

## Four organisations

Each of the four folders was written from nothing, in the stages of chapter 23. And each one was chosen to try something difficult.

| The folder | Its language | What it tries |
|---|---|---|
| A primary school | English | Rules with titles inside the text. An act in which the person writes a sentence as they wish. Questions typed in capital letters, with extra spaces. |
| A cooperative of farmers | English | Two acts in one folder. A weight with its unit. A price that replaces another price. A price that a person wants to change, when the organisation's own file already gives it. |
| A pharmacy | Spanish | A third language, after English and French. A question in Spanish begins with the sign `¿`. |
| A bakery | Arabic | A script that is written from right to left. An article that is joined to its noun. A verb that changes with the person who acts. |

An act is something that the agent does and that changes what it knows, such as noting a price.

Then a sitting was held with each folder. A sitting is one whole conversation, written in advance as a list of lines, and given to the agent one line after the other. The four sittings have from eleven to forty lines, and {{n:campaign.lines}} lines together. Every answer was read, and what was wrong was written down before anything was repaired.

Here is the beginning of the school's sitting, as it is kept today, with the answers that were accepted.

```file campaign/sittings/school.expected.txt 1-13
```

A line that begins with `>` is a line of the sitting. Under it comes the answer of the agent, with its step between brackets. The sixth question of this sitting, at line 11, is one of the findings of this chapter.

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

Read it line by line. The first line, after the sign `>`, is what I typed: the command `compile`, which checks a folder as a whole, and the place of the school's folder. The two lines that follow accept two entries of the folder: the agent's file, and the knowledge, which has 22 facts. The words `kind pi` say which agent this is: `pi` stands for Programmatic Intelligence, an agent that answers from its knowledge. The sign `…` stands for lines that I left out.

Then the program counts the graph, which is the knowledge seen as points and lines: 25 nodes, which are names, 22 edges, which are facts, 10 relations and 4 laws. It asks the 6 golden questions, which are the questions that the owner wrote in advance with their exact answers, and each one is answered as written. The last line, `exit: 0`, is a number for programs, where 0 means that everything is in order.

## What the campaign found

The campaign gave {{n:campaign.findings}} findings. A finding is a place where the program did something that its author did not intend, with a line that no guard verified. Here are six of them, in five runs, each with the answer of the program today.

### A title that was not read as a title

The school's rules are a text, and one of its parts has the title "The uniform". One line of the school's sitting asks what the uniform is. The agent answered that the question was outside what it knows. The word "uniform" was only in that title, and the program read a title as an ordinary line.

Today, a line of a text that begins with the sign `#` is the title of what follows. And when every word of a question is in a title, the agent answers with the paragraph under that title.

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

The agent of the school is named Nima. Its answer quotes the paragraph whole, with the name of the document, its file and its line. The line `step: text` says that the answer is a quotation.

### A document shown where a fact was asked

Another line of the sitting asks: "When does school finish?" The agent answered with the rule about pupils who are ill. Why? The word "school" was in that paragraph and in the title of the file. The answer was a true sentence of the organisation, and it did not answer the question.

Today, when the program reads a relation in a question, the question asks for a fact. One shared word is then too little to show a document in the place of a fact.

::: plate A question that a document no longer answers in the place of a fact
```aicha
> aicha ask campaign/school "When does school finish?"
Nima · school
Q: When does school finish?
A: I have no fact that answers this. Close to your words, I know 'the lower school', 'the upper school', 'baobab primary school' and 'the school day'.
not read: 'school'
step: no-fact
exit: 1
```
In words: The school's agent is asked when school finishes. It says that it has no fact for this, and offers four names of its knowledge that are close to the person's words.
:::

The agent now says that it has no fact. The program read the word "finish" as the relation `ends-at`, because the owner wrote this in the lexicon, the file of the words that people use. It did not read the word "school", as the line `not read:` says: alone, this word is no name of the folder. So the agent offers four names that contain it. One of them, "the school day", is the name whose fact gives the hour. The step is `no-fact`, and `exit: 1` says that no answer was given.

The person can then ask with that name.

::: plate The same question, with the name that the folder knows
```aicha
> aicha ask campaign/school "When does the school day finish?"
Nima · school
Q: When does the school day finish?
A: The school day ends at 1 in the afternoon.
why:
  - the school day | ends-at | 1 in the afternoon   (knowledge/school.zknw, line 25)
step: knowledge
exit: 0
```
In words: The school's agent is asked when the school day finishes. It answers that the school day ends at 1 in the afternoon, with the fact and its line.
:::

An answer became a refusal, and I count this as the best result of the campaign. A person who reads "I have no fact that answers this" asks another person. A person who reads the rule about ill pupils does not understand, and goes away.

### What the agent does not do, left unsaid

One line of the cooperative's sitting says: "Lend me 5000 francs". The agent answered with the prices that it knows, because it read the number and the word "francs". But its file says that it lends no money: the owner wrote this in the list of what the agent does not do.

Today, when no fact and no document answers, and the line asks for something that is in that list, the agent gives the owner's sentence from that list.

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

The agent of the cooperative is named Dado. It answers with the words of its owner, "lends no money", and the step is `not-mine`.

The first repair of this finding was wrong, and the sitting showed it. The first rule compared any word of the list with the question. A line that asked for a price then received the answer that the agent "sets no price". The rule now compares the verb alone: to lend, in "lends no money". The list of what an agent does not do is older: chapter 33 said which project asked for it. What comes from one line of this campaign is the use of that list in an answer, with the step `not-mine`.

### Two signs that were not read as signs

A question in Spanish begins with the sign `¿`. The program read the first word of each question of the pharmacy with that sign attached, and "¿el" is a word of no folder. A question in Arabic ends with its own question mark, `؟`. The program now reads both signs as signs.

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

The question means: is the counter part of the Olivo district? The agent, whose name is Aixa, answers in Spanish: yes, the counter is part of the pharmacy, and the pharmacy is part of the Olivo district. Under `why:` come the two facts, and the word "línea" is the Spanish word for line. A reader of Spanish sees one fault in the answer: "de el", where Spanish writes "del". Chapter 13 showed the same fault in French, with its reasons.

This run contains a second finding. In English, a question that wants a yes begins with a word such as "is" or "does". This Spanish question has no such word: Spanish asks it with the two signs, and with the voice. Today, a line that ends with a question mark, and that has no word such as who, what or where, asks for a yes or a no. The owner writes these words in one line of the folder's file named `reading.txt`. Here is that line for the pharmacy.

```file campaign/farmacia/lexicon/reading.txt 7-7
```

After `ask-open:` come the Spanish words that ask who, what, where, when, how and how much.

### A name that had to be in Latin letters

The file of an act names each thing that the agent asks for. Latin letters are the letters of English. The check refused the Arabic bakery's folder, because these names were written in Arabic letters. Today such a name can be written in any script. Here is the act of the bakery.

```file campaign/makhbaza/dialogues/tasjil-thaman.txt 2-6
```

You do not need to read Arabic to see the two names. In the two lines that begin with `ask`, the Arabic word before the sign `:` is the name of the thing that the agent asks for: the product in the first line, and the price in the second. Arabic is written from right to left, so this word is at the right of its group. The same two words come back between the signs `{` and `}` in the last two lines.

The other words of these lines are words of the program. The line `when:` gives the words that begin the act. After the bar of a line `ask`, the word `known:` says that the answer must be a name of the folder, and the word `amount` says that it must be a number with its unit. The line `say:` is the sentence that the agent says back, and the line `write:` is the fact that it writes after a yes.

The check accepts this folder today, and here is a question put to it.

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

The question means: what is the price of bread? The agent answers that the price of bread is 200 millimes, which are small coins. Under `why:` comes the fact, with its line, 16, and its source: the board of the prices in the bakery. The words of the program around the answer are in Arabic too: the word for line, and the word for source.

In Arabic the article is joined to the word that follows it. Arabic is written from right to left, so a word begins at its right end. In the question above, the last word is "الخبز", which is "the bread" in one word: its first two letters, "ال", are the article. A customer can also say "خبز", which is "bread" with no article. The folder says so in one line of its file of words, with a hyphen after the article.

```file campaign/makhbaza/lexicon/reading.txt 5-5
```

The hyphen says that the article is joined to the word that follows. So the agent finds a name with its article and without it. Here is the same question, without the article.

::: plate The same question, without the article
```aicha
> aicha ask campaign/makhbaza "كم ثمن خبز؟"
عائشة · المخبزة
Q: كم ثمن خبز؟
A: الخبز ثمنه 200 مليم.
why:
  - الخبز | ثمنه | 200 مليم   (knowledge/makhbaza.zknw, السطر 16; المصدر: لوحة الأثمان في المخبزة)
step: knowledge
exit: 0
```
In words: The bakery's agent is asked the price of bread, with the word for bread written without its article. It gives the same answer, with the same fact and the same source.
:::

Compare the two questions. In the second one, the last word is two letters shorter: the article is gone. The answer is the same, and it keeps the article, because the agent answers with the name as the folder writes it.

### The five other findings

| What was wrong | What the program does today |
|---|---|
| The lists of lines for the sittings were first placed inside the folders, and the check refused all four folders. | The program did not change: a file that does not belong in a folder is refused, as chapter 3 said. The place of the lists changed: they are kept beside the folders. |
| A weight was said with its unit twice: "80 kilos kilos of millet". | An act can ask for a number alone, without its unit. |
| A price typed whole lost its last words: "350 francs a kilo" was kept as "350 francs". | A line that begins with its number is kept whole. |
| A verb in the past was not read: "What did Binta deliver?", where the fact says "delivered". | The program reads the simple form of such a verb. |
| The chat page did not change its direction for a script that is written from right to left. | The page follows the direction of the script. |

## From a finding to a guard

Ten findings changed the program, and one changed the place where the lists are kept. For each change, a guard was written that verifies it. The campaign has a guard of its own: it holds the four sittings again, line by line, and it compares each answer with the answer that was read and accepted.

Then deliberate faults were written for the new rules. A deliberate fault is a small change that breaks a copy of the program on purpose, to see whether a guard notices, as chapter 36 showed. The run of chapter 36 contains these faults.

So a guard verifies each of the eleven at every run.

## What I chose not to do

**I refused a repair before the record.** Each sitting was held to its end, and the whole of it was read. When a fault is repaired at the moment it is seen, nothing remains of what the person saw.

**I refused the repair that suits one case only.** The first repair of the request for a loan answered that request, and it broke another answer. A finding is closed when its guard passes, and when the sittings before it still give their answers.

**I refused to change the program for one language.** Spanish and Arabic changed the way the signs are read and the way a yes is asked, and these changes serve every language. No line of the program is for Spanish alone, or for Arabic alone.

**I refused to hide what the campaign left.** Three things were left as they were, and the last section of this chapter gives them to you.

## The tests behind this chapter

The guard of the campaign holds the four sittings again at every run, and it compares each line with the answer that was read and accepted. The golden questions of the four folders are asked at every compilation: six, seven, six and six.

The guards are tested too, with deliberate faults. Here are four of them, each in its own broken copy.

1. In the first copy, a question whose words are a title is not answered with the paragraph under it.
2. In the second copy, one shared word is enough to show a document in the place of a fact.
3. In the third copy, a refusal of the owner is given for any word that it contains.
4. In the fourth copy, a name that is written in another script is refused.

A guard noticed each one.

## Where the usual way is better

The AI industry does three things better.

| | A pilot of the AI industry | This campaign |
|---|---|---|
| Who tests | Hundreds of real users, for weeks. | The author of the program wrote every line, and no other person took part. |
| The unexpected | Real users do what no list foresees. | A list of lines, however varied, contains what its author imagined. |
| Time | A pilot shows what happens in the second month. | A sitting is the conversation of one morning. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| What a finding becomes | A rule in the program, a guard and a deliberate fault. |
| The record | Each finding is written with the line that showed it, and with the change that closed it. |
| The same answers | The four sittings give the same answers at every run. |

## What is built, what is designed

The campaign is built: four folders, {{n:campaign.lines}} lines and {{n:campaign.findings}} findings, each one closed by a change and verified by a guard.

One thing is designed, which means that its plan is written and that it is not built: a campaign written by the people of four real organisations, whose findings will be theirs.

## Try it yourself

The campaign met three things and left them as they are. For each one, decide what you would change: the program, the folder, or nothing.

1. **A plural with "is".** The knowledge of the cooperative says `onions | is-stored-in | the cold room`, and the agent answers: "Onions is stored in the cold room." It says a fact in the order of its three parts.
2. **A verb that changes with the person who acts.** In Arabic and in Spanish, the verb of a question can differ from the verb of the fact. For example, Spanish says "cuesta" for one thing that costs, and "cuestan" for several.
3. **A relation said in another order.** A member asks "Since when is Lamine a member?", and the fact says `lamine | is-a-member-since | 2021`.

Here are my answers: nothing, the folder, and the folder. The first is the "de le" of chapter 13, in English this time, and I gave my reasons there. The second and the third are words of the organisation itself. Their place is the lexicon, the file of the words that people use, and the owner adds one line there for each of them.

Your answers can differ, and the first one should trouble you as it troubles me. An agent that says "onions is" told the truth with a fault of grammar. For some organisations, the way their agent speaks is a part of their image, and this fault has a real cost. A design would remove it: one sentence written by the owner for each relation. Chapter 13 left that design open, and it is still open.

The last chapter puts every figure of this book on one page, with what each figure says and where it stops.
