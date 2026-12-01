---
id: the-court-of-a-folder
part: 4
number: 16
title: The court that admits a model
subject: court
stage:
  built: "a test of the model that a folder names, which the program calls a court: the folder's own sentences in free words, each with its meaning; the program alone and the program with the model heard on every sentence; an exact computation of chance on the sentences where the two differ; a verdict kept in the folder, tied to that model and to those sentences"
  designed: "a court that runs again by itself when the sentences or the model change; a second verdict on sentences written by another person than the first"
  next: "the court of one organisation, on a hundred sentences that its people said, with as many sentences that mean nothing as sentences that mean something"
status: draft
research: research/ch16.md
---

The court is the test that decides whether Aicha, the AI agent of this book, may ask the AI model that its folder names. The program gives this test the name of a court because it hears two sides, the program alone and the program with the model, and writes a verdict, which is the decision of a court. In this chapter I show its three parts: the sentences that it hears, the count that it makes, and the verdict that it writes. I run it on the depot of the two chapters before. I say what the verdict is tied to, and what cancels it. I give the result of a second court, on sentences that the first had never heard. I end with two verdicts for you to compute.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry chooses a model in three usual ways.

| The usual way | What it is |
|---|---|
| The public rank | Models are compared on public lists of questions, and a team takes a model that stands high in the list. |
| A model as the judge | To judge thousands of answers of an agent, a second and larger model gives each answer a score. |
| Two versions, side by side | Two versions of a system answer real users, and the team compares the results. |

None of these three ways uses the organisation's own sentences, each with its written meaning, and a computation that says whether a difference could be luck.

## The principle of this chapter

**A model is admitted to a folder by a court: the model is tried on the organisation's own sentences, beside the program working alone, and it is kept only when its gains are too large to be chance.**

No model judges anything in this court. The right meaning of each sentence is written in a file by the owner, who is the person of the organisation that writes the folder. A program compares. At the end, the court says of the model that it is upheld, which means accepted, or that it is refused.

## The sentences

A folder that names a model keeps a file of sentences in free words: sentences that people say, and that the program does not read by itself. Each sentence is written with its meaning. In this chapter, to read a sentence is to find its meaning, and to read it as written is to find the meaning that the owner wrote. The file is named `intents.txt`, because an intent is what a person means, and the folder keeps it in `goldens/`, the part of the folder for the questions whose right answers the owner wrote in advance. Here are its first two sentences, at the depot.

```file samples/depot/goldens/intents.txt 3-6
```

Each line `Q:` is something that a person says at the depot. Each line `A:` is its meaning. Here the meaning is `ask keeps`: the person asks a question about the relation `keeps`. A relation is the word that links two names in a fact, as in "Salif keeps the paint shelf".

A meaning has three possible forms, and here is the second one.

```file samples/depot/goldens/intents.txt 21-22
```

The meaning is `do count-the-stock`: the person begins an act that the folder declares. An act is something that the agent does for the organisation, and at the depot the one act is to count the stock.

And here are the last two sentences of the file.

```file samples/depot/goldens/intents.txt 27-30
```

Their meaning is `none`: the sentence means nothing that the folder contains, and the model must name nothing.

The depot's file has fourteen sentences: nine that ask about a relation, three that begin the act, and two that mean nothing. The owner writes this file, and it is the hardest file of the folder to write well. The sentences must be what people really say. The meanings must be what the organisation wants the agent to understand. And the two sentences with `none` are as important as the twelve others.

The program checks this file against the rest of the folder. A meaning that names a relation which the knowledge does not contain, or an act which the folder does not declare, is refused.

## The court at work

The command is `court`, followed by the folder. I run it on a computer that has the model.

