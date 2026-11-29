---
number: 13
title: Make your own
status: draft
---

This last chapter is a path. It takes an owner from an empty folder to an assistant a house can rely on, in the order that experience suggests. Each step is small, and after each one she works.

## 1. Say who she is

Write `aicha.zpia`. Spend most of the time on two lines: `coverage`, one honest sentence on what she answers about, and `refuses`, the three or four things people will ask that she must decline. Writing the refusals first is the best design exercise in the whole folder: it is where an owner decides what kind of help this is.

## 2. Write twenty facts

Open `knowledge/<name>.zknw` and write what a new employee would need on the first day. Who is in charge of what. What is where. What costs what. When things open.

Write relations as you would say them: `is-in-charge-of`, `opens-at`, `costs`. Keep one way of naming each thing. Then give the laws: which relations chain, which read from both sides, which hold one value.

Run `aicha check`. Read each refusal; each one names its line.

## 3. Ask her, and write down what she must say

Ask the ten questions people really ask. For each good answer, put the question and the answer in `goldens/`. For each "I have no fact", decide: is it a fact to add, a word people use, or truly outside?

This is the loop the whole folder grows by, and it never ends: **a question, her answer, one line added.**

## 4. Add the words people use

Whenever a person's wording was not read, add a line to `lexicon/says.txt`. Synonyms, the other forms of a verb, the name everyone actually uses for the back room. Five to twenty lines cover most of a small house.

## 5. Give her the house's papers

Put the rules, the notice, the page for newcomers in `texts/`, as plain text with headings. She will quote them, with their place. Read each file once with her eyes: is every paragraph a passage that can stand alone?

## 6. Let people tell her things

Write one act in `dialogues/`, for the thing people most often need noted. Choose the kinds of slot with care: `one of` when the choices are few, `known` when her facts list them, `number` for a figure, `amount` for a figure with its unit. Read the sentence of the sheet aloud; it is what a person agrees to.

Look at `memory/told.zknw` each week. What she was told and still holds true belongs in the house's knowledge; move it there.

## 7. Open the page

`aicha serve <folder> as <your name>`. Use it on a phone-sized window. Give it to one colleague and watch without helping. What they type that she does not read is your next ten lines of `says.txt`.

## 8. Only then, a model

If people keep finding wordings you could not list, write them in `goldens/intents.txt` with what each means, name a small local model in `models/use.txt`, and run `aicha court`. If the court upholds it, she will use it for the lines nothing else reads, and say so each time. If it refuses, you have lost nothing and you have a written list of how people speak.

## 9. A voice, where hands are busy

Name a speech model, write the house's names in `lexicon/words.txt`, and try the Speak button. Listen to her answers. The names are where hearing fails first; the list is the remedy.

## What to resist

**Resist the wide folder.** An assistant for the market that also knows the bus timetable and the school calendar reads every question three ways. Make three folders and let her head choose.

**Resist facts you cannot keep true.** A price that changes daily belongs in her memory, told to her each morning by an act, with its date. The house's knowledge is for what the house decides.

**Resist the model as a first step.** Each line of `says.txt` is free, exact and yours. The model is for what remains.

**Resist silence about limits.** Her "outside my domain" is a service to the person asking. A folder whose assistant always has something to say is a folder nobody can trust.

## What you have at the end

A folder that a person can read from top to bottom in an hour. Every answer she gives can be traced to one of its lines. Every change to it can be checked by the questions it must still answer. It runs on the machine it sits on, with nothing sent anywhere, and it will run the same in five years, because it is text and a small program.

That is the claim of this book, stated once and plainly: for the knowledge a house owns, an assistant can be **written**. Written things can be read, corrected, tested and kept. A model has its place in such an assistant, at the far end, behind a court, naming one letter.

## Where it stands

**Built.** Every step of this chapter runs today, on the folders that ship with her.

**Designed.** A first-folder assistant: she asks an owner ten questions and writes the folder's first files, each line shown before it is kept.

**Next.** The folders that readers of this book will write, and the questions those folders will put to her design.
