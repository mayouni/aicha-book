---
id: the-conversation-is-the-interface
part: 6
number: 24
title: "The conversation is the interface"
subject: conversation
says: "Once an agent is in use, each question that it asks a person comes with what the person needs to answer it, a list of names to touch or a field, so that the work is done in the conversation, and the program writes at each turn one line of data that tells a page what to draw."
stage:
  built: "a line of data that says, at each turn of a conversation, what a page must draw: the kind of answer that is awaited, the names to offer, the facts that a yes will write, the parts that can be changed; a command that prints this line for a conversation typed at the keyboard; the program's own page, which draws the names as buttons, a field under a question for a number or an amount, and the act said back as a card"
  designed: "an action that a folder declares and that a page shows as a button, such as a screen of a product to open or a telephone number to call; a whole text of the folder opened from the conversation"
  next: "a person who does a real piece of work on the program's own page, and says where the page slowed them"
status: draft
research: research/ch24.md
---

An interface is what a person sees and touches to use a program: its screens, its buttons, its fields. In this chapter the interface is a conversation. I first show an application in which a sales representative does the work of a whole day by talking to an assistant, and I read six of its screens with you. Then I show what Aicha, the AI agent of this book, gives a page so that a person can work in the same way: one line of data at each turn, which says what the page must draw.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. In this industry, an assistant answers with text. The person reads the text, and then leaves the conversation to do the work somewhere else: in a form, in a list, on a map.

Some assistants now show buttons and small forms inside the conversation. In some of them, a model decides at the moment of the answer what the screen will show.

## The principle of this chapter

**A person does their work in the conversation: the agent asks only for what is missing, the program and the folder decide in advance the control that each question brings, an act is said back before it is written, and a page draws what the line of data says and adds nothing of its own.**

A control is what a person touches on a screen to answer: a button, a list, a field. An act, in this book, is something that the agent does and that will be written down, such as noting a price. Chapter 18 showed that an act waits for the yes of a person.

## An application where the conversation does the work

Marbooha is an application for sales representatives who travel. It has an assistant built into it, and the representative talks to this assistant to note a visit, to plan a round, and to close the day. A round is the list of the customers to visit in one day. An assistant is a program that helps a person in their work by talking with them. This one is also named Aicha, and it is a different program from the program of this book, which this book calls the agent. Chapter 29 tells what the agent took from the assistant.

::: figure marbooha-asks.webp
alt: Three phone screens of a conversation. On the first, the person wrote Note a visit, and the assistant asks At which customer, with three customers shown as buttons. On the second, the assistant asks What amount was ordered, and shows 1,000 DT, a slider, a field and a button Confirm. On the third, a card says Visit to record, with the customer, the order and the payment, above three buttons: Record the visit, Change, Cancel.
One visit noted in a conversation, in three screens of the application. They come from its own demonstration, with an invented representative, an invented company and invented customers, and its French words are put into English here.
:::

Read the three screens from left to right.

On the first, the representative wrote three words: "Note a visit". The assistant needs to know the customer. It does not ask the person to type a name: it shows the customers that are left on the round of the day, and the person touches one.

On the second, the assistant asks for the amount of the order. This question brings a slider, which is a bar on which a finger moves a value, and under it a field for the exact figure. A person who is driving moves the slider with a thumb, and a person at a desk types the figure. The letters DT are a currency, the dinar.

On the third, nothing is missing any more, and the assistant says the whole visit back as a card: the customer, the order with its amount, the payment. Three buttons follow. Nothing is recorded before the person touches the first one.

Each question of this conversation has its own control, and the rules of the application fix it in advance.

| The question of the assistant | The control in the conversation |
|---|---|
| At which customer? | A list to touch: the customers left on the round of the day |
| What result? | Choices: an order; a quote, which is a price proposed in writing; to follow up, which is to come back later; away, when nobody was there; no need |
| What amount was ordered? | A slider that starts at the customer's last order, and a field for the exact figure |
| A payment? | Choices: nothing collected, cash, a cheque, a transfer, or a bill of exchange, which is a written promise to pay later |
| A remark? | A field for a few words, and a button "No remark" |

