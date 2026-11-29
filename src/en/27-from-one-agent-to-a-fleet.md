---
id: from-one-agent-to-a-fleet
part: 7
number: 27
title: From one agent to a fleet
subject: fleet
stage:
  built: "in this program: an agent declared in a file, its acts declared one by one, a person's yes as the one place where an act is committed, a way back, a head over several agents that starts no act, a record of every exchange; in the platform: the paradigm in which an agent proposes and a governed actor commits, measured on a plan of 610 operations; a foundry that delivers a solution as a signed pack and runs it as a supervised fleet; a harness under which many working sessions build one body of work"
  designed: "an Aicha folder delivered as a pack of the foundry; an act of the agent rehearsed as a plan on a workbench; a second agent declared and authorised to give the yes"
  next: "one house's agents, each a folder, delivered as one pack and run for a month with their record read by a second person"
status: draft
research: research/ch27.md
---

A fleet is several agents at work on one body of work, each with its own part and its own limits. The software that houses now ask for is of this kind: an agent that answers customers, another that keeps the stock, a third that prepares the orders, and people who answer for all three. I show where the agent of this book stands in such a system. I present what the Softanza platform builds around agents: a paradigm, a foundry and a harness. And I say which parts of the way from one folder to a fleet are built, and which are designed.

[AUTHOR: the paradigm, the foundry and the harness are your designs, each with its own record. This chapter gives each a few paragraphs and its measure; what you would have a reader remember of each is yours to say.]

## The field

The field builds systems of agents with frameworks. An agent is a model with a prompt and a set of tools. A second agent plans, a third reviews, and a program passes messages among them. Such systems do real work today, in software and in research.

Their safety is most often written where their task is written: in the prompt. The agent is told what it may do, and it is trusted to comply, with filters before and after. An agent that was fooled by a text it read, or that misjudged, acts with the hands it was given. The field's own reports of agents that deleted what they were asked to tidy are the known cost.

This is general knowledge of the field, set down as I hold it and read at no dated source for this page.

## The principle

**The agent proposes, and it does not commit.**

That is the sentence of the Softanza site on its agentic paradigm, and I take it whole. The safety of a system of agents is in what stands around the agents. An agent that holds no power to commit can be wrong, or fooled, and the world stays as it was.

## Four mechanisms around an agent

The paradigm puts four things around an agent, and the Softanza site names them in order.

A grammar constrains what the agent can say. It speaks a declared language, and a sentence outside that language cannot be uttered.

A workbench rehearses. Every write and every deletion goes to a twin that holds no reference to the real thing, and what leaves the workbench is a plan that a person can read, one operation after another.

A court judges the plan: its scope, the capabilities it needs, and whether each act can be undone. An actor that does not say what it covers, or whether its acts are reversible, is refused before its first step.

A governed actor commits. A model never holds that capability. A person commits, or an actor entitled to it.

The site prints one run of this, measured in the library on {{n:agentic.day}}. An agent was set on a folder of {{n:agentic.proposed}} files and proposed a plan of {{n:agentic.proposed}} operations. None was committed, and the folder still held its {{n:agentic.proposed}} files.

## The same four, in one folder

The agent of this book was built before I set it beside that paradigm on this page, and the four mechanisms are in it, at the size of a folder.

| Around an agent | In an Aicha folder | Chapter |
|---|---|---|
| a grammar constrains | the lexicon and the dialogues: what a person can ask, and the only acts that exist | 10, 17 |
| a workbench rehearses | the act said back whole, as the facts it would write, before anything is written | 17 |
| a court judges | the check: an agent that does not say what it covers is refused, and so is an act that no file declares | 3, 18 |
| a governed actor commits | the person's yes, and the way back | 17 |

The check prints the declarations that a system would read before it lets this agent in.

