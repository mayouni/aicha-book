---
id: glossary
appendix: D
number: 104
title: Glossary
subject: glossary
status: draft
---

This glossary gives the words of the book in alphabetical order, each in one or two sentences, with the chapter that explains it. Four words have more than one use in this book: commit, court, engine and fleet. The glossary gives each use.

| The word | What it means in this book | Chapter |
|---|---|---|
| **act** | Something that the agent does and that changes what it knows, such as noting a price. The agent asks for what is missing, says back what it will write, and writes after a yes. | 18 |
| **agent** | A program that answers and acts for someone. In this book, an agent is one program and one folder. | 1 |
| **agent's file** | The file that says who an agent is: its name, what it covers, whether its acts can be undone, and what it does not do. | 3 and 19 |
| **AI model** | A program that learned its behaviour from a very large amount of text. Nobody wrote that behaviour line by line. | 2 |
| **charter** | A file in which the owner writes, for the people of the organisation, what they never want from their agent: for example, "never sets a price". The program keeps it with the folder. | 3 |
| **check** | The command that examines every entry of a folder, before any question, and that accepts or refuses the folder. | 3 |
| **command** | A line that a person types in the command window, and that makes the program do one thing. | 1 |
| **command window** | The window of Windows in which commands are typed. | 1 |
| **commit** | It has two uses. In chapter 32, to commit is to make a change that stays: a price written, a payment sent. In chapter 35, a commit is one recorded change in a repository. | 32 and 35 |
| **compilation** | The work of the command `compile`: it examines the folder, builds the graph, and asks the golden questions. | 7 |
| **control** | What a person touches on a screen to answer: a button, a list, a field. | 24 |
| **court** | It has three uses. In Aicha, the command `court` tests a small AI model on the test sentences of a folder, and admits the model or not. In the Softanza library, the court is the part that judges the plan of an agent before anything is done. In the robot's project of chapter 33, the court is the program that judges the text of a mission. | 16, 32 and 33 |
| **data** | An answer given to a program as one line: the step, the sentence, each fact with its place and its source, and the words that were not read. | 31 |
| **deliberate fault** | A small change that breaks a copy of the program on purpose, to see whether a guard notices. | 36 |
| **dialogue** | The file that says how an act goes: the words that begin it, its questions, what the agent says back, and what it writes. The skill of the same act is another file, which declares that the act exists. | 18 |
| **domain** | The subject that an agent knows: the market, the depot, the school. | 5 |
| **Domain Language Model** | The written language of one organisation: its names, its relations, the words of its people, the sentences of its agent. It is not an AI model. | 11 |
| **door** | A small program of the Softanza library, made for AI agents: it finds a definition, lists what a class can do, and runs an example. | 27 |
| **ear** | The speech model that turns a recording into a sentence. A speech model is an AI model that turns sound into text. | 25 |
| **edge** | A fact, seen in the graph: it joins two names. | 8 |
| **engine** | It has two uses. In chapter 14, an engine is a method that computes a part of an answer: for example, the method that follows the facts from one name to the next. In Appendix C, the engine of the Softanza library is the part through which the ear, the eye and the voice work. | 14 |
| **entry** | One of the twelve things that an agent's folder can contain: a file, or a folder of files. Appendix A lists the twelve. | 3 |
| **exit code** | The number that a command gives when it ends, printed in this book after the word `exit:`. In general, 0 means that all went well, 1 means that no answer was given or that two files disagree, and 2 means that the folder or the command is refused. Appendix B gives the numbers of each command. | 1, 7 and 27 |
| **eye** | What reads the text of a picture, such as the photograph of a note: a program that the computer already has. | 25 |
| **fact** | A sentence of three parts: a name, a relation, and a name or a value. | 5 |
| **fleet** | It has two uses. In this book, a fleet is a group of agents that work for one product. In the Foundry, a fleet is the agents of one pack at work. | 32 |
| **folder** | Everything that an agent is: up to twelve entries of plain text. Two of them are required: the agent's file and the knowledge. | 3 |
| **Foundry** | A tool of Softanza that delivers a group of agents, watches them while they work, and keeps a record of what they did. | 32 |
| **golden question** | A question that the owner wrote in advance, with the exact answer that it must get. | 7 |
| **governed actor** | In the Softanza library, the one who commits a plan: a person, or a program that a person chose. An AI model never has that power. | 32 |
| **graph** | The knowledge seen as points and lines: each name is a point, and each fact joins two names. | 8 |
| **guard** | A small program that tests Aicha: it asks the agent something, and it compares the result with what was written. | 36 |
| **harness** | The rules and the files that hold together the work of one programmer and many sessions of AI agents on one product, each handover written in a file. Softanza has one, named Takamba. | 26 and 30 |
| **head** | The part of Aicha that chooses, among several folders, the one that answers: each folder receives points for the names and the relations of the question that it knows, and the folder with the most points answers. | 17 |
| **interface** | What a person sees and touches to use a program: its screens, its buttons, its fields. | 24 |
| **knowledge** | What an organisation holds to be true, written as facts, with the laws on its relations and the sources of its facts. | 5 |
| **law** | A rule on a relation. There are three: `transitive` (a part of a part is a part of the whole), `symmetric` (what is true in one direction is true in the other), and `unique` (a thing has this relation one time only). | 6 |
| **lexicon** | The files of the words that people use, each given as a name or a relation of the knowledge. | 9 and 12 |
| **memory** | What the agent was told: one fact for each yes, with the name of the person and the hour. | 18 |
| **name** | A thing, a place or a person that the facts speak about: the bakery, ginger, Fatouma. | 5 |
| **node** | A name, seen in the graph. | 8 |
| **notice** | Something true that the check tells the owner, and that refuses nothing. | 3 |
| **ontology** | The section of a knowledge file that gives each relation its law. | 6 |
| **owner** | The person of an organisation who writes the folder and who is responsible for the agent. | 3 |
| **pack** | In the Foundry, what is delivered: the agents, what each one may do, and how they work together, in one folder that bears a signature. | 32 |
| **passage** | A paragraph of a document of the organisation, quoted whole with its place. | 10 |
| **persona** | What people meet of the agent: the name that they read, the greeting, and the sentences that the agent says. | 3 |
| **place** | Where a fact is written: its file and its line. The agent prints it under every answer. | 1 |
| **plan** | In the Softanza library, the list of the steps that an agent wants to take, written so that a person can read it before anything is done. | 32 |
| **plate** | A run of the program that is printed in this book, in a frame with a number. Each one was run again when the book was produced. | 1 |
| **port** | A number that tells apart the programs of one computer that wait for requests. | 31 |
| **Programmatic Intelligence** | A way of making a computer answer: a program computes the answer from knowledge that a person wrote down. | 1 |
| **provenance** | The section of a knowledge file that gives the sources of the facts. | 5 |
| **refusal** | It is one of two things. An agent refuses when it says that it has no answer, and why. The check refuses a folder when it finds a fault, and it says what to write. | 1 and 3 |
| **relation** | The middle part of a fact, such as `costs`. A relation of several words is written with hyphens. | 5 |
| **repository** | A place where the files of a program are kept with their whole history. | 35 |
| **runtime** | The program that runs another program: here, the one file that runs Aicha. | 21 |
| **setting of the computer** | A name and a value that the computer keeps for its programs. On Windows it is called an environment variable. Appendix C lists the four that Aicha reads. | 31 |
| **skill** | A file that declares one act: what it covers, and whether it can be undone. | 19 |
| **small AI model** | An AI model that is small enough to run on an ordinary computer of the organisation. A folder can admit one, after a test. | 15 |
| **Softanza** | A set of tools for building software. Aicha is used without it, and each tool is taken on the day when it is needed. | 4 |
| **Softanza library** | One of the tools of Softanza: a collection of ready-made pieces of program. | 4 and 27 |
| **source** | Where the organisation took a fact from, such as a price board. The owner writes it in the knowledge, and the agent prints it with the fact. | 5 |
| **step** | One word that says how an answer was made. The program prints it under every answer. Appendix B lists the steps. | 1 |
| **test sentences** | The sentences on which the command `court` tests a small AI model. The program names their file `intents.txt`. | 16 |
| **transcript** | The record of every exchange, kept in the folder, one file for each day. | 21 and 32 |
| **value** | The last part of a fact when it is not a name: a price, an hour, a number. | 5 |
| **verdict** | The result of a test or of a check: accepted or refused, admitted or not. | 16 |
| **voice** | What says an answer aloud: a voice of the computer itself. | 25 |
| **walk** | The way in which the program goes from one fact to the next, along a law: from "the bakery is part of the market" to "the market is part of the village". | 14 |
| **Wise Coding** | The practice of building with a program that asks for what it needs, and that refuses what it cannot accept: for example, the check refuses a folder and says which line to write. | 22 |
| **yes** | The word by which a person confirms an act. The agent writes a fact only after it. | 18 |
