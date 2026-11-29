---
id: guards-and-deliberate-faults
part: 7
number: 24
title: Guards and deliberate faults
subject: guards
stage:
  built: "seventeen guards that assert what the program does, word for word; a file of deliberate faults, each one small break of the program; a run that applies each fault alone to a copy and reports whether a guard noticed; the changes that the run itself forced on the program and on its guards"
  designed: "faults written by someone who did not write the guards; the fault run started by every change of the program, with no person asking"
  next: "the guards and the faults read by an auditor of a house that runs the agent"
status: draft
research: research/ch24.md
---

Guards are the programs that hold this agent to what this book says of it. In this chapter I show what a guard is and what it cannot prove. Then I show the method that tests the guards themselves: deliberate faults, each a small break made in a copy of the program, to see whether any guard notices. I give the count, and four things the fault run found that no guard was looking for.

[AUTHOR: testing in your own practice. You asked for each stage of this agent to be tested in depth before the next began: where does that insistence come from?]

## The field

The field tests software with programs that run it and compare what it does with what is expected. For the parts of an agent that are ordinary code, it does the same. For the model at the centre, it cannot: the same input may give different outputs, and no line of code says why. So the field evaluates. It scores answers on test sets, with judges that are people or other models, and reports a rate.

The field also knows a method for testing tests: change the program slightly, on purpose, and see whether a test fails. It calls this mutation testing, and uses it less than it praises it.

This is general knowledge of the field, set down as I hold it and read at no dated source for this page.

## The principle

**A claim about the agent is held by a guard that compares what the program does with what was written, and a guard is held by a fault that it must notice.**

## What a guard is

A guard is a program in the same language as the agent, which calls the agent's own functions, or runs its command as a person does, or starts it as a server on the machine's own address. It asks something and compares the result with a sentence written in the guard: the whole answer, the step, the exit code, a refusal word for word.

The program has {{n:guards.count}} guards. They make {{n:guards.assertions}} assertions and run in about {{n:guards.seconds}} seconds. Each belongs to one part of this book: the answering step, the check, the conversation, the page's data, the languages, the model, the ear, the routing, the graph, the campaign. Every chapter's section called "The court" named the ones that hold its claims.

A golden question is the smallest guard, and the owner writes it. Here are the depot's.

::: plate The golden questions of the depot
```aicha
> aicha goldens samples/depot
  [AS WRITTEN] Who keeps the paint shelf?
  [AS WRITTEN] What does cement cost?
  [AS WRITTEN] How much is white paint?
  [AS WRITTEN] What does the tool wall hold?
Golden questions: 4, as written: 4, different: 0
exit: 0
```
In words: The program asks the depot's four golden questions and finds each answered as written.
:::

## What a guard cannot prove

A guard that passes shows that the program does what the guard expects. It does not show that the guard expects enough.

A guard could assert that an answer is a sentence and never read the sentence. It could check the step and miss the reason. It could have been written the day a feature was built and never have met the case that breaks it. All such guards pass, and a count of passing assertions says nothing against any of them.

So the question after "do the guards pass?" is "would they fail, if the program were wrong?" That question has a method.

## A deliberate fault

A fault is one small change to the program that makes it wrong, and I can name the wrong. They are kept in a file, three lines each.

```file guards/faults.txt 13-15
```

The first line says what goes wrong: a transitive relation is not followed. The second is the text of the program to break. The third is what it becomes: the law is read as never set. With this change, the question of chapter 1 about the bakery and the village gets no chain.

```file guards/faults.txt 187-189
```

This one is graver. At the last step of an act, a no does what a yes does: it writes. Chapter 17 rests on this line of the program.

```file guards/faults.txt 700-702
```

And this one is quiet. The index of chapter 7 stops growing. Nothing is wrong on a small folder. On a large one, every lookup slows.

## The run

The run takes the faults one at a time. It makes a copy of the program, applies one fault to the copy, and runs the guards on it, in order, until one notices. Then it restores the copy and takes the next fault. The program itself is read and never written.

Each fault ends in one of three verdicts.

Caught: a guard failed, and the run names it with the number of its failing assertions. The guard that should own the fault is the one I expect to see named.

Not noticed: every guard passed on a broken program. That is a gap in the guards, found before any user found it, and the remedy is an assertion.

