---
id: the-words-people-use
part: 3
number: 10
title: The words people use
subject: words people use
stage:
  built: "the reading of a question by rules: small words set aside, a name found in each of its forms, a relation found in the forms of its verb, the lexicon's words, the questions that want a yes; the line that prints what was left unread; a near name offered"
  designed: "a report, from the transcripts, of the words people used and the folder did not read"
  next: "the reading rules of a third and a fourth language written by people who speak them"
status: draft
research: research/ch10.md
---

The words people use are never quite the words a house wrote, and this chapter reads how the program gets from the first to the second. I show the rules, one at a time: the small words it sets aside, the forms of a name, the forms of a verb, the questions that want a yes. I show where the rules stop, and what the program says there. I end on a plural it does not read.

## The field

The field reads a sentence in one of two ways. The older one is rules: lists of words, patterns, grammars written by hand, exact and narrow. The newer one is learning: a model that has seen so much text that it reads any phrasing, with no rule anyone could point to. The agents the field builds today take the second way, and the first survives where an answer must be explained: a form, a command, a query.

This is general knowledge of the field, set down as I hold it and read at no dated source for this page.

## The principle

**A question is read by rules that a person can list: whole words only, nothing guessed, and every word left over is printed.**

The library's third law, quoted in the first chapter, covers reading as much as answering: "every ambiguity refuses rather than guesses".

## Small words

Some words carry no name and no relation: "please", "tell", "me", "the", "does". The program holds a list of them and sets them aside. They are not read as anything, and they are not counted as unread.

::: plate A question wrapped in small words
```aicha
> aicha ask samples/market "Please tell me, who runs the cloth stall?"
Kadi · market
Q: Please tell me, who runs the cloth stall?
A: Idrissa runs the cloth stall.
why:
  - idrissa | runs | the cloth stall   (knowledge/market.zknw, line 16)
step: knowledge
exit: 0
```
In words: The agent is asked, politely and at length, who runs the cloth stall. It answers as it does to the short question.
:::

No line of unread words is printed: everything outside the name and the relation was a small word. The list for English is in the program. For another language it is a line of the folder, and the next chapter shows it.

## The forms of a name

A name is found as the house wrote it, and in three other forms: without its article, with a final s, and by any word the lexicon gives it.

::: plate A name without its article
```aicha
> aicha ask samples/market "Who runs bakery?"
Kadi · market
Q: Who runs bakery?
A: Amina runs the bakery.
why:
  - amina | runs | the bakery   (knowledge/market.zknw, line 14)
step: knowledge
exit: 0
```
In words: The agent is asked who runs "bakery", with no article. It finds the bakery and answers.
:::

::: plate A name in the plural
```aicha
> aicha ask samples/market "Who runs the spice stalls?"
Kadi · market
Q: Who runs the spice stalls?
A: Fatouma runs the spice stall.
why:
  - fatouma | runs | the spice stall   (knowledge/market.zknw, line 15)
step: knowledge
exit: 0
```
In words: The agent is asked who runs "the spice stalls". It finds the spice stall and answers.
:::

Both found, and the answer says the name as the house wrote it. These forms are not tried one after the other against the question. When the graph is built, each form of each name is put into the index of chapter 7, and the words of the question are looked up there.

A name is a whole word, or whole words. "Stall" inside "stalls" was found because the final s is a listed form. "Pit" would not be found inside "pitch".

## The forms of a verb

A relation is a verb, most often, and a question bends it. The file says `runs`. People ask "who runs", "does she run".

::: plate A question that wants a yes, with the verb bent
```aicha
> aicha ask samples/market "Does Fatouma run the spice stall?"
Kadi · market
Q: Does Fatouma run the spice stall?
A: Yes. Fatouma runs the spice stall.
why:
  - fatouma | runs | the spice stall   (knowledge/market.zknw, line 15)
step: knowledge
exit: 0
```
In words: The agent is asked whether Fatouma runs the spice stall. It says yes, and gives the fact.
:::

Two rules worked here. The relation `runs` was read in "run": a verb is found with or without its final s. And the question began with "does", one of the words that open a question wanting a yes or a no. The program then looks for the edge between the two names under the relation, finds it, and says yes with the fact.

A relation of several words has more forms. `is-part-of` is read in "is part of" and in "part of". `opens-at` is read in "opens at", "open at", and in the verb alone, "opens" or "open": that is how "When does the market open?" found its fact. A verb written in the past, `delivered`, is read in "deliver" too.

Those are all the forms. Here is one that is not among them.

::: plate A form of the verb that the rules do not hold
```aicha
> aicha ask samples/market "Who is running the spice stall?"
Kadi · market
Q: Who is running the spice stall?
A: I know 'the spice stall', and I have no fact that answers this.
not read: 'running'
step: no-fact
exit: 1
```
In words: The agent is asked who is running the spice stall. It knows the stall, does not read "running", and says that it has no fact for the answer.
:::

