---
id: the-graph-answers
part: 2
number: 8
title: The graph answers
subject: graph
stage:
  built: "the knowledge as a graph: a node for each name, an edge for each fact with its relation, its file and its line; an index written in the program that finds a node, an edge or a law in one lookup; the two commands that show the graph; the measures of this page"
  designed: "two walks joined on a node, for a question that crosses two relations"
  next: "an organisation's knowledge of a million facts, measured on its own machine"
status: draft
research: research/ch8.md
---

The graph is what the program answers from: a node for each name of the knowledge, and an edge for each fact. In this chapter I open it. I show what a node holds and what an edge holds, how a question finds its node without reading a line of text, and how a law becomes a walk from node to node. I give the measures on files of {{n:graph.large.facts}} and {{n:graph.huge.facts}} facts, and I end on a walk for you to do by hand.

## What is usually done

The AI industry has two ways to hold what an organisation knows for an agent. The first is the one most agents use: the documents are cut into pieces, each piece becomes a vector, a list of numbers, and a question is answered from the pieces whose vectors lie closest to its own. The second is the knowledge graph: names as nodes, facts as edges, kept in a graph database with a query language of its own, and served by a team that knows both.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**Every fact is an edge, every name is a node, and a question is answered by lookups and walks on the graph, never by reading the text again.**

The definition of the first chapter already said it: knowledge is "the modeling of information in GRAPH-BASED form". On 29 November 2026 I held the program to it, as typed: "Aicha must deal with the graph that reprsents that knwoledge and do all of it's work nativel as we made it on the graph module in Softanza!!!"

## Nodes and edges

Ask the program for one node of the market.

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

The bakery is node 3: the third name the file wrote. A node is a name and a number, and nothing more. Everything known about the bakery is in the edges.

An edge is a fact. It leaves its subject and reaches its object, it bears its relation as a label, and it keeps the file and the line it was read from. Two edges leave the bakery: it is part of the market, it is next to the well. Two reach it: Amina runs it, the spice stall is next to it. Four edges, four lines of the file, and nothing of the bakery lies anywhere else.

That is the whole structure. The sixteen names of the market are sixteen nodes, and the eighteen facts are eighteen edges. A value such as `7 in the morning` is a node too, with one edge reaching it.

## One lookup

A graph on paper is a drawing. In a program it is useful only if a node and its edges are found at once, however large the file. The program keeps an index for that: a table in which a key leads straight to what it names.

The keys are few. A name leads to its node. A node and a relation lead to the edges that leave that node under that relation, and to the edges that reach it. A fact, written as its three parts, leads to its edge. A relation leads to its edges, and to its laws. A fact leads to its sources.

Follow one question through it. "Who runs the spice stall?" The program takes the words of the question, and looks up each run of consecutive words as a possible name: "the spice stall" is a key of the index, and it leads to a node. The word "runs" is a relation. So the question is: the edges that reach this node under `runs`. That is one more key, and it leads to one edge: `fatouma | runs | the spice stall`. The answer is that edge, said as a sentence, with its line.

A handful of lookups. The file was read once, when the program started, and not one line of it was read again for the question. The same is true with eighteen facts and with a hundred thousand.

A name inside a longer name is one name. "The spice stall" holds the word "spice", and a folder may also have a product called spice. The program keeps the longest run of words that is a name, and does not count the shorter one inside it as a second find.

## A law is a walk

The last chapter's laws are movements on this structure.

A transitive question is a walk. "What is part of Zindara Village?" starts at the node of the village and takes the edges that reach it under `is-part-of`: one edge, from the market. It then stands on the market and takes the edges that reach it under the same relation: three edges, from the three stalls. It stands on each stall, finds no edge, and stops. The four edges it crossed are the answer, in the order it crossed them.

The walk remembers the nodes it has stood on. A knowledge in which river a flows to river b, b to c and c back to a is a circle, and the walk ends after one turn.

A symmetric relation changes one thing: at each node, the walk takes the edges that leave it and the edges that reach it. A unique relation is checked when the graph is built: a node from which two edges leave under that relation is the contradiction of the last chapter.

So a law costs what its walk costs: the edges it crosses, and one lookup at each node.

## The measures

The measure uses a register of {{n:graph.large.facts}} facts: products with a price, a shelf and a keeper each. Then one of {{n:graph.huge.facts}}.

| What was measured | {{n:graph.large.facts}} facts | {{n:graph.huge.facts}} facts |
|---|---|---|
| the folder judged and the graph built | {{n:graph.large.judge.seconds}} s | {{n:graph.huge.judge.seconds}} s |
| one question, from the start of the program to its answer | {{n:graph.large.question.seconds}} s | {{n:graph.huge.question.seconds}} s |

