---
number: 7
title: Acts, and the yes
status: draft
---

So far she only answers. An assistant becomes part of a house's work when people can *tell* it things: the price of the day, a delivery, an absence. That is also the moment it becomes dangerous, because now it changes something. Aicha's answer is a small, fixed ceremony.

An act is a text file in `dialogues/`:

```
# One act: a member brings a crop to the shed, and she records the weight.
when: record a delivery | new delivery | i bring
ask member: Which member? | one of: binta, lamine, sira
ask crop: Which crop? | known: is-a crop
ask weight: How many kilos? | number
say: I record that {member} delivered {weight} kilos of {crop}.
write: {member} | delivered | {weight} kilos of {crop}
```

`when` gives the words that start the act. Each `ask` names a slot, the question that fills it, and its kind. `say` is the sentence she shows before writing. `write` is the fact, with the slots in place.

## The ceremony

```
> record a delivery
Dado: Which member? ('binta', 'lamine' and 'sira')
> sira
Dado: Which crop? ('millet', 'maize', 'groundnuts', 'tomatoes' and 'onions')
> tomatoes
Dado: How many kilos?
> 120
Dado: I record that sira delivered 120 kilos of tomatoes. Shall I write it?
      (yes, no, or change and what)
> no
Dado: Nothing is written.
```

She asks for one missing thing at a time. She offers the choices when they are few. She shows the whole sheet. And she **writes nothing before the yes**. After a *no*, the folder is as it was, to the byte; a guard compares.

A person who says it all at once is not made to repeat it:

```
> I bring 80 kilos of millet, I am Binta
Dado: I record that binta delivered 80 kilos of millet. Shall I write it?
> yes
Dado: Written: binta | delivered | 80 kilos of millet (memory/told.zknw).
```

A slot is filled from the line only when the words leave no doubt: one member named, one crop named, one figure. Two crops in the line, and she asks which.

## Five kinds of slot

| kind | what fills it |
|---|---|
| `one of: a, b, c` | one of the listed choices |
| `known: is-a crop` | a name her facts know, of that kind |
| `amount` | a figure with the unit said with it: *350 francs a kilo* |
| `number` | the figure alone |
| `text` | whatever the person writes, when she asked for it |

`number` exists because of a defect the campaign found. The act's sentence said "{weight} kilos", the person said "80 kilos", and an amount keeps its unit: she recorded *80 kilos kilos of millet*. The fix was a kind that takes the figure alone.

## Her memory is her own

What she is told goes into `memory/told.zknw`, a knowledge file she writes and a person may read. This one is from a sitting at the depot, where the author gave his name at the start:

```
facts
    cement | has-in-stock | 38

provenance
    cement | has-in-stock | 38 | source | text | told by Mansour, 2026-11-29 02:52
```

Each fact keeps who said it and when. From the next line on she answers with it, and its place is printed like any other.

She never writes into the house's `knowledge/`. That folder is the owner's. The line between the two shows when they disagree:

```
> note a price
Dado: Which crop?
> millet
Dado: What is its price?
> 320
Dado: I cannot write that. The knowledge base says: Millet sells for 300 francs a kilo.
      (knowledge/coop.zknw, line 20). It is the house's knowledge, and I change nothing
      in it. Nothing is written.
```

`sells-for` is a unique relation, and the house has spoken. What she was merely *told*, she may be told again: a second price for groundnuts replaces the first in her memory, and the sheet says so before the yes: *This replaces what I was told: Groundnuts sells for 350 francs a kilo.*

## Small rules that protect people

**A question never starts an act.** *Is there a new price?* holds the starting words "new price". A line that ends with a question mark is a question. The first version opened the act and began asking for a product.

**Changing one's mind is one word.** At the sheet, *change weight* empties that slot and asks again. *Stop* or *never mind* ends the act with nothing written.

**The page shows the sheet as a card.** On the chat page the facts to be written are drawn in a card titled "What I will write", with three buttons: *Write it*, *Leave it*, and *Change* for each slot. A unique fact that would replace another shows the old one under it.

## What an act is not

An act writes facts. It sends no message, pays nothing, and calls no other system. That is narrow on purpose: every effect she has is one line in one file that a person can read and delete. Acts that reach outside her folder are the next step, and they will pass through the same sheet and the same yes.

## Where it stands

**Built.** Acts as text files, five kinds of slot, the sheet, the yes, her memory with who and when, the refusal to write over the house's knowledge.

**Designed.** Acts that call a product's own function after the yes, each declared in the agent file and undone by a declared reverse.

**Next.** A page for the owner that lists what she was told this week, to move the lasting facts into the house's knowledge.
