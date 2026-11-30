---
id: nothing-before-the-yes
part: 5
number: 18
title: Nothing before the yes
subject: yes
stage:
  built: "an act as a conversation: the agent asks for what is missing, says back what it will write, and writes on a yes and on nothing else; each fact written with who said it and when, in the agent's own memory; what a yes wrote taken back on a yes of its own; the organisation's knowledge closed to every act; a product or a routed line starts no act"
  designed: "an act that names who may do it, read from the knowledge; a second agent declared and authorised to say the yes for acts of a named kind"
  next: "the acts of an organisation at work, with the people entitled to each"
status: draft
research: research/ch18.md
---

The yes is the only thing that makes this agent act. In this chapter I show an act from its first word to the line it writes. The agent asks for what is missing, says back what it is about to write, and waits. I show the yes, the no, the change of mind, the way back, and the act that the organisation's own knowledge forbids. I show where an act cannot even begin. I end on the question that the yes leaves open: whose yes.

## What is usually done

The AI industry gives its agents tools: functions that send a message, change a record, place an order. The model decides which to call and with what, and the call is made. The AI industry knows the risk and names it: a text that the model reads, a web page or a document, may hold instructions, and the model may follow them. Its safeguards are a list of permitted tools, a filter on the calls, and for the gravest acts a person asked to approve.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**The agent can act for the organisation, by noting a price or recording a visit, and it writes nothing and does nothing until it has said back what it will do and a person has answered yes.**

On 29 November 2026 I wrote the rule as I want it kept, as typed: "Aicha never takes an action, unless it ask you for it and you answer \"yes\"". The library's architecture of intelligence has the same rule for every model it admits, in five words: "THE MODEL PROPOSES, THE VALIDATOR DECIDES."

## An act is a conversation

The market's agent can do one thing besides answering: note a price when a stall's owner says it. The act is a file of the folder.

```file samples/market/dialogues/note-a-price.txt 2-8
```

Seven lines. `when` gives the words that start the act. Each `ask` names one thing the act needs, the question that asks for it, and which answers are accepted: a product that the knowledge knows, a stall that is part of the market, an amount. `say` is what the agent says back. And `write` is what a yes will write: facts of three parts, with the things said in their places.

Fatouma runs the spice stall. She opens a conversation and gives the price of ginger.

::: plate An act, from its first word to what it writes
```aicha
> aicha talk samples/market as Fatouma
Kadi: Good morning. Ask me about the market.
> note a price
Kadi: Which product? ('ginger', 'dried pepper' and 'indigo cloth')
> ginger
Kadi: At which stall? ('the bakery', 'the spice stall' and 'the cloth stall')
> the spice stall
Kadi: What is its price?
> 300 francs a bag
Kadi: I note that ginger costs 300 francs a bag at the spice stall. Shall I write it? (yes, no, or change and what)
> yes
Kadi: Written: ginger | costs | 300 francs a bag (memory/told.zknw). Written: ginger | is-sold-at | the spice stall (memory/told.zknw).
> bye
Kadi: Goodbye.
exit: 0
```
In words: Fatouma tells the agent to note a price. The agent asks which product, at which stall and at what price, says back what it will note, and asks whether to write it. On her yes it writes two facts in its memory and names them.
:::

Follow the turns. The agent asked three questions, one for each thing the act needs, and for the first two it offered the names it would accept: the three products, the three stalls. Then it said the whole act back in one sentence and asked: shall I write it? Nothing had been written yet. The yes wrote two facts, and the agent printed both, with the file they went to.

The first chapter ended on a question with no price: "How much is ginger?" Ask it again, in a new run of the program.

::: plate The fact that the yes wrote, with who said it
```aicha
> aicha ask samples/market "How much is ginger?"
Kadi · market
Q: How much is ginger?
A: Ginger costs 300 francs a bag.
why:
  - ginger | costs | 300 francs a bag   (memory/told.zknw, line 6; source: told by Fatouma, …)
step: knowledge
exit: 0
```
In words: The agent is asked the price of ginger again. It now answers, from the fact in its memory, and gives as its source that Fatouma told it, with the day and the hour.
:::

Answered. And the reason carries what an auditor wants: the fact is in the agent's memory, at line 6, and its source is "told by Fatouma" with the date and the hour. The agent wrote the price. It also wrote who is answerable for it.

## The no, and the change

A person may say no at the last step, and nothing is written.

