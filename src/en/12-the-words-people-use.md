---
id: the-words-people-use
part: 3
number: 12
title: The words people use
subject: words people use
stage:
  built: "the reading of a question by rules: small words set aside, a name found in each of its forms, a relation found in the forms of its verb, the words that the owner listed, the questions that want a yes or a no; the line that prints the words that were not read; a close name offered"
  designed: "a report, made from the record of the questions and answers, of the words that people used and that the folder did not read"
  next: "the reading rules of more languages, each written by people who speak it"
status: draft
research: research/ch12.md
---

The words people use are seldom the exact words that an organisation wrote in its folder. A person says "bakery" where the folder says "the bakery", or "does she run" where the folder says `runs`. The folder is the set of text files in which an organisation writes what it knows, as facts of three parts such as `fatouma | runs | the spice stall`. In this chapter I show how Aicha, the AI agent of this book, goes from the words of a question to the words of the folder. It follows six rules, and I show them one at a time, each with a question that I ask. I show where the rules stop, and what the program says there. I end with a plural that it does not read.

## What is usually done

A program can read a sentence in two ways.

The older way is rules. A person writes lists of words and of forms, and the program reads what the lists contain. It is exact, and it is narrow: a wording that nobody listed is not read.

The newer way is an AI model: a program that learned its behaviour from a very large amount of text. Such a model reads almost any wording. But it follows no rule that a person could show, so nobody can say why it read a sentence in one way and not in another.

The AI industry is made of the companies and laboratories that build AI models and AI agents. Its agents read in the second way. The first way remains where a program must be able to say what it read, for example a form on a website that accepts only certain words.

## The principle of this chapter

**The program reads a question by rules that a person can list: it reads whole words only, it guesses nothing, and it prints every word that it did not read.**

Before the rules, the program recognises two ways of asking. The words "what is", before a name, ask what a thing is. The words "tell me about", before a name, ask for every fact about that name. For every other question, here are the six rules, with an example of each at the market.

| The rule | An example |
|---|---|
| 1. Small words are set aside. | "please", "tell", "me" |
| 2. A name is found in four kinds of form. | "the spice stall", "spice stall", "the spice stalls" |
| 3. A relation is found in a few forms of its verb. | `runs`, in "run" |
| 4. A question that begins with a word such as "does" or "is" wants a yes or a no. | "Does Fatouma run the spice stall?" |
| 5. A word that the owner listed is read as the owner said. | "owns", read as `runs` |
| 6. Every other word is printed. | `not read: 'running'` |

Four words of this table need a line each. A name is a thing, a place or a person that the knowledge speaks of: the bakery, ginger, Fatouma. A relation is the word that links two names in a fact: `runs`, `sells`, `costs`. A verb is a word that says what someone does, such as "runs" or "sells". And the owner is the person of the organisation who writes the folder.

## Rule 1: small words

Some words of a question carry no name and no relation: "please", "tell", "me", "the", "does". I call them small words. The program keeps a list of about eighty of them for English. It sets them aside when it looks for names and relations. It still notes the word that begins the question, and rule 4 uses it. The program looks for names first: a small word that is part of a name, such as "the" in "the bakery", stays in the name.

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

Read it line by line.

The first line, after the sign `>`, is what I typed: the name of the program, `aicha`, then the command `ask`, which asks one question, then the place of the market's folder, and my question between quotation marks. The second line gives the name of the agent, Kadi, and its subject, the market. The program is Aicha, and Kadi is the name that the owner of the market gave to its agent.

The line `Q:` repeats the question, and the line `A:` is the answer. The lines under `why:` give the fact from which the answer comes, with its file and its line. The word `knowledge` after `step:` means that the answer was found in the facts. The last line, `exit: 0`, is a number for a program that uses Aicha, such as the website of an organisation: 0 means that the agent answered, and 1 that it refused.

Now look at what the answer does not contain. When the program fails to read a word, it prints a line that begins with `not read:`. Here no such line is printed. The question had four words outside the name and the relation, "please", "tell", "me" and "who", and all four are small words.

The list for English is inside the program. For another language, the list is one line of a file of the folder, and the next chapter shows it.

## Rule 2: the forms of a name

A name is found in four kinds of form.

| The kind of form | For the name "the spice stall" |
|---|---|
| As the organisation wrote it | "the spice stall" |
| Without its article | "spice stall" |
| With a final s, with or without its article | "the spice stalls", "spice stalls" |
| By a wording that the owner listed | None for this name. For the bakery, the owner listed two: "the baker's" and "the bread stall". |

