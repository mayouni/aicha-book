---
id: the-declared-stack
part: 5
number: 20
title: The declared stack
subject: declared stack
stage:
  built: "four declarations around one agent, each judged by its own program: the computer in Harobanda, the chat page in Zayn, the site and this book in Prosa, the first part of this book in Minwel; the language of the program, Haro; a page that has an act and no way to take it back is refused"
  designed: "the computer built from its declaration and started with an agent in it; the chat page given to the other computers of an organisation through a declared network; a way for the organisation to know for certain which person is writing at the page"
  next: "one organisation that runs its agent on its declared computer, with the verdicts kept beside the folder"
status: draft
research: research/ch20.md
---

The declared stack is everything that stands around Aicha, the AI agent of this book, when each part is written in a file, called a declaration, and checked by a program, called a checker. Programmers call stack the layers on which a program rests: the language in which it is written, the computer on which it runs, its screens. In this chapter I go round five layers: the computer, the screens, the published texts, the lessons and the language. Two of the five are words about the agent: the pages of its site, and the chapters that teach it, such as this book. For the computer and the screens, I show the declaration itself. For four layers, I show the command that checks and the answer of the checker. And twice I change a copy, to show you a refusal.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. This industry places protections around an agent, so that the agent does no harm. It has four usual means.

| The means | What it does |
|---|---|
| A container | A closed space of software in which the agent runs |
| Network rules | A list of the places that the agent may reach |
| A gateway | A program that watches each request of the agent |
| A filter | A program that reads what the agent says |

The screens of the agent are reviewed by designers, and its texts by editors. These reviews are kept in documents, and they are made in meetings. Each layer is a product or a habit, and the team is what holds them together.

## The principle of this chapter

**Each layer around the agent, the programming language in which it is written, the computer on which it runs, its screens, its texts and its lessons, is declared as data and judged by a program before it runs; what a layer does not declare, it does not have.**

To declare is to write in a file what a thing is and what it may do. Data is information kept in a file, apart from the program that uses it. And the last words of the principle are the important ones: a computer that does not declare a network has no network.

## The computer: Harobanda

I begin with the computer, because its declaration is the easiest to read. Harobanda is a tool that describes a whole computer in one file. The computer of this chapter is a virtual one: a computer made of software, which runs inside a real computer. The file calls it a box.

```file machine/aicha_box.machine
```

You do not need every word of this file. Read it as five blocks. Each block ends with the word `RATIONALE`, followed by the reason for the block, written by the person who declared it.

| The block | What it declares |
|---|---|
| `MACHINE` | The computer: a common type of processor, with Linux. Linux is a common operating system, which is the basic program of a computer. |
| `CAPABILITY filesystem` | The right to read and to write files. `GRANT yes` gives it: the agent reads its folder, and writes there what people told it. |
| `CAPABILITY inference` | The right to make an AI model work. `GRANT yes` gives it. The reason in the file says, in other words: the model that passed the folder's test works here, when the program read nothing in a sentence. |
| `MOUNT folder` | One disk, which holds the folder of the agent |
| `SERVICE aicha` | The one program that runs: the agent in conversation. It receives 2,048 megabytes of the computer's working memory at most, and a limited share of the processor. |

Now read what is not in the file. It has no block for a network. In Harobanda, a network that is not declared does not exist: no other computer can find this one, and no program in it waits for a message from outside. So the sentence "nothing leaves this box" is a property of the declaration, and a program can verify it.

I ask Harobanda's checker to read the file. A checker is a program that reads a declaration, and accepts it or refuses it.

```
> harb check machine/aicha_box.machine
machine aicha_box -- hosted / x86_64 / kernel linux -- 1 service(s), 2 capabilities, 1 mount(s), 0 pin(s), 0 network(s), 0 peer(s) -- judged, no refusal
```

The answer is one line. It counts what the file declares: one service, two capabilities, which are the two rights, and one disk. The other counts, at zero, are for things that this file does not use. It says "0 network(s)": no network. And it ends with the verdict: "judged, no refusal".

A second command prints the plan of the computer that would be built.

```file machine/aicha_box.plan.txt
```

The plan says the same things in the order in which the computer would do them: it attaches the disk, it gives the two rights, and it starts the agent. The words "within 2048 MiB" and "at most 200% of a core" are the two limits of the service. MiB is a unit close to the megabyte. A processor has several cores, which are its units of computation, and 200% of a core means two of them.

One thing must be said plainly. The checker accepted the declaration. Building the computer from it, and starting it with an agent inside, is designed, which means that its plan is written and that it is not built.

## Five layers, five tools