::: plate The court sits on the depot's model
```aicha needs=model
> aicha court samples/depot
  [RIGHT] who looks after the paint shelf  ->  ask keeps
  [RIGHT] who is in charge of the cement bay  ->  ask keeps
…
  [RIGHT] I have just counted what is on the shelves  ->  do count-the-stock
…
  [RIGHT] is the cement any good  ->  none
  [RIGHT] tell me a story about paint  ->  none
Lines: 14; the reading with no model right on 2; the model right on 14; gained 12, lost 0; chance 1 in 4096.
The model granite-4.0-1b-Q8_0.gguf is upheld. The verdict is in models/court.txt.
exit: 0
```
In words: The court tests the depot's fourteen sentences with the model. The model reads all fourteen as written, where the program alone read two. Twelve sentences are gained and none lost, a result with one chance in 4,096 of arising by luck, and the model is upheld.
:::

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `court`, and the place of the depot's folder. Then the court prints one line for each sentence. I show five of the fourteen, and each line `…` stands for lines that I left out.

A line begins with `[RIGHT]` when the model gave the meaning that is written in the file. After the sentence comes an arrow, and then the meaning that the model gave. When the model gives another meaning, the line begins with `[WRONG]`, and the written meaning is printed beside it. Here all fourteen lines begin with `[RIGHT]`.

The line that begins with `Lines:` is the summary, and I read its numbers one by one.

| In the summary | What it means |
|---|---|
| `Lines: 14` | The court heard the fourteen sentences. The program calls each sentence a line. |
| `the reading with no model right on 2` | Without the model, the program gave the written meaning for {{n:court.floor.right}} sentences. |
| `the model right on 14` | The model gave the written meaning for {{n:court.model.right}} sentences. |
| `gained 12, lost 0` | On twelve sentences, the model did better than the program alone. On none, it did harm. |
| `chance 1 in 4096` | A result as good as this would come by luck one time in 4,096. |

Why is the program alone right on two sentences? Because it finds the meaning of none of the fourteen: that is why the owner put them in this file. So it is right on the two sentences whose written meaning is `none`, and on no other. With the model, one of these two is still decided by the program alone: for the story about paint, the model is not asked, as chapter 15 showed, and the result `none` is counted like the others.

The line before the last gives the verdict. It names the file of the model, and it says that the model is upheld. It also says where the verdict is written: in the file `models/court.txt` of the folder. And `exit: 0` means that the command ended well.

## Gains and losses

The court hears each sentence twice, once with the program alone and once with the model. Then it counts.

| On one sentence | What the court counts |
|---|---|
| The model gives the written meaning, and the program alone did not | A gain |
| The model gives a meaning, and it is not the written one | A loss |
| Any other case: both are right, or neither finds a meaning | Nothing: this sentence does not separate them |

A loss is the costly case. The model named something, the agent would answer with it, and the person would receive an answer that does not fit their question.

Two things about this count matter more than its arithmetic.

It looks only at the sentences where the two differ. A model that reads fourteen sentences which the program also reads has proved nothing, and the court ignores them.

And a loss counts against the model as much as a gain counts for it. Suppose that a model gains ten sentences and loses four others, so that fourteen sentences differ. The difference is six sentences in its favour, and that looks good. But the computation of the next section gives 1,471 ways of 16,384 for such a result to be luck, which is about one chance in eleven. The court refuses that model.

## Could it be luck?

The depot's model gained twelve sentences and lost none. Could that be luck?

Suppose that the model is useless: it harms as often as it helps. Then each sentence where the two differ is a gain or a loss with equal chance, like a coin that is thrown and that falls on one of its two faces. Twelve coins that all fall on the side of the gain: the chance is one half, multiplied by itself twelve times. That is 1 in 4,096.

When there are losses too, the court counts all the ways in which the coins can fall, and among them the ways that are as good for the model as its result, or better. The exercise at the end of this chapter does that count by hand.

The court upholds a model on two conditions. The model gained more sentences than it lost. And the chance that the result is luck is one in twenty at most. One in twenty is the usual limit in statistics, and the program takes it. Here the chance is far smaller, so the model is upheld.

