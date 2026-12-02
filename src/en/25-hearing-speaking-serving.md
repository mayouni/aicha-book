---
id: hearing-speaking-serving
part: 6
number: 25
title: "Hearing, reading, speaking, serving"
subject: hearing
stage:
  built: "an ear: a speech model on the organisation's computer turns a recording into a sentence, which is shown before it is answered, and the folder gives the ear its own names first; an eye: the computer's own reader turns a picture of text into a sentence, shown in the same way; a voice of the computer, which says an answer into a sound file; a chat page with a place to type, a button to speak and a button to listen, given on the computer's own address"
  designed: "the words of the page in the language of the folder; a voice chosen and judged by the people who will hear it"
  next: "a named person who speaks to the agent, listens to it, and says what they heard"
status: draft
research: research/ch25.md
---

Hearing is the first of four ways in which Aicha, the AI agent of this book, meets a person through something else than a typed question. The second way is reading a picture, the third is speaking, and the fourth is a page in a web browser. In this chapter I show a recording that becomes a question and receives its answer. The program calls ear the speech model with which the agent hears, and eye the program with which it reads a picture, and I keep these two words. I show what a folder gives to the ear, so that it hears the names of the organisation. I show a note in a picture, read in the same way. I describe the page, and what it does with a spoken sentence before anything is sent. And I say what a program can verify in all this, and what only a person can judge.

## What is usually done

The AI industry is made of the companies and laboratories that build AI models and AI agents. An AI model is a program that learned its behaviour from a very large amount of text, or of sound. In this industry, an assistant hears and speaks through services. The recording of a person's voice goes to the computers of another company, which send back the words. The answer comes back as sound in the same way.

The quality is high in the languages that have many hours of recorded speech. In the other languages it is lower, and the names of people, of places and of products are the first words to be heard wrongly.

Models that hear and speak on one ordinary computer now exist.

## The principle of this chapter

**What the agent hears, or reads in a picture, is shown as text before it is answered; what it says aloud is the sentence that it would have printed; and the page that it gives, at an address that only this computer opens, answers as the agent answers a typed question.**

The computer's own address is an address that only this computer can open, in its web browser. Chapter 21 presented it.

Chapter 21 counted three ways to reach the agent: the command window, the page and the service. The ear, the eye and the voice add no way of that sort. They work inside the commands and inside the page, and nothing that comes through them skips a step. A sentence that was heard, or read in a picture, is read by the rules of chapter 12, which find names and relations in it. It is answered in the order of chapter 15: the facts first, and an AI model last. And an act that it begins waits for the yes of a person, as chapter 18 showed. An act is something that the agent does for the organisation, such as noting a price.

## An ear on the computer

The folder of this section is the depot, a shop of building materials whose agent is named Awa. A small file of the folder names a speech model: an AI model that turns a recorded voice into words.

```file samples/depot/models/use.txt 5-6
```

The first line is a comment: a line that the program does not read, written for a person who opens the file. It says where the program looks for the file of the model. The second, `ear:`, gives the name of the file of the speech model. This file is on the disk of the organisation, as chapter 21 required. The command `hear` gives the agent a recording in the place of a typed question.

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

Read it line by line. The first line, after the sign `>`, is what I typed: the name of the program, the command `hear`, the place of the depot's folder, and the place of a sound file, `q1.wav`, which contains a spoken question. This sound file is kept with the tests of the program.

The second line is the whole work of the ear: the word `heard:`, and the words that it understood. Everything after that line is the agent that you know. The line `Awa · depot` gives its name and its subject. The line `Q:` repeats the question, so that the answer is tied to the words that were understood, and not to the sound. The line `A:` is the answer, and under `why:` comes its fact, with its file and its line. The word `knowledge` after `step:` means that the answer was found in the facts, and `exit: 0` is a number for a program that uses Aicha: 0 means that all went well.

This order is the principle of the chapter. What the ear understood is a proposal. With the command `hear`, the words are printed above the answer, so you see what the answer rests on. On the page, which a later section shows, the words wait for the person before anything is sent.

## The names of the organisation, first

A speech model hears "Tamba Depot" as it hears any sound: it gives the words that are the most likely. A name that it never met becomes the nearest common words. So the folder gives the ear a short list of names.

```file samples/depot/lexicon/words.txt 2-5
```

The list has four names: the three keepers of the depot, and the depot itself. The ear receives them before it listens, so that it prefers these names when a sound is close to one of them.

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

The ear wrote "Tamba Depot" as the list writes it. In its answer, the agent says the name as the knowledge file writes it, in small letters.

What does the ear hear without the list? I removed the list from a copy of the folder, and I gave the copy the same recording. Here is what the program answered.

