---
id: from-one-agent-to-a-fleet
part: 7
number: 27
title: From one agent to a fleet
subject: fleet
stage:
  built: "several folders side by side, with one head that sends each question to the folder that reads the most of it, holds no model and starts no act; a record of every exchange in each folder; the four protections around an agent, measured in the Softanza library; the Foundry, which delivers a pack and runs it as a supervised fleet"
  designed: "an Aicha folder delivered inside a pack of the Foundry; a second agent that the folder names and allows to give the yes"
  next: "an organisation whose product runs a fleet behind one door, from the first question of a customer to the record an auditor reads"
status: draft
research: research/ch27.md
---

A fleet is several agents at work for one product, each with its own part. This chapter shows how Aicha becomes the door of your application to such a fleet. I start with the simplest fleet there is: a few folders side by side, and Aicha sending each question to the right one. I show what that door does, and what it will never do. Then I present the Foundry, the product of Softanza for the day a fleet must be delivered, supervised and accounted for. And I say how to choose between the two.

## What is usually done

The AI industry builds systems of several AI agents with frameworks. One agent plans, a second does the work, a third reviews, and a program passes messages among them. Such systems do real work today.

Their safety is most often written where their task is written: in the instructions given to each AI model. An agent is told what it may do, and it is trusted to comply. An agent that was fooled by a text it read, or that misjudged, acts with the hands it was given. The AI industry's own reports of agents that deleted what they were asked to tidy are the known cost.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**One agent can be the door of a product to a fleet of agents, and whichever agent proposes an act, a governed actor commits it.**

The Softanza site says the second half in one line, on its way of building systems of agents: the agent proposes, and it does not commit. I take that line whole. To commit is to make a change that stays: a price written, a payment sent, a file deleted. The safety of a fleet is in what stands around its agents. An agent that holds no power to commit can be wrong, or fooled, and the world stays as it was.

## The simplest fleet

Put a few folders in one directory: a bakery, a depot, a market. Each is an agent of its own, with its own knowledge and its own words. Now ask the directory a question, without saying whom it is for.

::: plate One question, sent to the folder that can answer
```aicha
> aicha among samples "What does millet cake cost?"
head: amina 5, broken refused, depot 2, marche 0, market 2, softanza 0  ->  amina
Aicha · bakery
Q: What does millet cake cost?
A: Millet cake costs 250 francs.
why:
  - millet cake | costs | 250 francs   (knowledge/bakery.zknw, line 18; source: Amina's price board)
step: knowledge
exit: 0
```
In words: A question on the price of millet cake is put to a directory of six folders. Each folder that is sound reads the line and scores it, the bakery scores highest, and the bakery's agent answers with the fact, its line and its source.
:::

Read the first line: it is new. Each folder read your question with its own words, and counted how much of it it understood. The bakery, whose folder is named `amina`, counted 5. The depot and the market counted 2. The question went to the bakery, and the bakery answered as it always does.

The part of Aicha that does this is called the head. Ask something else.

::: plate Another question, another folder
```aicha
> aicha among samples "Who keeps the paint shelf?"
head: amina 0, broken refused, depot 5, marche 0, market 2, softanza 0  ->  depot
Awa · depot
Q: Who keeps the paint shelf?
A: Salif keeps the paint shelf.
why:
  - salif | keeps | the paint shelf   (knowledge/depot.zknw, line 12)
step: knowledge
exit: 0
```
In words: A question on who keeps the paint shelf is put to the same directory. The depot's folder scores highest, and the depot's agent answers that Salif keeps it, with the fact and its line.
:::

This time the depot scored 5, and its agent, Awa, answered.

Did an AI model choose between the folders? No. The head holds no model, and no knowledge of its own: every reading is a folder's. And look at the folder marked `refused` on both lines. It is the one that chapter 3 wrote to be refused. A folder that does not pass its check is left out of the fleet, and the head says so each time.

