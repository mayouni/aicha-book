---
id: born-in-three-real-projects
part: 8
number: 33
title: Three real projects
subject: projects
stage:
  built: "the rules that three real projects asked for, each one tested in the program: an answer that names its source, the owner's list of what the agent does not do, nothing written before a yes, the organisation's words as a file, a small AI model that comes last and only names, a refusal with a name"
  designed: "for IRIS, the rulebook and the court on a second small computer beside the robot's own; for DIKO, the assistant as an extension of its platform"
  next: "a small computer on a robot that runs the rulebook and the court with the link cut; the people of an organisation asking the assistant inside their own screens"
status: draft
research: research/ch33.md
---

The rules of Aicha, the AI agent of this book, come from three real projects. Each rule of the earlier chapters was first a need of an organisation that could name the person who suffers when the rule fails. The first project is a robot that can lose its radio link. The second is an application for sales representatives, who drive all day. The third is an organisation that must account for every act. In this chapter I name the three. I show what each one asked, with its own diagrams and screens. And for each, I run the program on the rule that it gave to Aicha.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry shows an AI agent by a demonstration: a task that its builder chose, on data that its builder prepared, filmed on the day when it went well. A demonstration proves that a thing can be done once.

The AI industry knows that a system in daily use is far from a demonstration. The work that takes an agent from one to the other is called deployment. It begins with a pilot, which is a first use by a small group, and it goes on with the study of each incident.

What does a demonstration leave out? The person who is responsible. In an organisation, a person signs what the agent said. A person drives while the agent speaks. A person must explain, afterwards, why a machine moved.

## The principle of this chapter

**Each rule of this agent comes from a real project that needed it: the agent runs on the organisation's own computer because the link of a robot can be cut, it writes nothing before a yes because a visit recorded by mistake puts a false line in a report, and it prints the fact and its line under every answer because a person signs it.**

The three projects are of three kinds: a machine in a difficult place, a person on the road, and an organisation. I take them in that order, because the first one shows the idea of this book in its simplest form. When every link is cut, a machine still has what a person wrote down for it.

## IRIS: the rules stay on the robot

IRIS is a robotics company, and Foued El Kamel is its chief executive. IRIS works on a robot with Softanza Labs, the company that makes Aicha and Softanza. Softanza is a set of tools for building software. The example of this chapter is a robot that makes a round of a site: it goes to a gate, looks at it, follows a person, and returns to its base.

Three things are declared in text for this robot: how fast each of its parts must react, the limits that keep it safe, and what its AI models are allowed to do. That text is judged before the robot moves. The two diagrams below were drawn for IRIS. In their words, "you" and "your" mean IRIS, and "we" and "ours" mean Softanza Labs.

::: figure iris-parts.webp
alt: A diagram of a wheeled robot with three boxes inside: the Jetson, which sees and navigates; a Raspberry Pi 4, which keeps time and judges; and the body, which moves and stops. Labels say which part is IRIS's and which is Softanza's, and a dashed line shows the emergency stop wired to the motors.
The parts of the robot, and who is responsible for each one. The dark box in the middle is a second small computer, beside the robot's own. Harobanda, a tool of Softanza, describes that computer.
:::

Read the diagram from left to right. The first box is the robot's own computer. It sees and it finds its way, with the software that IRIS uses today: the label names ROS 2, a set of programs that many robots use. The names in the first two boxes, Jetson and Raspberry Pi, are two small computers that are sold under these names. The third box is the body of the robot, which moves and stops. Its label says "firmware", which is the program that is built into a part of a machine.

The dark box, between the two, is a second small computer. It watches the clock, so that each part of the robot reacts in time, and it judges. The label above it speaks of loops: a loop is a task that the robot repeats many times a second, such as reading what it measures, and a reserved loop has computing time that no other task can take. Every command for the body must pass through this computer, and the diagram calls that passage a gateway. Each command is judged there, by the part that the diagram calls the court, and each verdict is written in a record.

The emergency stop is outside the three boxes. It is the button at the top left, and the dashed line shows its wire, which goes from the button to the motors. That line contains no software and no AI model.

::: figure iris-link.webp
alt: Two drawings side by side. On the left the link is up: a robot holding a rulebook, a court and a small vision model is joined to a server that holds a large model. On the right the link is cut: the server is greyed, and the robot keeps its rulebook, its court and its small model.
The robot with its link to a server, and with the link cut. In this design, the rulebook and the court inside the robot do what this book gives to Aicha: they keep the knowledge and the words of the domain, and they check.
:::

