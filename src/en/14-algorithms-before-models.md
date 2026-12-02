---
id: algorithms-before-models
part: 4
number: 14
title: Algorithms before models
subject: algorithms
stage:
  built: "the nine exact methods that do the agent's work: an index that finds a key immediately, the longest group of words for a name, a walk from node to node for a law, a count for a contradiction, shared words for a close name and for a passage, points for the choice of a folder, an exact computation of chance for the admission of a model, a mark computed from every byte of a model's file"
  designed: "an agent that calls the larger methods of the Softanza library, a planner, an optimiser and methods that learn from tables of numbers, each as a step that gives its reason"
  next: "an organisation whose agent plans a week of deliveries from its knowledge, and shows the reason for the plan as it shows the line of a fact"
status: draft
research: research/ch14.md
---

Algorithms do almost all the work of Aicha, the AI agent of this book. An algorithm is a method that a program follows step by step, and that gives the same result each time. The algorithms of this chapter are old and well known: a student of programming meets them in a first course. In this chapter I show three of them at work on one question, and then I name the nine that Aicha uses. For each one I say what the agent does with it, and which chapter shows it. Then I look beyond this program, at the larger methods of Softanza, a library of ready-made pieces of program. I end with a question for which you name the methods yourself.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. What it learned is kept as a long list of numbers, and no rule can be read in them. The attention of this industry is on models. When a system must do a task, the task is first given to a large model with a prompt: a text that tells the model what to do. Often the task stays there. In this way a model sorts requests, finds a date in a letter, chooses which program to start, or verifies an answer.

Many of these tasks have an exact method, which a first course of computing teaches: a search for a path, the computation of the best plan, a series of yes-or-no questions that leads to a decision. A prompt is quicker to write, so the model often does the task in the place of the method.

## The principle of this chapter

**The engines of this agent are exact methods: where an exact method exists for a step, the agent uses it, and it uses an AI model only for the steps that have none.**

Two words of this sentence need a line each. I call engine a method that computes a part of an answer. And a method is exact when a person wrote its rule, and when it gives the same result at every run. The opposite of an exact method is a learned one: no person wrote its rule, and its numbers come from examples, as in an AI model.

## One question, three methods

This chapter uses another folder of the book: a depot that sells building materials. It has a paint shelf, a cement bay and a wall of tools, and its agent is named Awa. Its knowledge is a graph, as chapter 8 showed: every name is a point, called a node, and every fact is a line between two nodes, called an edge. I ask the program for the node of cement.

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

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, `aicha`, then the command `graph`, which shows one node, then the place of the depot's folder, and the name that I ask for. The second line counts the graph of the depot: 18 nodes and 20 edges, with 8 relations, of which 3 have a law. The word "compiles" means that the knowledge was checked, and then built into a graph. The third line says that cement is node 10. Then come its four edges: three leave it, and one reaches it, from the cement bay. Each edge is a fact, with its file and its line. One of them also has a source: the owner wrote that the price of cement comes from the price board. The last line, `exit: 0`, is a number for a program that uses Aicha: 0 means that all went well.

How did the program find this node among eighteen? It did not read the eighteen names one after the other. It keeps a list in which it looks up a word, called its index. The word that is looked up is called a key: here, the name "cement". The method behind the index is the first method of this chapter, and its usual name is the hash table. The program computes a number from the letters of the key, and that number gives the place where the node is kept. So one computation finds the node, among eighteen names or among a hundred thousand.

Now I ask a question about the same name.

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

The command is now `ask`, which asks one question. The second line gives the name of the agent, Awa, and its subject, the depot. The line `Q:` repeats the question, and the line `A:` is the answer: the four facts of the node, said as four sentences. The lines under `why:` give each fact with its line. The word `knowledge` after `step:` means that the answer was found in the facts. And `exit: 0` says again that all went well: the agent answered.

Three methods are behind this answer. Here they are, in the order of time.

**Before any question, a count.** When the folder was checked, the program applied the law `unique` of the relation `costs`, which chapter 6 presented: a product has one price. It counted the edges that leave node 10 with `costs`. It found one, and it accepted the folder. With two prices for cement, it would have refused the folder.

**When the question arrived, the longest match.** The program took each group of words of the question, and asked its index whether the group is a name. It kept the longest group that is one. Here the name is one word, "cement". The depot also has a name "the cement bay". In a question about the cement bay, the program keeps these three words together, and it does not count "cement" as a second name.

