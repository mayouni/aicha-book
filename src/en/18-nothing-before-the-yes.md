---
id: nothing-before-the-yes
part: 5
number: 18
title: Nothing before the yes
subject: yes
stage:
  built: "an act as a conversation: the agent asks for what is missing, says back what it will write, and writes after a yes and after nothing else; each fact is written with the person who said it and the hour, in the agent's own memory; what a yes wrote is taken back after a second yes; no act changes the organisation's knowledge; a program that uses the agent, and a question sent to several folders, begin no act"
  designed: "an act that says who may do it, read from the knowledge; a second agent that is declared and allowed to say the yes for acts of a named kind"
  next: "the acts of an organisation at work, with the people who are allowed to do each one"
status: draft
research: research/ch18.md
---

A yes is the only thing that makes Aicha, the AI agent of this book, write a fact. An act is something that the agent does for the organisation, such as noting a price. In this chapter I follow one act from its first word to the line that it writes. The agent asks for what is missing, says back what it is about to write, and waits. I show the yes, the no, the word that is neither, and the way to take back what was written. I show an act that the organisation's knowledge forbids: its knowledge is the facts that the organisation wrote in its files. And I show a place where an act cannot begin. I end with the question that the yes leaves open: who may say it.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry gives its agents tools: small programs that send a message, change a record, or place an order. The model decides which tool to use, and with what, and the tool is used.

The industry knows the risk of this, and it has a name for it: prompt injection. A prompt is the text that a model receives, and to inject is to slip something in. A text that the model reads, such as a web page or a document, can contain instructions, and the model can follow them as if its user had given them. A page written by a stranger can then make an agent send a message, or pay.

Against that risk, the usual protections are three: a list of the tools that are allowed, a filter that examines each use of a tool, and, for the most serious acts, a person who is asked to approve.

## The principle of this chapter

**The agent can act for the organisation, by noting a price or recording a visit, and it writes nothing and does nothing until it has said back what it will do and a person has answered yes.**

The rule has no exception for a small act, and none for a sure one. The person always reads the act in words first, and then answers. And a text that the agent reads begins nothing: only the yes of a person makes the agent write.

## An act is a conversation

The agent of the market can do one thing besides answering: it can note a price, when the owner of a stall says it. Fatouma runs the spice stall. She opens a conversation and gives the price of ginger.