Not applied: the text the fault breaks is no longer in the program, because the program changed. The fault is written again.

The file holds {{n:faults.count}} faults. On {{n:measures.day}} the run applied all of them, and {{n:faults.caught}} were caught.

The count is the day's, and the path to it matters more. Each part of this agent was built with its guards, and then its faults were written and run. The first run of a new part was rarely clean. A fault that was not noticed sent the work back to the guard, and the guard gained the assertion it lacked.

## What the faults found

Four findings of the run were not about any fault.

A fault that changed nothing. One fault removed a line that reset a list, and every guard passed. I looked for the missing assertion and found a missing reason: another line already reset that list, so the line did nothing. It was removed. The fault had shown dead text in the program, which no guard could.

A guard that could hang. One fault made the agent start its server where a guard expected it to refuse. The guard waited for a server that would never stop, and the run waited with it. The guard was rewritten to start the server apart and to end only what it had started.

A box on a person's screen. A guard plants a stand-in for the engine's library, a text file that only has to be there. Unbroken, the program never opens it. One fault made the broken copy try, and the system showed an error box on my screen, in the middle of other work, and waited for a click. The run now starts with the system's error boxes switched off for itself and everything it starts, and the reason is written at the head of the file that does it.

A stale expectation. After a change to how the program counts one thing, a guard still expected the old wording. The run refuses to begin when a guard fails on the unbroken program: a run of faults means nothing if the guards do not pass first. It stopped at once and said which guard.

I keep these four in the chapter because they are the method working as it should. A fault run is a second reader of the program and of its guards, and it reads what I had stopped seeing.

## What I refused

**I refused the count of passing tests as evidence.** A thousand assertions that pass say that a thousand sentences match. The faults say whether the thousand are the right ones.

**I refused the rate.** A model's evaluation reports that most answers were good. A guard reports that this answer is this sentence, or that it is not.

**I refused to count a guard that stopped as a guard that noticed, without saying so.** When a fault makes a guard crash before its total, the run counts it as caught and prints "stopped" beside it, so that the difference can be read.

**I refused to keep a fault that tests nothing.** A fault whose break changes no behaviour is removed, with its reason written in the file.

## The court

This chapter is the court of the others, so its own court is thin, and I say so. The run is itself a program: it could be wrong. It is held by its own first step, which runs every guard on the unbroken program and refuses to go on if one fails, and by the three verdicts, each of which I have seen it give.

The plate and the files of this page were read from the program at commit {{n:pin.short}}.

## Where the field leads

The field leads on what it tests. Its evaluations cover fluency, tone, helpfulness and safety across thousands of cases. The guards cover what a sentence says, to the letter.

The field leads on independence. Its test sets and its red teams are other people. The guards and the faults of this chapter were written at the desk that wrote the program, and a fault I could not imagine is a fault I did not write.

The field leads on rightness. A guard proves that the program does what the guard says. A person decides whether what the guard says is right, and chapter 23 marked the places where only a person can.

Aicha leads on exactness: a guard fails on one changed word. It leads on the second question, whether the guards would notice, with a count for the answer. And it leads on speed: the guards run in under a minute, after every change.

## Where it stands

{{n:guards.count}} guards, {{n:guards.assertions}} assertions, {{n:faults.count}} faults, each caught. Faults written by someone who did not write the guards are designed, and so is a run started by every change of the program.

## In your hands

Write a fault. Take the rule of chapter 5 that a unique relation is borne once, and the refusal that names both lines. In words, with no code: what small break would make the agent keep the second price in silence? And which question, asked of the shop's folder of chapter 6, would show it?

The break is one condition read as always false: the check finds two prices and says nothing. The question is the price of tea, and the answer would be one of the two, with no sign of the other. A guard that plants two prices and expects a refusal catches it. Such a fault is in the file, and so is such a guard.

Now the unfinished part. Think of a break that none of the chapters' courts would notice. Here is mine: a refusal sentence in which a line number is right and the file name is wrong. Most guards compare the whole sentence, so most would catch it. Would all? I do not know without writing the fault, and that is the honest state of any set of tests: its gaps are known one fault at a time.

The next chapter takes the agent out of its own folders, into four houses it was not built for.
