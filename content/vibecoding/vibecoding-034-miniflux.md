---
title: "Vibecoding 034 — My news feeds, now on my phone"
date: 2026-11-30
description: "I moved my 39 RSS feeds off a desktop app and onto a small server at home. My phone reads them over a private network."
tags: ["vibecoding", "rss", "self-hosting", "miniflux", "tailscale", "android"]
weight: -34
images: ["og/miniflux.png"]
---

I read the news through RSS. It's been around since the late 1990s. Each site puts out a feed, a reader app collects the new posts, and I read them in order. No algorithm, no ads, no autoplay video. Mostly just text.

Yes, it's a bit nerdy. Most people let an app decide what they see. I pick my own sources, and I run my own reader to do it. That's half the fun.

My reader was NewsFlash, a desktop app. But my 39 feeds lived inside it, on one computer. My phone couldn't see them.

## A small server at home

So I set up Miniflux, a small feed server, on the machine at home. It checks my feeds and remembers what I've read. On the phone, the free Android app ReadYou syncs with it.

<img src="/images/writing/vibecoding-034-miniflux.jpg" alt="ReadYou on Android: 391 unread items, with the Blogs folder open showing feeds like Cal Newport, Derek Sivers and Simon Willison's Weblog" style="max-width:360px;width:100%;display:block;margin:1.5rem auto">

It's reachable only through Tailscale, a private network that links my own devices. My phone can reach it from anywhere. Nobody else can.

The machine has a power-saving mode that switches off some background services. I installed Miniflux so it keeps running anyway.

## Moving the feeds

I saved all 39 feeds from NewsFlash to one file, a standard format any reader can import. Then I deleted NewsFlash.

Same feeds as before. They just live on my own machine now. If I go off ReadYou, I can point another app at the same server.

## The bumps

The next morning, some feeds were empty on the phone. Naturally, the two security blogs I read most were among them, Schneier and Krebs. The server had their posts. The phone just never got them.

Every post has a number. The app and the server wrote those numbers in different ways. The phone asked for post 476, and the server went looking for post 1142. It found nothing, so the phone showed nothing.

The fix was one setting. ReadYou can talk to the server in more than one way, so I switched it to another one, called Fever. That took a few rounds of "try again, I'll check the log". Then every feed filled up.

*Part of the [100 Vibe Coding Projects](https://mrdee.in/vibecoding/) series.*
