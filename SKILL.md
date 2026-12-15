---
name: monk-reel
description: Make a 60-second vertical ink-wash monk fable reel (9:16, single calm male narrator, top serif captions with teal-accented italic keywords, one colour-accent object, beat-synced music + SFX) start to finish — kid-simple script, TTS voice, code-drawn ink characters with ghost dissolves, donghua Mode-A ink grade at 1080x1920. Use for any "monk reel", ink fable short, meditation/wisdom Short, or a remake/copy of the Tao Meditations racing-mind reference style. Not for generic explainers (see faceless-shorts / reachmora-2d-longform) or photoreal 3D.
---

# Monk Reel — ink-wash fable shorts (Version B donghua accent style)

Produce a finished ~60s vertical fable: a seeker asks a teacher one human problem, fails at the obvious fix, and lands one physical metaphor + one tiny practice. Everything drawn/animated in code (PIL frames → ffmpeg), one TTS voice, no AI images, no stock footage.

This skill encodes the measured style of the reference breakdown in `reference/BREAKDOWN.md` — read it before your first build. The generation prompts live in `prompt/STORY-SCRIPT-PROMPT.md` (long master prompt + short script-only prompt).

## Hard style rules (Version B — locked default)

- **Ink-wash (shui-mo) look:** cream paper, black-brown brush ink, soft wet edges, mist bands, wavy water lines, sparse grass. Characters are limited-animation pose swaps joined by 0.2–0.5s ghost dissolves (old pose fades as new pose fades in) — never hard scene cuts.
- **One colour accent object only** (default: vivid teal pond + ripples). Everything else monochrome ink.
- **Captions:** top-centre, hard cut per block, 1–3 lines. Base text black; **exactly one keyword per block in bold-italic serif tinted the accent colour (teal)**. Final grade uses dual-font ASS: condensed sans (Bahnschrift) base + Georgia bold-italic accent words.
- **Music + beat sync:** calm pad/pluck bed at **72 BPM** under the voice; accent-object ripples spawn **on every beat** (splash burst on the metaphor line). Never beat-cut the camera — beats drive only the accent object.
- **SFX:** soft water plips on beats, brush swishes on shot changes, gentle chime on the instruction line. All under the voice, peaks capped.
- **Voice:** single calm male narrator for every role (teacher slower/flatter, seeker slightly faster/higher). ≈2.3 words/sec, long pauses before key lines. Master ≈ −17 LUFS.

## Hard script rules (always)

From the `tts-friendly-scripting` rule — **always: AI-friendly names/words only, no unnecessary words or sentences, easy simple English a kid understands.**

- Role names, not invented names ("the boy", "the teacher", "the monk") — they never mispronounce.
- Shortest common word wins ("big" not "enormous", "tired" not "exhaustion"); if a word needs explaining, replace it.
- One idea per short sentence (8–18 words); repeat the key word instead of synonyms; cut filler ruthlessly.
- Word budget: total words ≈ seconds × 2.3 (60s ≈ 140–150 words). Spell numbers as spoken; no symbols/brackets in spoken text.

## Story structure (7 shots, ghost dissolves only)

1. **Hook + first instruction + failed attempt** (seeker bows/strains; one nature graphic intrudes)
2. **Confession with thought bubble** (miniature pair inside the bubble, real pair ghosted below)
3. **Metaphor turn** (teacher points at the accent object; splash/ripple burst on the key line)
4. **Pivot bridge** (~3s: teacher standing with cane, seeker kneeling — the *"But [verb] it, and it will follow"* line)
5. **Second instruction** (seated dialogue, teacher gesture)
6. **Breath close-up** (punch-in zoom-dissolve to serene profile on the sensory lines)
7. **Quiet ending** (wide two-shot, ghost close-up fades out, ending pose rhymes with opening)

Use `prompt/STORY-SCRIPT-PROMPT.md` to generate title + timed script + caption blocks + shot list from TOPIC / LESSON / LENGTH. Invent the story fresh — same beat skeleton, never the reference's lines.

## Workflow

**Setup (once per project folder):** copy `scripts/` into your work folder (or run them in place with `MONK_REEL_WORK` set — see `render_samples.py`). Install deps: `pip install -r requirements.txt`. Windows fonts used: Georgia + Georgia Italic (captions in drafts) and Bahnschrift (final ASS base font); both ship with Windows — on other OSes substitute a serif + condensed sans and update `make_ass.py`.