**Then, the hash table again.** The index gave the four edges of the node, and the program put them in the order of the file: line 17, then 21, 23 and 25.

## The nine methods of Aicha

Here are all the exact methods of the program. They are its algorithms, and the engines of the agent. You have just seen three of them: rows 1, 2 and 4 of this table.

| What the agent does | How, in plain words | The usual name | Chapter |
|---|---|---|---|
| It finds a name, a fact, a law or a source | A number computed from the letters of a key gives the place where the key is kept | Hash table | 8 |
| It reads a name in a question | It keeps the longest group of words that is a name | Longest match | 8 |
| It applies a law | It walks from node to node along the edges, the nearest nodes first, and it remembers the nodes that it visited | Breadth-first search, which this book calls a walk | 6 and 8 |
| It refuses a contradiction | It counts the edges that leave one node with one relation | A count | 6 |
| It proposes a close name | When it did not read a word of the question, it looks for the names that contain this word | Shared words | 2 and 12 |
| It chooses a passage of a document | It counts the words of the question in each passage and in its title | A count | 9 and 10 |
| It chooses a folder among several | Each folder receives points for what it reads in the question, and the largest total is chosen | A weighted count | 17 |
| It tests an AI model before the agent may use it | It counts the prepared sentences that the model reads better and worse than the program alone, and it computes exactly how often luck alone gives such a result | The sign test | 16 |
| It verifies the file of an AI model | It computes a mark from every byte of the file, and compares it with the mark that was written. A byte is the smallest piece of a file: change one, and the mark changes. | A digest | 21 |

The table has nine rows, and no row contains a number learned from examples. Each method is in any textbook of programming. Each one takes less than a page of the program. And each one gives the same result every time.

## What an exact method gives

An exact method gives three things that a learned one does not give.

**A proof.** The walk of row 3 keeps the list of the edges that it followed, and a count keeps the things that it counted. So every method of the table can show its work, and the agent prints it. You have seen the lines under `why:`. Chapter 17 prints the points of each folder. And chapter 16 prints the test of a model: each test sentence with its result, and the count of the sentences that the model read better or worse than the program alone.

**A small cost.** Here are four measures, taken on {{n:measures.day}} on {{n:measures.machine}}.

| What was measured | The time |
|---|---|
| {{n:index.insertions}} keys put into the index | {{n:index.milliseconds}} milliseconds |
| A knowledge file of {{n:graph.huge.facts}} facts, checked and built into a graph | {{n:graph.huge.judge.seconds}} seconds |
| {{n:head.questions}} questions, each one sent to one folder among six | {{n:head.milliseconds}} milliseconds for all of them |
| One question read by the small AI model of chapter 15 | {{n:court.seconds.a.line}} seconds |

The last row is the one step of Aicha that is not an exact method. It takes more than a second for a single question.

**A failure that can be explained.** When an exact method fails, the reason is stated in one sentence. The walk follows one relation only: it did not answer "Who runs the stall that sells ginger?", which needs two, and chapter 8 showed it. The rule for plurals does not know "bakeries": chapter 12 showed it. The rule for passages quoted a passage that did not answer "When is the market shut?": chapter 9 showed it. This book printed each of these failures, with the rule that caused it. The failure of a model cannot be printed in this way: a model prints no reason with its answer.

## Beyond this program

Aicha is one program, and it contains the nine methods of the table. Chapter 4 presented the Softanza library: a collection of ready-made pieces of program. This library contains larger methods. Most of them are exact, like those of the table. Some search for a path. Some compute the best choice within limits, such as the size of a lorry or the hours of a day: this is called optimisation. Some build a plan. A few others learn a rule from tables of numbers: they are learned methods of a small and old kind, with no AI model that reads or writes text.

Take the depot. It must plan its deliveries of the week: which client, on which day, with which load. No fact of its knowledge answers that question, and no AI model is needed for it either. It is a problem of optimisation, and optimisation has exact methods. Softanza has an optimiser for such problems. I do not show it at work here, because this book runs Aicha only.

An agent that calls this optimiser would answer as Aicha answers a question about a price: a result, and under it the reason. The step would have its own word after `step:`. And the order of the steps would not change: the exact methods first, and an AI model last.

