---
id: the-graph-answers
part: 2
number: 8
title: The graph answers
subject: graph
stage:
  built: "the knowledge kept as a graph: a node for each name, an edge for each fact, with its relation, its file and its line; an index that finds a node, an edge or a law immediately; two commands that show the graph; the measures of this chapter"
  designed: "a question that needs two relations, answered by joining two paths at one node"
  next: "the knowledge of an organisation with a million facts, measured on its own computer"
status: draft
research: research/ch8.md
---

The graph is the form in which Aicha, the AI agent of this book, keeps the knowledge so that it can answer. A graph is made of points, and of lines that join them. Here every name is a point, and every fact is a line. In this chapter I open the graph. I show how a question finds its point without reading the text again, and how a law becomes a path from point to point. I give the times measured on files of {{n:graph.large.facts}} and {{n:graph.huge.facts}} facts. I end with a path for you to follow by hand.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text. This industry has two ways to keep what an organisation knows, so that an agent can use it.

The first way is the most common. The documents are cut into pieces. Each piece is turned into a list of numbers, called a vector, which stands for its meaning. A question is turned into a vector too, and the agent answers from the pieces whose vectors are closest to it. How can numbers stand for a meaning? Another AI model computes them, in such a way that two texts with a similar meaning receive similar numbers. So "closest" means: with the most similar numbers.

The second way is the knowledge graph. Names are kept as points and facts as lines, in a database made for graphs. A database is a program that stores a large amount of information and finds it quickly. This one has a language of its own, and a team that knows the database and its language is needed to run it.

## The principle of this chapter

**The program keeps the knowledge as a graph, where every name is a node and every fact is an edge between two nodes; it answers a question by following edges, without reading the text again.**

Two words of this sentence are new. A node is a point of the graph. An edge is a line between two nodes. They are the usual words, and the program prints them, so I use them from here on.

Why a graph? Because a graph shows how things are linked, and an answer is found by following links.

## Nodes and edges

Ask the program for one node of the market. The command is `graph`, followed by the folder and by a name.

::: plate One node, and the edges that touch it
```aicha
> aicha graph samples/market "the bakery"
The knowledge compiles into a graph: 16 nodes, 18 edges, 8 relations, 4 laws.
node 3: the bakery
  leaves   the bakery | is-part-of | the market   (knowledge/market.zknw, line 11)
  leaves   the bakery | is-next-to | the well   (knowledge/market.zknw, line 24)
  reaches  amina | runs | the bakery   (knowledge/market.zknw, line 14)
  reaches  the spice stall | is-next-to | the bakery   (knowledge/market.zknw, line 25)
exit: 0
```
In words: The program shows the node of the bakery: two edges leave it and two reach it, each with the line of its fact.
:::

Read it line by line.

The first line counts the whole graph of the market: sixteen nodes, eighteen edges. "Compiles into a graph" means: is checked, then turned into a graph. "4 laws" means that four relations of the market have a law.

The second line says that the bakery is node 3. It is the third name written in the file. A node is a name and a number, and nothing more.

Then come four edges. An edge is a fact. It leaves its subject, and it reaches its object. So two edges leave the bakery: the bakery is part of the market, and the bakery is next to the well. Two edges reach the bakery: Amina runs it, and the spice stall is next to it.

Each edge keeps three things: its relation, its file, and its line. Everything that is known about the bakery is in these four edges. Nothing about it is kept anywhere else.

That is the whole structure. The sixteen names of the market are sixteen nodes, and its eighteen facts are eighteen edges. A value such as `7 in the morning` is one of the sixteen nodes too, with one edge that reaches it.

## Found immediately

A graph drawn on paper is a picture. In a program, a graph is useful only if a node and its edges are found immediately, even in a very large file.

For that, the program keeps a list of its own, which I call its index. It works like the index at the end of a book: you look up a word, called a key, and you go straight to what it names. The index grows as the knowledge grows.

The index has five kinds of keys.

| The key | What it gives |
|---|---|
| A name | Its node |
| A node and a relation | The edges that leave the node with that relation, and those that reach it |
| The three parts of a fact | Its edge, if the fact exists |
| A relation | Its edges, and its law |
| A fact that has a source | Its source: the place that the owner named, such as the market's board |

Follow one question through the index: "Who runs the spice stall?"

1. The program takes the words of the question and looks for a name. "The spice stall" is a key of the index, and it gives a node.
2. The word "runs" is a relation.
3. So the question becomes: which edges reach this node with the relation `runs`? That is one more key. It gives one edge: `fatouma | runs | the spice stall`.
4. The answer is that edge, said as a sentence, with its line.

The program searched its index a few times. It read the file once, when it started, and it did not read one line of it again for the question. This is true with eighteen facts, and with a hundred thousand.

One detail. "The spice stall" contains the word "spice", and a folder could also have a product called spice. The program keeps the longest group of words that is a name. It does not count the shorter name inside it as a second name.

## A law is a path

Chapter 6 presented three laws. On the graph, each law is a way of moving from node to node.

Take the transitive law, with the question "What is part of Zindara Village?"

1. The program starts on the node of the village. It takes the edges that reach this node with `is-part-of`. There is one, from the market.
2. It moves to the market, and does the same. There are three edges, from the three stalls.
3. It moves to each stall, finds no edge, and stops.

The four edges that it followed are the answer, in the order in which it followed them.

The program remembers the nodes that it has visited. Suppose a knowledge file where river A flows into river B, B into C, and C back into A. That is a circle. The program goes round it once, and stops.

The symmetric law changes one thing. At each node, the program takes both the edges that leave it and the edges that reach it.

The unique law is checked earlier, when the graph is built. If two edges leave one node with a unique relation, that is the contradiction that chapter 6 showed, and the folder is refused.