1. **Script:** generate with the prompt file. Verify: word count, promise line by ~7s, pivot metaphor, sensory close last, kid-simple pass done.
2. **Voice:** `edge-tts --voice en-GB-RyanNeural --rate=-12%` (calm male) → keep natural pauses (do **not** aggressive-trim calm narration; a light pause trim is fine). Build a 60s voice track with ffmpeg (`silenceremove` start + `adelay=400` + `atempo` to fit; pad/trim in Python, never `apad+atrim` chains — see `troubleshoot.md` §4.1).
3. **Render:** Route R (preferred): build the HyperFrames composition from `hyperframes-full/index.html` (boiling ink rigs; `npx hyperframes check` + snapshots, then render, mux the audio mix, and apply the donghua grade). Route P: `python render_full.py` (full 60s, 1440 frames at 24fps, scenes + ripples + SFX/music mix `mix60.wav`) — or `render_v3.py` / `render_samples.py` for 10s samples. Sanity: frame count must equal `duration × fps` exactly.
4. **Captions draft** are drawn in-frame during render; the **final** captions are burned at grade time from `make_ass.py` output (`captions.ass`, dual-font). For the grade render, re-render frames without captions: `NOCAP=1 FRAMESDIR=frames_nc python render_full.py`.
5. **Donghua grade (Mode A, 1080×1920):**
   ```bash
   ffmpeg -framerate 24 -i frames_nc/%04d.png -i mix60.wav -map 0:v -map 1:a \
     -vf "scale=1080:1920:flags=lanczos,colorhold=color=0x0096A5:similarity=0.30:blend=0.18,eq=contrast=1.18:brightness=0.0:gamma=0.98,unsharp=5:5:1.0:5:5:0.0,noise=alls=6:allf=t+u,ass=captions.ass" \
     -af "loudnorm=I=-17:TP=-1.5:LRA=11" -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -r 24 -c:a aac -b:a 160k -t 60 monk-donghua-inkwash-60s.mp4
   ```
   Tune `colorhold` hex to your accent object; keep contrast ≈1.18 on cream paper (1.35 stripes the mist — `troubleshoot.md` §6.1).
6. **QA:** contact sheet every 1s + stills at bubble/splash/close-up beats; ffprobe (duration/resolution/frames); loudnorm measure (target −17 LUFS, TP ≤ −1.0). Check heads sit on robes at final resolution and that beat ripples never draw over the close-up robe.
7. **Deliver:** final MP4 + script/caption files + **automatically generated publish pack** (`publish-<reel-slug>.md` beside the video: title options, short + full description, hashtags, tags — see Publishing metadata below). Videos, frames, and wavs are **never committed** to this repo (see `.gitignore`).

## Animation routes

**Route R — HyperFrames ink rigs (preferred for new builds).** SVG characters with named parts (head, arms, body, eyes) animated by a GSAP timeline, in the `hand-drawn-cartoon` style: ink outlines **boil** via 3 cycling displacement filters swapped every 2 frames, paper grain + vignette, anticipation squash → move → elastic settle, breathing/blink idles with staggered phases (never twin). Full60 build of this route: `hyperframes-full/index.html` (all 7 shots: strain, thought bubble, pond point + splash, standing pivot, gesture instruction, breath close-up, ghost-fade ending, with parallax mist layers and beat ripples) — copy it into a fresh `npx hyperframes init --resolution portrait` project, validate with `npx hyperframes check` (contrast ≥3:1 for teal keywords on cream; keep captions inside platform safe areas), snapshot every beat, then render and mux audio. Gesture rotations: SVG y-down means raising a down-pointing arm needs a large **positive** rotation (≈+125°) — see `troubleshoot.md` §6.3.

**Route P — PIL reference renderer (kept for speed/simplicity).** `scripts/render_full.py` draws flat pose scenes and crossfades them (ghost dissolves). Fast and fully deterministic, but characters are simple silhouettes. Use it for drafts/samples or when HyperFrames is unavailable.

Both routes share the same script, captions, music/SFX mix, and donghua grade — only the character animation engine differs.

## The flagship reel (reference example)