An article is a small word that stands before a name: "the", "a" or "an". Here are two of these kinds at work.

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

Both names were found. And each answer says the name as the organisation wrote it: "the bakery", with its article, and "the spice stall", in the singular. The person asked in their own form, and they were answered in the form of the folder.

How does the program find a form quickly? When it starts, it prepares its index: a list in which it looks up a word, as you do at the end of a book. Chapter 8 presented it. The program puts every form of every name into that index. Then it looks up the words of the question there, and it does not try the names one after the other.

A name is always a whole word, or several whole words. The word "stalls" was read because the final s is one of the four kinds of form. But suppose that the market had a name "the pit". The program would not find it inside the word "pitch", because "pitch" is another word.

## Rule 3: the forms of a verb

A relation is most often a verb, such as `runs` or `sells`. A question changes the form of the verb. The file says `runs`, and a person asks "does she run".

::: plate A question that wants a yes, with the verb in another form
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

Two rules worked in this question: rule 3 and rule 4.

First, the relation `runs` was read in the word "run". A verb is found with its final s, and without it.

Second, the question began with "does". The program has a short list of words that begin a question when a person wants a yes or a no: "is", "are", "does", "can", "has" and a few others. For such a question, it looks for a fact that links the two names, Fatouma and the spice stall, with the relation. It found one, so it said yes, and it gave the fact.

A relation of several words is written with hyphens in the file, such as `is-part-of`, and it has a few more forms.

| The relation in the file | It is also read in |
|---|---|
| `runs` | "run" |
| `is-part-of` | "is part of", "part of" |
| `opens-at` | "opens at", "open at", "opens", "open" |
| A verb in the past, such as `delivered` in another folder | "deliver" |

That is how the question "When does the market open?" finds the fact `the market | opens-at | 7 in the morning`: the verb alone, "open", is one of the forms.

These are all the forms. Here is a form of the verb that is not among them.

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

Read this answer line by line. The agent says that it knows the spice stall: the name was found. Then it says that it has no fact that answers. The line `not read:` shows why: the program did not read the word "running", so it found no relation in the question. The word after `step:` is `no-fact`, and the number is `exit: 1`, which means that the agent gave no fact. This is the first part of rule 6: the word that was not read is printed.

The program did not guess that "running" is close to `runs`. It printed the word, and the repair belongs to the owner. One line in the lexicon is enough: `running = runs`. The lexicon is the file where the owner lists the words that people use, with what each one means, and chapter 9 presented it.

## Rule 4: a yes comes from a fact

The question above wanted a yes, and it received one. I ask the same question about another person.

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

The agent does not say no. Why? Because no line of the knowledge file says that a stall has one keeper only, or that a person runs one stall only. Amina could run two stalls. So the agent says what is true: it has no fact that says so. Then it gives the two facts that a person needs to conclude: what Amina runs, and who runs the spice stall.

The word after `step:` is `partial`: the agent gave a part of what was asked. The number is `exit: 0`, because the agent gave facts.

This difference is important. An agent that turns "I have no such fact" into "no" has invented a fact about the organisation. In a list of accounts or of medicines, a no that was invented is an error that can harm someone. The program keeps the absence of a fact apart from a no, for every question.

One more detail on these questions. A sentence that ends with a question mark, and that contains no word such as "who", "what" or "when", also wants a yes or a no. So "The bakery is part of the market?" is read as "Is the bakery part of the market?".

## Rule 5: the words that the owner lists

The last forms come from the owner. Chapter 9 showed the lexicon as the place where an organisation decides what its words mean. For the reading of a question, the lexicon is one more list of forms.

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

One line of the market's lexicon is `keeps | owner of | owns = runs`. In this file, a bar separates two wordings, and it means "or". So the line reads: when a person says "keeps", "owner of" or "owns", understand the relation `runs`. The question was read in that way, and the answer came from the fact of line 16.

The owner of this market decided that "owns" means `runs`. Another market would decide otherwise, because a stall can be owned by one family and run by another. The rules for the forms of an English verb belong to the program. What "owns" means belongs to the organisation.

## Rule 6: a word that is not read is printed

Rule 6 has two parts. The program prints each word that it did not read: you saw it with "running". And it offers the names that contain that word. Here is the second part.

What does the program do with a word that is only a part of a name? Two names of the knowledge file contain the word "stall": the spice stall and the cloth stall. I ask about "the stall", without saying which one.