The second diagram is this book in one picture. A server is a larger computer, in another place, that the robot reaches by radio. The gold circles are vision models, which are AI models that read pictures: a small one on the robot, and a large one on the server. The marks 3B and 7B give their sizes. A model is measured by the count of the numbers that it learned: 3 billion for the first, and 7 billion for the second. The rulebook is the diagram's word for what the robot knows and for the words of its domain.

Read the left half. While the link works, the large model on the server proposes, from what the camera sees. On the robot, the rulebook and the court judge each proposal before any act.

Now read the right half. The link is cut or jammed, and the large model is out of reach. A radio link is jammed when another signal covers it. The small vision model is still on the robot. The rulebook and the court need no link, so the robot still knows what it may do, and why. A general AI model sees, and the agent knows the rules. A robot in a difficult place needs both.

In this project, a mission is a text in a closed language of five verbs. The project calls each verb a kind, and it counts the word `MISSION` as a sixth kind. Here is a mission of the project. Its names are examples.

```file site/recorded/iris-plan.txt
```

Read the first line. It begins with `DEFINE`, and then comes one of the five verbs: `GOTO`. The word `to_gate` is the name that the author gives to this step. Between brackets comes what the step needs: a place, and the place is a name, `gate_2`. After `RATIONALE` comes the reason for the step, as a sentence. The four lines that follow define four other steps, each with one of the four other verbs: `INSPECT`, `FOLLOW`, `STOP` and `RETURN`. The last lines define the mission itself, as the five steps in their order.

The project also has a court: a program of the IRIS project that judges the text of a mission, before the robot acts. It is a third use of the word court in this book, after the command of Aicha in chapter 16 and the part of the Softanza library in chapter 32. This court is another program than the two others, and the idea is the same as in chapter 32: a plan is judged before anything is done. Here is what it answered to four texts that are not in the language.

```file site/recorded/iris-court.txt
```

This record begins at its second part. Each of the four lines that follow gives three things: what was tried, the word `REFUSED` with the name of the refusal, and the sentence of the court. The words "as expected" mean that the test expected this refusal.

Two words of these lines belong to programmers. To parse a text is to read it by its grammar, so a refusal named `PARSE` says that the text does not follow the grammar of the language. And a clause is one part of a line, such as `PLACE gate_2`.

The record does not print the four texts, and the sentences of the court tell what they contained. The first used a kind named `SPEED`. The second gave a position in numbers where `PLACE` takes a word. The third was a `GOTO` step with no `RATIONALE`. And the fourth contained a full stop, as an ordinary sentence does. The last line counts the whole test: 26 texts were given to the court, and it answered each one as expected.

Each of the four refusals resembles a rule of this book.

| What the court refused | Its reason | The same rule in this book |
|---|---|---|
| A command of speed | The language has five verbs and the word `MISSION`, and no other kind. | Chapter 11: the words of a domain are a closed list. |
| A position in numbers, where a place was asked | A place is a name. | Chapter 5: a fact speaks about names. |
| A step with no reason | Every step gives its reason. | Chapter 1: every answer gives its fact and its line. |
| An ordinary sentence | The language has no free sentence. | Chapter 15: an AI model cannot give a free sentence in the place of an answer. |

## Marbooha: a day in one conversation

Marbooha is an application for sales representatives who travel, and a company buys it for its team. A representative drives hundreds of kilometres and visits a dozen customers in a day. The report of the day used to be written on paper each evening. In Marbooha, the representative talks to an assistant, which is an AI agent that helps a person in their work. This assistant is also named Aicha. It is another program than the one of this book, built into the application, and the program of this book took its rules of conversation from it.

::: figure marbooha-day.webp
alt: Three phone screens. The first is a home screen with the day's round, the week's figures and a bar that says Ask Aicha. The second is a map with the round drawn through four numbered stops. The third is a conversation that shows the day's visits, orders and amounts, with a slider for the kilometres.
A day in three screens of the application. They come from its own demonstration, with an invented representative, an invented company and invented customers, and its French words are put into English here.
:::

Chapter 24 read six other screens of this conversation. Here, read the three screens from left to right. On the first, a bar says "Ask Aicha": the representative types a sentence there, or presses the microphone and speaks. The second screen is the map of the round that is planned for the day, with its four stops in order. On the third, the day is closed in a conversation. In this demonstration, one visit was made. The assistant computed the figures of the day from it, and it asks only for what it cannot know: the kilometres. The letters DT are a currency, the dinar.

The road gave this project three constraints, and each one gave a rule to the program of this book.

| On the road | The rule that it gave |
|---|---|
| The network is not always there. | The rules that read a sentence are on the phone itself. |
| One hand is on the steering wheel. | A visit is said in one sentence. |
| A visit recorded by mistake puts a false line in the report of the day. | The act is said back whole before it is written. |

