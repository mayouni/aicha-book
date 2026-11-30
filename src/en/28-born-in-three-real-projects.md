---
id: born-in-three-real-projects
part: 7
number: 28
title: Three real projects
subject: projects
stage:
  built: "the rules that three real projects set, each held by the program: an answer that names its source, the owner's list of what the agent leaves to others, nothing written before a yes, the organisation's words as a file, a small model that comes last and only names, a refusal with a name"
  designed: "for IRIS, the rulebook and the court on a second small computer beside the robot's own; for DIKO, the assistant as an extension of its platform"
  next: "a board on a robot that runs the rulebook and the court with the link cut; the people of an organisation asking the assistant inside their own screens"
status: draft
research: research/ch28.md
---

Three real projects set the constraints that the agent of this book answers. Each rule of the earlier chapters was first a demand of an organisation that could name who pays when the rule fails: a robotics company whose robot loses its radio link, a sales representative at the wheel, an organisation that accounts for every act. In this chapter I name the three. I show what each one asked, in its own diagrams and screens, and I run the program on the rule that each one left in it.

## What is usually done

The AI industry shows an AI agent by a demonstration: a task its builder chose, on data its builder prepared, filmed on the day it went well. A demonstration proves that a thing can be done once. The AI industry knows the distance from there to a system in use, and it has a name for what closes it: deployment, with its pilots, its incidents and its reviews.

What a demonstration leaves out is the person who answers. In an organisation, someone signs for what the agent said. Someone is at the wheel while it speaks. Someone must explain, afterwards, why a machine moved.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**Each rule of this agent was set by a real project that needed it: it runs on the organisation's own machine because a robot's link is cut, it writes nothing before a yes because a visit was once recorded by mistake, and it names the source of every answer because someone signs for it.**

The three projects are of three kinds: a machine in a hard place, a person on the road, an organisation. I take them in that order, because the first shows the idea of this book at its barest. When everything else is cut off, what stays on board is what a person wrote down.

## IRIS: the rules stay on board

IRIS is a robotics company, and Foued El Kamel is its chief executive. Its joint work with Softanza is on a robot whose timing, safety limits and AI permissions are declared, and judged before any motion. The two diagrams below are the project's own, from its deck of first findings.

::: figure iris-parts.webp
alt: A diagram of a wheeled robot with three boxes inside: the Jetson, which sees and navigates; a Raspberry Pi 4, which keeps time and judges; and the body, which moves and stops. Labels say which part is IRIS's and which is Softanza's, and a dashed line shows the emergency stop wired to the motors.
One robot, each part in the right hands. Softanza's part is the dark box in the middle: a second small computer beside the robot's own, with the reserved loops, the gateway every command passes, the court and the record.
:::

Read the diagram from left to right. The robot's own computer sees and navigates, with the software IRIS runs today. The body moves and stops, on the firmware of its drive boards. Between the two sits a second small computer, which keeps the time and judges: every command for the body passes its gateway, and each verdict of the court goes to a record. The emergency stop stands outside all three. It goes by wire from the button to the motors, and that chain holds no software and no AI model.

::: figure iris-link.webp
alt: Two drawings side by side. On the left the link is up: a robot holding a rulebook, a court and a small vision model is joined to a server that holds a large model. On the right the link is cut: the server is greyed, and the robot keeps its rulebook, its court and its small model.
When the link drops, the rules stay on board. The rulebook and the court drawn inside the robot are Aicha: its knowledge base, the language of the domain, and its judges.
:::

The second diagram is this book in one picture. While the link is up, a large vision model on a server proposes from what the camera sees, and on the robot the rulebook and the court judge each proposal before any act. When the link is cut or jammed, that model is out of reach. The rulebook and the court need no link, so the robot still knows what it may do, and why. A general model sees and the agent knows the rules, and a robot in a hard place needs both.

A mission, in this project, is a text in a closed language of five verbs. Every place is a name, and every step carries its reason. The two files below are records kept with the agent's site: a worked plan of the project, whose names are examples, and what its court answered to four texts outside the language.

```file site/recorded/iris-plan.txt
```

```file site/recorded/iris-court.txt
```

Four refusals, and each has its twin in this book. A kind that the language does not hold is the closed set of chapter 11. A coordinate where a name was asked is the knowledge of chapter 5, where everything an organisation knows has a name. A step with no reason is the reason printed under every answer. And a sentence of prose is what chapter 15 keeps a model from giving in the place of an answer.