The computer is one of five layers. Each has a tool of the Softanza project, with a name of its own. Softanza is a set of tools for building software, and chapter 4 presented it.

| The layer | The tool | What is declared | What judges it |
|---|---|---|---|
| The computer | Harobanda | A whole computer, in one file | A checker |
| The screens | Zayn | What a person does on a page, and what each control promises | A verifier |
| The published texts | Prosa | The style of an organisation, for the pages that it publishes | A court |
| The lessons | Minwel | The readers of a lesson, and what they will be able to do | A court |
| The language of the program | Haro | The program itself: one file of text | The runtime, which is the small program that runs it |

Checker, verifier and court are three names for the same thing: a program that reads a declaration, and accepts it or refuses it.

## The screens: Zayn

Zayn is the tool for screens. A declaration says what a person does on a page, and what each control promises. A control is a button, or any place where the person acts. A verifier compares the declaration with numbered rules, before anything is drawn.

Aicha has a chat page, which chapter 25 shows. Here is the part of its declaration that concerns an act. An act is something that the agent does for the organisation, such as noting a price. Chapter 18 showed that an act waits for the yes of a person, and that the word "undo" takes back what a yes wrote.

```file page/chat.zayn 46-62
```

| The words | What they say |
|---|---|
| `INTERACTION answer_the_summary` | The moment when the person answers the sentence that the agent said back |
| `SATISFIES [UNDERSTAND, CONFIRM, ACT]` | What the person does at this moment: understand, confirm, act |
| `ALWAYS_REACHABLE [CANCEL, UNDO]` | What the person can always do: cancel, and take back |
| `ROLE reversible` | The promise of this moment: what it changes can be taken back |
| `ACTOR person` | Who answers: a person |
| `INTENT_FLOW act` | The whole act, with its three steps |

I ask Zayn's verifier to read this file.

```
> zayn check page/chat.zayn
clean — 1 file(s), 0 violations at level 2 against Zayn v3.17
```

The verifier found nothing against its rules. The level, here 2, says how strict the check is. Now, what does it say when a page has an act and no way to take it back? I removed the word `UNDO` from the first block of a copy of the file, and I asked again.

```
> zayn check chat_no_undo.zayn
chat_no_undo.zayn:49  error  MISSING_UNDO  answer_the_summary
    An act declares no way back: SATISFIES holds ACT, ALWAYS_REACHABLE lacks UNDO.
    Rule 79 · The Undo Covenant · Article IV · the right to reverse

1 error(s), 0 warning(s) across 1 file(s) at level 2
```

Read the answer. The first line gives the place, line 49 of the copy, and the name of the error: `MISSING_UNDO`. The second line says what is wrong: the page has an act, and the person cannot reach a way back. The third line names the rule that was broken, rule 79, which Zayn calls the Undo Covenant. A covenant is a solemn promise.

This rule about screens is the reason for the word "undo" of chapter 18. An agent whose acts are declared reversible must give a way back, and the verifier of its page requires one. A rule that was written for screens protects the agent itself.

## The published texts: Prosa

Prosa is the tool for the texts that an organisation publishes. The organisation declares its style: the words that it refuses, the length of a title, the length of a sentence. A court refuses each sentence that breaks the declaration, and it names the rule that was broken.

The pages of the Aicha site are tied to such a declaration, and so are the chapters of this book. Here are three rules of that style, as examples.

| The rule | What the court refuses |
|---|---|
| A title has six words at most | A longer title |
| A statement is said once in the first lines of a page | The same statement said twice |
| A claim is stated at its true size | A phrase that softens a claim, such as `kind of` |

When a sentence contains the phrase `kind of`, the court answers with these words: "State the claim at its true size." Here is its verdict on the pages of the Aicha site.

```
> prosa check site/site.proz
0 error(s), 0 warning(s) across 16 file(s) at level 4
```

The court read sixteen files of the site, and it found no error and no warning. In this book, it finds no error.

## The lessons: Minwel

Minwel is the tool for anything that teaches. A lesson declares its readers, what it teaches, and what the learner will be able to do afterwards. A court compares the lesson with rules that come from what is known about learning. Here is one of them: each thing that a lesson promises must have an exercise in which the learner produces an answer alone.

The first three chapters of this book are declared in this way, as three lessons. The exercises at the ends of chapters 1, 2 and 3 answer this court. You met them: a chain of facts to predict, a sentence of your own about the principle, three steps to name before you read.

Here are three lines of the court's report on these three chapters.

```
> minwel check book.minwel
  judged mechanically: 21 of 21 rules: 20 passed, 0 passed in part, 0 violated, 1 excused
  trial: none recorded. Nothing here says the artefact teaches.
0 error(s), 0 warning(s), 1 excused
```

