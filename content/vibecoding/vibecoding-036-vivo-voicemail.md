---
title: "Vibecoding 036 — The spare phone takes messages"
date: 2026-12-09
description: "My spare vivo phone now has voicemail with typed transcripts, a WhatsApp screener that flags strangers and scams, and a private inbox page that looks like a stack of 'While You Were Out' slips."
tags: ["vibecoding", "android", "asterisk", "whatsapp", "telegram", "self-hosting"]
weight: -36
images: ["og/vivo-voicemail.png"]
---

Three days ago my spare vivo phone got [a day job](/vibecoding/vibecoding-035-spare-phone/): serving me one private page every morning. It has a SIM card and a WhatsApp account too. Nobody answers either. So now it takes messages.

## What I asked for

> can you setup an asterix QEMU virtual instance on Debian box, which can be used as a virtual voicemail-box and whatsapp message screener for my Vivo phone

Asterisk, not Asterix. It's the free telephone-exchange software that a lot of office phone systems run on. No magic potion involved.

## The computer pretends to be a car

Calls to a mobile number go through the phone company. My computer at home can't receive them.

But a car can. When you pair your phone with a car, the car sees the call ringing, shows who's calling, and can answer it. So the AI set up my home computer to pretend to be a car's Bluetooth kit. The vivo sits next to it, paired.

When someone calls, it rings for ten seconds. If nobody picks up, the computer answers. A polite British voice says: "You've reached a voicemail box. Please leave your name, number, and a short message after the tone." Then the beep.

In effect, the phone now has a PA. Sir is not available. Kindly leave your name and number.

The voice is made by a speech program on the same computer. I asked for a celebrity voice first. The AI declined: copying a real person's voice without their consent is impersonation. So it made four ordinary voices to choose from, and I picked the British gentleman. The greeting doesn't say whose phone it is.

I had asked for a virtual machine, a computer inside the computer. The AI talked me out of it. Call audio over Bluetooth is fussy about timing, and the extra layer would likely have made messages choppy.

## The message comes to me

A minute or two after the caller hangs up, the recording shows up in Telegram, where my home-computer bot already sends me its news. It comes with a typed transcript, made on my own computer by a speech-to-text program.

Kannada messages get an English version on top, because the program's Kannada spelling is still a little creative. On the first one it couldn't decide between Telugu and Kannada, 49 to 47. Neighbouring states; it happens. It now picks only from English, Kannada and Hindi, and uses a bigger model for the last two. That takes about fifteen seconds for a short message.

Within half an hour of switching it on, the first real caller who wasn't me left a message. It said "Hello." That was the whole message.

## The WhatsApp screener

WhatsApp doesn't let outside programs read your messages, and I didn't want to use the unofficial back doors that get numbers banned. So the vivo reads its own notification shade every ten seconds, the way you would glance at it, and passes WhatsApp's notifications to the computer.

The computer sorts each one, like the watchman's register at an apartment gate, and sends it on to Telegram with a label:

- a message from a saved contact
- a number I don't have saved
- likely spam: an unknown number plus a link, or words like KYC, prize, part-time job
- a WhatsApp call
- a group chat

It can't reply, block or delete anything. It only reads what the notification shows.

## While You Were Out

Everything also lands on a private web page that only my own devices can open. The AI made it look like those pink "While You Were Out" message slips from old offices, with the boxes ticked in blue pen.

<img src="/images/writing/vibecoding-036-inbox.jpg" alt="The inbox page: a yellow WhatsApp slip from an unknown number stamped Suspicious, a pink voicemail slip in Kannada with an English version and a play button, and a yellow slip from Amma about lunch. The numbers are made up." style="max-width:360px;width:100%;display:block;margin:1.5rem auto">

Voicemails are pink, with a play button. WhatsApp messages are yellow. Suspicious ones get a red rubber stamp.

Each slip has two buttons. **Flag** marks a number so everything from it gets a red flag. **Drop** is stronger. A dropped number's WhatsApp messages stay out of Telegram, and if it calls, the computer hangs up while the phone is still ringing. The caller hears a rejected call and leaves no message. Name not on the list, gate stays shut.

It's still the same old phone on Android 8.1. It just takes messages now, and never once says "he's in a meeting."

*Part of the [100 Vibe Coding Projects](https://mrdee.in/vibecoding/) series.*
