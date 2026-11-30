---
id: the-declared-stack
part: 5
number: 20
title: The declared stack
subject: declared stack
stage:
  built: "five declarations around one agent, each judged by its own program on 29 November 2026: the program in Haro, the machine in Harobanda, the chat page in Zayn, the site and this book in Prosa, the first part of this book in Minwel; what three of those verdicts changed"
  designed: "the box built from its declaration and started with an agent in it; the chat page served to the other machines of an organisation through a declared network; the person at the page proven to the organisation"
  next: "one organisation running its agent on its declared box, with the five verdicts kept beside the folder"
status: draft
research: research/ch20.md
---

The declared stack is what stands around an agent of this book: a language, a machine, a law of interfaces, a law of text and a law of instruction, each written as data and each judged by a program. In this chapter I go round the five. For each I show the declaration and its verdict, as given on one day. Three verdicts were refusals, and I say what each refusal changed: in the agent, in the site, in this book.

## What is usually done

The AI industry secures an agent from outside. The agent runs in a container, a network policy limits what it reaches, a gateway watches its calls, and a filter reads what it says. Its interface is reviewed by designers, its texts by editors, and the review lives in documents and in meetings. Each layer is a product or a practice, and what holds them together is the team.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**Each layer around the agent, the language it is written in, the machine it runs on, its screens, its texts and its lessons, is declared as data and judged by a program before it runs; what a layer does not declare, it does not have.**

On 29 November 2026 I wrote the five names in one sentence, as typed: "security is better governed since Aicha and all it's AI agents can be hosted on Harobanda, the decalred machine, writen in Haro, the declared languge, and verified by Zayn if they touch UI, Prosa to write text in a mastered style and Minwel to convey meaning always in didactic way!" The library's note on agents gives the reason behind all five: "We will not build safe agents. We will build a safe world, and let ordinary agents loose inside it."

## The language: Haro

The program of this book is one file written in Haro, the foundational language of the Softanza family. A world is declared in Haro, a court made from that declaration judges every sentence, and a refusal is named. The runtime that runs the program is one file, of {{n:runtime.megabytes}} megabytes.

For the agent, that means three things an organisation can check. The program is text, {{n:program.lines}} lines of it, and can be read. It needs nothing installed beside its runtime. And every guard of chapter 31 is itself a Haro program that calls the agent's own functions.

## The machine: Harobanda

Harobanda declares a whole machine in one file. Here is the box for one agent.

```file house/aicha_box.machine
```

Read it as a list of grants. The machine is granted a file system, with the reason: the agent reads its folder and writes its memory and its transcripts. It is granted inference, the right to run a model, with its reason. It mounts one disk, which holds the folder. It runs one service, the agent in conversation, within 2,048 mebibytes of memory and two cores at most.

Now read what is not there. The file has no network block. In Harobanda, a network that is not declared does not exist: no address is configured and nothing listens. The sentence "nothing leaves this box" is a property of the declaration, checked by a program, and the last line of the file says so in its own rationale.

Harobanda's checker judged the file on 29 November 2026, in one line: "judged, no refusal". Its second command prints the plan it would build.

```file house/aicha_box.plan.txt
```

## The interface: Zayn

Zayn is the family's law for interfaces. A declaration says what a person is doing on a page and what each control promises, and a verifier holds it to numbered rules before anything is drawn. The agent's chat page was declared on 29 November 2026. Here is the part of the declaration that covers an act.

```file page/chat.zayn 46-62
```

The control that answers the agent's summary promises to be `reversible`: what it changes can be taken back. `ALWAYS_REACHABLE` lists what the person can always get to, and it lists `UNDO`.

It did not, at first. The first declaration was honest about the page as it was: an act with a yes, a no and a change, and no way back after the yes. The verifier refused it, in these words: "An act declares no way back: SATISFIES holds ACT, ALWAYS_REACHABLE lacks UNDO." It cited its Rule 79, which the law calls the Undo Covenant.

The finding was true of the agent, and of more than the page. Every act of every folder in this book is declared `reversible`, and a fact written on a yes could only be written over. The declaration of the act and the behaviour of the program disagreed, and nothing in the agent's own guards said so. A law written for interfaces found it.

So the way back was built the same day: the undo of chapter 18, with its own yes. The page offers it after each act. The declaration now says what the page does, and the verifier's answer is one line: clean, at level 2, against version 3.17 of the law.

## The text: Prosa