The assistant asks only for what the person did not say. Had the representative written "An order of 1,850 dinars at" followed by the customer's name, the assistant would have asked for neither the customer nor the amount.

## An answer is not always text

The same assistant answers a question with what fits the question, and text is one possibility among several.

::: figure marbooha-answers.webp
alt: Three phone screens of a conversation. On the first, the person wrote My results, and the assistant shows six figures and a chart of bars. On the second, the assistant proposes a round of three customers, about 89 kilometres, with three buttons: Take this round, See the map, Change it. On the third, the assistant shows a small picture of a printed sheet, the report of the day, above three buttons: Close and send to the manager, Close without sending, Cancel.
Three answers of the same assistant: figures and a chart, a round with its buttons, and the report of the day as the sheet that will be printed.
:::

On the first screen, the person asked for their results, and the answer is six figures and a chart of bars. The chart is the application's own drawing: the same one as on its screen of figures.

On the second, the person asked the assistant to propose the round of the next day. The assistant puts three customers in the shortest order and counts the kilometres, on the phone itself. Then come the buttons. "Take this round" is an act: the proposed round becomes the round of the day. "See the map" opens the application's map on that round.

On the third, the person closed the day. The assistant shows the report as a small picture of the sheet that will be printed, and a touch on the picture prints it.

So a button of Marbooha's conversation can do four different things.

| A button of Marbooha's conversation | What it does |
|---|---|
| An act | It does the work in the conversation: take a round, record a visit, send the report |
| A screen | It opens a screen of the application: the map of a day, a customer's sheet, the statistics |
| A call | It opens the telephone on the customer's number |
| A report | It shares the report of the day, or prints it, or saves it as a PDF file |

## The same act, typed in a command window

Now I leave Marbooha, and I come back to the program of this book. Here is an act of its market's agent, whose name is Kadi, as chapter 18 showed it: in a command window, which is the window in which commands are typed.

::: plate An act asked step by step, as text
```aicha
> aicha talk samples/market as Fatouma
Kadi: Good morning. Ask me about the market.
> note a price
Kadi: Which product? ('ginger', 'dried pepper' and 'indigo cloth')
> ginger
Kadi: At which stall? ('the bakery', 'the spice stall' and 'the cloth stall')
> the spice stall
Kadi: What is its price?
> 350 francs a kilo
Kadi: I note that ginger costs 350 francs a kilo at the spice stall. Shall I write it? (yes, no, or change and the part to change)
> no
Kadi: Nothing is written.
exit: 0
```
In words: A person asks the market's agent to note a price. The agent asks for the product, the stall and the price, gives between brackets the names that it accepts, says the whole act back, and writes nothing after the person's no.
:::

A command window shows text and nothing else. So the agent writes the names that it accepts between brackets, and it ends its last question with the three possible answers.

The agent too asks only for what is missing. Here the person says the whole act in one sentence.

::: plate An act said in one sentence
```aicha
> aicha talk samples/market as Fatouma
Kadi: Good morning. Ask me about the market.
> note a price: ginger costs 350 francs a kilo at the spice stall
Kadi: I note that ginger costs 350 francs a kilo at the spice stall. Shall I write it? (yes, no, or change and the part to change)
> no
Kadi: Nothing is written.
> bye
Kadi: Goodbye.
exit: 0
```
In words: The person gives the product, the price and the stall in one sentence. The agent asks no question, says the whole act back, and writes nothing after the no.
:::

The sentence held the three answers, so the agent went straight to the summary.

A page can do better than brackets: it can draw each name as a button. For this, the page must know more than the sentence. It must know that the agent waits for a name, and which names it accepts.

## One line of data at each turn

The program gives every answer a second form, for a page: one line of data. The command `turns` opens the same conversation as the command `talk`, and it prints each answer in that form.

