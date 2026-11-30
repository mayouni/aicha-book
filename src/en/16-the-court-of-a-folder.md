---
id: the-court-of-a-folder
part: 4
number: 16
title: The court that admits a model
subject: court
stage:
  built: "a court for the model a folder names: the folder's own lines of free words, each with what it means; the program alone and the program with the model heard on every line; an exact test on the lines only one of them reads; a verdict kept in the folder, bound to that model and to those lines"
  designed: "a court that sits again by itself when the lines or the model change; a second verdict on lines written by someone who did not write the first"
  next: "the court of an organisation, on a hundred lines its people said, with as many lines that mean nothing as lines that mean something"
status: draft
research: research/ch16.md
---

The court of a folder decides whether the agent may ask the model that its folder names. In this chapter I show its three parts: the lines it hears, the test it applies, and the verdict it writes. I run it on the depot. I say what the verdict is bound to, and what makes it fall. I give the figures of a second sitting on lines the first had never seen, and I end on two verdicts for you to compute.

## What is usually done

The AI industry chooses a model by its rank on public test sets, and then by trying it. To judge the answers of an agent in large numbers, it often asks a second, larger model to score them. Where it compares two versions, it runs both on live traffic and reads the difference. A small set of an organisation's own lines, with a test that says whether a difference could be chance, is rare.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**A model is admitted to a folder by a court: the model is tried on the organisation's own sentences, beside the program working alone, and it is kept only when its gains are too large to be chance.**

The rule is the library's, from its note on governing models, of November 2026: a challenger is upheld "only when its gains g among the n = g + l discordant items are improbable as chance: the exact one-sided sign test". The library's design of its model flow adds who may judge: "No LLM judge."

## The lines

A folder that names a model keeps a file of lines said in free words, each with what it means.

```file samples/depot/goldens/intents.txt 3-30
```

Fourteen lines. Each `Q` is something a person says at the depot, in words the program does not read by itself. Each `A` is its meaning, in one of three forms: `ask` and a relation of the knowledge, `do` and an act of the folder, or `none`.

The owner writes this file, and it is the hardest file of the folder to write well. The lines must be what people really say. The meanings must be what the organisation wants understood. And the last two lines matter as much as the first twelve: a line that means nothing the folder holds, where the right reading is to decline.

The check holds the file to the folder. A meaning that names a relation the knowledge does not hold, or an act the folder does not declare, is refused.

## The sitting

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
In words: The court gives each of the depot's fourteen lines to the model. The model reads all fourteen as written, where the program alone read two. Twelve lines are gained and none lost, a result with one chance in 4,096 of arising by luck, and the model is upheld.
:::

Upheld! Read the summary line, figure by figure.

The court heard every line twice. Once with the program alone: it read {{n:court.floor.right}} of the fourteen, the two whose right answer is `none`, since it reads nothing in them and says so. Once with the model: {{n:court.model.right}} of fourteen.

Then it set aside the lines on which the two agree, and counted the others. A line the model reads and the program does not is a gain. A line the program reads and the model spoils is a loss. Twelve gains, no loss.

## The test

The question is whether twelve to nothing could be luck. Suppose the model were worth no more than the program alone. Each line on which they differ would then fall to one side or the other like a coin. Twelve coins all falling on the same side has one chance in 4,096: a half, multiplied by itself twelve times.

The court upholds a model when it gained more than it lost and that chance is one in twenty at most. It is an exact count, with no approximation in it, and it has a name in statistics: the sign test.

Two things about this test are worth more than its arithmetic.

It looks only at the lines where the two differ. A model that reads fourteen lines the program also reads has proved nothing, and the court says so by ignoring them.

And a loss counts against the model as much as a gain counts for it. A model that reads ten new lines and spoils four that the program read has gained six lines on the page and little in the test. A lost line is the costly one: the organisation had a right answer, and the model took it away.

No model judges anything in this court. The right meaning of each line is written in the file, by the owner. A program compares.

## The verdict

```file samples/depot/models/court.txt 2-12
```

The verdict is a file of the folder, eleven lines long. It names the model, the lines it was heard on, the two scores, the gains, the losses, the chance, the cost of a line, the day, and the word: `upheld`.

The agent reads this file each time it starts, and the verdict is bound twice.