## Marbooha: a day in one conversation

Marbooha is the application of a mobile sales representative, and the platform a company buys for its team on the road. A representative drives hundreds of kilometres and sees a dozen customers a day, and the report used to be written on paper each evening. In Marbooha, Aicha is the conversation.

::: figure marbooha-day.webp
alt: Three phone screens. The first is a home screen with the day's round, the week's figures and a bar that says Ask Aicha. The second is a map with the round drawn through four numbered stops. The third is a conversation that shows the day's visits, orders and amounts, with a slider for the kilometres.
A day in three screens: one bar to ask Aicha, by typing or by voice; the day's round on the map; and the day closed in the conversation, where the agent computes its figures from the visits and asks only for what it cannot know. The screens are the application's own demonstration, with an invented representative, an invented company and invented customers, and its French words are put into English here.
:::

The road set its own constraints. The network comes and goes, so the rules that read a sentence are on the phone itself. One hand is on the wheel, so a visit is said in one sentence. And a visit recorded by mistake costs a customer, so the act is said back whole before it is written.

That last rule is the yes of chapter 18. The market's agent shows it as a representative meets it: each question comes with the names the agent accepts, the act is said back, and a no leaves everything as it was.

::: plate An act offered, said back, and declined
```aicha
> aicha talk samples/market
Kadi: Good morning. Ask me about the market.
> note a price
Kadi: Which product? ('ginger', 'dried pepper' and 'indigo cloth')
> ginger
Kadi: At which stall? ('the bakery', 'the spice stall' and 'the cloth stall')
> the spice stall
Kadi: What is its price?
> 350 francs a bag
Kadi: I note that ginger costs 350 francs a bag at the spice stall. Shall I write it? (yes, no, or change and what)
> no
Kadi: Nothing is written.
exit: 0
```
In words: A person asks the market's agent to note a price. The agent asks for the product and the stall, offering the names it knows, then for the price. It says the whole act back and asks whether to write it. The person says no, and nothing is written.
:::

The names in brackets came from the phone. A person at the wheel answers with a word they were just given, and a list of three is quicker than a free line. The short spoken sentence of chapter 24 came from there too. The project's record holds that its voice dialogue was spoken to and heard on a phone on 24 November 2026, and that each defect of that dialogue was found by that use.

## DIKO: it proposes, a person decides

DIKO is an NGO from Niger. Its platform serves the organisation and the partners it supports: requests, advances, reports, each with its circuit of approval. Its people ask the same things every day: where is my request, who is it waiting for, which rule applies, what is missing from my file.

::: figure diko-screen.webp
alt: A designed screen in French: a question on an advance, an answer with its sources, an offer to prepare a document, and a panel listing what the assistant does not do.
The assistant's screen, as the project's study designed it: an answer with its sources, an offer to prepare a document that the person then checks, and on the right, what the assistant does not do.
:::

Look at the panel on the right of that screen. It lists what the assistant does not do: it validates nothing, pays nothing, and sees only what the person has the right to see. An organisation that answers to its funders accepts an assistant by its limits, and wants them in sight at all times.

Those two things, an answer with its source and a limit in the owner's words, are in the smallest folder I can show: a store's rules, the example on the first page of the agent's site.

```file site/hero/knowledge/store.zknw
```

::: plate An answer that names its line
```aicha
> aicha ask site/hero "Who approves a refund?"
Aicha · store
Q: Who approves a refund?
A: The manager approves a refund.
why:
  - the manager | approves | a refund   (knowledge/store.zknw, line 9)
step: knowledge
exit: 0
```
In words: The store's agent is asked who approves a refund. It answers that the manager does, and names the fact the answer rests on, with its file and its line.
:::

::: plate A limit, in the owner's words
```aicha
> aicha ask site/hero "Can you take my payment?"
Aicha · store
Q: Can you take my payment?
A: That is something I do not do: takes no payment.
step: not-mine
exit: 1
```
In words: The store's agent is asked to take a payment. It answers that this is something it does not do, in the words of its owner's list, and the run ends with exit code 1.
:::

The person who signs can open line 9. And the sentence of the second plate was written by the store's owner, in the agent's file, as chapter 19 showed.

DIKO asked for three more things, and each is a chapter of this book. The organisation's own team maintains the knowledge, since it is text that they read and correct. The documents stay in the organisation, for they hold names, salaries and bank accounts. And the assistant is switched on by the organisation's decision, and switched off while the platform keeps running.