::: plate The same act, as the lines that a page receives
```aicha
> aicha turns samples/market as Fatouma
> note a price
{"who":"Kadi","step":"dialogue","words":"Which product? ('ginger', 'dried pepper' and 'indigo cloth')","short":"Which product?",…"input":"choice","offer":["ginger","dried pepper","indigo cloth"],…}
> ginger
…
> the spice stall
{"who":"Kadi","step":"dialogue","words":"What is its price?",…"input":"amount",…}
> 350 francs a kilo
{"who":"Kadi","step":"confirm",…"short":"I note that ginger costs 350 francs a kilo at the spice stall. Shall I write it?",…"input":"yes",…"change":["product","stall","price"],…"sheet":[{"subject":"ginger","relation":"costs","object":"350 francs a kilo","replaces":""},{"subject":"ginger","relation":"is sold at","object":"the spice stall","replaces":""}],…}
> no
{"who":"Kadi","step":"cancelled","words":"Nothing is written.",…}
exit: 0
```
In words: The same five lines are typed. After each one the program prints one line of data, which names the agent and the step, gives the sentence, and says what the agent waits for: a choice among three names, then an amount, then a yes with the two facts that the yes would write.
:::

Read the lines with me. In a line, a label is the word between quotation marks before a colon, and what follows the colon is what the label holds. Each sign `…` inside a line stands for labels that I left out. Most of them hold nothing at that turn, and one is cut to keep the line short: after "350 francs a kilo", the label `words` holds the whole sentence of the first plate. The line `…` alone stands for the answer to "ginger", which has the form of the answer before it.

Look at the line that follows "note a price". The label `input` holds the word `choice`: the agent waits for one of several names. The label `offer` holds the three names that it accepts. And the question is there twice. The label `words` holds it with the three names between brackets, for a place that shows text alone. The label `short` holds it without them, for a page that draws the names as buttons.

In the line that follows "the spice stall", `input` holds `amount`: the agent waits for a number with its unit. In the line that follows "350 francs a kilo", `input` holds `yes`. The label `sheet` holds the two facts that a yes would write. Each fact has the three parts of chapter 5, which the line names `subject`, `relation` and `object`, and a fourth label, `replaces`, which is empty here because the fact replaces no other. And the label `change` holds the three parts of the act that the person can still change.

| The label | What it says | What a page can draw |
|---|---|---|
| `step` | Where the conversation is: `dialogue` while the agent asks, `confirm` when it waits for the yes, `cancelled` after a no | Nothing: a program reads it |
| `input` | What the agent waits for: a yes, a choice, a text, a number, an amount | The control that fits: two buttons, a list, a field |
| `offer` | The names that the agent accepts, when they are eight at most | One button for each name |
| `sheet` | The facts that a yes will write, and what each one replaces | A card, shown before the yes |
| `change` | The parts of the act that the person can change | One button for each part |
| `undo` | Whether the last act can be taken back | A button |
| `why` | Each fact under an answer, with its file, its line and its source | The source, under the answer |

Nothing in this line comes from an AI model. What the agent waits for at each question is written in the file of the act, which chapter 18 opened. The names that are offered are names of the knowledge. And the facts of the card are computed from the person's own answers.

## The program's own page

The program has a page of its own, which chapter 25 presents: one command gives it at an address that is typed in a web browser, and that only your own computer opens. This page reads the line of data and draws it.

::: figure two-pages.webp
alt: Two phone screens side by side. On the left, Marbooha's card Visit to record, with three buttons: Record the visit, Change, Cancel. On the right, the page of the program of this book: the question What is its price with a field under it, then the act said back, a card named What I will write with two facts, and the buttons Write it, Leave it, Change product, Change stall, Change price.
An act said back before it is written, in two programs: Marbooha's assistant on the left, and the page of the program of this book on the right.
:::

Look at the screen on the right. Under the question "What is its price?" the page drew a field, because the line said `amount`. The person typed "350 francs a kilo" in it. Then the page drew the two facts of `sheet` as a card named "What I will write", and under the card two buttons for the yes and the no, and one button for each part that can be changed.