Prosa is the family's law for written text. A style is declared, and a court refuses every sentence the declaration forbids, by name. The pages of the Aicha site and the chapters of this book are each bound to the style of their organisation by a declaration.

The site's first verdict was a list of errors of three kinds. Titles ran over the six words the organisation allows. A statement stood twice in the opening lines of a page. And one page used a word that the organisation's list of confusions flags for its nearness to another. Each was reworded, and the verdict now holds no error and no warning.

This book's first verdict was two warnings, both hedges, phrases that soften a claim: one in chapter 5, one in chapter 18. Both sentences were made to say what they meant.

## The instruction: Minwel

Minwel is the family's law for anything that teaches. A lesson declares its audience, what it teaches and what the learner will be able to do, and a court holds it to thirty-seven rules taken from what is known of learning.

I declared the first part of this book: three chapters as three units, with what each defines, demonstrates and asks. The first verdict named real gaps. Five of the nine objectives had no exercise in which the reader produces an answer unaided. Seven were never practised again in a later chapter. The chapters told and showed, and asked too little.

Six exercises were added, and you met them at the ends of chapters 1, 2 and 3: a chain to predict, a sentence of your own on the principle, three steps to name before reading, the four lacks recalled and linked, the entries of the folder set against them, a question put to the smallest folder. The court now passes twenty of its twenty-one mechanical rules, and the last is excused by name, with its reason: one objective returns in chapter 7, outside the part that was declared.

The court ends its report with a sentence I leave as it stands: "trial: none recorded. Nothing here says the artefact teaches." It is right. Whether these chapters teach is for readers to show.

## What I refused

**I refused security as a wrapper.** A container around an agent that can reach anything is a wall around an open door. The box declares what the agent is granted, and the agent's own file declares what it does.

**I refused the review that leaves no rule.** A remark on a page, a title or an exercise corrects one case. Each of the three refusals of this chapter came from a rule that will be applied to the next page as well.

**I refused the excuse with no reason.** Where a rule is set aside, the declaration names the rule, the place and the reason, and the court prints the excuse in every report. An excuse that excuses nothing is itself refused.

**I refused to pass a verdict I did not like.** The first three verdicts of this chapter were refusals of my own work, on the day it was meant to be finished. Each is told here as it was given.

## How this chapter is checked

This chapter is its own court: five programs, five verdicts, one day. Harobanda's checker: judged, no refusal. Zayn's verifier, in two implementations: clean on the chat page and on the site's menu. Prosa's court: no error and no warning on the site and on the chapters of this book. Minwel's court: twenty of twenty-one mechanical rules on Part I, one place excused. The agent's own guards and faults are the subject of chapter 31.

The files of this page were read from the program's repository at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in running things. Its containers, its orchestration and its networks carry the world's services today, with years of hardening. The box of this chapter is a declaration that a checker accepts.

The AI industry is ahead in certification. Its platforms carry attestations that auditors know how to read. A verdict of this family is read by whoever reads the rule.

The AI industry is ahead in what a court cannot see. Zayn's own site says it of testing with people: "Nothing replaces it. No instrument here perceives for a person." The chat page was judged as a declaration. A person at the page judges the rest.

Aicha is ahead in the form: the same three words at every layer, declared, judged, refused. It is ahead in the moment, which is before anything runs. And it is ahead in what a refusal does: three of this chapter's five verdicts changed the thing they judged.

## What is built, what is designed

Five declarations stand around the agent, and each was judged on 29 November 2026. Building the box from its declaration and starting it with an agent inside is designed. So is a declared network through which the other machines of an organisation reach the chat page, and the proof of who is at the page.

## Try it yourself

Go back to the machine's file and find the grant of inference. Suppose an organisation wants an agent with no model at all, whatever its folder says. Which line changes, and to what?

One word: the grant becomes a refusal. The folder may still name a model. On a machine that does not grant inference, the model stays a file on the disk, and you know from chapter 3 what the agent then says of it: it answers without it. Two declarations, the folder's and the machine's, and the stricter one holds.

Now the unfinished part. The service of this box talks with the person at the box. An organisation will want the chat page on the desks of ten people, and that needs a network in the file: which machines, which port, and nothing else. Write the three things you would want that block to say, and the one thing you would want it to be unable to say. I have not written that block. It is the next declaration of this chapter, and it will be judged before it is trusted.

The next chapter counts what an organisation owns at the end: the files, the bytes, and the things nobody can take away.