So applying a law takes the time of its path: the edges that are followed, and one search in the index at each node.

## The measures

How fast is it? The measure uses a larger knowledge file: a list of products, each with a price, a shelf and a keeper. The first file has {{n:graph.large.facts}} facts, and the second has {{n:graph.huge.facts}}.

| What was measured | {{n:graph.large.facts}} facts | {{n:graph.huge.facts}} facts |
|---|---|---|
| Checking the folder and building the graph | {{n:graph.large.judge.seconds}} s | {{n:graph.huge.judge.seconds}} s |
| One question, from the start of the program to its answer | {{n:graph.large.question.seconds}} s | {{n:graph.huge.question.seconds}} s |

The second line is the full cost of one question typed as a command: the program starts, reads the folder, builds the graph, answers, and ends. Aicha can also stay open, on a page where a person types questions in a web browser. Chapter 24 shows that page. There the graph is built once, and each question takes only the time of its searches in the index.

These times were measured on {{n:measures.day}}, on {{n:measures.machine}}, with the runtime, the small program that runs Aicha, in the version of that day, {{n:measures.runtime.version}}.

And the index is fast to fill: {{n:index.insertions}} keys go into it in {{n:index.milliseconds}} milliseconds.

## What I chose not to do

**I refused the list.** The simplest program would keep the facts in a list, and read the whole list at each question. Here is what that way costs. With {{n:graph.large.facts}} facts, it took {{n:graph.large.before.judge.seconds}} seconds to check the folder, and {{n:graph.large.before.question.seconds}} seconds to answer one question. With the graph, the two figures are {{n:graph.large.judge.seconds}} and {{n:graph.large.question.seconds}}.

**I refused a database for the graph.** The graph is kept in the computer's memory, and it is built again from the text each time the program starts. So an organisation has no extra program to install, and no second copy of its knowledge that could differ from the first. It has one folder to save.

**I refused to find a fact by resemblance.** A node is found by its name, which is a key. The result is the node, or nothing. No fact is returned because it looks like the question.

**I refused a graph that the owner cannot see.** The command `graph` prints the relations with their laws, and any node with its edges. What the program answers from is on the screen, in the organisation's own words.

## The tests behind this chapter

A guard is a small program that tests Aicha. One guard tests the graph. It builds a small knowledge, and verifies its nodes, its edges and its relations one by one. It verifies each law as a path. Then it builds the knowledge file of {{n:graph.large.facts}} facts, asks two hundred questions, and verifies that each one is answered from its own edge.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are three of them.

1. An edge is not recorded for the node that it reaches.
2. A law is not found on the graph.
3. The index stops growing while the knowledge grows.

A guard noticed each one.

## Where the usual way is better

The two usual ways do three things better.

| | The usual way | Aicha |
|---|---|---|
| Questions | A database for graphs answers a question such as "the three cheapest products sold by a stall next to the well": it uses several relations, it compares prices, and it puts the results in order. | It answers a question that names things and one relation, with one law. |
| Size | Its graphs hold billions of edges, on many computers. | The largest file of this chapter holds {{n:graph.huge.facts}} facts, on one laptop. |
| Text that nobody prepared | A vector finds a paragraph that says the thing in other words. | A node is found by a name that the folder contains, or by a word that the owner listed. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| Weight | The graph needs no extra program and no second copy. |
| Exactness | A search in the index gives the node, or nothing. |
| Proof | The proof of an answer is the edges that were followed. |

## What is built, what is designed

The knowledge is a graph, and every answer that comes from a fact is found by following its edges.

One thing is designed, which means that its plan is written and that it is not built: a question that needs two relations, answered by joining two paths at one node. The last exercise below shows such a question.

## Try it yourself

Here is the node of the village. One edge reaches it, and no edge leaves it.

::: plate For you: the node where a path begins
```aicha
> aicha graph samples/market "zindara village"
The knowledge compiles into a graph: 16 nodes, 18 edges, 8 relations, 4 laws.
node 2: zindara village
  reaches  the market | is-part-of | zindara village   (knowledge/market.zknw, line 10)
exit: 0
```
In words: The program shows the node of the village: one edge reaches it, from the market.
:::

Follow by hand the path of "What is part of Zindara Village?", with the file of chapter 5 open. Start on node 2. Which edges do you take, in which order, and where do you stop? You should follow four edges and visit five nodes.

Now do the same for a question on which the program does not conclude: "Is the well part of the market?" Start on the well. The question asks what the well is part of, so this time you take the edges that leave the well. With `is-part-of`, which edges leave it? None. The path ends where it began. That is why chapter 6 got the answer "I have no fact that says so".

Last, ask for the keeper of the stall that sells ginger. Before you read the answer, say how many relations this question needs.

::: plate For you: a question that needs two paths
```aicha
> aicha ask samples/market "Who runs the stall that sells ginger?"
Kadi · market
Q: Who runs the stall that sells ginger?
A: The spice stall sells ginger.
why:
  - the spice stall | sells | ginger   (knowledge/market.zknw, line 17)
not read: 'stall'
step: partial
exit: 0
```
In words: The agent is asked who runs the stall that sells ginger. It gives the stall that sells ginger, says which word it did not read, and marks the answer as partial.
:::

The question needs two relations: `sells`, then `runs`. The program followed the first one. It found ginger, followed the edge of `sells`, and stopped on the spice stall. It did not go on with `runs`.

The answer says so. The word after `step:` is `partial`. And the line `not read:` shows the word "stall": the program did not understand "the stall that", the words that join the two halves of the question. You now have the name of the stall, and you can ask the second question yourself. Joining the two paths is what is designed.

The next chapter looks at the same knowledge from the side of the people who ask: the words that they use, and what it means for an organisation to decide their meaning in advance.