::: plate A word that two names share
```aicha
> aicha ask samples/market "Who runs the stall?"
Kadi · market
Q: Who runs the stall?
A: I have no fact that answers this. Close to your words, I also know 'the spice stall' and 'the cloth stall'.
not read: 'stall'
step: no-fact
exit: 1
```
In words: The agent is asked who runs "the stall". It does not read the word as a name, says that it has no fact for the answer, and offers the two names that contain the word.
:::

The agent first says that it has no fact. Then it adds the names that are close to the words of the question. The number is `exit: 1`, because the agent gave no fact.

The word "stall" alone is no name of the market, so the line `not read:` shows it. But the program looked in its index for the names that contain this word, and it found two. It offers both, and it chooses neither. The person reads the two names, and asks again with the right one.

The program looks among the names of the knowledge file only. That is why it does not offer "the bread stall", which is a wording of the owner for the bakery.

Rule 6 is the one that protects the person. The program never leaves a word unread without printing it. And when a name of the knowledge contains that word, the program offers the name.

## What I chose not to do

**I refused to read a part of a word.** A name or a verb is found as a whole word. A program that accepts a part of a word finds "cat" inside "category".

**I refused to cut words down to a root.** Many programs that read text cut each word down to its root, so that "running", "runner" and "runs" become one word. I list a few forms: the final s, the past in "ed", the verb alone. Each form that is added is one more chance to read a word wrongly. With a root, "runner" would be read as `runs`, which the person did not mean. A form that is missing costs one printed word, and one line of the lexicon.

**I refused the no that no fact supports.** A question that wants a yes gets it from a fact. Without that fact, it gets the sentence "I have no fact that says so", with what is known.

**I refused to hide what was not read.** Every word that is not a small word, a name or a relation is printed under the answer. Aicha keeps a record of every question with its answer. The owner reads that record and sees, word by word, what people say that the folder does not contain.

## The tests behind this chapter

A guard is a small program that tests Aicha. The guards of this chapter ask a question for each rule: a name without its article, a name in the plural, a verb in another form, a question that wants a yes. Each must get the exact answer that the guard expects.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are four of them, each in its own broken copy.

1. In the first copy, a name without its article is no longer read.
2. In the second copy, a name in the plural is no longer read.
3. In the third copy, a yes is given although a word of the question was not read.
4. In the fourth copy, the program acts as if it had read every word of the question.

A guard noticed each one.

## Where the usual way is better

An AI model does three things better.

| | An AI model | Aicha |
|---|---|---|
| Any wording | It reads "who's in charge of the spices?", "the spice lady, what's her name?", and a long sentence with many parts. | It reads names, verbs in a few forms, and the words that the owner listed. |
| Languages | A large model reads a hundred languages, and no file has to be written. | It reads English with its own list of words, and another language with the words that a file of the folder gives. |
| Mistakes of typing | It reads the word despite the mistake. | It prints the word that it did not read, and the person types the question again. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| It knows what it read | The rules found a name and a relation, or they did not, and the answer says which. |
| Every form is written | A person can look up each form: in this chapter, or in a file of the folder. |
| The yes | A yes is given from a fact, or it is not given. |

## What is built, what is designed

The six rules are built, with the forms that this chapter lists.

One thing is designed, which means that its plan is written and that it is not built: a report, made from the record of the questions and answers, of the words that people used and that the folder did not read.

For a question in a wording that the rules do not read, a folder can let a small AI model propose a reading, once the model has passed a test. Part IV presents it.

## Try it yourself

The plural of "bakery" is "bakeries". Before you read the answer below, apply the four kinds of form to the name "the bakery", and write down the wordings that they give. Is "the bakeries" one of them?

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

It is not one of them. The four kinds of form give six wordings: "the bakery" and "bakery", the same two with a final s, and the two wordings that the owner listed, "the baker's" and "the bread stall". With a final s, "bakery" becomes "bakerys", which no person writes. So the word "bakeries" was not read, and the program printed it.

There are two ways to repair this. Which one would you choose?

| | The repair | What it reaches |
|---|---|---|
| The owner's repair | One line in the lexicon: `the bakeries = the bakery` | It repairs one name. An owner can write such a line in any language. |
| The program's repair | A new rule: a name that ends in "y" takes "ies" in the plural | It repairs every folder at once, but in English only. |

I chose the first. A rule for plurals is true in one language. In French, the plural of "journal" is "journaux". In Arabic, a plural can change the letters inside the word. So the program knows the final s and no other plural, and the organisation writes the rest in its lexicon.

A question stays open behind this choice, and it is for you. What should a program know about a language, and what should an organisation say about its own words?

The next chapter takes the same six rules to French, Spanish and Arabic. There the program knows no word of the language, and the folder gives every one.
