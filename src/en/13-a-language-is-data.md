---
id: a-language-is-data
part: 3
number: 13
title: A language is data
subject: language
stage:
  built: "an agent in any language from two files of its folder: the words that it reads and the sentences that it says; folders in English, French, Spanish and Arabic, each with its golden questions answered as written; a folder that names a language and gives neither file is refused"
  designed: "a way for the owner to write how a relation is said, where the plain order of a fact reads badly"
  next: "a folder in one more language, written and judged by people who speak it"
status: draft
research: research/ch13.md
---

A language is data for Aicha, the AI agent of this book: the words of French, of Spanish or of Arabic are written in two files of the folder, and no part of the program contains them. Data is information kept in a file, apart from the program that uses it. In this chapter I show a market that speaks French, a pharmacy that speaks Spanish and a bakery that speaks Arabic. One program runs the three, and it knows none of the three languages. I open the two files, and I show what the program checks in them. I end with a French sentence whose facts are right and whose grammar is wrong.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. The large models learned from text in many languages, and they answer in most of them with no preparation.

Their quality in a language depends on the amount of text that exists in it. It is high for English. It is lower for a language that has few written pages on the internet, and many languages of Africa and of Asia are in that case. An organisation that works in such a language receives a weaker agent, and it has no way to correct how the model reads and writes its language.

## The principle of this chapter

**The program contains the rules of reading, and a language is two files of the folder that the owner writes: the words that the agent reads, and the sentences that it says.**

English is the one exception. Its words and its sentences are inside the program, so that a first folder works with nothing more to write. Every other language comes from the folder.

## One line names the language

The French market is the market of this book, written in French. Chapter 3 presented the file that declares an agent: its name, its subject, and what it refuses to do. In the French folder, that file has this line.

```file samples/marche/aicha.zpia 7-7
```

The line says that the agent speaks French: `fr` is the usual short code for that language, as `en` is the code for English. When the line names another language than English, the folder must contain two more files.

| The file | What it holds |
|---|---|
| `lexicon/reading.txt` | The words that the agent reads: the small words, the words such as "the" that stand before a name, the words that begin a question |
| `persona/sentences.txt` | The sentences that the agent says and that are not facts: a refusal, a yes, a greeting |

The first file is in `lexicon/`, the part of the folder that holds its words. The second is in `persona/`, the part that says how the agent presents itself. A folder that names a language and lacks one of these files is refused, and the refusal names both files.

A folder in any language also keeps the file of chapter 9, `lexicon/says.txt`, where the owner lists the words that people use. The owner is the person of the organisation who writes the folder. You will see that file at work three times in this chapter.

The knowledge, which is the files of facts of the folder, needs nothing special, because it was always written in the words of the organisation. Here is the beginning of the facts of the French market.

```file samples/marche/knowledge/marche.zknw 9-14
```

These are five facts of three parts, as in chapter 5, with the accents and the apostrophes of French. In English they say: the market is part of the village of Zindara, the bakery is part of the market, the spice stall is part of the market, Amina keeps the bakery, and Fatouma keeps the spice stall. The relations are French words: `fait-partie-de` means "is part of", and `tient` means "keeps".

The word `facts` stays in English. It is a word of the format of the file, which is the same for every folder, and not a word of the organisation.

## The words that the agent reads

Here are seven lines of the file `lexicon/reading.txt`.

```file samples/marche/lexicon/reading.txt 2-8
```

Each line begins with a key: a word that the program knows, followed by a colon. After the key come the French words for it.

| The key | What its words are | Some of the French words |
|---|---|---|
| `small` | The small words of chapter 12, which the program sets aside | "le" (the), "de" (of), "qui" (who) |
| `what-is` | The ways to ask what a thing is | "qu'est-ce que" (what is), "c'est quoi" (what is it) |
| `about` | The ways to ask for everything about a name | "parle-moi de" (tell me about) |
| `articles` | The small words that can stand before a name | "le", "la" and "les", which all mean "the" |
| `ask-first` | The words that begin a question that wants a yes or a no | "est" (is), "est-ce" (is it) |
| `yes` | What counts as a yes, when the agent asks a person to confirm something | "oui" (yes), "d'accord" (agreed) |
| `no` | What counts as a no | "non" (no) |

Two details of the file can surprise you. In two of its lines the words are separated by spaces, and in the others by bars: a bar lets a wording have several words, such as "parle-moi de". And the program reads an apostrophe as a space. So the file writes "qu est-ce que" where French writes "qu'est-ce que", and the letter "l" alone is what remains of "l'", a short form of "le".

