---
title: "Vibecoding 035 — A spare phone with a day job"
date: 2026-12-06
description: "An old vivo phone now serves me one private page a day: a Kagga verse, Wodehouse, my HN Blackout poem, xkcd and my news headlines."
tags: ["vibecoding", "android", "termux", "tailscale", "self-hosting"]
weight: -35
images: ["og/vivo-day-job.png"]
---

I have a spare vivo phone. It runs Android 8.1, which stopped getting updates years ago. It has 3 GB of memory. By the standards of the Apollo guidance computer, that's a lot. By today's standards, it's a spare phone.

So I gave it a job.

## One page a morning

The phone now runs a tiny website. Only my own devices can open it. It shows one page, called Today.

<img src="/images/writing/vibecoding-035-today.jpg" alt="The Today page on the vivo phone: the date, a Miniflux card with five unread headlines, and the start of the day's HN Blackout poem" style="max-width:360px;width:100%;display:block;margin:1.5rem auto">

Nothing on it is new. It's my own leftovers, served warm:

- **A verse from Mankutimmana Kagga**, in Kannada, with the English meaning. All 945 came from the bot I built for Mastodon.
- **A Wodehouse line**, from my Bluesky bot.
- **A mindfulness quote**, from my Telegram bot.
- **A Notepad++ quip.** The editor hides 247 of them in its source code.
- **A Rajnikanth joke**, from this site's own 404 page. Type a wrong address here and you'll meet him.
- **Today's HN Blackout poem**, with the headlines blacked out, like the image I post.
- **The latest xkcd**, with the hidden joke you normally see by hovering. Phones can't hover, so you tap.
- **My unread news headlines**, from my feed reader at home.

Each card has an "Another" button. The daily pick stays the same all day. It's the same for everyone. Everyone is me.

## Reading without the big computer

My feed reader runs on the main computer at home. That machine is often off.

So every five minutes, the phone copies my newest 60 unread articles, full text and all. If the computer is off, the page still has them. It just shows when it last managed to sync.

<img src="/images/writing/vibecoding-035-reader.jpg" alt="An article from Marginal Revolution open in the offline reader, with its feed, author, time and links to the original" style="max-width:360px;width:100%;display:block;margin:1.5rem auto">

The xkcd comics work the same way. The phone keeps the last 20, so I can page back through them.

## Small things

The phone had a fair amount of factory clutter. Most of it was already switched off. I removed a few more, including a log collector that had no business running on a phone nobody uses.

The web server program is 90 KB. That's about three xkcd comics.

The page itself came to almost 1 MB, mostly Kannada verses. I split it into small pieces, so it now loads about 117 KB. Nobody asked for this. I did it anyway.

It has a proper icon too: ಕ, for Kagga, on terracotta.

The phone stays off the public internet. Tailscale, a private network, links it to my own devices and to nothing else. The address is just "vivo", plus a port number.

It isn't fast. It isn't new. It does one small thing every morning, on time. For a spare phone, that's a decent second innings.

*Part of the [100 Vibe Coding Projects](https://mrdee.in/vibecoding/) series.*
