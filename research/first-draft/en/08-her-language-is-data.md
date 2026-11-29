---
number: 8
title: Her language is data
status: draft
---

The author of this project lives between Arabic, French and English, and the people an assistant like this is for speak those and a dozen more. An assistant that reads only English would be a demonstration. So the question was asked early: what, in her, is English? The answer was collected into two lists, and the two lists were moved out of the program into the folder.

**What she reads** is `lexicon/reading.txt`: the small words she passes over, the words that open a yes-or-no question, the words that ask who, what and where, the articles, and the words for yes, no, stop, change, hello and goodbye.

```
# Les mots qu'elle lit en français.
small: le la les un une des du de à au en et ou est sont que qui quoi où quand comment ...
what-is: qu est ce que | c est quoi | qui est
articles: le | la | les | l | un | une | des
ask-first: est est-ce y sont peut a ont
yes: oui | d accord | ok | vas y | écris le
no: non
cancel: annule | stop | laisse tomber
is-a: est-un | est-une
hello: bonjour | bonsoir | salut
```

**What she says** is `persona/sentences.txt`: each of her sentences, with numbered places for what she knows.

```
outside: Cela sort du domaine « {1} » (je connais {2} noms et {3} relations).
know-no-fact: Je connais {1}, et je n'ai aucun fait qui réponde à cela.
shall: Je l'écris ?
written: Écrit :
cannot-write: Je ne peux pas écrire cela. La base de connaissances dit : {1} ({2}). ...
```

The agent file says `speaks: fr`. A folder that names a language other than English and gives her only one of the two files is refused: she will not read French and answer in English.

The facts need nothing special. They are written in the language of the house:

```
Amina | tient | la boulangerie
le pain | coûte | 150 francs
la boulangerie | fait-partie-de | le marché
```

And the conversation follows:

```
> Combien coûte le pain ?
Aïcha : Le pain coûte 150 francs.
> Est-ce que la boulangerie fait partie du village de Zindara ?
Aïcha : Oui. La boulangerie fait partie de le marché. Le marché fait partie de le village
de Zindara.
```

That last answer shows what she does not do: she writes *de le marché*, where French contracts to *du marché*. She joins the three parts of a fact as they are written. A French reader understands and winces. It is printed here because it is what she says.

## A third language in an hour

The test of an idea like this is a language nobody planned for. During the campaign a Spanish folder was written: a neighbourhood pharmacy, sixteen facts, the two language files, one act. The program was not opened.

Four of its six golden questions were answered as written on the first run. The two that were not showed two things the program had assumed about sentences.

The first was the mark `¿`. It was glued to the first word, so *¿El* was a word she did not know. She now reads past the marks of Spanish sentences, and of Arabic ones.

The second was the yes-or-no question with no opening word, told in chapter 5. After those two corrections, both general, the folder answered six of six, held an act in Spanish, and refused in Spanish to write over the house's price.

## Arabic

Then a bakery in Arabic. Three things could have gone wrong: the script runs right to left; the article is joined to its noun; verbs change with who acts.

The first run refused the folder, for a reason that came as a surprise: the act's slots were named in Arabic, and a slot's name had to be Latin letters. A slot's name is a word people say (*change price*), so it belongs to their language; the rule was widened to any script. After that:

```
> من يدير المخبزة؟
عائشة: أمينة تدير المخبزة.
> هل المخبزة جزء من قرية الزيتونة؟
عائشة: نعم. المخبزة جزء من السوق. السوق جزء من قرية الزيتونة.
```

Six golden questions of six. The joined article needed nothing, because the facts and the questions both carry it. The verb forms needed the owner's lever from chapter 5: four lines in `says.txt`. And a whole act was held in Arabic, including the refusal to write a price over the house's own, said in the sentence the folder gave her.

The chat page turns itself right to left when the folder speaks Arabic.

## What stays English

Two things, both small and both known. The comment she writes at the head of her memory file is English in every folder. And her way of lowering capitals is her own for Latin letters; scripts with no capitals need none.

## Why this matters more than it looks

Moving the language into data was the correction of a design mistake as much as a feature. A program that holds its own English words holds, without saying so, a view of who its users are. A folder that carries its own words can be written by a teacher in Sfax or a pharmacist in Seville, and judged by the same guards.

## Where it stands

**Built.** Reading and speaking as two files of the folder; English built in; French, Spanish and Arabic folders that answer all their golden questions and hold acts.

**Designed.** Contractions and agreements as data (*de le* to *du*), so that her sentences are well formed in each language.

**Next.** A folder in Hausa and one in Tunisian Arabic, written with people who speak them.