The six rules of chapter 12 do not change. Small words are set aside. A name is found without its article, so "le pain", which means the bread, is also found as "pain". A question that begins with a listed word wants a yes or a no. The rules belong to the program, and their words now belong to the folder.

In some languages the article is joined to the word that follows it. In Arabic, "الخبز" is "the bread" in one word. Arabic is written from right to left, so the word begins at its right end: its first two letters, "ال", are the article, and the rest, "خبز", is "bread". A folder in such a language writes its article with a hyphen after it, as in `articles: ال-`. The hyphen says that the article is joined to the word that follows. A name is then found with its article and without it. Chapter 37 shows it, with a bakery whose folder is in Arabic.

I ask the French agent a question.

::: plate A question in French
```aicha
> aicha ask samples/marche "Qui s'occupe de la boulangerie ?"
Aïcha · marché
Q: Qui s'occupe de la boulangerie ?
A: Amina tient la boulangerie.
why:
  - Amina | tient | la boulangerie   (knowledge/marche.zknw, ligne 13)
step: knowledge
exit: 0
```
In words: The agent of the French market is asked who looks after the bakery, in French. It reads "s'occupe de" as the relation "tient", and answers that Amina keeps the bakery, with the fact and its line.
:::

Read it with me. The first line is what I typed, and this time the folder is `samples/marche`, the French market. The second line gives the name of the agent and its domain, which is its subject. The owner of the French market gave the agent the name of the program itself, in its French spelling, where the owner of the English market chose Kadi. Any name was possible.

The question means: who looks after the bakery? And the answer means: Amina keeps the bakery.

Every word of the question was read from the folder. "Qui" and "de" are small words of the file `lexicon/reading.txt`. "La boulangerie", the bakery, is a name: a thing that the facts speak about. And "s'occupe de", which means "looks after", is a wording that the owner listed in the file `lexicon/says.txt`. Here is the line.

```file samples/marche/lexicon/says.txt 2-2
```

It reads: when a person says "gère" (manages), "s'occupe de" (looks after) or "patronne de" (boss of), understand the relation `tient`.

The word `knowledge` after `step:` means that the answer was found in the facts, and `exit: 0` means that the agent answered.

Look at the reason, under `why:`. Even the word for "line" is French: `ligne`. It comes from the file `persona/sentences.txt`, which the next section opens. The words `Q:`, `A:`, `why:`, `step:` and `exit:` stay as they are in every language. They mark the parts of the reply so that another program can find them, and they are not words of the conversation.

## The sentences that the agent says

The file `persona/sentences.txt` contains every sentence that the agent says and that is not a fact. It has about forty lines, and here are the first three.

```file samples/marche/persona/sentences.txt 2-4
```

Each line has a key, which names one situation of the program, and a sentence, which the owner wrote. Here are the three, with their sentence in English.

| The key | The situation | The owner's sentence, in English |
|---|---|---|
| `outside` | The question is outside the domain of the agent | "That is outside the domain '{1}' (I know {2} names and {3} relations)." |
| `no-fact` | No fact answers the question | "I have no fact that answers that." |
| `know-no-fact` | The agent knows a name of the question, and no fact answers | "I know {1}, and I have no fact that answers that." |

The marks `{1}`, `{2}` and `{3}` are places. The program puts there what the agent knows. In the first line, they receive the name of the domain and the two numbers.

::: plate A refusal in French
```aicha
> aicha ask samples/marche "Quel temps fait-il ?"
Aïcha · marché
Q: Quel temps fait-il ?
A: Cela sort du domaine « marché » (je connais 14 noms et 8 relations).
step: outside
exit: 1
```
In words: The agent of the French market is asked about the weather. It answers, in the sentence its owner wrote, that this is outside the domain, with the number of names and relations it knows.
:::

The question means: what is the weather? The answer is the line `outside` of the file, with its three places filled: the domain "marché", 14 names and 8 relations. The French market has two names fewer than the English one, because its knowledge file is shorter. It is the refusal of chapter 1, in the French of the owner, with French quotation marks.

Now look at the last two lines: `step: outside` and `exit: 1`. They are the same as for the English market. The word `outside` says that the question is outside the domain, and the number 1 says that the agent refused. A program that uses the agent, such as the website of the organisation, reads these two lines, and they do not depend on the language.