**"Why Does Fighting Your Mind Keep You Awake?"** — the first full build of this skill (60.0s, 1080×1920, 24 fps, −17 LUFS), made from the measured reference breakdown in `reference/BREAKDOWN.md`.

> A boy asks a teacher how to quiet a racing mind at night. The teacher says: sit down, tell your thoughts to stop. The boy tries hard — face tight, chest heavy — and gives up, exhausted: *"The harder I try to stop them, the louder they get."* The teacher points to a dark pond in the garden: *"If you slap the water, you make more ripples. But leave it alone, and calm will follow."* So the boy tries again, this time just following his breath. *"Feel it come in. Feel it go out."* And when he stops fighting, sleep finds him in the quiet.

Style as built: ink-wash brush animation on cream paper; the **teal pond is the only object in colour** (ripples pulse on the 72 BPM beat, splash burst on the slap line); music bed + water-plip/brush SBX under one calm male narrator; top captions in clean condensed sans with the key word in **teal bold-italic serif**; donghua Mode-A grade (teal `colorhold`, ink contrast, animated grain) at 1080×1920. Publish copy for this reel: `reference/PUBLISH-PACK.md`.

## Publishing metadata (automatic after each FULL FINAL render — never skip)

**Immediately after each full final video is rendered, automatically generate its publish pack** — title options, short + full description, hashtags, and tags (template + worked flagship example in `reference/PUBLISH-PACK.md`). Save it next to the video as `publish-<reel-slug>.md` and include it in the delivery report. No final reel is "done" until its publish pack exists. (10s samples/drafts do not need a pack unless one is promoted to final.)

1. **Title** (≤60 chars, question or paradox — the hook is the title; offer 1 primary + 2 alternates)
2. **Short description** (1–2 lines, ≤100 chars shown first: the struggle + the promise)
3. **Full description:** 2–3 sentence story précis in kid-simple English → what the viewer can do tonight (the one practice) → style/credit line (original ink animation, synthetic voice, no copyrighted material) → chapters if the reel is multi-part
4. **Hashtags:** 10–15, mixed broad + niche (`#shorts` first when publishing as a Short)
5. **Tags/keywords** for the upload form (struggle, teaching, and style terms)

Keep publish copy in the same simple, warm English as the script — no hype words, no ALL-CAPS, no emoji spam (0–1 max if the platform suits it).

## Files in this skill

| Path | What |
|---|---|
| `prompt/STORY-SCRIPT-PROMPT.md` | Master + short generation prompts (script, captions, shots, style lock) |
| `reference/BREAKDOWN.md` | Measured reference breakdown (specs, style/media/sound measurements, uncertainties) |
| `reference/PUBLISH-PACK.md` | Publish template + flagship reel's title, description, hashtags and tags |
| `reference/SCRIPTS-01-10.md` + `reference/PUBLISH-PACKS-01-10.md` | Ten ready scripts (stone/lantern/coal/bowl/ink/lotus/sand/window/rice/gong) with accent props, kid-simple flags, and a publish pack each |
| `scripts/render_full.py` | Full 60s renderer (7 shots, bubble, splash, close-up, ghost ending, music/SFX mix) |
| `scripts/render_v3.py` | 10s inkwash-accent sample renderer (Version B proof) |
| `scripts/render_samples.py` | Original 10s A/B samples + shared helpers (music, voice stretch) |
| `scripts/make_ass.py` | Dual-font ASS caption generator (Bahnschrift base, Georgia teal-italic keywords) |
| `scripts/ci_check.py` | CI validator (frontmatter, README sections, no-media policy, compile) |
| `hyperframes-full/index.html` | Route-R full composition (60s: boiling ink rigs, articulated arm/head arcs, parallax mist, bubble/splash/close-up shots, dual-font captions) |
| `CHANGELOG.md` | Update log (Keep a Changelog) — append an entry for every skill/repo change, in the same commit |

## Pitfalls (full log in `troubleshoot.md`)

- PIL `ImageDraw` **overwrites** alpha — accumulate washes by compositing per-pass overlays or figures turn ghost-pale.
- ffmpeg `apad+atrim` (and `areverse` chains) can deadlock with 0-byte output — pad/trim in Python instead.
- Frame count bug `int(W * DUR * FPS)` renders width× too many frames — assert `frames == DUR × FPS`.
- Aggressive pause-trim destroys calm narration pacing — trim lightly or not at all for fable pace.
