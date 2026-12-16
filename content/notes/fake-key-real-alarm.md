---
title: "A Fake Key That Texts Me When Someone Steals It"
date: 2026-12-16
description: "A decoy password file with a silent alarm attached, and the small bit of plumbing that sends the alert to my phone."
tags: ["security", "canary", "telegram", "notes"]
images: ["og/fake-key-real-alarm.png"]
---

Most break-ins are not noticed for weeks. The thief does not knock, and nothing on your screen changes. You find out later, if at all.

There is a cheap way to find out sooner. You leave a fake key where a thief would look, and you wire it to an alarm. Real people never touch it, so when it rings, something is wrong.

## The idea

The free site canarytokens.org, run by a company called Thinkst, makes these decoys. I asked it for a fake set of Amazon cloud keys. They look real, but they have no power to do anything. If anyone tries them, the site sends me a message.

The fake keys sit in a file on my home computer, in the folder where the Amazon tools look for passwords. That is the first place a thief checks. I never use them myself, so any alert is a stranger.

## The plumbing

The site can send its alert to a web address. I wanted it to land in Telegram, where I already get my home-lab messages. So I wrote a small program that sits between the two. It takes the site's alert and passes it to my Telegram bot as a short message: which key, when, and from where.

It does three things on purpose:

- It only answers to one long secret address. Anything else gets "Not found".
- It refuses oversized messages.
- It shows the alert as plain text, so a hostile message cannot dress itself up.

## The bumps

The first time I tried it, the site said "Invalid webhook". My program was answering with an error because Telegram had turned the message down, and Telegram's own reply was only "Not found". That tells you nothing.

So I made my program say what Telegram said, plus the length of the two secrets it held (never the secrets themselves). A few tries later the alert arrived on my phone. I still cannot say which step fixed it. My guess is a stray character from pasting a long token.

I also tried opening the address in a browser and got nothing. That is correct. The program only listens for the site's messages, not for visitors.

## Where it stands

The alert from my own test arrived. I have not yet had a real one from the fake keys, and I will not claim it catches anyone until it does.

If you want to try this, canarytokens.org needs no account. Keep the note you attach to a token generic, because it travels with the alert. Use something like "backup keys", not your name.
