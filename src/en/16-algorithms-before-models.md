---
id: algorithms-before-models
part: 4
number: 16
title: Algorithms before models
subject: algorithms
stage:
  built: "the classic methods that do the agent's work, each exact: a hash table for the index, the longest match for a name, a breadth-first walk for a law, a check of uniqueness, a count of shared words for a near name and for a passage, a weighted count for the head, an exact test for the court, a digest for a model's file"
  designed: "an agent that calls the planner, the optimiser and the classic learners of the Softanza library, each as a step with its own reason"
  next: "a house whose agent plans a week of deliveries from its knowledge, and shows the plan's reason as it shows a fact's line"
status: draft
research: research/ch16.md
---

Algorithms, the classic ones that a student meets in a first course, have done almost all the work of this book so far. In this chapter I name them. For each I say what the agent uses it for, where an earlier chapter showed it, and why an exact method stands in a place where the field would put something learned. Then I look past the program, at the larger methods that the Softanza library holds and that an agent of this kind is designed to call.

## The field

The field's attention is on models. A task that a system must do is first tried on a large model with a prompt, and often stays there: sorting requests, extracting a date, choosing a tool, checking an answer. Methods that were textbook material twenty years ago, a search of a graph, a linear programme, a decision tree, are used less often than they were for exactly the problems they solve, because a prompt is quicker to write.

This is general knowledge of the field, set down as I hold it and read at no dated source for this page.

## The principle

**Where an exact method exists for a step, the agent uses it; a model is kept for the steps where none does.**

The doctrine of 13 July 2026, quoted in the first chapter, names the ingredients: intelligence "is KNOWLEDGE + search + optimization + learning + rules + NEW KNOWLEDGE", "running locally, explaining itself, costing nothing". And the library's note on the needs of its intelligence states the division of work in one sentence: "The deterministic core of each area stays the answer; the model explains, chooses and drafts."

## The methods at work

| What the agent does | The method | Shown in |
|---|---|---|
| finds a name, an edge, a law, a source | a hash table: a key leads to its bucket | chapter 7 |
| reads a name in a question | the longest run of words that is a key | chapters 7 and 10 |
| derives along a law | a walk over the graph, breadth first, that remembers where it stood | chapters 5 and 7 |
| refuses a contradiction | a count of the edges that leave one node under one relation | chapter 5 |
| offers a near name | whole words shared between the question and a name | chapter 2 |
| chooses a passage | a count of the question's words in each passage and its title | chapter 12 |
| routes a line among folders | a weighted count for each folder, and the largest | chapter 15 |
| admits a model | an exact tail of the binomial distribution: the sign test | chapter 14 |
| pins a model's file | a digest of every byte of the file | chapter 20 |

Nine lines, and not one learned number in them. Each method is in any textbook, each fits in a page of the program, and each gives the same result on every run.

Three properties follow, and they are the reason for the order of this part's title.

The first is the proof. A walk leaves the edges it crossed. A count leaves its terms. Every method of the table can show its work, and the agent prints it: the `why` of an answer, the head line of a routing, the gains and losses of a court.

The second is the cost. The index takes {{n:index.insertions}} keys in {{n:index.milliseconds}} milliseconds. A knowledge of {{n:graph.huge.facts}} facts is compiled in {{n:graph.huge.judge.seconds}} seconds. The head read {{n:head.questions}} questions against six folders in {{n:head.milliseconds}} milliseconds. The one learned step of the agent costs {{n:court.seconds.a.line}} seconds a line.

The third is the failure. The failure of an exact method can be stated. The walk does not join two relations. The plural rule does not know "bakeries". The passage rule gave an answer beside the question in chapter 8. Each of those was shown in this book on a plate, with the rule that caused it, because each can be shown.

## One node, read by three methods

Here is one node of the depot's graph.

::: plate The node of cement
```aicha
> aicha graph samples/depot "cement"
The knowledge compiles into a graph: 18 nodes, 20 edges, 8 relations, 3 laws.
node 10: cement
  leaves   cement | is-a | product   (knowledge/depot.zknw, line 21)
  leaves   cement | costs | 5500 francs a bag   (knowledge/depot.zknw, line 23; source: the price board)
  leaves   cement | comes-from | the port warehouse   (knowledge/depot.zknw, line 25)
  reaches  the cement bay | holds | cement   (knowledge/depot.zknw, line 17)
exit: 0
```
In words: The program shows the node of cement in the depot's graph: three edges leave it and one reaches it, each with its line.
:::

The hash table found the node from its name. Now a question about it.

