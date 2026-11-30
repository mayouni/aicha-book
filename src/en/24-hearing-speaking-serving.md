---
id: hearing-speaking-serving
part: 6
number: 24
title: "Hearing, reading, speaking, serving"
subject: hearing
stage:
  built: "an ear: a speech model on the organisation's machine turns a recording into a line, which is shown before it is answered; the folder's own names given to the ear first; an eye: the machine's own reader turns a picture of text into a line, shown the same way; a voice of the machine that says an answer into a sound file; a chat page with a line to type, a button to speak and a button to listen, served on the machine's own address"
  designed: "the page's own words in the folder's language; a voice chosen and judged by the people who will hear it"
  next: "a named person who speaks to the agent, listens to it, and says what they heard"
status: draft
research: research/ch24.md
---

Hearing is the first of four ways this chapter gives the agent to meet a person without a keyboard and a command line. The second is reading a picture, the third is speaking, and the fourth is a page. I show a recording turned into a question and answered. I show what the folder gives the ear so that it hears the organisation's own names. I show a note in a picture, read the same way. I describe the page a person uses, and what it does with a spoken line before anything is sent. And I say plainly what an instrument can report of all this, and what only a person can.

## What is usually done

The AI industry's assistants speak and listen through services. A recording of the person's voice goes to another company's machines, which return the words, and the answer comes back as sound the same way. The quality is high in the languages with much recorded speech. In the others it falls, and names of people, of places and of products are where it falls first.

Models that hear and speak on one machine now exist, small enough to run without a graphics card.

What this section describes is well known to people who build software. I give it as I know it, and I name no dated source for it.

## The principle

**What the agent hears, or reads in a picture, is shown as text before it is answered; what it says aloud is the sentence it would have printed; and the page it serves on the machine's own address answers as the keyboard does.**

The ear, the eye and the voice are three more doors into the same agent. Nothing that passes through them skips a step of the earlier chapters: a line that was heard or read in a picture is read by the rules of chapter 12, answered in the order of chapter 15, and an act that it starts waits for the yes of chapter 18.

## An ear on the machine

The depot's folder names a speech model beside its language model.

```file samples/depot/models/use.txt 5-6
```

The model is a file on the organisation's disk, as chapter 21 required. The command below gives the agent a recording in place of a typed line.

::: plate A recording, heard and answered
```aicha needs=ear
> aicha hear samples/depot guards/recordings/q1.wav
heard: Who keeps the paint shelf?
Awa · depot
Q: Who keeps the paint shelf?
A: Salif keeps the paint shelf.
why:
  - salif | keeps | the paint shelf   (knowledge/depot.zknw, line 12)
step: knowledge
exit: 0
```
In words: The depot's agent is given a recording of a spoken question. It prints what it heard, "Who keeps the paint shelf?", then answers that question as it answers a typed one.
:::

Heard! The first line is the ear's whole work: `heard:` and the words. Everything after it is the agent you know. The question is printed again under `Q`, so that the answer is tied to the words that were understood and not to the sound.

That order is the principle of the chapter. The ear's reading is a claim, and it is put in front of the person before anything rests on it.

## The organisation's names, first

A speech model hears "Tamba Depot" as it hears any sound: by what is likely. A name it has never met comes out as the nearest common words. So the folder gives the ear a short list.

```file samples/depot/lexicon/words.txt 2-5
```

Four names: the three keepers and the depot. The ear is given these before it listens, and they tilt its hearing toward the organisation.

::: plate A name of the organisation, heard as written
```aicha needs=ear
> aicha hear samples/depot guards/recordings/q5.wav
heard: When does Tamba Depot open?
Awa · depot
Q: When does Tamba Depot open?
A: Tamba depot opens at 8 in the morning.
why:
  - tamba depot | opens-at | 8 in the morning   (knowledge/depot.zknw, line 27)
step: knowledge
exit: 0
```
In words: The agent is given a recording that asks when Tamba Depot opens. It hears the name as the folder writes it, and answers with the opening hour.
:::

