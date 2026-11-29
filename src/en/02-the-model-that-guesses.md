---
id: the-model-that-guesses
part: 1
number: 2
title: The model that guesses
subject: model that guesses
stage:
  built: "the steps of an answer that end in a refusal, each with its own sentence: outside the domain, a name with no fact, an act the agent does not do; the line that names the words the program did not read; the runs of this page"
  designed: "a refusal that proposes the nearest question the folder does answer"
  next: "the same four refusals measured on the questions of a house at work, beside a large model given the same documents"
status: draft
research: research/ch02.md
---

A model that guesses stands at the centre of the agent the field builds, and this chapter reads what a house pays for it. I say where a guess comes from. I name four things that a generated answer lacks, and I show the program at each of the four places: the word it did not read, the name almost said, the act it does not do. I end on the place where the field is ahead, shown on a run that fails.

[AUTHOR: a case you witnessed. An answer that a model gave with confidence inside a company or an administration, and that was wrong: what it was about, and what it cost. No name of a customer.]

## The field

A language model computes one thing: given the words so far, how likely each next word is. It writes a likely word, adds it to the words so far, and computes again. It learned those likelihoods from a body of text larger than a person reads in many lives. It holds no register of facts with an address for each, so it has nothing to open when asked where an answer comes from. Asked the same question twice, it may write two answers.

The field calls a fluent answer with nothing under it a hallucination, and it answers with four remedies. Retrieval pastes pieces of the house's documents in front of the question, chosen by their likeness to it. A prompt, the text given to the model before the question, instructs it to stay within those pieces. Safeguards filter what comes out. And reviews, by people or by a second model, sample the answers afterwards. The field has a word for building software by prompting a model until the result looks right: vibe coding.

This is general knowledge of the field, set down as I hold it and read at no dated source for this page.

## The principle

**A guess said fluently is the costliest answer a house can receive, so the program answers what the knowledge holds and says where it stops.**

On 13 July 2026 the library's architecture of intelligence described the practice in one sentence: "the human prompts and the machine guesses. Structure is whatever survives the guessing; the knowledge lives nowhere".

## Where a guess comes from

A guess is the model working as built. The likeliest next words after a question about a stall's price are the words of a price. Whether the house has that price is a second question, and the model has no step for it.

Four things follow, and each is a cost for a house that must answer for what its agent says.

**The answer has no address.** A clerk who is asked "who told you that?" opens a file. A generated sentence has no file and no line. Retrieval adds pieces of documents beside it, and the sentence is still written by the model.

**The knowledge has no border.** The model has words for every subject, so it has no place where it stops knowing. A question about the weather and a question about the house's own rule are written with the same ease.

**The answer does not repeat.** The same question may be written in two ways on two days, and a small change of wording may change the answer. A procedure cannot be audited on that.

**The knowledge lives nowhere.** After a year of prompts, what the house knows is spread between documents, instructions and the habits of a model that the house does not own. Nobody can read it, correct one sentence of it, or hand it to the next team.

The agent of this book takes the four in order. The address was the first chapter's plate: a fact, its file, its line. The border, the repetition and the place are the rest of this chapter.

## The word it did not read

I ask the market's agent for advice. Its folder holds products and stalls, and nothing on what a person should buy.

::: plate Advice it has no fact for
```aicha
> aicha ask samples/market "Should I buy ginger or dried pepper?"
Kadi · market
Q: Should I buy ginger or dried pepper?
A: I know 'ginger' and 'dried pepper', and I have no fact that answers this.
not read: 'buy'
step: no-fact
exit: 1
```
In words: The agent is asked whether to buy ginger or dried pepper. It says that it knows both names and holds no fact for the answer, and names the word it did not read.
:::

Refused, and look at the line under the answer. `not read: 'buy'` is the program saying which word of the question it could give no meaning to. It knew two names. It found no relation of its knowledge in the rest, and one word was left over. The person now knows what happened: the question was understood as far as the two products, and no further.

