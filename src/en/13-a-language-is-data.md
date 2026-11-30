---
id: a-language-is-data
part: 3
number: 13
title: A language is data
subject: language
stage:
  built: "an agent in any language from two files of its folder: the words it reads and the sentences it says; folders in English, French, Spanish and Arabic, each with its golden questions answered as written; a folder that names a language and gives neither file is refused"
  designed: "a way for the owner to write how a relation is said, where the plain order of a fact reads badly"
  next: "a folder in a language this desk does not read, written and judged by its own speakers"
status: draft
research: research/ch13.md
---

A language, for this program, is data: two files in the folder, one for the words the agent reads and one for the sentences it says. In this chapter I show a market that speaks French, a pharmacy that speaks Spanish and a bakery that speaks Arabic, all run by the same program, which knows none of the three. I open the two files. I show what the folder must give and what the check refuses. I end on a French sentence that is correct in its facts and wrong in its grammar.

## What is usually done

The AI industry's large models were trained on text in many languages and answer in most of them with no preparation. Their quality follows the amount of text each language had: high for English, lower for a language with few written pages, and the AI industry calls the second kind low-resource languages. An organisation that works in one of those has little say in how the model reads and writes it.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**The program holds the rules of reading and no language; the words read and the sentences said are two files that the owner writes.**

## One line names the language

The French market's file is the market's file of chapter 3, in French, with one line changed in kind.

```file samples/marche/aicha.zpia 2-10
```

`speaks: fr`. The program reads English by itself: its small words, its question forms and its sentences are inside it. For any other value of `speaks`, the folder must give the two files, and a folder that names a language and gives neither is refused, with a sentence that names both: `lexicon/reading.txt`, the words the agent reads, and `persona/sentences.txt`, what the agent says.

The knowledge needs nothing special. It was always the organisation's words.

```file samples/marche/knowledge/marche.zknw 9-14
```

Facts of three parts, in French, with their accents and their apostrophes. The relations are French words, and the three laws keep their names: a law is a word of the format.

## The words it reads

```file samples/marche/lexicon/reading.txt 2-8
```

Seven of its lines. Each begins with a key that the program knows, and gives the French words for it.

`small` is the list of chapter 12: the words that carry no name and no relation. `what-is` gives the ways to ask what a thing is, and `about` the ways to ask for everything on a name. `articles` lists what may stand before a name, so that "le pain" is also found as "pain". `ask-first` gives the words that open a question wanting a yes. Then come the words of a conversation: what counts as a yes, as a no.

The rules of the last chapter are untouched. Small words are set aside, a name is found without its article, a question that opens on a listed word wants a yes. The rules are the program's, and their words are now the folder's.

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

Read from the folder alone. "Qui" and "de" are small words of the first file. "S'occupe de" is a line of the French lexicon, which gives it to the relation `tient`. "La boulangerie" is a name of the knowledge. Even the word for "line" in the reason is French: `ligne`.

## The sentences it says

The second file holds every sentence the agent says that is not a fact.

```file samples/marche/persona/sentences.txt 2-9
```

Eight of its lines. Each key names one situation of the program, and each sentence is the owner's. The places `{1}`, `{2}`, `{3}` receive what the agent knows: the domain's name and its two counts, in the first line.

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

The first chapter's refusal, in the owner's French, with French quotation marks. The step and the exit code are the same in every language: a product that calls the agent reads those, and they are not words.

The check holds this file to the program. A key that names none of the agent's sentences is refused. So is a sentence that has lost one of its places: an owner who translates the refusal and drops `{1}` would have an agent that says "outside the domain" of nothing. And the owner may write fewer sentences than the program has: a situation with no line keeps the English one.

A persona is more than a name, then. Chapter 3 renamed the agent. This file gives it its way of speaking: curt or courteous, formal or familiar, every sentence chosen by its owner.

## Three more scripts

The pharmacy's folder is in Spanish, with its opening question marks. Its six golden questions are asked in one command.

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

The bakery's folder is in Arabic, written from right to left, with an article that is joined to its noun.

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

The same steps, the same reason, the same exit code. The agent's name is in Arabic letters, and so is the domain's. The Arabic question mark closes the question. The article `ال` is one line of the reading file, and the rule that finds a name without its article works on a prefix as it does on a separate word.

The question says "يدير" and the fact says "تدير": the verb agrees with a man in one and a woman in the other. The program knows nothing of that agreement. A line of the bakery's lexicon gives the first form to the second.

Nothing in the program was changed for any of these folders. That is the claim of the chapter, and the plates are its proof: three languages, two scripts, two directions of writing, and one program that was not told.

## What I refused

**I refused a language inside the program, beyond the first.** English is there because the program had to start somewhere. Every other language is a folder's, so that an organisation whose language has few written pages is served exactly as well as one whose language has billions.

**I refused translation.** The agent does not translate a question into English to read it, or an answer from English to say it. A French fact is read and said in French. A translated answer is a generated one.

**I refused a sentence the owner did not write.** Every refusal, every question of an act, every greeting is a line of a file. An owner who dislikes how the agent speaks changes that line.

**I refused to let a translation lose a place.** A sentence whose `{1}` was dropped is refused by the check, with the key and the place named.

## How this chapter is checked

Each folder holds its own golden questions, and each set is asked at every compilation: eight in French, six in Spanish, six in Arabic. A guard holds the two files: a key that names no sentence, a sentence that lost its place, a language named with no file to read it by. The deliberate faults break them: a language the program does not read is accepted with nothing to read it by, a sentence may lose the place for what the agent knows, the folder's small words are not taken. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in having no file to write. A large model answers in French, Spanish and Arabic the moment it is asked. Here somebody who speaks the language writes two files first, a few dozen lines together.

The AI industry is ahead in grammar. A model makes its words agree. The program says a fact in the order it was written, and the last section of this chapter shows the price.

The AI industry is ahead in mixing. A person who begins in French and ends in Arabic is followed by a model. A folder speaks one language.

Aicha is ahead in the languages the AI industry serves least. The reading and the saying are files, and their quality is the care of the person who wrote them. It is ahead in the voice, which is the owner's sentence by sentence. And it is ahead in sameness: the step, the reason and the exit code do not depend on the language.

## What is built, what is designed

A folder speaks the language its two files give it, and four languages are held by their golden questions. A way for the owner to write how a relation is said is designed.

## Try it yourself

Here is a golden question of the French market, answered as written.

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
In words: The agent of the French market is asked whether the bakery is part of the village. It says yes and gives the two facts of the chain, each said in the order it is written.
:::

A reader of French winces. "De le marché" is not French: "de" and "le" join into "du". The answer is true, the chain is right, and the sentence is wrong.

It is wrong for a reason that is the design itself. The program says a fact in the order of its three parts and adds nothing. The join of "de" and "le" is grammar, and the program has none. The question was read correctly with "du", because the owner listed that form in the lexicon. Saying is the other direction.

What would you do? You could write the fact differently, so that its plain order reads well. You could ask for a line in the persona that says how this relation is spoken. Or you could accept the sentence as it is, as a clerk's note that everyone understands. The second is designed and not built, and I have not chosen its form: a sentence for each relation is simple, and it is one more file to keep true.

The next part names the engines that compute an answer: exact methods first, then the one place where this program lets a model speak, last and under a court.
