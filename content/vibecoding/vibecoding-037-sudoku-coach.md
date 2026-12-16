---
title: "Vibecoding 037 — Naked singles, hidden doubts"
date: 2026-12-16
description: "I built a Sudoku game that teaches. Ask for a hint and it tells you where to look, why it works, and only then fills the square. The AI checked every hint against the real answer."
tags: ["vibecoding", "sudoku", "game", "learning", "javascript"]
weight: -37
images: ["og/sudoku-coach.png"]
---

Most Sudoku apps have a hint button. You press it, a number appears, and you are none the wiser. I wanted one that behaves like a patient uncle at the dining table: "Look at this box. Why can't a 7 go anywhere else?"

So I asked the AI for that.

## A hint in three steps

Ask for a hint and it doesn't hand over the answer. First it shows where to look. Press again and it tells you, in plain words, why the move works. Press once more and it fills the square.

Behind this are ten techniques, from the easy "this is the only square left for a 5" to the fancy ones with names like X-Wing. Each has a lesson with six real examples taken from actual puzzles, stepped through the same way: where to look, why it works, the result.

## Spot the technique

The practice mode shows a puzzle position and asks which technique applies. You get three hearts. The positions are shuffled each time (digits swapped, rows and columns mixed, the grid flipped), so you can't memorise your way through.

There's a small game layer on top: points, seven ranks, a daily streak, 14 badges, and up to three stars per technique. There is also a daily puzzle, the same for everyone.

## Who checks the AI?

This was the part I cared about. A teaching app that gives a wrong hint is worse than no app.

Every puzzle has exactly one solution and can be solved by logic alone, with no guessing. And every hint the program gives is compared against the true solution in the tests. None has ever contradicted it. The tests also play a full game and open every worked example in a pretend browser.

## One bump

Hard puzzles turned out to be rare. Only about 1 in 150 puzzles with the fewest possible clues needs the harder techniques. So the generator removes clues in stages and tries again, and the label always shows the real level. It won't call a puzzle hard just because it looks scary.

## Try it

[Play Sudoku Coach](https://sudoku.mrdee.in/). It runs in your browser, and your progress is saved on your device.

The code is MIT and the written lessons are CC BY 4.0, so borrow whatever is useful.

*Part of the [100 Vibe Coding Projects](https://mrdee.in/vibecoding/) series.*