The program checks this file as it checks every other part of the folder.

| What the owner wrote | What the program does |
|---|---|
| A key that the program does not know, for example a key with a spelling mistake | It refuses the folder, and it names the line. |
| A sentence that lost one of its places | It refuses the folder, and it names the key and the place. |
| Fewer sentences than the program has | It accepts the folder. A situation with no line is said in the English of the program, until the owner writes the line. |

Why refuse a sentence that lost a place? Think of an owner who translates the refusal and forgets `{1}`. The agent would say "outside the domain", and it would name no domain.

So the persona gives the agent more than a name. Chapter 3 showed the file `persona/persona.txt`, which names the agent. The file `persona/sentences.txt` gives the agent its manner of speaking: short or courteous, formal or familiar. The owner chooses every sentence.

## Spanish and Arabic

The folder of the pharmacy is in Spanish. A question in Spanish begins with an inverted question mark, `¿`. I ask the golden questions of this folder with one command. A golden question is a question that the owner wrote in advance, with the exact answer that it must get.

::: plate The golden questions of a folder in Spanish
```aicha
> aicha goldens campaign/farmacia
  [AS WRITTEN] ¿Quién atiende el mostrador?
  [AS WRITTEN] ¿Cuánto cuesta el jarabe?
  [AS WRITTEN] ¿Qué vende el mostrador?
  [AS WRITTEN] ¿A qué hora abre la farmacia?
  [AS WRITTEN] ¿El mostrador forma parte del barrio del Olivo?
  [AS WRITTEN] ¿Qué tiempo hace hoy?
Golden questions: 6, as written: 6, different: 0
exit: 0
```
In words: The program asks the six golden questions of a pharmacy's folder in Spanish: who attends the counter, the price of the syrup, what the counter sells, the opening hour, whether the counter is part of the district, and the weather. Each is answered as written.
:::

Each line begins with `[AS WRITTEN]`: the program asked the question, and the answer was the written one, letter by letter. The six questions ask who serves at the counter, what the syrup costs, what the counter sells, at what time the pharmacy opens, whether the counter is part of the Olivo district, and what the weather is today. The last one is outside the domain, and its written answer is the refusal.

The line before the last one counts: six questions asked, six answered exactly as written, none answered differently. And `exit: 0` means that the test is passed.

The folder of the bakery is in Arabic. Arabic is written from right to left, with other letters than English.

::: plate A question in Arabic
```aicha
> aicha ask campaign/makhbaza "من يدير المخبزة؟"
عائشة · المخبزة
Q: من يدير المخبزة؟
A: أمينة تدير المخبزة.
why:
  - أمينة | تدير | المخبزة   (knowledge/makhbaza.zknw, السطر 11)
step: knowledge
exit: 0
```
In words: The agent of the Arabic bakery is asked, in Arabic, who runs the bakery. It answers that Amina runs the bakery, with the fact and its line.
:::

The question means: who runs the bakery? The answer means: Amina runs the bakery. The first line gives the name of the agent, which is Aicha written in Arabic letters, and its domain, the bakery. The word before the number 11 means "the line". And the Arabic question mark, `؟`, ends the question.

Look closely at the verb. The question says "يدير", and the fact says "تدير". In Arabic, a verb takes one form for a man and another for a woman. The question used the first form, and the fact uses the second, because Amina is a woman. The program knows nothing about this rule of Arabic. The owner of the bakery wrote this line in the file `lexicon/says.txt`.

```file campaign/makhbaza/lexicon/says.txt 2-2
```

Arabic is read from the right. The line begins, on the right, with three wordings, and the first of them is the form of the question. It ends, on the left, after the equals sign, with the relation of the knowledge. So the question was read, and the answer came from the fact.

The word after `step:`, the reason and the number after `exit:` are the same as in English. One program read the three folders, and it contains no word of their languages. That is the claim of this chapter, and the runs above support it: three languages, two kinds of letters and two directions of writing.

## What I chose not to do

**I refused a second language inside the program.** English is inside the program so that a first folder works with nothing more to write. Every other language belongs to a folder. So an organisation whose language has few written pages is served by the same program. How well it is served depends on how carefully its two files are written.

**I refused translation.** The agent does not translate a question into English to read it, and it does not translate an answer from English to say it. A French fact is read in French, and said in French. A translated sentence is a new sentence, which nobody in the organisation wrote.