::: plate The same node, asked about
```aicha
> aicha ask samples/depot "Tell me about cement"
Awa · depot
Q: Tell me about cement
A: The cement bay holds cement. Cement is a product. Cement costs 5500 francs a bag. Cement comes from the port warehouse.
why:
  - the cement bay | holds | cement   (knowledge/depot.zknw, line 17)
  - cement | is-a | product   (knowledge/depot.zknw, line 21)
  - cement | costs | 5500 francs a bag   (knowledge/depot.zknw, line 23; source: the price board)
  - cement | comes-from | the port warehouse   (knowledge/depot.zknw, line 25)
step: knowledge
exit: 0
```
In words: The depot's agent is asked about cement. It gives the four facts at that node, in the order the file wrote them.
:::

The longest match read "cement" in the question. The index gave the edges that leave the node and those that reach it, and a merge put the two lists back in the order of the file: line 17, then 21, 23 and 25. Three small methods, and the answer is the node itself, said in sentences.

The unique law is the third reading. `costs` is unique in the depot's ontology, so the check of chapter 5 counted the edges that leave node 10 under that relation, found one, and let the folder pass.

## Past the program

The table above is what this program holds. The doctrine asks for more: search, optimisation, learning. The Softanza library holds them, as modules of its own, and the same July document says with what: classic learners to perceive, a planner and an optimiser to decide, rules to react, "WITHOUT any LLM".

Take the house named at the head of this chapter: a depot that must plan a week of deliveries. Its knowledge holds the clients, the days, the loads. The question "which client on which day?" has no fact for an answer and needs no model either. It is an optimisation, a problem with an exact method, and the library's optimiser returns a plan with the reason for each choice.

An agent that calls that optimiser would answer as this one answers a question on a price: a result, and under it the reason. The step would have a name of its own. And nothing in the order of chapter 13 would change: the exact steps first, and a model last.

That agent is designed. What is built is the place for it: a folder already declares what an agent may do, one file for each act, and a new step is a new file of that folder.

## What I refused

**I refused a model for a step that has a method.** Finding a name, following a chain, counting a tie: each has an exact answer, and a model's answer to the same question is the same answer most of the time.

**I refused the method nobody can explain to the owner.** Each line of the table can be told to a shop's owner in two sentences. A method that needs a specialist to say why it chose is a model by another name.

**I refused to tune by hand what a court can decide.** The head's weights, three for a name and two for a relation, were set once and are held by the measure of chapter 15. A change to them is judged by that measure and by nothing else.

**I refused the word "simple" as an apology.** A hash table and a walk are simple. They are also the reason every answer of this book has a line number under it.

[AUTHOR: the library's planner, optimiser and learners. Which of them would you give an agent first, and for which house? A sentence from you would turn the design of this chapter into a plan.]

## The court

Each method of the table has its assertions in the guard of its chapter, and its deliberate faults: the index loses its keys when it grows, a run of words inside a longer run is counted as a second find, a walk takes an edge that reaches a node for one that leaves it, the court upholds on gains alone. Chapter 31 gives the whole list and its result.

The plates of this page were run against the program at commit {{n:pin.short}}, and the figures are those of {{n:measures.day}}.

## Where the field leads

The field leads on learning from data. A learner finds a pattern in ten thousand records that no person wrote down. Every method of this chapter applies what a person wrote.

The field leads on problems with no exact method: reading a sentence, writing one, recognising a voice. The agent has a model for the first, the owner's sentences for the second, and chapter 23 for the third.

The field leads on scale of optimisation and of search, in systems built for them alone.

Aicha leads on the fit: each step has the smallest method that does it exactly. It leads on the proof each method leaves. And it leads on what a house must understand to trust its agent, which is nine lines of a table.

## Where it stands

The agent's steps are exact methods, and one of them admits a learned one under a court. An agent that calls the library's planner, optimiser and learners is designed, each call a declared step with its reason.

## In your hands

Take the table and one question: "Who keeps the paint shelf?" asked among the six folders of chapter 15. Write, in order, the methods that run from the moment the line arrives to the moment the answer is printed.

The weighted count runs first, once for each folder, and inside it the longest match and the hash table: each folder looks for its names and its relations in the line. The largest count chooses the depot. Then the depot answers: the longest match and the hash table again, for the name and the relation, and one more lookup for the edge. No walk, since `keeps` bears no law. No model, since a fact answered.

Now change the line to "who looks after the paint shelf". Which method is added, and at which point? The count still chooses the depot, on the name alone. The depot's own reading finds the name and no relation, the texts give nothing, and on a machine that holds the depot's model, the model is asked its closed question. One learned step, after the exact ones, and the table tells you which is which.

The unfinished part is the tenth line of the table. Write it for a house you know: a step that its agent would need, with an exact method that nobody would call intelligence, a schedule, a route, a total. That line is where this part of the book stops and the library's larger methods begin.

The next part goes back to the agent as a thing that acts: what it may write, on whose word, and what stands around it.