The command is `talk`, followed by the folder, the word `as` and the name of the person who speaks. In the run below, the first line is that command. After it, each line that begins with `>` is what Fatouma types, and each line that begins with `Kadi:` is what the agent answers. Kadi is the name that the owner of the market gave to its agent.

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
Kadi: I note that ginger costs 300 francs a bag at the spice stall. Shall I write it? (yes, no, or change and the part to change)
> yes
Kadi: Written: ginger | costs | 300 francs a bag (memory/told.zknw). Written: ginger | is-sold-at | the spice stall (memory/told.zknw).
> bye
Kadi: Goodbye.
exit: 0
```
In words: Fatouma tells the agent to note a price. The agent asks which product, at which stall and at what price, says back what it will note, and asks whether to write it. On her yes it writes two facts in its memory and names them.
:::

Follow the conversation turn by turn.

Fatouma says "note a price", and the act begins. The agent asks three questions, one for each thing that the act needs: the product, the stall and the price. For the first two, it gives the names that it accepts: the three products of the market, and its three stalls.

Then the agent says the whole act back in one sentence: "I note that ginger costs 300 francs a bag at the spice stall." And it asks: "Shall I write it?" At this moment nothing is written. Fatouma can answer yes, or no, or the word "change" with what must be changed.

She answers yes. The agent writes two facts, and it prints both, with the file where they are kept: `memory/told.zknw`. The memory is the part of the folder where the agent keeps what people told it. A fact is a sentence of three parts, as chapter 5 showed. The last line, `exit: 0`, is a number for a program that uses Aicha: 0 means that all went well.

Where does this conversation come from? The act is described in a file of the folder, and here are its seven lines.

```file samples/market/dialogues/note-a-price.txt 2-8
```

| The line | What it says |
|---|---|
| `when` | The words that begin the act. The bar separates three ways of saying it: "note a price", "new price" or "note the price". |
| `ask product` | The question for the product. After the bar comes the rule for the answer: `known: is-a product` accepts a name that the knowledge calls a product. |
| `ask stall` | The question for the stall, and its rule: a name that is part of the market |
| `ask price` | The question for the price, and its rule: an amount |
| `say` | The sentence that the agent says back before it asks. A name between braces, such as `{product}`, is replaced by the answer that has this name. |
| `write`, twice | The two facts that a yes writes. Here the bars separate the three parts of a fact, as chapter 5 showed, and the answers take their places. |

So the owner of the folder wrote every question of the conversation, and every fact that it can write.

The first chapter ended with a question that had no answer: "How much is ginger?" I ask it again, with the command `ask`, which asks one question.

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

It answers now. The second line, `Kadi · market`, gives the name of the agent and its subject. Read the line under `why:`, which gives the reason for the answer. The fact is in the memory of the agent, at line 6. And it has a source: "told by Fatouma". The sign `…` stands for the day and the hour, which are different at each run. So the agent wrote the price, and it wrote who said it, and when.

The word `knowledge` after `step:` means that the answer was found in a fact. For this word, a fact that the agent was told counts as much as a fact that the organisation wrote.

## The no, and the word that is neither

A person can say no at the last step, and nothing is written.

::: plate A no at the last step
```aicha
> aicha talk samples/market as Fatouma
Kadi: Good morning. Ask me about the market.
> new price
Kadi: Which product? ('ginger', 'dried pepper' and 'indigo cloth')
> dried pepper at the spice stall, 200 francs
Kadi: I note that dried pepper costs 200 francs at the spice stall. Shall I write it? (yes, no, or change and the part to change)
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

This time Fatouma gave the product, the stall and the price in one sentence. The agent took all three, and it asked no other question: it asks only for what is missing. But the last step is the same. The agent says the whole act back, it asks, and it waits.

She answers no, and the agent says: "Nothing is written." She verifies it herself: she asks the price of dried pepper, and the agent has no fact that answers.