This computation is exact: it counts the ways in which the coins can fall, and it uses no approximation. Statistics calls it the sign test.

## The verdict

The court writes its verdict in a file of the folder.

```file samples/depot/models/court.txt 2-12
```

| The line | What it says |
|---|---|
| `model` | The file of the model that was tested |
| `intents` | A mark that the program computed from the text of the file of sentences |
| `lines` | The number of sentences |
| `floor right` | The sentences that the program alone read as written. The program calls this result the floor: the level that the model must improve. |
| `model right` | The sentences that the model read as written |
| `gained` and `lost` | The gains and the losses |
| `chance` | The chance that the result is luck |
| `milliseconds a line` | The time that the model took for one sentence, in thousandths of a second |
| `date` | The day of the court |
| `verdict` | `upheld`, or `refused` |

The agent reads this file each time it starts, and the verdict is tied to two things.

It is tied to the model. A verdict that was given on one file of a model does not admit another file, even a model of the same family, which is a group of models made by the same company.

And it is tied to the sentences. The mark after `intents` is a number that the program computes from every letter of the file of sentences. Change one sentence, or add one, and the mark no longer agrees. The verdict is then cancelled, and the agent answers without the model until the court has run again.

The command `check`, which examines a folder, says in which of three states the model is.

| The state | What the agent does |
|---|---|
| The model's file is not on this computer | It answers without the model. |
| The model has no verdict for these sentences | It answers without the model. |
| The model was upheld | It asks the model, as the last step. |

So a model enters a folder only through this test, and a changed sentence cancels the verdict. A person who reads the folder reads what was tested, on which day, and with what result.

## A second court, on sentences never heard

Fourteen right answers of fourteen is a result to doubt, and here is why. These fourteen sentences served to prepare the depot's folder: the list of choices that the model receives was corrected while they were being tried. Sentences that served for a repair cannot judge that repair.

So a new list of {{n:court.fresh.lines}} sentences was written afterwards, and the court heard it once. The table gives the result of that one hearing.

| | The list of this chapter | The new list, never heard before |
|---|---|---|
| Sentences | {{n:court.lines}} | {{n:court.fresh.lines}} |
| Read as written by the model | {{n:court.model.right}} | {{n:court.fresh.right}} |
| Gained | {{n:court.gained}} | {{n:court.fresh.gained}} |
| Lost | {{n:court.lost}} | {{n:court.fresh.lost}} |
| The chance of luck | {{n:court.chance}} | {{n:court.fresh.chance}}, about 1 in 90 |

Where does 92 come from? On the new list, thirteen sentences differ: eleven gains and two losses. Thirteen coins can fall in 8,192 ways. In 1 of these ways, no coin is against the model. In 13 ways, one coin is against it. In 78 ways, two coins are against it. That is 1 + 13 + 78 = 92 ways.

The folder that the court heard on that day is kept with the program. Here are its sixteen sentences, each with the meaning that its author wrote under it.

```file records/second-list/goldens/intents.txt
```

And here is the verdict that the court wrote in that folder, in the form that this chapter read above.

```file records/second-list/models/court.txt 2-12
```

Read this verdict with the table of gains and losses. Three of the sixteen sentences are written with the meaning `none`. The program alone is right about them, because it reads nothing in them: this is the line `floor right`. With the model, fourteen sentences get their written meaning: these three, and eleven others, which are the gains. For the two sentences that remain, the model gave a meaning that is not the written one: these are the two losses.

The column of the new list is the one that I trust. It has two losses, and every model makes some errors. Its chance of luck is still smaller than one in twenty, so the model is upheld on these sentences too. And it has a limit of its own: the same person wrote the two lists, so the second list may resemble the first.

The rule is for you as well. When you repair a folder after you looked at its test sentences, write new sentences before you believe the result.

## What I chose not to do

**I refused the public rank.** The place of a model in a public list, which no organisation wrote, says little about the fourteen sentences of the depot. The court hears the sentences of the folder, and no others.