How well does such a head send questions? Chapter 17 measured it on every golden question of these folders: {{n:head.right}} of {{n:head.questions}} went to the folder they belong to, among {{n:head.folders}} folders, in {{n:head.milliseconds}} milliseconds. The one that went astray is a question that two folders read equally well.

So here is your first fleet. No server to install, no framework to learn: folders side by side, and Aicha in front of them.

## What the door will not do

Your application now has one door, and several agents behind it. Send that door the line that opens an act: the market's agent can note a price, as chapter 18 showed.

::: plate A line that opens an act, put to the head
```aicha
> aicha among samples "note a price"
head: amina 0, broken refused, depot 2, marche 0, market 6, softanza 0  ->  market
Kadi · market
This line starts one of the agent's acts (note a price). An act is done in a conversation, where the agent asks and waits for the yes: aicha talk samples/market
step: act
exit: 0
```
In words: The line "note a price" is put to the directory. The market's folder scores highest. Its agent answers that this line starts one of its acts, that an act is done in a conversation where the agent asks and waits for the yes, and names the command that opens that conversation.
:::

The head found the right agent, and it stopped there. It did not start the act. It told you where the act is done: in a conversation with that agent, where a person can say yes.

This is the rule of the whole book, kept at every size.

| How many agents | Who routes | Where the yes is said |
|---|---|---|
| One agent | No one | To that agent, in a conversation |
| Several folders behind the head | The head, with no model | To the agent that will write, in a conversation |
| A product that holds the organisation's key | The product | Nowhere: a product gets answers, and starts no act |

## Why a fleet can be trusted

What makes a group of agents safe? Softanza puts four protections around each agent, and its site names them in order.

**A grammar.** The agent speaks a declared language, and a sentence outside that language cannot be said.

**A workbench.** Every change that the agent wants is first made on a copy, with no link to the real thing. What leaves the workbench is a plan that a person can read, one step after another.

**A court.** The plan is judged: what it touches, what it needs, and whether each step can be undone.

**A governed actor.** Someone commits the plan: a person, or an actor that a person entitled. An AI model never holds that power.

The Softanza site prints one run of this, measured in the library on {{n:agentic.day}}. An agent was set on a folder of {{n:agentic.proposed}} files, and it proposed a plan of {{n:agentic.proposed}} steps. None was committed. The folder still held its {{n:agentic.proposed}} files.

You have met all four in this book, at the size of one folder.

| Around an agent | In an Aicha folder | Chapter |
|---|---|---|
| A grammar | The words people use and the dialogues: what can be asked, and the only acts that exist | 12, 18 |
| A workbench | The act said back whole, as the facts it would write, before anything is written | 18 |
| A court | The check: an agent that does not say what it covers is refused, and so is an act that no file declares | 3, 19 |
| A governed actor | The person's yes, and the way back | 18 |

## When folders are not enough

Folders side by side go a long way: a shop, a school, a small company. What they lack appears when the fleet grows, and the stakes with it. Four questions come up.

Who delivered this version of the agents, and was it changed on the way? Was the whole tried before it ran? Who watches the agents while they work? And what exactly happened last Tuesday at four?

The Foundry is the product of Softanza that answers those four questions. Its own first sentence says so: it "delivers an agentic solution made in Softanza to the people who run it: as a signed pack, rehearsed before it runs, deployed as a supervised fleet, with a verifiable record of every run."

Three words carry it, and each answers one of the questions.

**The pack** is what you deliver: the agents, what each one may do, and how they work together, in one folder that bears a signature. A pack that was changed on the way no longer matches its signature.

**The fleet** is the pack at work: its agents running on a host, under supervision.

**The run record** is the proof: what happened, written so that a second person can verify it.

A pack also declares how much freedom its agents have, among four levels: manual, assisted, supervised and autonomous. At the first, a person performs every act. At the second, an act above the agent's authority waits for a person's signed decision. The folders of this book live at those two levels: the person's yes is the decision, and the agent writes on it.

