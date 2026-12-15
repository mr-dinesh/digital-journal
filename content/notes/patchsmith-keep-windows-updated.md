---
title: "PatchSmith: One Button to Keep Windows and Your Apps Updated"
date: 2026-12-15
description: "A small free tool that checks Windows, your apps and your browsers for updates, and installs them when you say so."
tags: ["windows", "updates", "tools", "notes"]
---

Updates on a Windows PC are scattered. Windows has one place, Office has another, each browser looks after itself, and the rest of your apps wait until you remember them. I built a small tool that looks in all of those places and gives you one list.

It is called **PatchSmith**. It is free.

## What it does

- Checks Windows updates, Microsoft Office, Defender (the built-in virus protection), your browsers and your other apps.
- Tells you what is out of date. Nothing changes until you press the button.
- Installs the updates when you choose **Install updates**.
- **Never restarts your PC on its own.** If a restart is needed, it says so at the end and you pick the time.

## How to use it

1. Download and run the installer.
2. Open **PatchSmith** from the desktop icon.
3. Press **Check only** and read the list. It takes a few minutes.
4. If you are happy with the list, press **Install updates**.

Close your browser and other apps before installing. Updates to an app that is open can fail.

## Things to know

- **Windows will warn you about the installer.** It shows a blue "Windows protected your PC" box because the installer is not signed by a paid certificate. Click *More info*, then *Run anyway*. If you prefer, compare the file's fingerprint (below) before running it.
- **Some apps refuse to update.** A few apps from the Microsoft Store, and a few with broken download links, never update this way. The tool lists them as "still outdated" so you know to update them by hand. An app that was open during the update, such as Windows Terminal, finishes updating the next time you close and reopen it.
- **It needs a working internet connection.** On a slow connection, a big update can take a long time. The tool gives up on an app that takes more than 45 minutes.
- **I tested it on Windows 10 and Windows 11** in test machines, not on a long line of real PCs. Try **Check only** first.

## Download

[PatchSmith-Setup-2.0.2.exe](/downloads/PatchSmith-Setup-2.0.2.exe) (2.2 MB, for Windows 10 and 11)

File fingerprint (SHA-256), if you want to check you got the right file:

```
7ad81f717354b41cf4ebad5fe226b350950c07e12c97db3cb72ba0d626e923d0
```

The source is on [GitHub](https://github.com/mr-dinesh/patchsmith). It is released under the MIT licence: use it, share it, change it.
