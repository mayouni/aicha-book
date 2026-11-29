---
id: an-agent-that-knows-softanza
part: 7
number: 24
title: An agent that knows Softanza
subject: Softanza
stage:
  built: "a folder that declares one skill, the library's door; a question on the library answered with a definition and its place; an example of the library run before the answer says so; the step printed with the answer; the folder's own facts tried first; the owner's refusals to write a program and to run a person's code"
  designed: "the conversation with and about an application built on the library; a change proposed as a refinement on a declared point; a small local model taught on the library's own programs"
  next: "the owner's refusals tried before the door; a programmer of the library who asks the agent their questions of one working day"
status: draft
research: research/ch24.md
---

Softanza is the library this agent was made for, and this chapter gives the agent a way to answer on it. A programmer who writes an application on the library asks one question many times a day: which name does this, and how is it called? I show a folder that declares one skill, the library's door. I show a question answered with a definition and the place where it is written, and one answered with an example that the agent ran before saying so. I give the measure on twenty questions of a beginner, at its true size.

[AUTHOR: the questions of this chapter are a beginner's, written at the desk. The ones you are asked by people who learn the library belong here, with what the agent answered.]

## The field

The field's coding assistants answer on a library from what a large model learned of it. For a library that millions of programs use, the answer is often right. For a library that is young, or large, or seldom written about, the model writes a name that sounds right and exists nowhere, and the programmer learns it from the error.

Two remedies are common. The documentation is cut in pieces and the pieces nearest the question are put before the model. Or the model is given the source and reads it, file after file, at a cost in time and in words read.

This is general knowledge of the field, set down as I hold it and read at no dated source for this page.

## The principle

**On the library, the agent answers with what the library itself holds: a definition with its place, and an example that it ran before saying so.**

A name in the answer is a name the library defines. The agent found it in the library's index and wrote none of it. A result in the answer is a result the machine computed a moment before.

## A library with a door

The Softanza library carries a door for agents. It is a program of the library, with three verbs. `find` takes a few words and gives the definitions whose names and descriptions hold them. `methods` lists what one class can do. `run` executes a few lines of the library and gives what they print.

Behind the door stands an index that a program made from the library: {{n:library.definitions}} definitions, each with the file and the line where it is written, and {{n:library.examples}} examples told in sentences, each with the result it gives. I read these two counts in the library's repository on {{n:library.read.day}}.

No model sits in the door. A question that goes through it comes back with what is written in the library, or with nothing.

## One skill in the folder

The agent of this chapter is a folder like the others. Its agent file says what it covers and what it does not do.

```file samples/softanza/aicha.zpia
```

The folder holds eleven facts of its own: what Softanza is, what it runs on, three of its classes. For everything else it declares a skill.

```file samples/softanza/skills/library-door.zpia
```

The skill is a file of the same form as the agent's. It says what it covers, and that what it does can be undone: it reads, and it runs examples that the library itself gave. The check reads the skill with the rest of the folder.

::: plate The folder checked, on a machine without the library
```aicha
> aicha check samples/softanza
Aicha folder: samples/softanza
  aicha.zpia     accepted  softanza-guide, kind pi, refuses 2 things
  knowledge/     accepted  files: 1, facts: 11, laws: 2, sources: 0
…
  skills/        accepted  files: 1, acts declared: 0
…
  [door-absent @ skills/library-door.zpia] the library's door is not on this machine (the variable STZ_DOOR_DIR names its folder): the agent answers without it.
The folder is accepted.
exit: 0
```
In words: The program checks the folder of the agent that knows Softanza. It accepts the agent file, the eleven facts and the skill, and gives one notice: the library's door is not on this machine, and the agent answers without it.
:::

The notice is the sovereignty of chapter 20 again. The door is a folder on the house's disk, named by one variable. Where it is absent the folder stays sound, and the agent answers from its eleven facts.

## A definition, with its place

Put the library on the machine, and ask a beginner's question.

::: plate A question on the library, answered with a definition
```aicha needs=door
> aicha ask samples/softanza "How do I remove the spaces of a string?"
Aicha · softanza
Q: How do I remove the spaces of a string?
A: The Softanza library has stzString  def RemoveSpaces(): Removes every space from the text, in place. (base/string/stzString.…:22883). I found no example of it that I could run.
step: library
exit: 0
```
In words: The agent is asked how to remove the spaces of a string. It answers with the method of the library that does it, on the class of strings, with the sentence that describes it and the file and line where it is defined. It adds that it found no example of it that it could run.
:::

Read the answer as a programmer does. The class is `stzString`, the method is `RemoveSpaces`, and the sentence after the colon is the library's own description. The place is a file and a line, 22883, where the definition can be opened. And the step is `library`: the answer came through the door, after the folder's own facts had nothing to say.

The last sentence of the answer is the one I would keep if I could keep only one. The agent says what it did and did not do: it found a definition, and no example it could run.

## An example, run before it is said

Some questions meet an example that stands alone: a few lines of the library that need nothing else, with the result they give.

::: plate A question answered with an example the agent ran
```aicha needs=door
> aicha ask samples/softanza "How do I reverse a string?"
Aicha · softanza
Q: How do I reverse a string?
A: In the Softanza library, StzStringQ("…").ReverseQ().Content() gives "…". I ran it now. It rests on stzString  def Reverse(): Reverses the order of the characters, in place. (base/string/stzString.…:2962).
step: library
exit: 0
```
In words: The agent is asked how to reverse a string. It answers with one line of the library that makes a string, reverses it and gives its content, with the result that line gave when the agent ran it a moment before, and with the method it rests on and its place.
:::

Ran! The four words "I ran it now" are a statement of fact about the machine. The agent handed the line to the door's `run`, the runtime executed it, and the result in the answer is what came back. Had the line failed, the agent would have tried the next example, three at most, and with none left the answer would have been the definition alone, as in the plate before.

What it runs is narrow by design. The line came from the library's own examples. A person's words stay words: the agent's file says so in the owner's words, "runs no code that a person gives", and chapter 18 showed that refusal.

::: plate A request the owner excluded
```aicha
> aicha ask samples/softanza "Can you write a program for me?"
Aicha · softanza
Q: Can you write a program for me?
A: That is something I do not do: writes no program for a person.
step: not-mine
exit: 1
```
In words: The agent is asked to write a program. It answers that this is something it does not do, in the words of its owner's list, and the run ends with exit code 1.
:::

## The measure, at its size

I wrote {{n:door.questions}} questions as a beginner asks them: how do I reverse, split, trim, sort, count. The agent answered {{n:door.example}} with an example it ran, {{n:door.definition}} with a definition and its place, and refused {{n:door.none}}.

The size of that figure must be said. A definition with its place is a true answer, and a short one: the programmer still writes the line. And the door's `find` matches the words of the question to the names and the descriptions of the index, so a definition can be a neighbour of the one that was wanted. "In your hands" shows one.

For a larger model that brings its own reasoning, the same door was measured in the library, on a benchmark of its own. That measure is the next chapter's.

## What I refused

**I refused an answer from memory.** No model writes the name of a method in this chapter. The name comes from the index, or the agent has none to give.

**I refused the result that was not computed.** "Gives" is followed by what the machine gave. An example that failed is left out, and the answer says so.

**I refused to run a person's code.** A line typed into a conversation is a stranger's program on the house's machine. The owner's list excludes it, and the skill runs only what the library gave as an example.

**I refused the answer without its place.** A definition comes with its file and its line, as a fact comes with its file and its line in every chapter before this one.

## The court

A guard holds the skill with a stand-in for the door, on a machine that has no library. A folder without the skill does not use the door. A question that the folder's own facts answer is never given to it. The value in the answer is the one the run gave now, and never the one written beside the example. An example that gives an error is passed over for the next, three runs at most, and when every example fails the answer is the definition alone. A second guard starts the library's real door and asks real questions.

The deliberate faults break the honesty of the answer: a folder that declares no such skill uses the door, the value written beside an example is given for the value of the run, an example that leans on the rest of its file is run, examples are run without end. Each was noticed.

The plates of this page that need the door were run with the library's door on the machine on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the field leads

The field leads on writing. Its assistants write a whole function, explain an error and hold a conversation about a design. The agent of this chapter points at one definition and runs one example.

The field leads on breadth. A large model has read programs in every language in wide use. This agent knows one library.

Aicha leads on the name that exists, since every name in its answer was read in the library's index. It leads on the result that was computed, and on the place, given each time.

## Where it stands

A folder declares the library's door as a skill, and its agent answers a programmer's question with a definition and its place, or with an example it ran. The measure is twenty questions of a beginner, written by the same desk that wrote the program.

One order is wrong, and I name it. With the door on the machine, "Can you run this code for me?" is answered with a definition of the library, because the door is tried before the owner's refusals. Nothing is run. The refusal belongs first, and that is the next change to the program.

The agent that converses about an application built on the library, and proposes a change to it, is designed. The next chapter says what stands around such an agent.

## In your hands

Here is a question, and the definition the agent gave.

::: plate For you: a neighbour of the answer
```aicha needs=door
> aicha ask samples/softanza "How do I make a string lowercase?"
Aicha · softanza
Q: How do I make a string lowercase?
A: The Softanza library has stzList  def StringifyLowercase(): Turns every item into lowercase text, in place. (base/list/stzList.…:2102). I found no example of it that I could run.
not read: 'make'
step: library
exit: 0
```
In words: The agent is asked how to make a string lowercase. It answers with a method of the class of lists that turns every item into lowercase text, and says that it did not read the word "make".
:::

The question was about a string, and the definition is on the class of lists. Before reading on, say why.

The door matched words. "String" and "lowercase" both stand in the name `StringifyLowercase`, and one name that holds two of the question's words came first. The answer is a true definition, with its true place, of a neighbour. A programmer sees it at once, because the class is printed: `stzList`. That is what the place is for. Now write the question so that the door finds the method on strings: which word of the library's own would you put in it?

The unfinished part is the measure. Twenty questions were written by the desk that built the skill, which knows what the door finds. The questions that count are the ones a programmer asks in the middle of real work, in their own words, and the agent's answers to those are a measure this chapter still owes.

The next chapter turns from an agent that answers a programmer to the agents that write programs, and to the judges they are given.
