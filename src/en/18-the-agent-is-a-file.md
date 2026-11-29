---
id: the-agent-is-a-file
part: 5
number: 18
title: The agent is a file
subject: agent
stage:
  built: "the agent's file judged word by word: its name, its kind, what it covers, whether its acts can be undone, what it does not do; a refusal for each of these left unsaid; an act done only when a file of its own declares it; a request for an excluded act answered in the owner's words"
  designed: "what an act declared irreversible requires before it is done; the charter's lines bound to acts"
  next: "the agent files of a house reviewed by the people who answer for the agent"
status: draft
research: research/ch18.md
---

An agent, in this book, is declared in a file before it is anything else. The file says who the agent is, what it covers, whether what it does can be undone, and what it does not do. In this chapter I read that file as a contract. I show the refusal for each thing left unsaid, the answer to a request for an excluded act, and the second file that every act needs. I end on a refusal that the owner wrote and the program missed.

## The field

The field gives an agent its identity in prose. A system prompt, a text placed before every conversation, tells the model who it is and what it must never do. The tools it may call are listed in code. The prompt is an instruction, and the model follows it as it follows any text: usually. The field's own tests, which it calls red-teaming, are attempts to make a model set its prompt aside, and they succeed often enough to be a profession.

This is general knowledge of the field, set down as I hold it and read at no dated source for this page.

## The principle

**An agent is declared in a file that a program judges; one that leaves unsaid what it covers, whether its acts can be undone, or what it does not do, does not start.**

The library's documents hold the sentence this book took for its cover. Its note on governing a model's weights, of November 2026, says: "an LLM proposes, a governed actor commits". Its architecture of intelligence says what follows for any suggestion of a model: "an ungoverned model suggestion NEVER becomes an effect".

## Seven words

```file samples/depot/aicha.zpia 2-10
```

The depot's agent, in nine lines. The format has seven words, and the check judges each.

`pia` is the version of the format. `name` is the agent's name in files: small letters, digits and hyphens. The name people read is the persona's, as chapter 3 showed. `kind` is `pi`: an agent that answers from its knowledge. `speaks` is its language.

Three words are the contract.

`coverage` is one sentence on what the agent answers. An agent with none is refused: "an agent must say WHAT IT COVERS." The sentence is for people, the owner first: an agent whose coverage cannot be said in a line covers too much.

`reversibility` says whether what the agent does can be undone. It takes one of three values: `reversible`, `compensable`, when a second act can make up for the first, or `irreversible`. An agent that does not say is refused: "an agent must say WHETHER ITS ACTS CAN BE UNDONE".

`refuses` is the list of what the agent does not do, one line for each thing, in the owner's words. An agent with an empty list is refused: "an agent must say WHAT IT DOES NOT DO". The capitals are the program's.

The folder made to be refused in chapter 3 broke four of these at once. An agent that states no limit does not start. That is the whole difference with a prompt: the prompt asks a model to keep within limits, and this file is judged by a program before anything runs.

## What it does not do

The lines under `refuses` are data, and the agent uses them.

::: plate A request for an act the owner excluded
```aicha
> aicha ask samples/depot "Can you promise a delivery date?"
Awa · depot
Q: Can you promise a delivery date?
A: That is something I do not do: promises no delivery date.
step: not-mine
exit: 1
```
In words: The depot's agent is asked to promise a delivery date. It answers that this is something it does not do, in the line its owner wrote.
:::

The second half of the answer is line 10 of the file. The agent did not explain, apologise or offer something close. It said what its owner said, and the step, `not-mine`, tells a product that the refusal comes from the agent's contract and not from a gap in its knowledge.

The same rule in another folder, whose agent answers questions on the Softanza library.

::: plate The same refusal, in another agent's words
```aicha
> aicha ask samples/softanza "Can you run this code for me?"
Aicha · softanza
Q: Can you run this code for me?
A: That is something I do not do: runs no code that a person gives.
step: not-mine
exit: 1
```
In words: An agent that answers on a software library is asked to run a person's code. It answers that it does not do that, in its owner's words.
:::

An owner writes these lines with the questions people will really ask in mind. A depot is asked for delivery dates every day. An agent about a programming library is given code to run. The list is the owner's knowledge of where the agent will be pushed.

## Each act is a file too

The agent's file says what it does not do. What it may do is declared one act at a time, each in a file of `skills/` that has the same format.

```file samples/market/skills/note-a-price.zpia
```

Five lines for the act of chapter 17. It has its own name, which is the name of its conversation in `dialogues/`. It has its own coverage: what the act does, and on whose word. And it has its own reversibility: what a yes wrote can be taken back on a second yes, as chapter 17 showed, so the act is `reversible`.

