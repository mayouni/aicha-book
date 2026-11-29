---
number: 5
title: Reading a question
status: draft
---

She reads a question the way a careful clerk reads a form: she looks for what she knows, and notes what she could not place.

Take *How much is the indigo cloth at the cloth stall?* She makes the line plain (small letters, marks removed) and looks for three kinds of thing.

**Names.** `indigo cloth` and `the cloth stall` are subjects or objects of her facts. `cloth` alone, inside the longer names, is not a third find.

**Relations.** No relation is written in the question as the facts write it. The folder's file of the words people use has a line for that:

```
# lexicon/says.txt
price | how much = costs
keeps | owner of | owns = runs
the baker's | the bread stall = the bakery
```

So `how much` is read as `costs`.

**Small words.** *is, the, at* carry no meaning for her and are passed over.

Every remaining word is one she **did not read**. Here there is none. Had the person written *How much is the indigo cloth today?*, the answer would come with a line under it:

```
A: Indigo cloth costs 4000 francs a length.
not read: 'today'
step: partial
```

That line is a small thing with a large effect. The person sees at once that "today" played no part in the answer, and can judge whether it mattered.

## From what was read to an answer

What she does next depends only on the count of names and relations.

| she read | she does |
|---|---|
| one name, one relation | gives the fact: the side the name stands on decides which way she reads first |
| a relation alone | gives every fact of that relation, when every word was read |
| a name alone, asked "what is" or "tell me about" | gives what the thing is, or all she knows of it |
| several names and a relation | looks for the chain that links them, and says yes only when it closes |
| nothing she knows | says the question is outside her domain |

*Who sells ginger?* and *What does the spice stall sell?* use the same relation from its two ends. The name before the relation is its subject, the name after is its object; if that reading finds nothing she tries the other.

## Never beside the question

The rule that cost the most work is a refusal: she does not answer *beside* the question. When she knows the names and no fact answers, she says exactly that.

```
> What is the price of bread?
A: I know 'bread', and I have no fact that answers this.
not read: 'price'
step: no-fact
```

The first version of the program answered this with what the bakery sells. It was a true fact about bread and it was not an answer. A person who asks a price and is told who sells the thing has been given noise in a confident voice. The author's instruction on reading three such answers was to repair them and then test the rung "in depth and more systematically to build on solid ground", and that sentence became the rule for every rung after it.

When a word she did not read is close to a name she knows, she offers the name:

```
> When does school finish?
A: I have no fact that answers this. Close to your words, I also know 'the lower school',
'the upper school', 'baobab primary school' and 'the school day'.
```

## The owner's lever

When a real person's wording is not read, the remedy is one line in `says.txt`. The test campaign's Arabic folder shows why this file matters beyond synonyms. Arabic verbs change with who acts: the fact says the bakery *sells* in the feminine, and a person asks who sells in the masculine. One line maps the forms:

```
يبيع | يباع = تبيع
```

The Spanish folder needed the plural of *costs* the same way. The program stays ignorant of grammar; the folder's owner, who knows the language, writes the few forms that people use.

## Yes-or-no, in any language

English opens such a question with *is, does, can*. French has *est-ce que*. Spanish and spoken English often have nothing but the mark at the end: *¿El mostrador forma parte del barrio?*, or *The bakery is part of the market?* A line that ends with a question mark and holds none of the words that ask *who, what, where* wants a yes or a no. The Spanish folder taught her that; before it, such a question got its facts and no "Sí".

## Where it stands

**Built.** Reading by names, relations, the words people use, with the unread words printed; the five shapes of answer; the refusal to answer beside.

**Designed.** A reader that conjugates and declines for the languages that need it, as data.

**Next.** A view for the owner of the questions that ended in "no fact", gathered from the transcripts, since each one is a line someone could add.
