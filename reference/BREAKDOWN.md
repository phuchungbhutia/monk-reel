# Reference breakdown — measured specs of the source reel

Source: YouTube Short `uvmCJ3--yjk` — "How do you stop a racing mind? A wise monk's teaching" (Tao Meditations), dissected with rea-video (agent visual review, 7/7 shots; no VLM, audio judged from stems/waveforms — see Uncertainties).

## Container

| | |
|---|---|
| Duration | 61.3 s |
| Size (as served) | 720×1280 (9:16), 24 fps |
| Shots | 7 (6 dissolves, 0 hard scene cuts) |
| Mean shot length | 8.8 s (5.9 cuts/min) |

## Picture (all 7 shots: code/template render)

Hand-drawn-feel **vector ink animation built in code** — not filmed, not AI video. Evidence: perfectly stable outlines, flat palette, limited pose-swap animation (characters jump between poses), translucent "ghost" copies overlapping during transitions, zero texture flicker or morphing.

- **World:** flat cream void (#E9DBC0-class), thin wavy water lines low in frame, flat rocks, sparse grass tufts, huge empty upper area left for captions.
- **Characters:** disciple (conical hat, spiral shoulder motif, dark robe) + bald monk (dark robe, cane when standing). Same designs in every shot.
- **Camera:** locked-off static wide, except a thought-bubble grow (shot 2) and a zoom-dissolve punch-in to a profile close-up (shot 6).
- **Transitions:** every change is a 0.2–0.5 s dissolve with ghost layering — no cuts, wipes, or whip moves between scenes.

## Shot map

| # | Time | Beat |
|---|---|---|
| 1 | 0.0–19.2s | Seated pair by water; question + first instruction; wave intrudes ~5s; seeker strains, bows head, gives up |
| 2 | 19.2–25.3s | Thought bubble dissolves in (miniature pair inside); confession: the harder he tries, the more he thinks |
| 3 | 25.3–37.2s | Monk explains the river metaphor; seeker hauls ropes/stakes (metaphor acted out); monk stands with cane |
| 4 | 37.2–40.0s | Bridge: standing monk, kneeling seeker — "But direct it, and it will follow." |
| 5 | 40.0–49.7s | Seated dialogue: "What do you mean?" → second instruction (follow the breath) |
| 6 | 49.7–52.8s | Punch-in close-up profile on "Feel it come in. Feel it go out." |
| 7 | 52.8–61.3s | Wide again, ghost close-up fades; eyes close; opening pose rhymes at the end |

## Text (packaging layer)

- Top-centre captions, black serif book font, 1–3 lines, centered; measured line height ≈ 3.0–4.4% of frame height (~38–56 px at 720×1280).
- **Hard cut in/out per line** (no fade/typewriter/karaoke). Italic emphasis on single key words ("*Exactly.*", "*direct*").
- Captions carry the full narration verbatim, dialogue in quotes. ~18 caption blocks (27 OCR lines incl. transitional duplicates).

## Sound (measured from stems)

- **Voice:** single male narrator for all roles (pitch ≈135 Hz). TTS-vs-human is *unconfirmed* (tool heuristic 64% TTS / 27% human; no listening check). Calm story pace ≈2.3 words/s overall; teacher lines slower/flatter, seeker lines faster/higher; 0.6–0.9s pauses before key lines.
- **Music:** detector verdict `Music: False`. Stem energy exists only under the opening (~0–9s, ≈ −16 to −24 dB relative to voice) then falls to separation leakage (≈ −44 dB relative) — effectively **voice-only after a faint intro sting**. Identity of the sting is *unconfirmed*.
- **SFX:** none detected (0 events). Not beat-synced. Overall ≈ −17.7, peak −1.3 dB.

## Our Version-B defaults (what this skill does differently, by design)

The reference has no music bed and no colour; this skill's locked style adds, deliberately: one teal accent object with beat-synced ripples (72 BPM), a soft music bed + water/brush SFX under the voice, teal-italic caption keywords, and the donghua Mode-A ink grade at 1080×1920. See `SKILL.md` → "Hard style rules".

## Uncertainties (honest limits)

- No VLM configured during dissection; shot classification rests on pixel statistics + agent visual review of frames.
- Audio was not listened to: TTS-vs-human, sting identity, and any very light SFX remain *unconfirmed*.
- Exact caption font is identified by class (serif book face), not by name.
- ASR transcript contained errors (e.g. the "Sit down, take a deep breath" line); on-screen captions were treated as authoritative.
