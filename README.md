# Monk Reel

**A complete skill for making 60-second ink-wash monk fable reels — kid-simple script, one calm narrator, teal-accent objects, beat-synced music and SFX, donghua grade at 1080×1920.**

Monk Reel encodes a measured reference style (a Tao Meditations monk Short, dissected shot-by-shot — see `reference/BREAKDOWN.md`) into a reusable agent skill plus a working Python/PIL + ffmpeg reference implementation. It writes the story with a strict kid-simple/TTS-friendly script prompt, voices it with a single calm male TTS narrator, draws the ink characters and ghost-dissolve poses in code, then finishes with the donghua ink-wash grade: high-contrast black ink on pale paper, one object kept in vivid teal, dual-font captions with teal italic keywords.

[![Lint](https://github.com/phuchungbhutia/monk-reel/actions/workflows/lint.yml/badge.svg)](https://github.com/phuchungbhutia/monk-reel/actions/workflows/lint.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://www.python.org/)
[![Stars](https://img.shields.io/github/stars/phuchungbhutia/monk-reel?style=social)](https://github.com/phuchungbhutia/monk-reel/stargazers)

> No hosted demo. Rendered reel videos are intentionally **not** in this repo (maintainer policy: no media binaries) — run the workflow below to generate your own.
> Repository: <https://github.com/phuchungbhutia/monk-reel>

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project File Structure](#project-file-structure)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Deployment Workflow](#deployment-workflow)
- [Scripts Reference](#scripts-reference)
- [Git Commit Commands](#git-commit-commands)
- [Tutorials & Use Cases](#tutorials--use-cases)
- [Resources](#resources)
- [GitHub Stats](#github-stats)
- [Agent Skills](#agent-skills)
- [Contributing](#contributing)
- [License](#license)
- [Contact & Support](#contact--support)
- [Acknowledgments](#acknowledgments)

## Overview

Faceless wisdom/meditation Shorts live or die on three things: a script a voice model reads cleanly, a visual style that reads in one second, and pacing that holds a child and an adult at once. This repo packages all three as one skill:

| Deliverable | Where |
|---|---|
| Story/script generation prompt (master + short) | `prompt/STORY-SCRIPT-PROMPT.md` |
| Measured reference breakdown (specs, shots, sound) | `reference/BREAKDOWN.md` |
| Publish pack template + flagship example (title, description, hashtags) | `reference/PUBLISH-PACK.md` |
| Full 60s renderer (7 shots, bubble, splash, close-up, music/SFX mix) | `scripts/render_full.py` |
| 10s sample renderers (Version B proof, A/B A/B) | `scripts/render_v3.py`, `scripts/render_samples.py` |
| Dual-font ASS caption generator | `scripts/make_ass.py` |
| The agent skill itself (workflow + hard rules) | `SKILL.md` |

Flagship example built with this skill: *"Why Does Fighting Your Mind Keep You Awake?"* — a boy, a teacher, a dark pond, and one breath. Its full publish pack is in `reference/PUBLISH-PACK.md`.

## Features
- **Locked Version-B style** — ink-wash brush animation on cream paper, exactly one colour-accent object (default: teal pond), beat-synced ripples at 72 BPM, music+SFX under one narrator (`SKILL.md` hard rules, `scripts/render_full.py`)
- **Kid-simple, AI-friendly scripts** — role names only ("the boy", "the teacher"), shortest common words, no unnecessary words/sentences, numbers spelled as spoken; enforced by the prompts in `prompt/` and the checker list in `SKILL.md`
- **7-shot fable grammar** — hook → failed attempt → thought-bubble confession → metaphor with splash → pivot bridge → instruction → breath close-up → quiet loop ending, joined only by ghost dissolves
- **Dual-font captions** — condensed sans base (Bahnschrift) with bold-italic serif (Georgia) keywords tinted to the accent colour, generated as ASS (`scripts/make_ass.py`)
- **Donghua Mode-A grade** — ffmpeg `colorhold` keeps the accent hue while everything else crushes to ink; tuned contrast keeps cream paper clean (see `troubleshoot.md` §6.1)
- **Publish pack per reel** — title options, short + full description, hashtags and tags generated from the template in `reference/PUBLISH-PACK.md`
- **Two animation routes** — preferred HyperFrames ink-rig route (boiling outlines, breathing/blinking idles, anticipation+settle acting; full composition in `hyperframes-full/`) and the fast PIL reference renderer (`scripts/render_full.py`)

## Tech Stack
| Layer | Technology |
|---|---|
| Language | Python 3.12 (tested on 3.12.10) |
| Drawing/animation | Pillow (PIL) — ink washes, brush strokes, pose library, ghost dissolves |
| Audio synthesis | NumPy — 72 BPM pad/pluck bed, water plips, brush swishes, splash, chime |
| Voice | edge-tts (`en-GB-RyanNeural` in the reference builds) |
| Video grade/encode | FFmpeg (colorhold, eq, unsharp, noise, ASS burn-in, loudnorm) |
| Captions | ASS (libass via ffmpeg subtitles filter) |
| Fonts | Georgia / Georgia Italic, Bahnschrift (ship with Windows; substitute on other OSes) |

## Project File Structure
```text
monk-reel/
├── SKILL.md                  # the agent skill: hard rules + workflow
├── README.md                 # this file
├── LICENSE                   # MIT
├── CHANGELOG.md              # update log (Keep a Changelog)
├── requirements.txt          # Pillow, numpy, edge-tts
├── troubleshoot.md           # every costly bug hit building this, with fixes
├── prompt/
│   └── STORY-SCRIPT-PROMPT.md  # master + short script-generation prompts
├── reference/
│   ├── BREAKDOWN.md          # measured dissection of the source reel
│   └── PUBLISH-PACK.md       # title/description/hashtags template + flagship example
├── hyperframes-full/
│   └── index.html            # Route-R full composition (60s, boiling ink rigs, all 7 shots)
├── scripts/
│   ├── render_full.py        # full 60s renderer (scenes, ripples, music/SFX mix)
│   ├── render_v3.py          # 10s inkwash-accent sample renderer
│   ├── render_samples.py     # original 10s A/B samples + shared audio helpers
│   ├── make_ass.py           # dual-font ASS caption generator
│   └── ci_check.py           # CI validator (frontmatter, sections, no-media policy)
└── .github/workflows/
    └── lint.yml              # compile + content checks on every push
# Generated at runtime in your work folder (git-ignored, never committed):
#   frames/, frames_nc/, in/, vo/, *.mp4, *.wav, *.png
```

## Prerequisites
- **Python 3.12** and **ffmpeg** on PATH (`ffmpeg -version` should print a build).
- Dependencies: `pip install -r requirements.txt`
- **Fonts:** Georgia + Georgia Italic and Bahnschrift on Windows (`C:\Windows\Fonts`). On macOS/Linux, install equivalents and update the font names in `make_ass.py` / `render_full.py`.
- **Paths:** prefer a spaceless project path (some ffmpeg filter paths break on spaces). Scripts take their work directory from the current folder (samples: `MONK_REEL_WORK` env var, default `./work`).
- **Voice:** `edge-tts` needs network once per render to synthesise the free neural voice.

## Quick Start
```console
# 1. deps + smoke checks (no render)
pip install -r requirements.txt
python -m py_compile scripts/render_full.py scripts/render_v3.py scripts/render_samples.py scripts/make_ass.py
python scripts/ci_check.py

# 2. copy the scripts into your work folder and make a reel (see Deployment Workflow)
```

## Deployment Workflow
1. Create a work folder (spaceless path), copy `scripts/*.py` into it. `render_samples.py` reads/writes under `$MONK_REEL_WORK` (default `./work`); `render_full.py` works in its own folder (`in/`, `vo/`, `frames/`).
2. **Script:** paste `prompt/STORY-SCRIPT-PROMPT.md` (short version is enough for most reels) into your LLM with TOPIC / LESSON / LENGTH filled in. Keep the kid-simple pass: role names, shortest words, no filler.
3. **Voice:** `edge-tts --voice en-GB-RyanNeural --rate=-12% --file spoken_oneline.txt --write-media in/vo.mp3` then trim the head silence only (`silenceremove` + `adelay=400` + `atempo` to fit; pad in Python — never `apad+atrim`, see `troubleshoot.md` §4.1).
4. **Render:** Route R (preferred): build from `hyperframes-full/index.html` in a fresh HyperFrames portrait project (`npx hyperframes check` → snapshots → render → mux audio → donghua grade). Route P: `python render_full.py` → 1440 frames + `mix60.wav` (voice + 72 BPM bed + SFX). Assert frame count == duration × fps.
5. **Captions:** `python make_ass.py` → `captions.ass` (dual-font, teal keywords). For the graded render, re-render frames without burned captions: `NOCAP=1 FRAMESDIR=frames_nc python render_full.py`.
6. **Grade + export (1080×1920):**
   ```bash
   ffmpeg -framerate 24 -i frames_nc/%04d.png -i mix60.wav -map 0:v -map 1:a \
     -vf "scale=1080:1920:flags=lanczos,colorhold=color=0x0096A5:similarity=0.30:blend=0.18,eq=contrast=1.18:brightness=0.0:gamma=0.98,unsharp=5:5:1.0:5:5:0.0,noise=alls=6:allf=t+u,ass=captions.ass" \
     -af "loudnorm=I=-17:TP=-1.5:LRA=11" -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -r 24 -c:a aac -b:a 160k -t 60 monk-donghua-inkwash-60s.mp4
   ```
7. **QA + publish pack:** contact sheet every 1s + stills at bubble/splash/close-up; `ffprobe` duration/size/frames; loudnorm measure ≈ −17 LUFS, true peak ≤ −1.0. **After each full final render, automatically generate the publish pack** (title options, short + full description, hashtags, tags — template in `reference/PUBLISH-PACK.md`) and save it beside the video as `publish-<reel-slug>.md`.

No GitHub Actions render workflow is provided: renders are local and media files are never uploaded (see Contributing).

## Scripts Reference
| Script | Purpose (inputs → outputs) |
|---|---|
| `scripts/render_full.py` | Full 60s build: 7 shots, bubble, splash, close-up, ghost ending; renders frames + `mix60.wav` (voice file `vo/voice60_raw.wav` in → frames/wav out) |
| `scripts/render_v3.py` | 10s inkwash-accent sample (Version B proof) → `framesC/` (imports `render_samples.py`) |
| `scripts/render_samples.py` | Original 10s A/B samples + shared helpers (voice stretch, music synth, wav IO); work dir from `MONK_REEL_WORK` |
| `scripts/make_ass.py` | Generates `captions.ass` from the 14 caption blocks (Bahnschrift base, Georgia teal-italic keywords) |
| `scripts/ci_check.py` | CI gate: SKILL.md frontmatter, README sections, compile, and the no-media-files policy |

## Git Commit Commands
```console
git status
git add -A && git commit -m "feat: ..."
git log --oneline -10
```
Convention: [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `chore:`), imperative subject ≤72 chars, small commits pushed after each meaningful unit.

## Tutorials & Use Cases
1. **First reel in an afternoon:** use the short prompt with TOPIC="a racing mind at night", LESSON="stop fighting thoughts, follow the breath", LENGTH=60 → voice → `render_full.py` → grade command above → publish pack from the template.
2. **New accent object:** change the pond colour in `render_full.py` (TEAL constants), the `colorhold` hex in the grade command, and the keyword tint in `make_ass.py` — e.g. a vermilion lantern (`0xC8102E`) instead of the pond.
3. **10-second teaser:** run `render_v3.py` for a Version-B sample of any new story before committing to the full render.
4. **Different length:** change `DUR` and the word-count proportions in `render_full.py` (`WORDS` list), regenerate the voice, and update the shot boundaries — everything else (grade, captions, mix) follows.

## Resources
- [`reference/BREAKDOWN.md`](reference/BREAKDOWN.md) — measured specs of the source reel this style is built from
- [`prompt/STORY-SCRIPT-PROMPT.md`](prompt/STORY-SCRIPT-PROMPT.md) — generation prompts (master + short)
- [`troubleshoot.md`](troubleshoot.md) — every costly trap hit while building this (ffmpeg deadlocks, PIL alpha, grade banding…)
- [edge-tts](https://github.com/rany2/edge-tts) · [FFmpeg filters (colorhold/eq)](https://ffmpeg.org/ffmpeg-filters.html) · [ASS subtitle format](https://asssrs.org/) · [Blackpaper/Wikimedia Commons](https://commons.wikimedia.org/) (not used here — all art is code-drawn)

## GitHub Stats
[![Stars](https://img.shields.io/github/stars/phuchungbhutia/monk-reel?style=social)](https://github.com/phuchungbhutia/monk-reel/stargazers)
[![Forks](https://img.shields.io/github/forks/phuchungbhutia/monk-reel?style=social)](https://github.com/phuchungbhutia/monk-reel/forks)
[![Issues](https://img.shields.io/github/issues/phuchungbhutia/monk-reel)](https://github.com/phuchungbhutia/monk-reel/issues)
Live charts: [commit activity](https://github.com/phuchungbhutia/monk-reel/graphs/commit-activity) · [contributors](https://github.com/phuchungbhutia/monk-reel/graphs/contributors) · [pulse](https://github.com/phuchungbhutia/monk-reel/pulse)

## Agent Skills
This repository **is** the `monk-reel` agent skill (`SKILL.md` at the root). To use it with an agent that loads skills from a skills directory, copy the folder (excluding `.git/`) into your skills root, e.g. `<project>/.agents/skills/monk-reel/` (workspace) or `~/.agents/skills/monk-reel/` (global). Generated media stays out of the repo by policy — renders happen in your own work folder.

## Contributing
1. Fork, branch from `main`: `git checkout -b feat/your-change`.
2. Code style: Python 3.12, no new dependencies without discussion; keep scripts runnable from a plain work folder.
3. **Quality gate (must pass):** `python scripts/ci_check.py` and `python -m py_compile scripts/*.py` — CI runs both on every push.
4. **Generated-file rules:** never commit `*.mp4`, `*.mov`, `*.wav`, `*.mp3`, frame PNGs, or `work/` folders (enforced by `.gitignore` + CI). Attach finished reels as Release assets instead if needed.
5. Issues: include OS, Python/ffmpeg versions, exact command and error text; check `troubleshoot.md` first.
6. PRs: small, focused, CI green; visual changes need before/after stills described in the PR (attach locally, don't commit media).

## License
MIT — see [LICENSE](LICENSE). The script *prompt* produces original stories only; fonts (Georgia, Bahnschrift) are system fonts and are not redistributed here.

## Contact & Support
- Maintainer: [@phuchungbhutia](https://github.com/phuchungbhutia)
- Bugs: [Issues](https://github.com/phuchungbhutia/monk-reel/issues)
- Questions: [Discussions](https://github.com/phuchungbhutia/monk-reel/discussions)

## Acknowledgments
- The Tumon Meditations source Short (`uvmCJ3--yjk`) for the measured style reference dissected in `reference/BREAKDOWN.md`.
- rea-video (shot-level reverse engineering) for the breakdown workflow and measurements.
- FFmpeg, Pillow, NumPy, edge-tts, and the Georgia/Bahnschrift system fonts.

---
<details>
<summary>README self-assessment (template QA)</summary>

- [x] All required sections present in template order (overview → self-assessment)
- [x] Badges: Lint (workflow committed), License, Python version only where true; star/fork shields resolve post-creation
- [x] Commands copied from the real scripts/manifests in this repo (`requirements.txt`, script names, grade filter chain)
- [x] File tree matches the committed tree (generated dirs marked git-ignored)
- [x] Assumptions stated: MIT + public visibility as defaults; no hosted demo and no committed media by policy; Windows fonts with substitution notes; primary testing on Windows + Python 3.12 (untested on macOS/Linux — font substitution required there)
- [x] No claim of a live render in CI; renders are local by design
</details>