::: plate A no at the last step
```aicha
> aicha talk samples/market as Fatouma
Kadi: Good morning. Ask me about the market.
> new price
Kadi: Which product? ('ginger', 'dried pepper' and 'indigo cloth')
> dried pepper at the spice stall, 200 francs
Kadi: I note that dried pepper costs 200 francs at the spice stall. Shall I write it? (yes, no, or change and what)
> no
Kadi: Nothing is written.
> How much is dried pepper?
Kadi: I know 'dried pepper', and I have no fact that answers this.
> bye
Kadi: Goodbye.
exit: 0
```
In words: Fatouma gives a product, a stall and a price in one sentence. The agent says the act back and asks. She says no, the agent says that nothing is written, and the price of dried pepper is still unknown.
:::

She said three things in one sentence, and the agent took all three: it asks only for what is missing. The sentence said back is the same, and so is the question. A long way or a short way into an act, the last step is identical: the whole act in words, then the wait.

Any other word at that step is neither a yes nor a no, and the agent says so.

::: plate Answers the agent does not take, and a word that is no yes
```aicha
> aicha talk samples/market as Fatouma
Kadi: Good morning. Ask me about the market.
> note a price
Kadi: Which product? ('ginger', 'dried pepper' and 'indigo cloth')
> saffron
Kadi: I need one of 'ginger', 'dried pepper' and 'indigo cloth'. Which product?
> dried pepper
Kadi: At which stall? ('the bakery', 'the spice stall' and 'the cloth stall')
> the spice stall
Kadi: What is its price?
> cheap
Kadi: I need a number. What is its price?
> 200 francs a bag
Kadi: I note that dried pepper costs 200 francs a bag at the spice stall. Shall I write it? (yes, no, or change and what)
> maybe
Kadi: Say yes to write it, no to leave it, or change and what to change: 'product', 'stall' and 'price'.
> no
Kadi: Nothing is written.
> bye
Kadi: Goodbye.
exit: 0
```
In words: Fatouma names a product the knowledge does not hold, then a price that is no number, then answers "maybe" to the last question. Each time the agent says what it needs and asks again. On her no, nothing is written.
:::

Saffron is no product of this market, so the act does not take it: the choices come from the knowledge, and an act cannot write about a thing the organisation has never named. "Cheap" is no amount. And "maybe" is no yes. The agent tells her the three things she can say, and waits again.

## The way back

A yes can be regretted. The act of this chapter is declared reversible, and the word has to be true: what a yes wrote can be taken back, in the same conversation, on a yes of its own.

::: plate What a yes wrote, taken back on a second yes
```aicha
> aicha talk samples/market as Fatouma
Kadi: Good morning. Ask me about the market.
> note a price
Kadi: Which product? ('ginger', 'dried pepper' and 'indigo cloth')
> dried pepper
Kadi: At which stall? ('the bakery', 'the spice stall' and 'the cloth stall')
> the spice stall
Kadi: What is its price?
> 200 francs a bag
Kadi: I note that dried pepper costs 200 francs a bag at the spice stall. Shall I write it? (yes, no, or change and what)
> yes
Kadi: Written: dried pepper | costs | 200 francs a bag (memory/told.zknw). Written: dried pepper | is-sold-at | the spice stall (memory/told.zknw).
> undo
Kadi: I will take back what I wrote last: Dried pepper costs 200 francs a bag. Dried pepper is sold at the spice stall. Shall I take it back? (yes or no)
> yes
Kadi: Taken back: dried pepper | costs | 200 francs a bag (memory/told.zknw). Taken back: dried pepper | is-sold-at | the spice stall (memory/told.zknw).
> How much is dried pepper?
Kadi: I know 'dried pepper', and I have no fact that answers this.
> bye
Kadi: Goodbye.
exit: 0
```
In words: Fatouma has the agent note a price and says yes, then says "undo". The agent says which two facts it will take back and asks. On her second yes it removes both from its memory, and the price of dried pepper is unknown again.
:::

Taken back, and by the same rule as the writing. The agent did not undo at the word. It said what it would remove, sentence by sentence, and waited. An undo changes the memory, so it is an act, and an act has its yes.

When the fact taken back had replaced an earlier one, the agent says that too, before the yes: "That puts back what I was told before". The earlier fact returns with its own author and hour. The way back leads to the exact state that was, with who was answerable for it.

The way back was built on 29 November 2026. Chapter 20 tells how it came to be asked for: a program that judges interfaces refused the chat page of this agent, by a rule that is called the Undo Covenant.

## The organisation's knowledge is closed

Idrissa runs the cloth stall. The knowledge file gives indigo cloth one price, under a unique law. He tries to note another.

::: plate An act that the organisation's knowledge forbids
```aicha
> aicha talk samples/market as Idrissa
Kadi: Good morning. Ask me about the market.
> note a price
Kadi: Which product? ('ginger', 'dried pepper' and 'indigo cloth')
> indigo cloth
Kadi: At which stall? ('the bakery', 'the spice stall' and 'the cloth stall')
> the cloth stall
Kadi: What is its price?
> 4500 francs a length
Kadi: I cannot write that. The knowledge base says: Indigo cloth costs 4000 francs a length. (knowledge/market.zknw, line 23). I change nothing in the knowledge base. Nothing is written.
> bye
Kadi: Goodbye.
exit: 0
```
In words: Idrissa tells the agent a new price for indigo cloth. The agent answers that it cannot write it, because the organisation's knowledge file gives another price at a line it names, and that nothing is written.
:::