A model given the same question writes a paragraph on the merits of ginger. The paragraph can be a good one. The market's owner did not write it and cannot answer for it.

## A name almost said

A person types fast and drops a letter.

::: plate A name that is one letter away
```aicha
> aicha ask samples/market "Who runs the spice stal?"
Kadi · market
Q: Who runs the spice stal?
A: I have no fact that answers this. Close to your words, I also know 'the spice stall'.
not read: 'spice' and 'stal'
step: no-fact
exit: 1
```
In words: The agent is asked who runs "the spice stal". It answers that it has no fact for this, and says that it knows a name close to those words.
:::

The program saw the near name and offered it. It did not answer for it. The difference matters in a house where two names are one letter apart: two medicines, two account numbers, two clients. The person reads the offer, sees that it is the name meant, and asks again. One more line typed, and no answer given for a question that was not asked.

Should the program correct in silence when only one name is close? I decided that it does not. The exit code is 1, and a product that calls the agent reads that code before it reads the sentence.

## An act it does not do

A border also runs around what the agent does. The market's owner wrote three things it never does, in the file that declares it. One of them: it changes no stall's price.

::: plate A request for an act that the agent's file excludes
```aicha
> aicha ask samples/market "Can you change the price of ginger?"
Kadi · market
Q: Can you change the price of ginger?
A: That is something I do not do: changes no stall's price.
step: not-mine
exit: 1
```
In words: The agent is asked to change the price of ginger. It answers that this is something it does not do, in the words its owner wrote.
:::

The second half of the sentence is the owner's line, word for word. The step has its own name, `not-mine`, so that a product reading the answer can tell three refusals apart: the question is outside what the agent knows, the name is known and the fact is missing, or the act is one that its owner excluded. Chapter 18 reads the file where those lines are written.

## The same answer, twice

Run any plate of this book again and the answer is the same, to the letter. That is how the book is built: each plate is given to the program when the book is assembled, and a plate whose answer differs stops the build. The first chapter's five plates and this chapter's were answered as printed on the day named under the title.

The program has nothing that draws at random. The same folder and the same question go through the same steps. Change one sentence of the knowledge and the answers that rest on it change; the others stay. A house can keep a list of questions with the answers they must get, and run it every morning. The folders of this book do: they hold {{n:golden.questions}} such questions, and chapter 9 reads them.

## What I refused

**I refused the silent correction.** The near name is offered and the question stays unanswered. A correction is the person's to accept.

**I refused one refusal for all cases.** "I cannot help with that" tells a person nothing. The program has four sentences for four situations, and each tells the person what to do next: ask about something else, give the missing fact, turn to whoever does that act, or type the name again.

**I refused to hide the unread word.** A program that understood half a question and answers the half it understood is guessing by omission. The line `not read` prints what was left over, on every answer where something was.

**I refused a model as the judge of the answers.** The library's design of its model flow gives the rule for scoring a model in three words: "No LLM judge." What an answer must be is written beside its question, and a program compares the two.