It is bound to the model. A verdict given on one file does not admit another, even of the same family.

And it is bound to the lines. The entry `intents` is a mark computed from the words of the lines file. Change one line, add one, and the mark no longer matches: the verdict falls, and the agent answers without the model until the court has sat again. The check says which of the three states a folder is in: the model is absent from the machine, the model has no verdict for these lines, or the model was upheld.

So a model cannot be slipped into a folder, and the lines cannot be changed under a verdict. Whoever reads the folder reads what was tested, on which day, with what result.

## A second sitting

Fourteen right of fourteen deserves suspicion, and I had a reason for it. Between the first sitting and this one, the way the program puts its question to the model was changed. At the first sitting the model read {{n:court.first.right}} of the fourteen. The choices were then worded as questions, and it read fourteen. The model was the same. The lines had been looked at while the wording was repaired, and lines that have been looked at are no longer a fair test.

So {{n:court.fresh.lines}} lines were written afterwards, by the same hand, and judged once. The model read {{n:court.fresh.right}} of them. It gained {{n:court.fresh.gained}} lines and lost {{n:court.fresh.lost}}, and the chance of that is {{n:court.fresh.chance}}: about one in ninety, still under one in twenty.

That second figure is the one I trust. It has two losses in it, which is what a real model looks like. And it has a bound of its own: the same person wrote both sets of lines.

## What I refused

**I refused the public rank.** A model's place on a test set that no organisation wrote says little about the depot's fourteen lines. The court hears the folder's lines and no others.

**I refused a model as the judge.** The meaning of each line is written by the owner, and the comparison is a program's.

**I refused to uphold on gains alone.** A count of new lines read is the figure a seller quotes. The court counts the losses beside them and asks whether the difference could be chance.

**I refused a verdict that travels.** The verdict names its model and marks its lines. It admits nothing else.

## How this chapter is checked

The court is held by the guard of the model, with a stub in the model's place: a verdict given on another model does not count, a verdict given on other lines does not count, a verdict that refuses does not uphold, a line named as something else is counted as a loss. A second guard runs the real court on the real model.

The deliberate faults break the court itself: it upholds on gains alone, whatever the chance; it writes no verdict; it sits with no model on the machine; the mark of the lines does not follow their words. Each was noticed.

The court of this page sat with {{n:court.model}} on {{n:measures.day}}, on {{n:measures.machine}}.

## Where the usual way is better

The AI industry is ahead in the size of its tests. Its public sets hold thousands of lines, and its live comparisons millions. The depot's court heard fourteen, then sixteen.

The AI industry is ahead in what it measures. Fluency, helpfulness, tone: a judge model scores what no written answer could. The court scores one thing, a choice against a written meaning.

The AI industry is ahead in independence. Its test sets are written by people who did not build the system. The lines of this chapter were written at the desk that wrote the program.

Aicha is ahead in whose test it is: the organisation's own lines. It is ahead in the losses, which are counted. And it is ahead in the binding: the verdict falls when the model or the lines change, without anyone having to remember.

## What is built, what is designed

A folder's model is heard on the folder's lines and upheld by an exact test, and the verdict is bound to both. A court that sits again by itself when either changes is designed. So is a second verdict on lines written by someone who did not write the first.

## Try it yourself

Two courts have sat. Compute each verdict before you read mine.

The first model gained five lines and lost one. Six lines differ. For the model to do this well by luck, five or six coins of six must fall its way. There are sixty-four ways for six coins to fall. Six of them have exactly five on one side, and one has all six. Seven in sixty-four: about one in nine. Not upheld.

The second gained eight and lost one. Nine lines differ, and there are 512 ways. Nine of them have eight on the model's side, one has all nine. Ten in 512: about one in fifty. Upheld.

Now look at what separated them: three more lines. The first model may be exactly as good as the second, and the court could not tell on six lines. A court does not say that a model is bad. It says that six lines are too few to tell, and the remedy is more lines.

That is the unfinished part, and it is the organisation's work. How many lines should the depot's file hold before its verdict means what a manager thinks it means? And how many of them should mean `none`? The depot has two. I have set no minimum in the program, and I think one is owed.

The next chapter leaves the single folder: several bodies of knowledge side by side, and the question of which one a line belongs to.