The second line is the whole cost of a question at the command line: the program starts, reads the folder, builds the graph, answers and ends. On the chat page the graph is built once and stays, and a question costs its lookups.

Measured on {{n:measures.day}}, on {{n:measures.machine}}, with the runtime at version {{n:runtime.version}}.

The index is a table of buckets written in the program itself, in Haro. A key is turned into a number, the number names a bucket, and the bucket holds the few keys that share it. When the table fills, it is made four times larger. {{n:index.insertions}} keys go into it in {{n:index.milliseconds}} milliseconds.

## What I refused

**I refused the list.** The first version of this program kept its facts in a list and read the list from its first fact to its last at each question. It answered rightly, and on {{n:graph.large.facts}} facts it took {{n:graph.large.before.judge.seconds}} seconds to judge the folder and {{n:graph.large.before.question.seconds}} to answer one question. I read that, and wrote the sentence quoted under the principle. The graph was built the same day, and the two figures became {{n:graph.large.judge.seconds}} and {{n:graph.large.question.seconds}}.

**I refused a database for the graph.** The graph lives in the program's memory and is built from the text at each start. An organisation has no server to install, no second copy of its knowledge to keep in step with the first, and nothing to back up but a folder.

**I refused closeness as a way to find a fact.** A node is found by its name, which is a key, and the lookup has two outcomes: the node, or nothing. No fact is returned because it resembles the question.

**I refused a graph the owner cannot see.** The two commands of this chapter print the relations with their laws, and any node with its edges. What the program answers from is on the screen, in the organisation's own words.

## How this chapter is checked

The graph has a guard of its own. It builds a small knowledge and asserts the nodes, the edges and the relations one by one. It asserts the edges that leave and reach a node, each law as a walk, and the index under keys that collide. Then it builds the register of {{n:graph.large.facts}} facts, asks two hundred questions on it, and asserts that each is answered from its own edge.

The deliberate faults break the graph where it matters: an edge is not indexed by the node it reaches, a law is not found on the graph, the index does not grow, a second edge of a unique relation is accepted when it comes after the first. Each was noticed.

The plates of this page were run against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in queries. A graph database answers a question that joins five relations, filters on a number and sorts the result, in a language made for it. The program answers a question that names things and one relation, along one law.

The AI industry is ahead in size. Its graphs hold billions of edges across many machines. The register of this chapter holds {{n:graph.huge.facts}} on one laptop.

The AI industry is ahead in text nobody structured. A vector finds a paragraph that says the thing in other words. A node is found by a name that the folder holds, or by a word of the lexicon.

Aicha is ahead in the weight: the graph needs no server and no second copy. It is ahead in exactness, since a lookup finds the node or nothing. And it is ahead in the proof, which is the edges crossed.

## What is built, what is designed

The knowledge is a graph, and every answer of this book is a set of lookups and walks on it. At the command line the graph is built for each question, in the times of the table above. On the chat page it is built once and kept for the whole conversation. Two walks joined on a node are designed.

## Try it yourself

Here is the node of the village. One edge reaches it and none leaves it.

::: plate For you: the node where a walk begins
```aicha
> aicha graph samples/market "zindara village"
The knowledge compiles into a graph: 16 nodes, 18 edges, 8 relations, 4 laws.
node 2: zindara village
  reaches  the market | is-part-of | zindara village   (knowledge/market.zknw, line 10)
exit: 0
```
In words: The program shows the node of the village: one edge reaches it, from the market.
:::

Do the walk of "What is part of Zindara Village?" by hand, with the file of chapter 5 open. Start on node 2. Which edges do you take, in which order, and where do you stop? You should cross four edges and stand on five nodes.

Now the same walk for a question the program refuses to conclude: "Is the well part of the market?" Start on the well. Under `is-part-of`, which edges leave it? None. The walk ends where it began, and the answer of chapter 6 is the honest report of an empty walk.

One thing here is unfinished, and the program shows it itself. Ask for the keeper of the stall that sells ginger.

::: plate For you: a question that needs two walks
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

One walk out of two. The program found ginger, crossed the edge under `sells`, and stopped on the spice stall. The question wanted a second walk from there, under `runs`. The answer is honest: it is marked partial, it prints the word left unread, and the person now has the name to ask the second question with. Joining two walks on a node is the next step on this structure, and it is designed.

The next chapter looks at the same graph from the side of the people who ask: the words they use, and what it means for an organisation to have fixed their meaning in advance.