::: plate What a folder declares of itself
```aicha
> aicha check samples/market
Aicha folder: samples/market
  aicha.zpia     accepted  market-guide, kind pi, refuses 3 things
…
  skills/        accepted  files: 1, acts declared: 1
…
  dialogues/     accepted  acts: 1
…
The folder is accepted.
exit: 0
```
In words: The program checks the market's folder. It accepts the agent file, with its name, its kind and three refusals, one declared skill that holds one act, and one dialogue for that act.
:::

One act exists in this folder, and it is declared twice: as a dialogue, which is the conversation that leads to the yes, and as a skill, which says what the act covers and whether it can be undone. An act with a dialogue and no skill is refused at the check, as chapter 18 showed. The agent's kind is `pi`: its intelligence is programmatic. In the library's design, an actor driven by a model is declared as another kind, and its set of capabilities is empty.

## Several agents, one head

The smallest fleet is in chapter 15: several folders behind one head. A line arrives, each folder reads it with its own language, and the head sends it to the folder that reads the most of it.

Two properties of that head matter here. It holds no knowledge of its own: every reading is a folder's. And it starts no act. Chapter 17 sent the head a line that opens an act in one of its folders, and the head answered that an act is done in a conversation with that agent. The head routes questions. It commits nothing, and neither does the command of the last chapter.

So the rule holds at each size. One agent: nothing before the yes. Several agents behind a head: the head routes, and the yes is said to the agent that will write. A product with a key: answers, and no acts.

## The record

Every exchange with an agent of this book is written to its folder as it happens: the hour, the agent's name, the step, the question, the answer, and the fact with its line. Ask one question, and check the folder again.

::: plate One question, and the record it leaves
```aicha
> aicha ask samples/market "Who runs the cloth stall?"
Kadi · market
Q: Who runs the cloth stall?
A: Idrissa runs the cloth stall.
why:
  - idrissa | runs | the cloth stall   (knowledge/market.zknw, line 16)
step: knowledge
exit: 0
```
In words: The market's agent is asked who runs the cloth stall, and answers with the fact and its line.
:::

::: plate The folder, checked after the question
```aicha
> aicha check samples/market
…
  transcripts/   accepted  files: 1
…
The folder is accepted.
exit: 0
```
In words: The program checks the market's folder again. It now finds one file of transcripts, which the question of the plate before wrote.
:::

The file holds the exchange you just read, under its hour. A written fact carries more: who said it, and when, as chapter 17 showed. Together the two files answer the question a house asks after something went wrong. What was asked, what was answered, on which fact, and who told the agent that fact?

This is the smallest form of what the platform asks of a fleet: a record of every run that a second person can verify.

## Delivered as a pack

A system of agents has to reach the people who run it, and stay governed there. The Softanza Foundry is the part of the platform made for that. Its own first sentence, read in its repository on {{n:foundry.read.day}}, says what it does: it "delivers an agentic solution made in Softanza to the people who run it: as a signed pack, rehearsed before it runs, deployed as a supervised fleet, with a verifiable record of every run."

Three units carry it. The pack is the unit of delivery: the agents, their capabilities and their composition in one folder, with a digest and a signature. The fleet is the unit of production: the pack's agents running under supervision on a host. The run record is the unit of proof.

A pack also declares the highest level of autonomy it may run at, among four: manual, assisted, supervised and autonomous. At the first, a person performs every act. At the second, an act above the agent's authority waits for a person's signed decision. The folder of this book lives at those two levels: the person's yes is the decision, and the agent writes on it.

On the day I read it, the Foundry's guards stood at {{n:foundry.guards}} assertions of {{n:foundry.guards}}.

## Built by an ensemble

One more part of the platform belongs on this page, because it is the oldest in use. Takamba is the harness under which Softanza itself is built. The Softanza site describes it in one line: many working sessions on one body of work, with a directory and a version control system and no framework.

Each session has its own part. Each handover from one to the next is written down. A ruling is quoted with its date. A result is reported with the program that gave it. The program of this book was made at one desk of that ensemble, and the rules this book applies to an agent, declare, judge, record, are the rules the ensemble applies to itself.

