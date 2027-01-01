<p align="center"><img src="art/hero.svg" width="100%" alt="SCREEN RECORDER IN BLOOD LANGUAGE"></p>

<h1 align="center">🩸 SCREEN RECORDER IN BLOOD LANGUAGE 🩸</h1>

<p align="center"><b>A whole game recorder in 209 KB. Written in a language that's barely been born.</b></p>

<p align="center">
<img src="https://img.shields.io/badge/app_code-100%25_BLOOD-ff1f3d?style=for-the-badge&labelColor=07060a" alt="App code: 100% Blood">
<img src="https://img.shields.io/badge/size-209_KB-ff1f3d?style=for-the-badge&labelColor=07060a" alt="Size: 209 KB">
<img src="https://img.shields.io/badge/idle-0%25_CPU-ff1f3d?style=for-the-badge&labelColor=07060a" alt="Idle: 0% CPU">
<img src="https://img.shields.io/badge/windows-11-ff1f3d?style=for-the-badge&labelColor=07060a" alt="Windows 11">
</p>

No OBS. No ffmpeg. No Electron. Just [Blood](https://github.com/anomalyco/blood) talking straight to Windows and your graphics card.

I built it with AI agents because I'm making a Fortnite map and got tired of typing out what was broken. Now I hit a key, play, flag the bug, and my agents look at exactly what I saw.

## ☠️ THE NUMBERS

| | Waiting | Recording |
|---|---|---|
| **Processor** | 0% | about 9% of **one** core |
| **Memory** | under 1 MB in RAM | about 137 MB |
| **Graphics card, game part** | 0% | about 1% |
| **Picture** | asleep | 1080p at 60 fps |

<sub>Measured on one PC with a GTX 1070, with Fortnite and UEFN open in the background. Fps and input delay in a live match haven't been measured yet.</sub>

## ⚡ HOW IT STAYS OUT OF THE WAY

<p align="center"><img src="art/flow.svg" width="100%" alt="Your game, GPU copy, video chip, video.mp4"></p>

- **Pictures never leave the graphics card** until they're already squeezed into video.
- **If your PC falls behind, it skips a picture.** It doesn't make your game wait.
- **After each recording it swaps itself for a fresh copy**, so all that memory goes straight back.
- **The timer sits on your second monitor**, not on your game.

## 🎮 TWO KEYS. THAT'S IT.

```text
╔══════════════════╦══════════════════════════════════╗
║  CTRL + ALT + R  ║  start / stop                    ║
║  CTRL + ALT + F  ║  flag it: "look at THIS"         ║
╚══════════════════╩══════════════════════════════════╝
```

No F keys, so 60% keyboards are welcome. You can also click the timer to start or stop, and click its x to quit.

## 🤖 MADE FOR AI AGENTS

Plenty of agents can't watch video, so every recording also comes with pictures and notes they can read.

```text
Videos\Recordings
├── latest.txt                     path of the newest recording
└── 2027-01 January
    └── 01 Friday
        └── 22-05-09 (10.05 PM)
            ├── video.mp4          game sound + your mic
            ├── notes.md           agents start here
            └── frames
                └── MARK_....jpg   the moments you flagged
```

Paste this to your agent:

> Open the folder named in `Videos\Recordings\latest.txt` and read `notes.md`. Look at the MARK pictures first.

## 🔨 BUILD IT

You need Blood 0.0.30, LLVM, and Visual Studio Build Tools 2022 with the C++ tools and Windows SDK.

```powershell
blood build recorder.main --opt z --lto full -o recorder.exe
```

Put the code in a folder with a **short path**, like `C:\rec`. Blood 0.0.30 fails on long ones with `errno 2`.

**Want it always on?** Copy `recorder.exe` to `%USERPROFILE%\bin\screen-recorder-in-blood-language.exe`, then run `setup.ps1`. It starts with Windows and pins your recordings in File Explorer.

## 👁️ KNOW BEFORE YOU RECORD

- It records **everything on your main monitor, plus your mic**. Add `--no-mic` to leave your mic out.
- Recordings stay on your PC. The app has no upload code.
- Fast gameplay can use about 90 MB a minute. It stops by itself when the drive has under 2 GB left.
- If the PC crashes or shuts down while recording, that video is lost.
- Blood is very early and its Windows support is experimental. This has only been tested on one PC.

<p align="center"><b>If this goes hard, drop a ⭐</b></p>