The list has a cost, and the check states it. A list given to the ear is read by the speech model each time it listens. Measured on the library's hearing, a list of eighty-two bytes makes a hearing 1.41 times as long, and one of five hundred and fifteen bytes 2.92 times. A folder whose list passes eighty-two bytes gets a notice that says so, with those two figures. The names that the ear most needs are few: the ones no dictionary holds.

## What the ear was measured on

{{n:ear.recordings}} recordings of questions were made for the depot and for the French market, and the ear was {{n:ear.model}}. It heard {{n:ear.exact}} of the {{n:ear.recordings}} word for word, in about {{n:ear.seconds}} seconds each, on {{n:measures.machine}}.

The size of that figure must be said. The recordings were spoken by a voice of the machine, a synthetic one, in a quiet file. The figure says that the path works, from a sound file to an answer. How the agent hears the people of an organisation, in their rooms and with their accents, is a measure that belongs to the organisation.

## An eye on the machine

A question does not always come as a sound. It comes as a note left on a counter, a label, a line of a form held up to a camera. The French market's folder names a reader of pictures beside its ear.

```file samples/marche/models/use.txt 3-4
```

One word, `platform`: the reader is the one the machine already has. Nothing is downloaded for it, and the picture stays on the organisation's disk. The command below gives the agent a picture in place of a typed line.

::: plate A note in a picture, read and answered
```aicha needs=eye
> aicha read samples/marche guards/pictures/note-fr.png
read: Combien coûte le pain ?
Aïcha · marché
Q: Combien coûte le pain ?
A: Le pain coûte 150 francs.
why:
  - le pain | coûte | 150 francs   (knowledge/marche.zknw, ligne 21; source: l'ardoise d'Amina)
step: knowledge
exit: 0
```
In words: The French market's agent is given a picture of a note. It prints the line it read, "Combien coûte le pain ?", then answers that question as it answers a typed one: bread costs 150 francs, with the fact, its line and its source.
:::

Read! The first line is the eye's whole work, as `heard:` was the ear's: `read:` and the words. Everything after it is the agent of the earlier chapters. The reader is asked in the folder's own language, French here, and it holds the languages that the machine's owner installed.

A folder that names no reader reads nothing, and its refusal says which line would give it one.

::: plate A folder with no eye
```aicha
> aicha read samples/market guards/pictures/note-fr.png
Nothing was read: the folder names no reader of pictures (models/use.txt, a line 'eye: platform').
exit: 2
```
In words: The English market's folder names no reader of pictures. Given the same picture, the agent reads nothing, names the file and the line that would give it a reader, and the run ends with exit code 2.
:::

The same form of sentence refuses a picture that is not there, a file that is no picture, and a file too heavy to be a note. On this desk, reading the note took {{n:eye.milliseconds}} milliseconds.

The library measured the machine's reader before the agent used it: {{n:stack.reading.platform}} on {{n:stack.reading.platform.pages}} pages of printed text, on {{n:stack.reading.day}}. A note of one line is the easy case of that measure, and a page of a form is the hard one.

## A voice of the machine

In the other direction, the agent can say its answer. It uses a voice that the machine already has, chosen by the folder's language or by a name the folder gives, and writes the sentence into a sound file.

What is said is what would have been printed, with one care. An answer on the page has its reason under it: the fact, the file, the line. Read aloud, a file path is noise. So the voice says the sentence and leaves the line number to the page, where the person who wants it can look.

A voice is the part of an agent that a person judges in a second, and no figure of mine stands in for that second.

## A page of its own

The third door is the one most people will use. One command makes the agent serve a page on the machine's own address, as chapter 21 described, and a browser on that machine opens it.

The page is a conversation. The agent's turns are on one side, each with the name its owner gave it and the hour. Under an answer stands its source: the fact, where it is written, and who said so. A refusal is drawn differently from an answer, so that the eye knows before the reading. The list of what the agent does not do is one touch away, in the owner's words.

An act shows what the yes will write, as a sheet of facts, before the two buttons that answer it. After a yes, the page offers the way back.

A person may speak. The page records the line, hands it to the agent's ear, and puts what was heard into the place where a line is typed. It does not send it. The person reads the words, corrects a name if the ear missed it, and sends. Nothing a person said is acted on as heard.