**I refused a manner of speaking that the owner cannot change.** In a folder of another language than English, every refusal and every greeting is a line of a file. In an English folder, the greeting is a line of the persona, and the other sentences are in the program. An owner who does not like how the agent speaks changes that line.

**I refused a sentence that lost a place.** A sentence without its `{1}` is refused when the folder is checked, with the key and the place named.

## The tests behind this chapter

Each folder contains its own golden questions, and they are asked each time the folder is checked: eight in French, six in Spanish, six in Arabic.

A guard is a small program that tests Aicha. One guard tests the two files: a key that the program does not know, a sentence that lost a place, a language that is named with no file to read it.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are three of them, each in its own broken copy.

1. In the first copy, a folder names a language other than English, gives neither file, and is accepted.
2. In the second copy, a sentence that lost a place is accepted.
3. In the third copy, the small words of the folder are not used.

A guard noticed each one.

## Where the usual way is better

A large AI model does three things better.

| | A large AI model | Aicha |
|---|---|---|
| Nothing to write | It answers in French, in Spanish and in Arabic as soon as it is asked. | Someone who speaks the language first writes two files: a few dozen lines together. |
| Grammar | It makes the words of a sentence agree with one another. | It says a fact in the order in which the fact is written. The exercise below shows what that costs. |
| Two languages in one question | It follows a person who begins in French and ends in Arabic. | A folder speaks one language. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The languages with few written pages | The reading and the speaking are two files. Their quality is the care of the person who wrote them. |
| The manner of speaking | It belongs to the owner, sentence by sentence. |
| The same result in every language | The word after `step:`, the reason and the number after `exit:` do not depend on the language. |

## What is built, what is designed

A folder speaks the language that its two files give it. Four languages are tested by their golden questions: English, French, Spanish and Arabic.

One thing is designed, which means that its plan is written and that it is not built: a way for the owner to write how a relation is said. The exercise below shows why it is needed.

## Try it yourself

Here is a golden question of the French market. It means: is the bakery part of the village of Zindara? The French relation is `fait-partie-de`, which means "is part of". Before you read the answer below, write in English the two facts that you expect in it.

::: plate For you: a French answer made of two facts
```aicha
> aicha ask samples/marche "Est-ce que la boulangerie fait partie du village de Zindara ?"
Aïcha · marché
Q: Est-ce que la boulangerie fait partie du village de Zindara ?
A: Oui. La boulangerie fait partie de le marché. Le marché fait partie de le village de Zindara.
why:
  - la boulangerie | fait-partie-de | le marché   (knowledge/marche.zknw, ligne 11)
  - le marché | fait-partie-de | le village de Zindara   (knowledge/marche.zknw, ligne 10)
step: knowledge
exit: 0
```
In words: The agent of the French market is asked whether the bakery is part of the village. It says yes and gives the two facts that link them, each said in the order it is written.
:::

The answer is true. It says yes, "Oui", and it gives the two facts that lead from the bakery to the village: the bakery is part of the market, and the market is part of the village.

But a reader of French sees a fault immediately. The answer says "de le marché", and French does not allow these two words side by side: "de" and "le" join into one word, "du". The correct sentence is "La boulangerie fait partie du marché".

Why does the program make this fault? Because it says a fact in the order of its three parts, and it adds nothing. The fact is `la boulangerie | fait-partie-de | le marché`, so the sentence is those three parts, one after the other. Joining "de" and "le" is a rule of French grammar, and the program contains no grammar that builds a sentence. Its only rules about the forms of words are the reading rules of chapter 12.

Notice that the question itself said "du", and that it was read correctly. In the file `lexicon/says.txt`, the owner wrote this line.

```file samples/marche/lexicon/says.txt 7-7
```

It reads "fait partie du" and "fait partie de la" as the relation `fait-partie-de`. So the fault is in the speaking only, and not in the reading.

What would you do? Here are three ways.

| The way | What it costs |
|---|---|
| Write the fact differently, so that its three parts read well one after the other | The owner chooses words for the program, and no longer the words of the organisation |
| Add to the persona a line that says how this relation is spoken | One more line for each relation, to correct when the relation changes |
| Accept the sentence as it is, as a short note that everyone understands | The agent speaks French with a fault |

The second way is the one that is designed: one sentence for each relation, written by the owner. The choice between the three belongs to each organisation, and your answer to this exercise is as good as mine.

The next part, The Engines, presents the methods that compute an answer: exact methods first, and then the one place where Aicha lets an AI model work, last and after a test.