[AUTHOR: your position on review by people. In a critical system, who reads the transcripts, how often, and what do they look for? The program keeps every exchange in the folder's `transcripts/`.]

## The court

The four refusals are held by the guards that own the answering step. A guard asks a question whose answer is a refusal and compares the sentence, the step and the exit code. The deliberate faults then break the program one line at a time: the words left unread are no longer counted, a question outside the domain is marked as answered, an agent's file may omit what it does not do. Each of those faults was noticed by a guard on {{n:measures.day}}.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the field leads

The field leads on free words, and here is the run that shows it. The depot is a second invented house: a builder's store with shelves and keepers. Its knowledge says that Salif keeps the paint shelf. A person does not say "keeps".

::: plate A question in words the folder does not hold
```aicha
> aicha ask samples/depot "who looks after the paint shelf"
Awa · depot
Q: who looks after the paint shelf
A: I know 'the paint shelf', and I have no fact that answers this.
not read: 'looks' and 'after'
step: no-fact
exit: 1
```
In words: The agent of the depot is asked who looks after the paint shelf. It knows the shelf, does not read "looks after", and has no fact for the answer.
:::

The fact is in the file, and the program does not reach it. A large model reads "looks after" as "keeps" without being told. The program is honest about its failure, and it is still a failure. On fourteen such lines written for the depot, the program read {{n:court.floor.right}} by itself.

There are two repairs, and the book gives a part to each. The owner can write the words people use, one line in the lexicon: Part III. Or a small model can be asked to name what the line means, after a court has measured it on those fourteen lines: Part IV. With that model the same fourteen lines are all read.

The field leads on tone as well. A model softens, encourages, rephrases. The program says the fact.

Aicha leads on the address, the border, the repetition and the place. Every answer has a file and a line. Every refusal says which border was met. The same question gets the same answer. And the knowledge is a folder that the house owns and reads.

## Where it stands

The program refuses in four ways and says which. It prints the words of a question it did not read. It offers a near name and leaves the question open. A refusal that proposes the nearest question the folder does answer is designed.

## In your hands

Here is a question with two parts, one inside the market's knowledge and one outside. Say what you expect the agent to do with each part, then read the answer.

::: plate For you: a question with two parts
```aicha
> aicha ask samples/market "Who runs the cloth stall and when does the market open?"
Kadi · market
Q: Who runs the cloth stall and when does the market open?
A: Idrissa runs the cloth stall. The market opens at 7 in the morning.
why:
  - idrissa | runs | the cloth stall   (knowledge/market.zknw, line 16)
  - the market | opens-at | 7 in the morning   (knowledge/market.zknw, line 26; source: the market's board)
step: knowledge
exit: 0
```
In words: The agent is asked who runs the cloth stall and when the market opens. It answers both, each with its fact, and the second fact carries the source its owner gave it.
:::

Both parts were inside. Two facts, two lines, and on the second a source: the market's board. Now replace the second part with "and is it a good stall?", and say what the answer becomes. The program reads the first part and has one word left over. Does it answer the half it knows and print the rest as unread, or does it refuse the whole? Both are defensible. The program answers the half, and prints the word. Whether a critical system should prefer the whole refusal is a decision I have left open, with this plate as its first piece of evidence.

Now three questions for the market's agent. Before each plate, write the step you expect: `outside`, `no-fact`, `not-mine` or `knowledge`.

::: plate For you: a name the knowledge holds
```aicha
> aicha ask samples/market "Who runs the well?"
Kadi · market
Q: Who runs the well?
A: I know 'the well', and I have no fact that answers this.
step: no-fact
exit: 1
```
In words: The agent is asked who runs the well. It knows the well and holds no fact for the answer.
:::

::: plate For you: a request that looks like an excluded act
```aicha
> aicha ask samples/market "Can you sell me some ginger?"
Kadi · market
Q: Can you sell me some ginger?
A: The spice stall sells ginger.
why:
  - the spice stall | sells | ginger   (knowledge/market.zknw, line 17)
step: knowledge
exit: 0
```
In words: The agent is asked to sell some ginger. It answers with the fact that says who sells ginger.
:::

::: plate For you: a question about the sky
```aicha
> aicha ask samples/market "Is it going to rain?"
Kadi · market
Q: Is it going to rain?
A: That is outside the 'market' domain (I know 16 names and 8 relations).
step: outside
exit: 1
```
In words: The agent is asked whether it will rain. It answers that the question is outside its domain.
:::

The second is the one to check. The owner wrote that the agent sells nothing, and you may have expected `not-mine`. The program read a relation and a name of the knowledge in the question, and the knowledge comes first: it said who sells ginger. The owner's refusals are looked at when no fact answers.

Last, without looking back: name the four things that a generated answer lacks. Then, for each, find the line of a plate of chapter 1 that supplies it. The address is the line under `why`. The border is the sentence of a refusal, with its two counts. The repetition is the note under each plate, which says that it was answered as printed. And the place is the file that the reason names.

The next chapter opens the folder: twelve entries, one program, and the check that accepts or refuses them before a single question is asked.