The first line counts the rules that a program can verify: 21, of which 20 passed. One rule is excused: the declaration sets it aside for one place, and it gives the reason.

Read the second line with care. A trial is a test with real learners, and the artefact is the lesson. The court says that no such test is recorded, and that nothing in its report shows that these chapters teach. It is right. A court can verify that an exercise exists. Whether a chapter teaches, only readers can show.

## The language: Haro

The last layer is under all the others. Haro is the programming language in which Aicha is written.

| | In Haro |
|---|---|
| The program | One file of text, of {{n:program.lines}} lines, which a programmer can read |
| The runtime | One file of {{n:runtime.megabytes}} megabytes, which runs the program |
| What must be installed | Nothing else |
| The tests of the agent | Each of them is itself a program in Haro, and chapter 32 presents them |

This chapter shows no verdict for this layer, because each command printed in this book was run by the Haro runtime.

## What I chose not to do

**I refused protection from the outside alone.** A container closes the agent in, and it does not say what the agent may do. The declared computer says what the agent receives, and the file of the agent says what the agent does.

**I refused the review that leaves no rule.** A remark on one page, one title or one exercise corrects one case. Each refusal of this chapter comes from a rule, and the rule is applied to the next page too.

**I refused the exception with no reason.** When a rule is set aside, the declaration names the rule, the place and the reason, and the court prints the exception in every report. An exception that excuses nothing is itself refused.

**I refused to hide a verdict.** The report of Minwel's court says that nothing shows that these chapters teach, and this chapter prints that sentence.

## The tests behind this chapter

This chapter is tested by the four programs that it presents. Here are their verdicts on 30 November 2026.

| The program | What it judged | Its verdict |
|---|---|---|
| Harobanda's checker | The file of the computer | "judged, no refusal" |
| Zayn's verifier | The chat page | "clean", with 0 violations |
| Prosa's court | The Aicha site, and this book | No error |
| Minwel's court | The first three chapters of this book | 20 rules passed of 21, and one excused |

The tests of the agent itself are the subject of chapter 32.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha |
|---|---|---|
| Running at a large size | Its containers and its networks carry very large services today, after years of use. | The computer of this chapter is a declaration that a checker accepts. |
| Certificates | An outside examiner gives a large company a document that its customers trust. | No such document exists for these verdicts. A verdict means something only to a person who has read the rule. |
| What a program cannot see | Designers test a page with real people. | The chat page was judged as a declaration. What a person feels in front of it, only a person can say. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| One form | The same three words at every layer: declared, judged, refused |
| The moment | Before anything runs |
| The reach of a rule | A rule about screens requires that the agent itself can take back an act. |

## What is built, what is designed

Four declarations stand around the agent, and a program judged each of them. The language of the program is the fifth layer.

Three things are designed, which means that their plan is written and that they are not built. The first is the computer, built from its declaration and started with an agent inside. The second is a declared network, through which the other computers of an organisation reach the chat page. The third is a way for the organisation to know for certain which person is writing at the page.

## Try it yourself

Go back to the file of the computer, and find the right named `inference`. Suppose that an organisation wants an agent with no AI model at all, whatever its folder says. Before you read on, say which line you would change.

The line is `GRANT yes`, under `CAPABILITY inference`: it becomes `GRANT no`. I changed it on a copy of the file, and I asked the checker.

```
> harb check box_no_inference.machine
machine (line 24): aicha needs inference, which is declared and refused (GRANT no)
```

The checker refused my copy, and it is right. Look at line 24 of the file, in its last block. The service says `NEEDS [filesystem, inference]`: it asks for a right that the computer no longer gives. I removed `inference` from that line, and I asked again.

```
> harb check box_no_inference.machine
machine aicha_box -- hosted / x86_64 / kernel linux -- 1 service(s), 2 capabilities, 1 mount(s), 0 pin(s), 0 network(s), 0 peer(s) -- judged, no refusal
```

So the change is two lines, and the checker did not let me forget the second one. What happens then to a folder that names a model? On a computer that does not give this right, the model stays a file on the disk. The agent answers without it, as chapter 15 showed. There are two declarations, the folder's and the computer's, and the stricter one wins.

The last exercise has no answer in this book. The service of this computer talks with the person who sits in front of it. An organisation will want the chat page on the desks of ten people, and that needs a block for a network in the file. Such a block would name the computers that may reach the page, and the one door by which they reach it. Write the three things that you would want this block to say, and the one thing that it must never be able to say. My own answer to the second question is: "any computer".

The next chapter counts what an organisation holds at the end: the files, their sizes, and the things that nobody can take away.