And a person may listen: each answer has a control that says it aloud, in the browser's own voice.

This page is the one that Zayn's verifier judged in chapter 20. Its declaration holds that a spoken line is a proposal, which commits nothing until the person accepts it, and that is what the last paragraph but one describes.

## What I refused

**I refused to act on a sound, or on a picture.** A line that was heard or read in a picture is shown first, at the command line and on the page. The ear and the eye propose, like the model of chapter 15, and a person or the reading rules dispose.

**I refused the ear and the eye in the cloud.** A recording of a person's voice in an organisation is among the most personal data that organisation holds, and a photographed document is close behind. The speech model is a file on its disk, and the reader is the machine's own.

**I refused the long word list.** Every name added slows every hearing. The check counts the bytes and prints the cost.

**I refused to call any of this finished on a figure.** Fourteen of fifteen is a count of files. Whether a clerk at a counter is understood, and whether the voice is one they would listen to, are questions for a person.

## How this chapter is checked

The ear is held by a guard that works with no speech model on the machine: a recording that is not there, a file that is no sound file, a recording at another rate or on two channels, each with the sentence that says what the ear takes. A second guard loads the real model and hears the real recordings.

The deliberate faults break the path: a file that is not a sound file is taken, a recording at another rate is taken, a folder that names no ear hears all the same, the long word list's cost is not said. Each was noticed.

The eye has a guard of its own, which works with no reader on the machine: a folder that names no eye, a picture that is not there, a file that is no picture, a picture too heavy, each with its sentence, and the path from a read line to an answer. Its deliberate faults were noticed too: a folder with no eye reads all the same, a file that is no picture is taken, the line that was read is hidden.

The plates of this page were run with {{n:ear.model}} on {{n:measures.day}}, against the program at commit {{n:pin.short}}.

## Where the usual way is better

The AI industry is ahead in hearing people. Its services were trained on years of human speech, in rooms and streets, and hear through noise and accent. The ear of this chapter was measured on fifteen clean recordings of a synthetic voice.

The AI industry is ahead in reading. Its services read handwriting, tables and whole pages, in a hundred scripts. The eye of this chapter reads lines of printed text, in the languages the machine's reader holds.

The AI industry is ahead in the voice. Its speech sounds like a person and carries feeling. The agent uses a voice the machine came with.

The AI industry is ahead in the conversation without turns: a person interrupts, and the assistant stops. The page of this chapter takes one line at a time.

Aicha is ahead in where the sound goes, which is nowhere. It is ahead in the names of the organisation, given to the ear in a file. And it is ahead in the pause between hearing and acting, in which the person sees what was heard.

## What is built, what is designed

The agent hears, reads a picture, speaks and serves a page, on the organisation's machine, and each of the four passes through every step of the earlier chapters. The instruments have reported what instruments can: a recording becomes the right line, a picture of a note becomes the right line, a sentence becomes a sound file, the page's declaration is judged clean. A named person who speaks to the agent and listens to it is the next court, and its verdict will be printed here in their words.

## Try it yourself

Here is the list the French market gives its ear, and a question for it.

```file samples/marche/lexicon/words.txt
```

Three names. The market's knowledge holds fourteen. Why these three, and not "la boulangerie" or "le gingembre"?

Because a speech model for French already knows the words of French. "Boulangerie" is in every recording it learned from. "Zindara" is in none. The list is for the names that exist only in this organisation: a village, two people. Write the list for the organisation you chose in the last chapter, and keep it under eighty-two bytes. Which names of yours would a stranger misspell on hearing them?

The unfinished part is the largest of this book, and I will not dress it. Everything in this chapter was checked by programs, and this chapter is about the two senses that programs do not have. The recordings were heard by a model, and the page was judged as a declaration. The court this chapter still owes is a person who sits at the page, says a line aloud, and tells me whether the agent heard them and whether they would listen to its voice. Read this chapter as the report of the instruments, which is what it is.

The next part is about adoption: how Aicha is taken on the day you build, and on the day your product runs.