```
heard: When does TomBot Depot open?
Awa · depot
Q: When does TomBot Depot open?
A: I have no fact that answers this. Close to your words, I know 'tamba depot'.
not read: 'tombot' and 'depot'
step: no-fact
```

Without the list, the ear heard "TomBot Depot": two common sounds, in the place of a name that it never met. The agent then found no name in the question. The line `not read:` gives the words in which it recognised nothing: "depot" alone is not a name of the folder, only "tamba depot" is. So the agent could only offer the name that is close.

The list has a cost, and the command `check`, which examines a folder, says it. The speech model reads the list each time it listens, so a longer list makes each hearing longer.

| The size of the list | The time of one hearing |
|---|---|
| 82 bytes, which is about 82 letters | 1.41 times the time with no list |
| 515 bytes | 2.92 times |

A list longer than 82 bytes receives a notice. The notice gives these two measures, and it ends with the words "Keep it short." The names that the ear needs most are few: they are the names that no dictionary contains.

## What was measured for the ear

{{n:ear.recordings}} recordings of questions were made for the depot and for the French market. The speech model was {{n:ear.model}}. It heard {{n:ear.exact}} of the {{n:ear.recordings}} questions word for word, in about {{n:ear.seconds}} seconds for each one, on {{n:measures.machine}}.

Read this figure at its true size. The questions were spoken by a voice of the computer, which is an artificial voice, in a recording with no noise. So the figure says that the path works, from a sound file to an answer. How well the agent hears the people of an organisation, in their rooms and with their own way of speaking, is a measure that each organisation makes with its own people.

## An eye on the computer

A question does not always come as a sound. It can be a note left on a counter, a label, or one line of a form in front of a camera. Many computers contain a program that finds the letters in a picture. The folder of the French market names this reader.

```file samples/marche/models/use.txt 3-4
```

The first line is a comment in French: it says that the agent reads a picture with the reader of the computer itself. The second line, `eye: platform`, means the same thing: the word `platform` stands for the computer itself, with what it contains. So the reader is the one that the computer already has. Nothing is downloaded for it, and the picture stays on the disk of the organisation. The command `read` gives the agent a picture in the place of a typed question.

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

The second line is the whole work of the eye, as `heard:` was the whole work of the ear: the word `read:`, and the words of the note. They mean: how much does the bread cost? The agent of the French market, named Aïcha, answers in French that the bread costs 150 francs. In the lines of the run, "marché" means market, and "ligne" means line. Under `why:`, the source of the fact is "l'ardoise d'Amina", which means Amina's slate.

The agent tells the computer's program for pictures to look for French, the language of the folder. That program knows the languages that were added to the computer, in its settings.

A folder that names no reader reads nothing. The English market is such a folder.

::: plate A folder with no eye
```aicha
> aicha read samples/market guards/pictures/note-fr.png
Nothing was read: the folder names no reader of pictures (models/use.txt, a line 'eye: platform').
exit: 2
```
In words: The English market's folder names no reader of pictures. Given the same picture, the agent reads nothing, names the file and the line that would give it a reader, and the run ends with exit code 2.
:::

The agent refuses, and its refusal says what to write, and where: a line `eye: platform` in the file `models/use.txt`. The number `exit: 2` means that the command was refused. A sentence of the same form refuses a picture that does not exist, a file that is not a picture, and a file that is too large to be a note.

Reading this note took {{n:eye.milliseconds}} milliseconds on an ordinary laptop. A note of one line is the easy case for such a reader, and a whole page of a form is the hard case.

## A voice of the computer

In the other direction, the agent can say its answer. The command `say` receives a question and the name of a sound file.

```
> aicha say samples/market "Who runs the spice stall?" answer.wav
Kadi · market
Q: Who runs the spice stall?
A: Fatouma runs the spice stall.
why:
  - fatouma | runs | the spice stall   (knowledge/market.zknw, line 15)
step: knowledge
said: answer.wav (Microsoft Zira Desktop - English (United States))
```

The agent answers on the screen, as it always does. The last line is new: the word `said:`, the name of the sound file that it wrote, and between brackets the name of the voice. It is a voice that the computer already has. The agent chooses it by the language of the folder, or by a line `voice:` of the file `models/use.txt`.

For this answer, what is said is what is printed, with one difference. On the screen, an answer has its reason under it: the fact, the file and the line. Read aloud, the name of a file helps nobody. So the voice says the sentence, and it leaves the number of the line on the screen, where the person who wants it can look.