That agent is designed, which means that its plan is written and that it is not built. One part of it exists today. A folder already declares each act that its agent may do, in one file for each act, as Part V shows. An act is something that the agent does for the organisation. A new step would be a new file of that kind.

## What I chose not to do

**I refused an AI model for a step that has an exact method.** Finding a name, following a chain of facts, counting the edges of a node: each of these has one right result. A model gives that result most of the time, and an exact method gives it every time.

**I refused a method that cannot be explained to the owner.** The owner is the person of the organisation who writes the folder. Each row of the table can be explained to the owner of a shop in two sentences. A method that needs a specialist to say why it chose is, for the owner, the same thing as a model.

**I refused a number that no measure verifies.** When several folders can answer, a name counts three points and a relation two, because a name says more than a relation about the folder where a question belongs. Chapter 17 prints these points with every choice, and it measures the result on every question that the owners of the folders prepared.

**I refused to treat a simple method as a weak one.** A hash table and a walk are simple. They are also the reason why every answer of this book has the number of a line under it.

## The tests behind this chapter

A guard is a small program that tests Aicha. Each method of the table is tested by the guard of its own chapter.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are four of them, each in its own broken copy.

1. In the first copy, the index loses keys when it grows.
2. In the second copy, a group of words inside a longer name is counted as a second name.
3. In the third copy, a walk takes an edge that reaches a node where it should take an edge that leaves it.
4. In the fourth copy, an AI model is accepted for the sentences that it reads better, and the sentences that it reads worse are not counted.

A guard noticed each one. Chapter 36 presents the deliberate faults, and it prints three of them.

## Where the usual way is better

The usual way does three things better.

| | The usual way | Aicha |
|---|---|---|
| Learning from data | A method that learns finds, in ten thousand records, a rule that no person wrote down. | Every method of this chapter applies what a person wrote. |
| Tasks that have no exact method | A model reads a sentence in any wording, writes a sentence, and recognises a voice. | Aicha uses a small model for the first task and the owner's sentences for the second. Chapter 25 shows the third. |
| Size | Some systems are built for search or for optimisation alone, on many computers. | The methods of the table work on one computer. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| The right size | Each step has the smallest method that does it exactly. |
| The proof | Each method keeps what it did, and the agent prints it. |
| What the organisation must understand | The nine rows of one table. |

## What is built, what is designed

The nine methods are built, and every answer of this book comes from them. One of them, the test of chapter 16, decides whether the one learned step may be used.

One thing is designed, which means that its plan is written and that it is not built: an agent that calls the planner, the optimiser and the learning methods of Softanza, each as a declared step that gives its reason.

## Try it yourself

Take the table of the nine methods, and one question for the depot: "Who keeps the paint shelf?" Before you read the answer, write the methods that work, in their order, from the moment the question arrives to the moment the answer is printed.

::: plate For you: a question, and the methods behind its answer
```aicha
> aicha ask samples/depot "Who keeps the paint shelf?"
Awa · depot
Q: Who keeps the paint shelf?
A: Salif keeps the paint shelf.
why:
  - salif | keeps | the paint shelf   (knowledge/depot.zknw, line 12)
step: knowledge
exit: 0
```
In words: The depot's agent is asked who keeps the paint shelf. It answers that Salif keeps it, with the fact and its line.
:::

Here is the order.

1. The longest match finds the name "the paint shelf" and the relation `keeps` in the question.
2. The hash table gives the node of the paint shelf.
3. The hash table gives the edge that reaches this node with `keeps`, and the agent says it.

No walk was needed, because `keeps` has no law. For the same reason, the count of row 4 had nothing to verify when the folder was checked. And no model was asked, because a fact answered.

Now change the question to "who looks after the paint shelf". The program finds the name. It finds no relation, because the depot's owner did not list the words "looks after". And the depot has no documents to quote. What remains for an exact method to do? Nothing. Here, and only here, the one learned step of Aicha can work: a small AI model receives one question, with a list of possible answers. The next chapter shows it.

The last exercise has no answer in this book. Write a tenth row of the table for an organisation that you know: a step that its agent would need, with an exact method that nobody would call intelligence, such as a timetable, a route or a total.

The next chapter presents that one learned step: a small AI model, asked last, with one question and a list of possible answers.