Not read, and the program says which word. The repair is the owner's, in one line of the lexicon: `running = runs`. I have kept the list of forms short on purpose. Each added form is a chance to read a word as a relation it is not, and a form that is missing costs one printed word and one line.

## A yes is never guessed

The question above wanted a yes and got one. Now ask it of the wrong person.

::: plate A question whose yes the knowledge does not hold
```aicha
> aicha ask samples/market "Does Amina run the spice stall?"
Kadi · market
Q: Does Amina run the spice stall?
A: I have no fact that says so. What I know: Amina runs the bakery. Fatouma runs the spice stall.
why:
  - amina | runs | the bakery   (knowledge/market.zknw, line 14)
  - fatouma | runs | the spice stall   (knowledge/market.zknw, line 15)
step: partial
exit: 0
```
In words: The agent is asked whether Amina runs the spice stall. It says that no fact says so, and gives the two facts it has: what Amina runs, and who runs the spice stall.
:::

The program does not say no. Nothing in the file says that a stall has one keeper, or that a person runs one stall. Amina could run two. So it says what is true: no fact says so. And it gives the two facts a person needs to conclude.

This matters more than it looks. An agent that turns "I have no such fact" into "no" has invented a fact about the house. In a register of accounts or of medicines, that invented no is an error with consequences. The program keeps the absence of a fact apart from a no, on every question.

## The lexicon, again

The last source of forms is the owner. Chapter 8 read the lexicon as the place where meaning is fixed. For the reading, it is one more list of forms.

::: plate A word the owner gave to a relation
```aicha
> aicha ask samples/market "Who owns the cloth stall?"
Kadi · market
Q: Who owns the cloth stall?
A: Idrissa runs the cloth stall.
why:
  - idrissa | runs | the cloth stall   (knowledge/market.zknw, line 16)
step: knowledge
exit: 0
```
In words: The agent is asked who owns the cloth stall. It reads "owns" as "runs", as the owner's lexicon says, and answers.
:::

The market's owner decided that "owns" means `runs` at this market. Another market would not: a stall may be owned by one family and run by another. The rule for English verbs is the program's. What "owns" means is the house's.

## What I refused

**I refused to read a word in part.** A name or a verb is found as a whole word. A match inside a longer word is how a reader of text finds "cat" in "category".

**I refused the stem.** The field cuts words to a root, so that "running", "runner" and "runs" become one. I list the forms instead: the final s, the past in "ed", the verb alone. A runner is no relation of this market.

**I refused the silent no.** A question that wants a yes gets one from a fact, or the sentence "I have no fact that says so" with what is known.

**I refused to hide what was not read.** Every word that is neither small, nor a name, nor a relation is printed under the answer. The owner reads the transcripts and sees, word by word, what people say that the folder does not hold.

[AUTHOR: natural language in your work. You have written on programming in near-natural language for years: what did that teach you about how much of a sentence a program should claim to understand?]

## The court

The reading is held by the guards of the answering step: a name without its article, a name in the plural, a verb bent, a question that wants a yes, each with the answer it must get. The deliberate faults break the rules one by one: a name without its article is not read, a plural name is not read, a yes is given when a word was not read, the words left unread are not counted. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the field leads

The field leads on this whole chapter. A language model reads "who's in charge of the spices?", "the spice lady, what's her name?", and a sentence with three subordinate clauses. The rules read names, verbs in a few forms, and listed words.

The field leads on languages. A large model reads a hundred of them with no file written. The program reads English by itself and another language through two files of the folder.

The field leads on mistakes of typing. A model reads through them. The program offers a near name and leaves the question open.

Aicha leads on knowing what it read. The rules either found a name and a relation or they did not, and the answer says which. It leads on the list: every form is written somewhere a person can look. And it leads on the yes, which is given from a fact or not at all.

## Where it stands

The reading rules are built, and their forms are those of this chapter. A report of the words people used and the folder did not read is designed. Reading in free words is the work of a small model under a court, in Part IV.

## In your hands

Here is a plural that the final s does not make.

::: plate For you: a plural the rules do not read
```aicha
> aicha ask samples/market "Who runs the bakeries?"
Kadi · market
Q: Who runs the bakeries?
A: I have no fact that answers this.
not read: 'bakeries'
step: no-fact
exit: 1
```
In words: The agent is asked who runs "the bakeries". It does not read the word, and says that it has no fact for the answer.
:::

"Bakery" with a final s is "bakerys", and nobody writes that. You have two repairs. The owner's: one line in the lexicon, `the bakeries = the bakery`. The program's: a rule that a name ending in y takes "ies". Which would you choose?

The second repairs every folder at once, and it is English only: in French the plural of "journal" is "journaux", and in Arabic a plural can change the inside of the word. The first is one line for one name, in any language, written by someone who knows the word. I have added no plural rule since the final s. The unfinished question is where the line falls between what a program should know of a language and what a house should say of its own words.

The next chapter takes the same reading to French, Spanish and Arabic, where the program knows nothing by itself and the folder says everything.