In a conversation, the agent also asks questions, as chapter 24 showed when a price is noted, and there the sentence to be heard differs more from the sentence on the screen. The command `turns` shows it. It starts a conversation with the agent in the command window, and it goes by turns: a turn is one line that the person types and the agent's answer to it. After each line, the command prints the answer as one line of data, which is the form of the answer that a page receives. A line of data begins with the sign `{` and ends with the sign `}`. Each part of it begins with its name between quotation marks and a colon, and chapter 24 calls this name a label. Three parts give the agent's sentence, in three forms: `words`, for a place that shows text alone, such as the command window; `short`, for a page that draws the names to choose as buttons; and `spoken`, the sentence to be heard, for a person who listens.

The words `as Fatouma` say who types. Fatouma runs the spice stall, and she notes a price for her own stall.

::: plate The sentence to be heard, beside the sentence for a screen
```aicha
> aicha turns samples/market as Fatouma
> note a price
{"who":"Kadi","step":"dialogue","words":"Which product? ('ginger', 'dried pepper' and 'indigo cloth')","short":"Which product?","spoken":"Which product? Ginger, dried pepper or indigo cloth.",…}
> ginger
{"who":"Kadi","step":"dialogue",…"short":"At which stall?",…}
> the spice stall
{"who":"Kadi","step":"dialogue",…"short":"What is its price?",…}
> 350 francs a kilo
{"who":"Kadi","step":"confirm",…"short":"I note that ginger costs 350 francs a kilo at the spice stall. Shall I write it?","spoken":"I note that ginger costs 350 francs a kilo at the spice stall. Shall I write it? Yes, or no?",…}
> no
{"who":"Kadi","step":"cancelled",…"short":"Nothing is written.",…}
exit: 0
```
In words: Fatouma asks the market's agent to note a price. The agent asks for the product, the stall and the price, says the whole act back, and Fatouma refuses it, so nothing is written.
:::

Read the plate line by line with me. The sign `…` marks parts of a line that the plate does not print. The part `step` says what the agent does at that turn: `dialogue` when it asks for something that is missing, `confirm` when it says the act back and waits for a yes, and `cancelled` when the person refused the act, so that nothing is written.

In the first line of data, the part `words` gives the question with the three products between brackets, each one in single quotation marks. The part `short` gives the question alone, because a page draws the three products as buttons under it. The part `spoken` says the three products as a list joined by "or", as a person asks for a choice aloud, because a person who only hears cannot see a button. The agent lists the choices in this way when there are four at most; with five or more, it asks the person to say a name. The next two lines ask for the stall and the price. In the line after the price, `short` and `spoken` differ only at the end: the sentence to be heard adds "Yes, or no?", where a page shows two buttons.

The command `say` writes the sentence to be heard into its sound file, and the agent's page says it aloud, as the next section shows.

A person judges a voice in one second, and no figure of this book replaces that second.

## A page of its own

The fourth way is the one that most people will use. The command `serve` makes the agent give a page on the computer's own address, as chapter 21 described. The program prints one line with that address, which begins with `http://127.0.0.1`, and a web browser on the same computer opens it. The page is a conversation, and chapter 24 read the line of data that tells it what to draw.

| On the page | What the person sees |
|---|---|
| An answer | The sentence of the agent, with the name that its owner gave it, and the hour |
| The source | Under an answer, the fact, the place where it is written, and who said it |
| A refusal | It is drawn in another colour than an answer, so that the person sees a refusal before reading it |
| What the agent does not do | A button shows the list that the owner of the folder wrote |
| An act | Before the two buttons for yes and no, the facts that a yes will write. After a yes, the page offers to take them back. |

Whose name does a yes on the page write? The name that was given with the word `as` when the page was started. With no name, the agent writes "the person at the keyboard". The page does not prove who is writing: chapter 20 lists that proof among the things that are designed.

A person can speak to the page, by pressing its microphone button. The page records the sentence, gives it to the ear of the agent, and puts the words that were heard in the place where a sentence is typed. It does not send them. The person reads the words, corrects a name if the ear heard it wrongly, and sends. So nothing is done with what a person said before that person has read it.

And a person can listen: each answer has a button that says it aloud, as the sentence to be heard, with the voice of the web browser, which can be another voice than the one of the command `say`. When the person spoke the line, the page does not wait for the button: it says the answer by itself. After a line that was typed, or a name that was pressed, it stays silent. A press anywhere on the page, the microphone button included, a key typed in the place where a sentence is typed, or a new sentence sent, stops its voice at once.

This page is the one that chapter 20 examined with Zayn, the tool that compares the declaration of a page with numbered rules. That declaration says that a spoken sentence is a proposal, which begins nothing until the person accepts it.

