# 🕷️ Guess the Letter

A simple letter-guessing game built in Python using membership operators.

---

## How It Works

The program has a secret word. The user guesses a letter and the program checks
whether it exists inside the word using `in` and `not in`. A hint is given if
the guess is wrong. The game keeps running until the user closes it.

---

## What I Learned

- What **membership operators** are — `in` and `not in`
- That they work on any sequence: strings, lists, tuples, sets, and dictionaries
- How to use `in` to check if a value exists inside a string
- How to use `not in` to trigger a hint when the guess is wrong
- How a `while True` loop keeps a program running instead of ending automatically

---

## Usage

```bash
python guess_the_letter.py
```

```
Guess a letter in the secret word: S
There is a S

Guess a letter in the secret word: z
z was not in the word
Hint: Marvel Hero
```

---

## About

I'm a beginner learning Python and built this as a hands-on way to understand
how operators work. Watching YouTube videos helps but messing around with the
code a few times is what makes it stick.
