---
number: 9
title: A model, and the court that judges it
status: draft
---

The fact says `keeps`. The customer says *who looks after the paint shelf*. The owner can add *looks after* to the words file, and should. But people will always find a wording nobody wrote down, and for that last stretch a small language model is the right tool, on one condition: that its job is made so narrow that its mistakes are cheap and visible.

## The job

The model is asked only when her rules, her facts and her texts read nothing. It is shown the person's line and a list of lettered choices, and it writes **one letter**.

```
What the person says: who looks after the paint shelf

Choices:
A. the person wants to: count the stock (count the stock)
B. the person asks: the paint shelf is part of what?
C. the person asks: who or what keeps the paint shelf?
D. the person asks: the paint shelf holds what?
E. none of these

The letter:
```

The choices are made from the folder: her acts, and the relations borne by a name the person said. The model sees no fact's other side: not *Salif*, not a price. It can repeat only what it was shown.

Then her rules take over.

```
> who looks after the paint shelf
Awa: I read this as: keeps. Salif keeps the paint shelf.
    why: salif | keeps | the paint shelf   (knowledge/depot.zknw, line 12)
step: named
```

She says what the model named, in the open, before the answer. If it named wrongly the person sees *I read this as: holds* and knows what happened. When it names an act, the act opens, and still waits for its yes. When it writes *none*, or a letter that is no choice, she says what she would have said without it.

A question is never offered an act as a choice, and a line said outside a conversation never opens one.

## The court

Which model? The folder decides, and proves it. `goldens/intents.txt` holds lines people say that her rules do not read, each with what it means:

```
Q: who looks after the paint shelf
A: ask keeps
Q: I have just counted what is on the shelves
A: do count-the-stock
Q: is the cement any good
A: none
```

`aicha court <folder>` gives every line to the model the folder names and sets its choice beside the one written.

- A **gain** is a line the model names as written. Without the model she read nothing there.
- A **loss** is a line where the model names something else. She would then answer beside the question, which is the one thing she is built not to do.
- A line it leaves at *none* when it meant something is neither: she is where she was.

The model is **upheld** when gains outnumber losses and an exact sign test says the difference is no accident: the chance of that many gains among the lines that differ, if gain and loss were equally likely, is 1 in 20 or less. Four gains of four is 1 chance in 16 and is refused. Five of five is 1 in 32 and is upheld.

The verdict is a file in the folder, and it names the model file and a mark of the intents it was given on. Name another model, or change one line of the intents, and the verdict no longer counts: she answers without the model until the court sits again. A guard holds each of those.

## What was measured

The model in this book is Granite 4.0 1B, a file of 1.7 GB, run on a laptop's processor through the Softanza engine.

| lines | named as written | gained | lost | chance |
|---|---|---|---|---|
| the depot's own 14 | 14 | 12 | 0 | 1 in 4,096 |
| 16 fresh lines, measured once | 14 | 11 | 2 | 92 in 8,192 |

Both rows matter, and the second matters more. The wording of the choices was changed once while looking at the first fourteen lines: written as bare relation names the model named 9 of 14, written as questions it named 14. Lines used to tune a wording cannot then be its fair measure. So sixteen new lines were written and judged one single time.

The two losses there are instructive. *Who do I see about trowels on the tool wall* names two things she knows, and the model chose what the wall holds. *White paint, what is the damage* is an idiom for price that a model of this size does not know.

It takes 1.3 seconds a line, and about 20 seconds to load the model the first time.

## Why a court and not a setting

It would be simpler to let the owner switch a model on. The court exists because "this model is good" is not a property of a model. It is a property of a model **on a folder**. A model that names the depot's lines well may confuse a clinic's. The folder's own lines are the only fair exam, and writing them down is an hour of the owner's time that also documents how the house's people actually speak.

The court also gives the owner a way to say no. A larger model that loses three lines and gains ten is refused by arithmetic, and the smaller one stays.

## The size of the door

The same engine could let a model write the whole answer. The project chose the narrow door, and one of its own measures says why: asked to write Softanza code, small local models pass 1 to 7 of 38 tasks. Asked for one letter among a folder's own choices, this one names 14 of 16 unseen lines. The work was in finding the job that a small, private, offline model does well.

## Where it stands

**Built.** The closed choice, the letter, "I read this as", the court with its exact test, the verdict bound to the model and the intents. One model upheld on one folder.

**Designed.** A second kind of help from the model: choosing which known name a misspelt or half-said name means.

**Next.** The court sitting on folders in French and Arabic, with the models that read those languages.