**I refused a model as the judge.** The owner writes the meaning of each sentence, and a program compares.

**I refused to admit a model on its gains alone.** The number of new sentences that a model reads is the number that a seller gives. The court counts the losses beside it, and asks whether the difference could be luck.

**I refused a verdict that can be carried elsewhere.** The verdict names its model and carries the mark of its sentences. It admits nothing else.

## The tests behind this chapter

A guard is a small program that tests Aicha. One guard tests the court on a computer with no model: a small piece of program stands in the place of the model, and answers what the guard chose. It verifies four things: a verdict given on another model does not count, a verdict given on other sentences does not count, a verdict `refused` admits nothing, and a sentence that the model names wrongly is counted as a loss. A second guard runs the real court with the real model.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are four of them, each in its own broken copy.

1. In the first copy, the court upholds a model on its gains alone, whatever the chance.
2. In the second copy, the court writes no verdict.
3. In the third copy, the court runs although the computer has no model.
4. In the fourth copy, the mark of the sentences does not change when a sentence changes.

A guard noticed each one.

The court of this chapter ran with {{n:court.model}} on {{n:measures.day}}, on {{n:measures.machine}}.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha |
|---|---|---|
| The size of the test | Public lists hold thousands of questions, and comparisons on real users hold millions. | The depot's court heard fourteen sentences, and then sixteen. |
| What is measured | A model that judges gives a mark for the ease of a text, for its usefulness, for its tone. | The court measures one thing: a choice, compared with a written meaning. |
| Independence | The public lists are written by people who did not build the system. | The sentences of this chapter were written by the person who wrote the folder. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| Whose test it is | The organisation's own sentences |
| The losses | They are counted, beside the gains. |
| The tie | The verdict is cancelled when the model or the sentences change, and no person has to remember it. |

## What is built, what is designed

The court is built: it hears the model of a folder on the folder's own sentences, it admits the model by an exact computation of chance, and its verdict is tied to the model and to the sentences.

Two things are designed, which means that their plan is written and that they are not built. The first is a court that runs again by itself when the model or the sentences change. The second is a second verdict, on sentences written by another person than the first.

## Try it yourself

Two courts have run. Compute each verdict before you read mine. Remember the two conditions: more gains than losses, and a chance of luck of one in twenty at most.

**The first model gained five sentences and lost one.** Six sentences differ, so think of six coins. Each coin has two faces, so six coins can fall in 2 × 2 × 2 × 2 × 2 × 2 ways, which is 64. For the model to do this well by luck, five coins or six must fall on its side. With five, one coin is against the model, and that coin can be any of the six: 6 ways.

| | The number of ways |
|---|---|
| Six coins can fall in | 64 ways |
| Exactly five fall on the side of the model in | 6 ways |
| All six fall on the side of the model in | 1 way |
| So five or six fall on its side in | 7 ways of 64 |

Seven in 64 is about one in nine. One in nine is a larger chance than one in twenty, which is the limit of the court, so the model is not upheld.

**The second model gained eight sentences and lost one.** Nine sentences differ, and nine coins can fall in 512 ways: 2 multiplied by itself nine times. Eight fall on the side of the model in 9 ways, because the one coin against it can be any of the nine. All nine fall on its side in 1 way. That is 10 ways of 512: about one in fifty, which is a smaller chance than one in twenty. The model is upheld.

Now look at what separated the two models: three more sentences. The first model is perhaps as good as the second, and the court could not know it from six sentences. A court does not say that a model is bad. It says that six sentences are too few to know, and the remedy is to write more sentences.

One question remains, and it belongs to the organisation. How many sentences must the depot's file contain before a manager can rely on its verdict? And how many of them must mean `none`? The depot has two. The program sets no minimum, and the arithmetic above tells you what a small number of sentences can prove.

The next chapter leaves the single folder. An organisation often keeps several folders side by side, and a question must go to the right one.