The screen on the left is Marbooha's, and it does the same thing in its own way: a card, and three buttons. The rule is the one that the program of this book took from that application, and its place is the same: before anything is written.

The program's page draws what the line names: buttons, a field, a card. A slider needs a lowest and a highest value, which the line does not carry. A chart and a map are made of an application's own figures, and they belong to the application that uses the agent, as chapter 27 shows for a product that has its own screens.

## What I chose not to do

**I refused the screen that a model composes.** When a model decides what the screen shows, the same question can bring a list one day and a sentence the next. Here the kinds of answer are a closed list, the file of the act names the kind for each question, and the same question always brings the same control.

**I refused the button that the agent presses.** On the page of the program of this book, a button is a proposal: the page shows it, and a person touches it. The agent never follows one of its own buttons.

**I refused to give the program an application's drawings.** A chart of orders and a map of a round are made of the application's own figures. The program gives the line of data, and the application draws what belongs to it.

## The tests behind this chapter

A guard is a small program that tests Aicha, and an assertion is one comparison that a guard makes. One guard types a conversation into the command `turns`, in a folder that it prepares, and it compares the lines: what the agent waits for at each turn, the names offered, the fact that a yes would write with what it replaces, and one line of data for each line typed.

A deliberate fault is a small change that breaks a copy of the program on purpose, to see whether a guard notices. In one copy, the command `turns` prints the answer as text, and in another it behaves exactly as the command `talk`: a guard notices both.

Another guard asks the program for its page, and verifies that the page draws a field under a question for a number or an amount. This guard reads the text of the page. The buttons were tried in a web browser on 1 December 2026, with the market's folder: the names as buttons, a field under the question of the price, the card and the buttons under it.

Marbooha's conversation is tested by its own project. A person used it on a phone on 24 November 2026, as chapter 29 tells.

## Where the usual way is better

**A model that composes the screen can show what nobody planned.** For a question that no rule foresaw, such a model can still draw a table or a form. The program of this book has a closed list of kinds, and a question with no planned control receives a sentence.

**An application's own controls know more than a line of data.** Marbooha's slider starts at the customer's last order, because the application knows that order. The page of the program has a field, and the person types the whole amount.

**Marbooha's assistant speaks its users' language on every button.** The buttons of the program's page say "Write it" and "Leave it" in every folder, even in a folder whose agent speaks Arabic. Chapter 25 comes back to this point.

## What is built, what is designed

The line of data is built, with the labels of this chapter, and so is the command `turns`. The program's page is built: the names as buttons, a field for a number and for an amount, the act said back as a card, one button for each part to change, and a button to take the last act back.

Two things are designed, which means that their plan is written and that their code is not. The first is an action that a folder declares, in a file of its own: the words on the button, and an address, such as a screen of a product to open or a telephone number to call. The check, which is the command that examines a folder, will judge that file as it judges the other files, and a page will draw the action as a button that a person touches. The second is a whole text of the folder opened from the conversation: today the agent quotes the passage that answers, with its title and its line, as chapter 10 showed.

Marbooha is a different program, and the six screens of it that this chapter shows are built.

## Try it yourself

You need the download of chapter 3, and the folder `market` that it contains.

1. Type `aicha turns market as` followed by your first name. Then type `note a price`, and answer each question. Before each answer, find the label `input` in the last line, and say aloud which control a page should draw.
2. At the last question, answer `change price`. Which label of the next line says that the agent waits for an amount again?
3. Type `aicha serve market`, and open in a web browser the address that the command prints. Ask the page to note a price. For each thing that the page draws, name the label of the line of data that asked for it.
4. The line holds no lowest and no highest value, so the page draws no slider. Which two labels would you add to the line, and which file of the folder, among those that chapter 18 opened, could give their values?

The next chapter gives the agent an ear, an eye and a voice, and it opens the agent's page in a web browser.