The Foundry and Takamba are two sides of one idea. Takamba governs the agents that build a solution. The Foundry governs the agents that are the solution.

## The second yes

My rule for the agent is one sentence, given on 29 November 2026: Aicha never takes an action unless it asks for it and a person answers yes, or unless other agents were declared and authorised to do so.

The first half is chapter 17, built and held by guards. The second half is the door from one agent to a fleet, and it is designed. An agent that may give the yes is declared in the folder, by name, with the acts it may confirm, and the check judges that declaration as it judges the rest. Its yes is recorded as a person's is: who said it, and when. An agent that was declared for one act and confirms another is refused, with the rule's name.

## What I refused

**I refused safety by instruction.** A sentence in a prompt that tells an agent what it may do is a request. The agent of this book has no act that a file does not declare, and no way to write without a yes.

**I refused the agent that commits.** At every size of this chapter, the thing that reasons and the thing that commits are two. The yes belongs to a person, or to an actor that a person declared.

**I refused the fleet without a record.** An exchange that was not written down cannot be answered for. The transcript and the source of each fact are written as the exchange happens.

**I refused autonomy as a default.** The four levels begin at manual. A house raises the level one act at a time, on its own record, and can lower it.

## The court

Each part of this chapter has its own court, and I give each at its size. The paradigm was measured in the library: a plan of {{n:agentic.proposed}} operations proposed, none committed. The Foundry is held by its own guards, {{n:foundry.guards}} of {{n:foundry.guards}} on the day I read it. In this program, the conversation and its yes are held by a guard of 128 assertions, the head over several folders by one of 32, and the deliberate faults of chapter 31 include a product's line that may start an act and any word at the summary counting as a yes. Each was noticed.

The join between them has no court, and I say so in "Where it stands".

The plates of this page were run on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the field leads

The field leads on reach. Its frameworks connect agents to hundreds of services, and its agents run for hours on tasks of many steps.

The field leads on use. Systems of agents built with its frameworks are at work in many companies, and the practice of running them is being learned at that scale.

Softanza leads on where the agent stands. It proposes, a twin rehearses, a court judges, and an actor that a person entitled commits. And Aicha leads on the smallest case of that, which a house can read in an afternoon: one folder, one declared act, one yes, one record.

## Where it stands

The agent of this book is a governed unit: declared, judged, recorded, and committing nothing by itself. The paradigm around agents is built in the library and measured there. The Foundry delivers packs and runs fleets, with its guards green. Takamba is in daily use.

The join is designed. An Aicha folder is to be delivered as a pack of the Foundry, its acts rehearsed as plans on a workbench, and a second agent declared to give the yes. Each of the three is a design on paper today, and each will be reported here with its own guards.

## In your hands

A cooperative runs three agents of the kind this book builds. One answers the members' questions. One notes the weight of each delivery. One prepares the payments from the weights. A member asks the first agent: "Pay me for last week."

Before reading on, decide what each of the three does with that line, and where a yes is said.

The first agent answers questions and has no act of paying, so the line is no act of its own. Behind a head, the line goes to the agent that reads the most of it: the third. That agent opens its conversation: for which member, for which week, at which rate? It says the payment back whole, and it waits. And here is the design question that this chapter leaves with you. Who says the yes? The member who asked is the one person who should not. The treasurer is a person, and can. Or the cooperative declares that the second agent, which holds the weights, may confirm a payment that matches them, and that the treasurer confirms the others. Write that declaration in words: which agent, which act, under which condition. What would you want the record to hold when a member disputes a payment a month later?

The unfinished part is the join, and it is the largest of this part of the book. Three things described in this chapter were each built and each judged by their own guards, in three repositories. Their meeting, an Aicha folder inside a pack, run as a fleet, with one agent confirming another's act, is the run this chapter owes. Read the chapter as a map of ground that is built on three sides and open in the middle.

The next part goes back to where this agent comes from: three real projects, the agents of the field, and the research behind it.