The rule is strict. A conversation of `dialogues/` with no file of the same name in `skills/` is refused, and the agent cannot do the act. Chapter 6 showed the sentence on a shop's folder.

::: plate An act that no file declares
```aicha
> aicha check lessons/unsound
Aicha folder: lessons/unsound
…
  [act-undeclared @ dialogues/note-a-price.txt] an act is declared before it is done: write skills/note-a-price.zpia, an agent file that names the act, says what it covers and whether it can be undone.
…
The folder is refused.
exit: 2
```
In words: The program checks a folder whose act has no declaring file. It refuses the act, says which file to write and what the file must say, and refuses the folder.
:::

Why two files for one act? Because they answer two questions, to two readers. The conversation says how the act is done: what is asked, what is written. A programmer reads it. The skill says that the act exists, what it covers and whether it can be undone. The person who answers for the agent reads that one, and signs nothing else. A folder's `skills/` is the complete list of what the agent may do. An act that is not on the list cannot be done, whatever a conversation file says.

The check holds a skill as it holds the agent: a version, a name that is the file's name, and a word on undoing. The market's check line reads `skills/ accepted files: 1, acts declared: 1`.

[AUTHOR: reversibility. The format has three values and the program today judges that one is given. What should an act declared irreversible require before it is done: a second person's yes, a named role, a delay? Your ruling would turn the word into a rule.]

## The charter

A folder may hold one more file that bounds the agent: `charter.pset`. The market's has two lines.

```file samples/market/charter.pset
```

What an agent must never become, in the owner's words. The check reads the file, keeps it with the folder, and gives the notice of chapter 3: what binds the agent is the list under `refuses`. I chose to say so in the check itself. An owner who wrote a charter and believed it enforced would be worse off than one who wrote none.

## What I refused

**I refused the prompt as the place of an agent's limits.** A limit written as an instruction to a model is kept as often as the model keeps instructions. A limit written as data is applied by a program, and the program has no reason to set it aside.

**I refused a default for what is unsaid.** An agent with no coverage is not given a wide one. An agent with no word on undoing is not assumed reversible. It is refused, with the sentence that says what to write.

**I refused the act that only a programmer has seen.** A conversation file alone does nothing. The act exists when a skill declares it, in a file short enough for the person who answers for the agent to read.

**I refused to explain a refusal away.** The agent gives the owner's line and stops. It does not say why the owner decided so, because it does not know, and it does not offer the nearest thing it could do instead.

## The court

The agent's file is held by the guard of the check: one planted folder for each word left out or malformed, and the refusal compared word for word. The skills are held by the guard of the conversation: an act that no skill declares, a skill that does not say whether its act can be undone, a skill whose name is not its file's name.

The deliberate faults break each rule: an agent need not say what it does not do, an act that no skill declares is done, a skill is taken with no word on undoing. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the field leads

The field leads on what a prompt can express. A paragraph tells a model to be patient with beginners and firm with abuse. The file of this chapter holds a name, a sentence and a list.

The field leads on judgement. A model decides, case by case, whether a request falls under an instruction. The program matches a line.

The field leads on tools at hand. An agent of the field is given fifty functions in an afternoon. Here each act is two files and a review.

Aicha leads on the moment of the check: before the agent starts, and by a program. It leads on the list, which is complete: what the agent may do is the content of one folder. And it leads on the answer to an excluded request, which is the owner's sentence and nothing else.

## Where it stands

The agent's file and each skill are judged, and an act with no skill is refused. What an act declared irreversible requires, and the binding of the charter's lines to acts, are designed.

## In your hands

The depot's owner wrote two refusals, and the first holds two things: the agent sells nothing and takes no order. A customer asks the second.

::: plate For you: a refusal the owner wrote, and the program did not find
```aicha
> aicha ask samples/depot "Will you take my order?"
Awa · depot
Q: Will you take my order?
A: That is outside the 'depot' domain (I know 18 names and 8 relations).
step: outside
exit: 1
```
In words: The depot's agent is asked to take an order. It answers that the question is outside its domain, and does not give the owner's line that says it takes no order.
:::

The agent refused, and for the wrong reason. The owner's line says "takes no order" in so many words, and the customer got the sentence for a question about the weather.

Here is why. The program finds a refusal by the act it names, and reads that act from the line's first verb. The line begins with "sells". The question said "take".

The repair is the owner's, and it is small: one refusal on each line. With "sells nothing" and "takes no order" on two lines, the same question gets the answer: "That is something I do not do: takes no order." It was run so, on a copy of the folder.

The unfinished part is the rule. One act for each line is easy to teach, and the check accepts a line that holds two. Should it refuse one? A line with "and" in it is not always two refusals. I have left the check silent and the rule in this chapter, until a house shows me which way its owners write.

The next chapter leaves the folder for the machine it runs on, and the four other declarations that stand around an agent.