## Folders, or the Foundry

Which one is for you? Set them side by side.

| | Folders that Aicha manages | The Foundry |
|---|---|---|
| What you deliver | A directory of folders | A signed pack |
| Before it runs | The check and the golden questions of each folder | The same, and a rehearsal of the whole |
| While it runs | One head that sends each question | A supervised fleet, at a declared level of freedom |
| Afterwards | A record of every exchange, in each folder | One record of every run, which a second person can verify |
| It suits | An organisation that starts, or a product with a few agents | An organisation that must answer to an auditor for many agents |

Start on the left. Nothing you write there is lost: a folder stays a folder. Go to the right on the day someone outside your team asks you to prove what your agents did.

## The second yes

My rule for the agent is one sentence, given on 29 November 2026: Aicha never takes an action unless it asks for it and a person answers yes, or unless other agents were declared and authorised to do so.

The first half is chapter 18, and it is built. The second half is the way from one agent to a fleet that acts, and it is designed. An agent that may give the yes is named in the folder, with the acts it may confirm, and the check judges that line as it judges the rest. Its yes is recorded as a person's is: who gave it, and when. An agent that was named for one act and confirms another is refused.

## What I refused

**I refused safety by instruction.** A sentence that tells an AI model what it may do is a request. The agent of this book has no act that a file does not declare, and no way to write without a yes.

**I refused the agent that commits.** At every size of this chapter, what reasons and what commits are two different things. The yes belongs to a person, or to an actor that a person named.

**I refused the fleet without a record.** An exchange that was not written down is an exchange that nobody can be responsible for. Each folder writes its exchanges as they happen, with the hour, the question, the answer and the fact.

## How this chapter is checked

Each plate of this page was run by the build of this book, and each ended with the number you read. The head has a test of its own in the program, and so has the conversation with its yes.

The four protections were measured in the Softanza library on {{n:agentic.day}}: {{n:agentic.proposed}} steps proposed, none committed. The Foundry is held by its own tests, {{n:foundry.guards}} of {{n:foundry.guards}} as read on {{n:foundry.read.day}}.

The plates of this page were run on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in reach. Its frameworks connect agents to hundreds of services, and its agents work for hours on tasks of many steps.

The AI industry is ahead in use. Systems of agents built with its frameworks are at work in many companies, and the practice of running them is being learned at that scale.

Softanza is ahead in where the agent stands: it proposes, a copy rehearses, a court judges, and an actor that a person named commits. And Aicha is ahead in the smallest case of that, which an organisation can read in an afternoon: one folder, one declared act, one yes, one record.

## What is built, what is designed

Several folders behind one head are built, and they run from the same download as one folder. The four protections are built in the Softanza library and measured there. The Foundry delivers packs and runs fleets, held by its own tests. Delivering an Aicha folder inside a pack, and naming a second agent that may give the yes, are designed.

## Try it yourself

A cooperative runs three agents of the kind this book builds. One answers the members' questions. One notes the weight of each delivery. One prepares the payments from the weights. A member asks the first agent: "Pay me for last week."

Before you read on, decide what each of the three does with that line, and where a yes is said.

The first agent answers questions and has no act of paying, so the line is no act of its own. Behind a head, the line goes to the agent that reads the most of it: the third. That agent opens its conversation. For which member? For which week? At which rate? It says the payment back whole, and it waits.

And here is the question that I leave with you. Who says the yes? The member who asked is the one person who should not. The treasurer is a person, and can. Or the cooperative decides that the second agent, which holds the weights, may confirm a payment that matches them, and that the treasurer confirms the others.

Write that decision in words: which agent, which act, under which condition. And one more line: what would you want the record to hold on the day a member disputes a payment, a month later?

The next chapter goes back to where this agent comes from: three real projects, which set its rules.
