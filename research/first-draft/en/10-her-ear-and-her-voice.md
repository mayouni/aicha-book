---
number: 10
title: Her ear and her voice
status: draft
---

In many of the places this assistant is meant for, typing is the slow way. A stall owner with flour on her hands will speak. So she hears, and she speaks, and both are kept inside the same discipline as the rest.

## Hearing

The folder names a speech model in the same file that names a language model:

```
# models/use.txt
ear: ggml-small.bin
```

and she hears a recording:

```
> aicha hear samples/depot question.wav
heard: Who keeps the paint shelf?
Awa · depot
Q: Who keeps the paint shelf?
A: Salif keeps the paint shelf.
why:
  - salif | keeps | the paint shelf   (knowledge/depot.zknw, line 12)
step: knowledge
```

The first line is the part to notice: **she prints what she heard.** From there on, what she heard is a line like any other. It is read by her rules and answered from her facts. Hearing adds no new way of being wrong downstream; it adds one upstream, and that one is shown.

The speech model is Whisper small, run on the same machine by the Softanza engine. Before it listens it is given the folder's short list of names, `lexicon/words.txt`:

```
Salif
Mariam
Oumar
Tamba Depot
```

so that a name it hears is spelled as the folder spells it. Her facts say *tamba depot*; a speech model left alone might write *Tambah Deppo*, and her reading by whole words would then find nothing. The list is kept short on purpose: the library's own measures show that a list of 82 bytes costs 1.4 times the plain hearing time and one of 515 bytes costs 2.9 times. She says so when the list grows.

A recording must be a sound file of the plain kind, at 16,000 samples a second on one channel, and of two minutes at most. Anything else is refused with its reason: *the recording is 22050 Hz on 1 channels; her ear takes 16000 Hz on 1 channel.*

## On the page

The chat page has a **Speak** button. The browser records the microphone, the page brings the sound to the form her ear takes, and sends it to her. She answers with what she heard and nothing else, and the page puts it **in the line**.

The person reads it, corrects it if it is wrong, and sends it.

That small design carries a large guarantee. A mis-heard word is caught by the one person who knows what was said, before anything is done with it. And an act still has its sheet and its yes after that. Between a spoken sentence and a fact written in her memory there are two moments where a person looks.

## What was measured

Fifteen recordings were made: ten questions in English about the depot, five in French about the market, each spoken by a voice of the computer itself.

- 14 of the 15 were heard word for word.
- The fifteenth was a French question in which *vend* (sells) was heard as *vent* (wind). She answered: *Je connais 'la boulangerie', et je n'ai aucun fait qui réponde à cela.* A mis-hearing became "I have no fact", and the person would have seen the wrong word in the line first.
- Hearing takes about 4.7 seconds a question at the command line, most of it loading the speech model.

A computer's voice is the easiest speaker there is: steady, close, with no market behind it. Fourteen of fifteen says the path from sound to answer is sound. It is the floor. The measure that matters is a person in the place the assistant is for, saying twenty sentences of their own, and it belongs to the first people who use her.

The French *vent* has a one-line remedy in the owner's hands, the same file as always: `vent = vend`. A mis-hearing that recurs is a word people use.

## Speaking

Her voice is the machine's. At the command line:

```
> aicha say samples/marche "Combien coûte le pain ?" answer.wav
A: Le pain coûte 150 francs.
said: answer.wav (Microsoft Hortense Desktop - French)
```

She chooses the first voice of the machine that names the folder's language, or the one whose name the folder gives. On the chat page each of her answers has a **Listen** button, and the browser's own voice says it in the folder's language.

What she says aloud is the short form of her answer. A long list of sources is for the eye; the ear gets the sentence.

## The choice not made

She could have been built voice-first, with a model that listens and talks and decides in one piece. Such systems are impressive and opaque: when they answer wrongly nobody can say at which step. Here the steps stay separate and each leaves a trace. The ear writes a line. The rules read it. A fact answers. The voice says the sentence. Any of the four can be replaced by a better one without touching the others, and each has its own guard.

## Where it stands

**Built.** Hearing a recording with the folder's names given first; the Speak button that puts what she heard in the line; her answer said into a sound file and by the browser.

**Designed.** Listening as a conversation, with her answer spoken as soon as it is ready and a pause that waits for the yes.

**Next.** Twenty sentences said by a person in each of three languages, with every mis-heard term counted.