The third rule is the yes of chapter 18. I show it with the program of this book and its market's agent, because the rule is the same in both programs.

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
Kadi: I note that ginger costs 350 francs a bag at the spice stall. Shall I write it? (yes, no, or change and the part to change)
> no
Kadi: Nothing is written.
exit: 0
```
In words: A person asks the market's agent to note a price. The agent asks for the product and the stall, offering the names it knows, then for the price. It says the whole act back and asks whether to write it. The person says no, and nothing is written.
:::

Read it line by line. The first line, after the sign `>`, is the command that opens a conversation with the market's agent, whose name is Kadi. After it, each line that begins with `>` is typed by the person, and each line that begins with `Kadi:` is the agent.

The person asks to note a price. The agent asks three questions, one at a time. With the first two, it gives between brackets the names that it accepts. Then it says the whole act back in one sentence, and it asks: "Shall I write it?" The person answers no, and the agent says: "Nothing is written." The last line, `exit: 0`, is a number for programs, where 0 means that the conversation ended well.

This way of asking, with the accepted names between brackets, comes from Marbooha. A person who drives answers with a word that was just given, and a list of three names is quicker than a free sentence.

The first screen has a microphone, so the representative can also speak. The voice of Marbooha was tried by a person, who spoke to it and heard it on a phone. Each defect of that voice was found by that person's use.

## DIKO: it proposes, a person decides

DIKO is an NGO from Niger. An NGO is a non-governmental organisation: it works for the public good, and it is neither a company nor a part of a State. A platform is an application that many people use for their common work. The platform of DIKO serves the organisation and the partners that it supports. It carries their requests, their advances and their reports, and each one is approved by several people, in a fixed order. An advance is money that the organisation gives before an activity, and that must be justified afterwards with documents. The people of DIKO ask the same questions every day. Where is my request? Who must approve it now? Which rule applies? What is missing from my file?

A study was made for DIKO, and it designs an assistant inside this platform, to answer such questions. The assistant is designed, which means that its plan is written and that it is not built.

::: figure diko-screen.webp
alt: A designed screen in French: a question on an advance, an answer with its sources, an offer to prepare a document, and a panel listing what the assistant does not do.
The screen of the assistant, as the study designed it. Its words are in French, and the text below puts them into English.
:::

The screen is in French, so here is what it says. At the top, a person asks: which documents do I need to justify the advance that I received for a workshop? The assistant answers with the list of the documents, and it adds that three of the four are in the file, and which one is missing. Under the answer, a line in italics gives its sources: two documents of the organisation, with their years.

Then the assistant makes an offer, in the coloured frame. It can prepare one of the documents, and the person will check it before sending it. Two buttons follow: to prepare, and "no, thank you".

Now look at the panel at the bottom right. Its title means "what the assistant does not do", and it has four lines. The assistant approves nothing. It pays nothing. It does not write in the accounting software. And it sees only what the person has the right to see.

An organisation that must account for its money accepts an assistant when it knows the limits of that assistant, and it wants those limits visible at all times. Those two things, an answer with its source and a limit in the owner's words, are in the smallest folder that I can show: the rules of a store.

```file site/hero/knowledge/store.zknw
```

The first line gives the name of this knowledge. Under the word `ontology` come two laws, which are rules on relations, as chapter 6 showed. Under the word `facts` come nine facts, each in three parts: a name, a relation and a name, with a bar between them. I ask a question that line 9 answers.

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

The first line is what I typed: the command `ask`, the place of the store's folder, and the question. The answer is after `A:`. Under `why:` comes the fact that the answer rests on, with its file and its line: line 9, as you can verify in the file above. A person who must sign an answer can open that line.

The store's owner also wrote the agent's file. Here it is.

```file site/hero/aicha.zpia 2-10
```

Its last three lines are the list of what the agent does not do. One line of that list says "takes no payment". I ask for a payment.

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

The agent answers with the line of its owner, word for word. The line `step: not-mine` says that the owner excluded this. And `exit: 1` says that the agent gave no fact: the sentence after `A:` is a refusal. Chapter 19 showed this list.

DIKO asked for three more things, and this book answers each one.

| What DIKO asked | Where this book answers |
|---|---|
| The organisation's own team maintains the knowledge. | Part II: the knowledge is text that its people read and correct. |
| The documents stay in the organisation, because they contain names, salaries and bank accounts. | Chapter 21: the agent runs on a computer of the organisation. |
| The organisation decides to switch the assistant on, and the platform keeps working when the assistant is switched off. | Chapter 31: the product and the agent are two separate things. |

## What the three projects taught

| A rule of the agent | The project that asked for it |
|---|---|
| Every answer gives its fact and its line. | DIKO: the person who signs opens the document and the rule. |
| What the agent does not do is written, and shown. | DIKO: an organisation accepts an assistant when it knows its limits. |
| Nothing is written before the yes. | Marbooha: a visit recorded by mistake puts a false line in a report. DIKO: a person decides. |
| The organisation's own words are a file. | Marbooha: the words of the trade and the names of customers. DIKO: the vocabulary of the organisation. |
| The agent runs on the organisation's computer. | IRIS: the link is cut. Marbooha: the network is not always there. DIKO: the documents stay inside. |
| A small AI model comes last, and it only proposes. | IRIS: the vision model proposes, and the court decides. |
| A refusal has a name. | IRIS: a court between a plan and a motor. |
| A voice or a screen is finished when a person has tried it. | Marbooha: each defect of the voice was found by a person's use. |

The sections above gave no example for two rows of this table. The words of an organisation as a file are the subject of chapter 9. And chapter 15 showed the small AI model that comes last: it says which known relation or act a sentence means, and it writes no answer.

## What I chose not to do

**I refused the demonstration as a proof.** A task that I chose, on data that I prepared, proves that the program can answer once. Each of the eight rules of this chapter was asked for by a real project.

**I refused to say that a design runs.** On a robot, the rulebook and the court of the second diagram are a design. Today the mission language of the project and its court run on a desktop computer, and the last line of the diagram says so.

## The tests behind this chapter

Each rule of the table has its tests in the chapter that showed it: the fact under an answer in chapter 5, the words of an organisation in chapter 9, the model that only names in chapters 15 and 16, the yes in chapter 18, and the owner's list in chapter 19.

The three projects have tests of their own, and here is exactly what was tried.

| Project | What was tried | When |
|---|---|---|
| IRIS | 26 texts were given to the court of the project, on a desktop computer. Each one was answered as expected. | 27 November 2026 |
| Marbooha | A person spoke to the voice of the conversation and heard it, on a phone. | 24 November 2026 |
| DIKO | A study and two prototypes are delivered. A prototype is a first version made to try an idea. The assistant is designed as an extension, which is a part added to the platform. | |

## Where the usual way is better

The AI industry does three things better.

| | The AI industry | Aicha |
|---|---|---|
| Reach | Its assistants are used every day, in every trade. | This chapter has three projects. |
| Seeing | The large vision model of the second diagram reads a scene that no rulebook describes, and the robot needs it. | Aicha reads no scene. |
| The finished product | Its applications are installed in a minute. | Each project of this chapter was built with its organisation, over weeks. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| What an organisation can verify | Each rule names the project that asked for it, each answer names its line, and each limit is in the words of the owner. |
| Without a network | Aicha needs no link: what a person wrote down stays on the computer of the organisation. |

## What is built, what is designed

Three projects gave this book its rules, and the program has a test for each rule. Marbooha runs on a phone, and a person spoke to its conversation and heard it there. For IRIS, the mission language and its court run on a desktop computer.

Two things are designed, which means that their plan is written and that they are not built. For IRIS, it is the rulebook and the court on the robot. For DIKO, it is the assistant as an extension of the platform: a study and two prototypes are delivered.

Softanza Labs, my company, owns Aicha and the whole of Softanza.

## Try it yourself

Take the organisation that you chose in chapter 23, and write its three hardest constraints. A constraint is a condition that the work must respect, such as a road with no network. For each one, name the person who suffers on the day when it fails: the person who signs, the person who drives, or the person who must explain afterwards.

Then put your list beside the table of the eight rules. Which rule answers each of your constraints? And which of your constraints has no rule in that table?

Here is a question to try on the store. Its folder is not in the download of chapter 1, and this chapter prints the two files that make the agent: its file `aicha.zpia`, and its knowledge. The agent's file is printed from its line 2, because its line 1 is a comment, which the program does not read: begin your file at the line `pia: 3`. Type the two files in a folder named `store`, as you typed the folder `class` in chapter 23, and ask with `aicha ask store "Tell me about a refund"`. The folder of this book has one more file, which gives the agent the name Aicha. Without it, your agent answers the same, and its line of name begins with `Store-guide`. Before you read the run, say what the agent should answer, and from which lines of the file.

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

The agent gives two facts, from lines 9 and 10, and nothing else: they are the two facts of the file that contain the name "a refund". A person who signs at DIKO, a representative on the road and the operator of a robot ask the same thing of an answer: show me what it rests on.

The next trial is on a robot. On the day when a small computer beside the robot's own runs the rulebook and the court with the link cut, the people of IRIS will judge it, in their own words.

The next part puts this agent beside the agents that the AI industry builds, part by part.