## What I chose not to do

**I refused to act on a sound, or on a picture.** A sentence that was heard, or read in a picture, is shown first, in the command window and on the page. The ear and the eye propose, like the model of chapter 15. A person, or the reading rules, decide.

**I refused an ear and an eye on the computers of another company.** The recording of a person's voice is among the most personal things that an organisation holds, and the photograph of a document comes close to it. The speech model is a file on the organisation's disk, which the organisation holds and can move, as chapter 21 asks. The reader of pictures and the voice are different: they belong to the system of the computer itself. They stay on the organisation's computer, and they are not files that it moves with the folder.

**I refused the long list of names.** Each name that is added makes every hearing slower. The check counts the bytes, and it prints the cost.

**I refused to call this finished because of a figure.** {{n:ear.exact}} of {{n:ear.recordings}} is a count of sound files. Whether a person at a counter is understood, and whether the voice is one that they accept to listen to, are questions for a person.

## The tests behind this chapter

A guard is a small program that tests Aicha. One guard tests the ear on a computer with no speech model. It tries a recording that does not exist, a file that is not a sound file, and a sound file in a form that the ear cannot read. Each time, the agent must say which form it reads. A second guard uses the real speech model and the real recordings. The eye has a guard of the same kind.

Two other guards run the conversation of the plate above. They compare each sentence to be heard with the sentence written in the guard, letter by letter. They also read the page's code, which is the text of the program that the web browser runs, and verify that it contains the instruction to say the sentence to be heard after a spoken line, and the instructions that stop its voice at a press and at a key. Whether the voice is then heard, only a person who listens can say.

The guards are tested too, with deliberate faults. A deliberate fault is a small change that breaks a copy of Aicha on purpose, to see whether a guard notices. Here are five of them, each in its own broken copy.

1. In the first copy, a file that is not a sound file is accepted.
2. In the second copy, a folder that names no ear hears all the same.
3. In the third copy, the cost of a long list of names is not said.
4. In the fourth copy, a folder that names no eye reads all the same.
5. In the fifth copy, the sentence that was read in a picture is hidden.

A guard noticed each one.

## Where the usual way is better

The services of the AI industry do four things better.

| | The usual way | Aicha |
|---|---|---|
| Hearing people | Its services learned from years of human speech, in rooms and in streets, and they hear through noise. | The ear of this chapter was measured on fifteen recordings of an artificial voice, with no noise. |
| Reading | Its services read handwriting, tables and whole pages, in a hundred kinds of writing. | The eye reads lines of printed text, in the languages that the computer's reader knows. |
| The voice | Its speech sounds like a person. | The agent uses a voice that came with the computer. |
| Interruptions | When a person starts to speak, the service's voice stops and listens. | The page's voice stops at a press anywhere on the page or at a key. If the person speaks without a press, the page goes on speaking. |

And here is where Aicha does more.

| | Aicha |
|---|---|
| Where the sound goes | Nowhere: it stays on the computer. |
| The names of the organisation | The folder gives them to the ear, in a file. |
| Between hearing and acting | The person sees what was heard, and can correct it. |

## What is built, what is designed

The agent hears, reads a picture, speaks, and gives a page, on the computer of the organisation. Each of these four ways goes through every step of the earlier chapters.

The guards and Zayn verified what a program can verify: a recording becomes the right sentence, a picture of a note becomes the right sentence, a sentence becomes a sound file, each answer of the plate's conversation has the expected sentence to be heard, the page's code contains its instructions for the voice, and Zayn accepts the declaration of the page. Whether a person is understood, and whether the voice is pleasant to hear, only a person can say. That judgement belongs to the people of each organisation.

Two things are designed, which means that their plan is written and that they are not built. The first is the words of the page in the language of the folder: today the buttons and the titles of the page are in English, even for a folder in French. The second is a voice that is chosen and judged by the people who will hear it.

## Try it yourself

Here is the list that the French market gives to its ear.

```file samples/marche/lexicon/words.txt
```

It has three names. The knowledge of the French market has fourteen names. Why these three, and not "la boulangerie", the bakery, or "le gingembre", ginger? Write your answer before you read mine.

Here is mine. A speech model for French already knows the words of French. "Boulangerie" is in every recording from which it learned. "Zindara" is in none of them. So the list is for the names that exist only in this organisation: one village, and two people.

Now write the list for the organisation that you chose in chapter 23, and keep it under 82 bytes, which is about 82 letters. One question will help you to choose: which of your names would a stranger write wrongly after hearing them once?

The next part is about programming with Aicha: how a programmer works with a coding model, an AI model that writes code, and how Aicha keeps the project and checks the work.