## What the three taught

| A rule of the agent | Where it was learned |
|---|---|
| Every answer names its source | DIKO: the person who signs opens the file's log and the rule. |
| What the agent does not do is written, and shown | DIKO: an organisation accepts an assistant by its limits. |
| Nothing is written before the yes | Marbooha: a visit recorded by mistake. DIKO: a person decides. |
| The organisation's own words are a file | Marbooha: trade words and customers' names. DIKO: the organisation's vocabulary. |
| It runs on the organisation's machine | IRIS: the link is cut. Marbooha: the road. DIKO: the documents stay in. |
| A small model comes last, and only names | IRIS: a model that can only propose. Marbooha: the last reader of a sentence. |
| A refusal has a name | IRIS: a court between a plan and a motor. |
| Done when a person has perceived it | Marbooha: each defect of the voice was found by a person's use. |

## What I refused

**I refused the demonstration as proof.** A task that I chose, on data that I prepared, proves that the program can answer once. Each rule of this book is in the program because an organisation needed it every day.

**I refused to print a project's own data.** The screens of this chapter are a demonstration's, with invented people, and a study's drawing. The diagrams were drawn for a deck. Nothing of a customer's files is on these pages.

**I refused to say that a design runs.** The rulebook and the court of the second diagram are a design. The project's mission language and its court run today on a desktop computer, on the runtime that runs the agent, and the diagram's own last line says so.

## How this chapter is checked

Each rule of the table has its check in the chapter that built it: the reason under an answer in chapter 8, the words of an organisation in chapter 12, the model that only names in chapters 15 and 16, the yes in chapter 18, the owner's list in chapter 19.

The projects have courts of their own, and I give each at its size. The worked declarations of the IRIS project were judged on a desktop computer on 27 November 2026, and the last line of the record above is the count of that sitting: every text was answered as expected. Marbooha's voice dialogue was spoken to and heard on a phone on 24 November 2026. For DIKO, a study and two prototypes are delivered, and the assistant is designed as an extension of the platform.

The plates of this page were run on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in reach. Its assistants are in daily use across every trade. This chapter has three projects.

The AI industry is ahead in seeing. The large vision model of the second diagram reads a scene that no rulebook describes, and the robot needs it.

The AI industry is ahead in the finished product. Its applications are installed in a minute. Each project of this chapter was built with its organisation, over weeks.

Aicha is ahead in what an organisation can check: each rule names the project that set it, each answer names its line, and each limit is in the owner's words. And it leads where the link is cut, since what a person wrote down stays on board.

## What is built, what is designed

Three projects set the rules of this book, and the program holds each rule. For IRIS, the rulebook and the court on the robot are a design, and the mission language runs on a desktop computer. Marbooha runs on a phone, and its conversation was spoken to and heard there. For DIKO, a study and two prototypes are delivered, and the assistant is designed as an extension. Softanza Labs, my company, owns Aicha and the whole of Softanza.

## Try it yourself

Take the organisation you chose in chapter 23, and write its three hardest constraints. For each one, name the person who pays on the day it fails: who signs, who is at the wheel, who explains afterwards.

Then set your list beside the table of this chapter. Which rule of the eight answers each of your constraints? And which constraint of yours has no rule there?

Here is a question to try on the store. Before you run it, say what the agent should answer, and by which lines of the file.

::: plate For you: one question, two facts
```aicha
> aicha ask site/hero "Tell me about a refund"
Aicha · store
Q: Tell me about a refund
A: The manager approves a refund. A refund needs a receipt.
why:
  - the manager | approves | a refund   (knowledge/store.zknw, line 9)
  - a refund | needs | a receipt   (knowledge/store.zknw, line 10)
step: knowledge
exit: 0
```
In words: The store's agent is asked to tell about a refund. It gives the two facts the file holds on it, that the manager approves it and that it needs a receipt, each with its line.
:::

Two facts, lines 9 and 10, and nothing beside them. A signer at DIKO, a representative on the road and the operator of a robot ask the same thing of an answer: show me what it rests on.

The unfinished part is on a robot. The second diagram is a design, and the day a board beside a robot's computer holds the rulebook and the court, with the link cut, is the trial this chapter owes. Its verdict belongs to the people of IRIS, in their words.

The next part sets this agent beside the agents the AI industry builds, part by part.