What happens with a word that is neither a yes nor a no? Here is a conversation with three such answers.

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
Kadi: I note that dried pepper costs 200 francs a bag at the spice stall. Shall I write it? (yes, no, or change and the part to change)
> maybe
Kadi: Say yes to write it, no to leave it, or change and the part to change: 'product', 'stall' and 'price'.
> no
Kadi: Nothing is written.
> bye
Kadi: Goodbye.
exit: 0
```
In words: Fatouma names a product the knowledge does not hold, then a price that is no number, then answers "maybe" to the last question. Each time the agent says what it needs and asks again. On her no, nothing is written.
:::

| What Fatouma answered | Why the agent did not accept it | What the agent said |
|---|---|---|
| "saffron" | Saffron is no product of this market. An act cannot write about a thing that the organisation never named. | "I need one of" the three products |
| "cheap" | The price must be an amount. | "I need a number." |
| "maybe" | It is neither a yes nor a no. | The three things that she can say |

Each time, the agent says what it needs, and it asks again. A doubtful word never becomes a yes.

## Taking back what was written

A person can regret a yes. The act of this chapter is declared reversible: a file of the folder says that what it wrote can be taken back. The next chapter shows where an act declares this. Here is the way: the word "undo", in the same conversation.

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
Kadi: I note that dried pepper costs 200 francs a bag at the spice stall. Shall I write it? (yes, no, or change and the part to change)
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

The first half of this conversation is the act that you know: three questions, the sentence said back, the yes, and two facts written.

Then Fatouma says "undo". Look at what the agent does. It does not remove anything at this word. It says which facts it will take back, sentence by sentence, and it asks: "Shall I take it back?" After her second yes, it removes the two facts, and it prints them. She asks the price of dried pepper, and the agent has no fact again.

Taking back follows the same rule as writing. It changes the memory, so it is an act, and an act waits for its yes.

Two things remain to see: the word "change", and a price that replaces an earlier one. Since the first run of this chapter, ginger has a price: 300 francs a bag. Fatouma gives a new one.

::: plate A change before the yes, a price replaced, and the way back
```aicha
> aicha talk samples/market as Fatouma
Kadi: Good morning. Ask me about the market.
> note a price
Kadi: Which product? ('ginger', 'dried pepper' and 'indigo cloth')
> ginger
Kadi: At which stall? ('the bakery', 'the spice stall' and 'the cloth stall')
> the spice stall
Kadi: What is its price?
> 350 francs a bag
Kadi: I note that ginger costs 350 francs a bag at the spice stall. This replaces what I was told: Ginger costs 300 francs a bag. I already know: Ginger is sold at the spice stall. Shall I write it? (yes, no, or change and the part to change)
> change price
Kadi: What is its price?
> 320 francs a bag
Kadi: I note that ginger costs 320 francs a bag at the spice stall. This replaces what I was told: Ginger costs 300 francs a bag. I already know: Ginger is sold at the spice stall. Shall I write it? (yes, no, or change and the part to change)
> yes
Kadi: Written: ginger | costs | 320 francs a bag (memory/told.zknw).
> undo
Kadi: I will take back what I wrote last: Ginger costs 320 francs a bag. That puts back what I was told before: Ginger costs 300 francs a bag. Shall I take it back? (yes or no)
> yes
Kadi: Taken back: ginger | costs | 320 francs a bag (memory/told.zknw).
> bye
Kadi: Goodbye.
exit: 0
```
In words: Fatouma gives a new price for ginger, changes it before she says yes, and then says "undo". Each time the agent says what the new price replaces, and before it takes the price back it says which earlier price will return.
:::

When the agent says the act back, it adds two sentences this time. "This replaces what I was told" gives the price that the new one will replace. "I already know" gives the fact that it will not write a second time.

Fatouma answers "change price". The agent asks for the price only, and it says the whole act back again, with 320 francs. After her yes, one fact is written.

Then she says "undo". Before her second yes, the agent says what will come back: "That puts back what I was told before: Ginger costs 300 francs a bag." That earlier fact returns with its own author and its own hour.

## No act changes the organisation's knowledge

Idrissa runs the cloth stall. The knowledge file of the market gives indigo cloth one price, 4000 francs a length, and the relation `costs` has the law `unique`: a product has one price. Chapter 6 presented that law. Idrissa tries to note another price. Remember the difference with ginger: the price of ginger was in the memory of the agent, and this price is in the file of the organisation. A length is the piece of cloth that the stall sells.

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

The agent refuses, and this time it does not ask "Shall I write it?", because there is nothing that it could write. It gives its reason: the knowledge base, which is the knowledge that the organisation wrote, gives another price, at line 23 of the knowledge file. And it says that nothing is written.

A folder keeps two things apart, as chapter 3 showed.

| | The knowledge | The memory |
|---|---|---|
| Who writes it | The organisation, in its knowledge files | The agent, after a yes |
| Can an act change it? | No | Yes |
| How is a price changed? | The person who keeps the folder, here the owner of the market, changes the file | A later yes replaces it, and the agent says first what the new fact replaces |

So an act writes in the memory of the agent, and the memory cannot contradict the organisation.

## Where an act cannot begin

An act is done in a conversation, and in no other place. Chapter 17 showed the command `among`, which sends one question to several folders. I give it words that begin the act of the depot: the depot's agent, Awa, can count the stock.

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

I left out one line, shown by `…`: the points that each folder received when the program chose among them, as chapter 17 showed. The depot's agent recognises its act, and it does not begin it. It says where the act is done: in a conversation, with the command `talk`, to which the person adds the word `as` and a name. The word after `step:` is `act`: these words begin an act, and the act was not done.

A program of the organisation that uses the agent, such as its website, follows the same rule. It asks a question and receives an answer, and it begins no act. So nothing is written at the request of a program, and chapter 21 presents this case.

The small AI model of chapter 15 is another case. In a conversation, it can recognise an act that a person says in other words. The act then goes on as always: the agent asks, says the act back, and waits. A model never says the yes.

## What I chose not to do

**I refused an act that is done at once, with nothing said back.** A person can give everything in one sentence, and the agent still says the act back and waits. The yes answers a sentence that the person has just read.

**I refused to count a doubtful answer as a yes.** Silence and "maybe" write nothing. The words that count as a yes are a short list. In English they are "yes", "y", "ok", "okay" and "write it", and they are inside the program. For another language, the list is a line of the folder.

**I refused an act that changes the organisation's knowledge.** The memory of the agent is a file of its own. The knowledge belongs to the organisation, and no conversation changes it.

**I refused the act with no author.** Each fact that is written carries the name of the person who said it, and the hour. A fact with no author is a rumour.

**I refused to take back at one word.** Taking back changes the memory as much as writing does. The agent says what it will take back, and it waits for a yes.

## The tests behind this chapter

A guard is a small program that tests Aicha. The guard of the conversation is the largest of the program's guards, and a second guard runs whole conversations as a person does. Together they verify every turn of this chapter: the question for each missing thing, the sentence said back, the yes, the no, the change, the word that is neither, the taking back, and the refusal that protects the organisation's knowledge.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are seven of them, each in its own broken copy.

1. In the first copy, the agent writes when it says the act back, before the yes.
2. In the second copy, a no writes.
3. In the third copy, any word counts as a yes.
4. In the fourth copy, the agent writes over the organisation's knowledge.
5. In the fifth copy, the name of the person who said the fact is not written.
6. In the sixth copy, "undo" takes back with no yes.
7. In the seventh copy, the fact that had been replaced does not come back.

A guard noticed each one.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha |
|---|---|---|
| What an agent can do | Its tools send a message, reserve a seat, pay, and install a program. | The acts of this chapter write a fact in a file. |
| Several acts in a row | An agent plans ten uses of tools, and makes them. | Each act is one conversation, with one yes. |
| Speed | No person is waited for. It is also the risk. | The agent waits for a person. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The wait | Nothing is written that a person did not read and accept. |
| Two places | What the organisation wrote and what the agent was told are kept apart. |
| The trace | Each fact that is written names its author and its hour. |

## What is built, what is designed

An act asks, says back, waits and writes. What it wrote can be taken back after a second yes, and no act changes the organisation's knowledge. Today the yes is said by the person in the conversation, under the name that is given when the conversation opens.

Two things are designed, which means that their plan is written and that they are not built. The first is an act that says who may do it. The second is another agent that says the yes in the place of a person, for acts of one kind only, such as noting a count. A person would give it this right in advance, in a file of the folder. So the principle would still hold: behind every yes, a person decided.

## Try it yourself

Look again at the run of Idrissa. He runs the cloth stall, and he was refused, because the organisation's knowledge gives the price of indigo cloth.

Now suppose that he says "ginger". Ginger is sold at the spice stall, which Fatouma runs. Before you read on, answer: will the agent accept a price of ginger from Idrissa?

It will. The agent asks its three questions, says the act back, and writes after his yes, with the source "told by Idrissa". The program records who spoke. It does not verify that this person is allowed to speak for the stall.

The knowledge contains what such a verification needs: the fact `fatouma | runs | the spice stall`. An act could say "only the person who runs the stall", and the agent could read the answer in its facts. This is the first of the two things that are designed.

How would you write that rule in the file of the act? Perhaps with one more line, such as `who: runs {stall}`: the person who speaks must run the stall that was named.

Then a second question. Who tells the agent that the person who types is really Fatouma? The program takes the name that it receives when the conversation opens. Proving who is typing is the work of the organisation. Chapter 20 lists a way to know it for certain among the things that are designed.

The next chapter reads the file that declares an agent, and the smaller files that declare each of its acts.