Refused before the question. The agent did not ask "shall I write it?", because there was nothing it could write. The price of indigo cloth is a line of the knowledge file, which the organisation wrote and compiled. An act writes in the agent's memory, and the memory may not contradict the organisation.

This is the division of chapter 3 at work. What the organisation decided and what the agent was told are two entries. A price that the agent was told can be replaced by a later yes, and the agent then says, before asking, what the new fact replaces. A price the organisation wrote is changed in the file, by whoever is entitled to change the file.

## Where an act cannot begin

An act is done in a conversation, and in no other place. Chapter 17 puts one question to several folders at once. Here is that command given a line that starts an act of the depot.

::: plate A line that starts an act, outside a conversation
```aicha
> aicha among samples "count the stock"
…
Awa · depot
This line starts one of the agent's acts (count the stock). An act is done in a conversation, where the agent asks and waits for the yes: aicha talk samples/depot
step: act
exit: 0
```
In words: A line that starts an act is put to several folders. The depot's agent recognises its act, does not begin it, and says that an act is done in a conversation where it waits for the yes.
:::

The same holds for a product that calls the agent as a service. A product asks a question and gets an answer as data. It starts no act, so nothing is ever written at a product's word. And where a small model is admitted, in Part IV, it may recognise that a person's free words start an act. The act then begins as any other, with its questions and its wait. A model never says the yes.

## What I refused

**I refused the act in one sentence.** A person may give everything at once, and the agent still says it back and waits. The yes answers a sentence the person has just read.

**I refused a yes by default.** Silence, "maybe" and "fine, I suppose" write nothing. The words that count as a yes are a short list, the program's in English and the folder's in another language.

**I refused to let an act touch the organisation's knowledge.** The agent's memory is a file of its own. The knowledge is the owner's, and no conversation changes it.

**I refused the act with no author.** Every fact written carries who said it and when. A fact that nobody is answerable for is a rumour with a line number.

**I refused the undo at a word.** Taking back changes the memory as much as writing does. The agent says what it will take back and waits for a yes.

## How this chapter is checked

The acts are held by the guard of the conversation, the largest of the program's guards, and by a second that runs whole sittings as a person does. They assert every turn of this chapter: the question for each missing thing, the sentence said back, the yes, the no, the change, the word that is neither, the way back, the refusal on the organisation's knowledge.

The deliberate faults then break the wait itself: the agent writes at the summary, before the yes; a no writes; any word at the summary counts as a yes; the agent writes over the organisation's knowledge; who told it is not written; undo takes back with no yes; what a fact had replaced does not come back. Each was noticed on {{n:measures.day}}.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in what an agent can do. Its tools send, book, pay, deploy. The acts of this chapter write a fact in a file.

The AI industry is ahead in chains. An agent of the AI industry plans ten calls and makes them. Here each act is one conversation with one yes.

The AI industry is ahead in speed. No one waits for a person. That is also its risk.

Aicha is ahead in the wait: nothing is written that a person did not read and accept. It is ahead in the border between what the organisation wrote and what the agent was told. And it is ahead in the trace: each written fact names its author and its hour.

## What is built, what is designed

An act asks, says back, waits and writes, what it wrote can be taken back on a second yes, and the organisation's knowledge is closed to it. Today the yes is said by the person in the conversation, under the name given when the conversation opens. A second agent declared and authorised to say the yes for acts of a named kind is designed, and I wrote it on the same day as the rule: "or if other subagents were decalred and authorised to do so."

## Try it yourself

Look again at Idrissa's plate. He runs the cloth stall, and he was refused: the organisation's knowledge held the price. Now suppose he had said ginger. Ginger is sold at the spice stall, which Fatouma runs. The agent would have asked its three questions, said the act back, and written on his yes: "told by Idrissa".

The program records who spoke. It does not check that the speaker is entitled. The knowledge holds what is needed for the check: `fatouma | runs | the spice stall`. An act could say "only who runs the stall", and the agent could read the answer from the graph.

That is the unfinished part, and it is the next rule of this chapter. How would you write it in the act's file? One more line, perhaps: who may do this, as a relation between the speaker and something said. Then ask who tells the agent that the person typing is Fatouma. The program takes the name it is given when the conversation opens. Proving it is the work of the organisation the agent runs in, and chapter 20 goes there.

The next chapter reads the file that declares an agent, and the smaller files that declare each of its acts.
