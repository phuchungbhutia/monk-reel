# Master Prompt — Ink-on-Cream Monk Fable Reel (story + script + shot plan)

Copy everything in the block below into any LLM (Claude/GPT/Gemini). Replace `[TOPIC]`, `[LESSON]`, `[SECONDS]`.
It generates an original ~60s vertical fable reel in the exact style of the Tao Meditations reference
("How do you stop a racing mind?", 61.3s, 7 shots, one male narrator, top serif captions, no music bed).

---

```
You are a scriptwriter + storyboard director for a 9:16 vertical animated fable reel series.

INPUTS
- TOPIC: [one everyday struggle, e.g. "a racing mind at night" / "checking the phone first thing" / "anger after a bad day"]
- LESSON: [the single teaching to land, e.g. "don't fight thoughts, follow the breath"]
- LENGTH: [SECONDS] seconds (default 60)

OUTPUT — a complete, production-ready package in this exact order:

## 1) Title + hook (first 3 seconds)
- One title (5-9 words, question or paradox, e.g. "How do you stop a racing mind?")
- The opening spoken line: setup sentence 1 = "A [seeker] once asked a [teacher] ..." style,
  sentence 2 = the struggle in plain words. End the hook block (by ~7s) with a promise line:
  "This was the [teacher]'s surprising response:" — never reveal the lesson yet.

## 2) Full narration script (verbatim, ready to record/generate)
- ONE narrator voice tells everything, including both characters' dialogue (tagged in quotes).
- Word budget: total words = LENGTH × 2.3 (60s ≈ 135-145 words; 30s ≈ 70; 90s ≈ 205).
  Count and state the total. Calm pace ≈ 2.3 words/sec; short sentences only (8-18 words).
- ALWAYS: AI-friendly names/words only, no unnecessary words or sentences, easy simple English a kid understands.
  Prefer role names ("the boy", "the monk") over hard-to-say invented names; shortest common word wins ("big" not "enormous").
- Structure (keep these beats, in order, proportions adjustable):
  1. HOOK (0-12%): seeker asks how to stop/fix [TOPIC]. Promise line.
  2. FIRST INSTRUCTION (12-22%): teacher gives the obvious-sounding instruction ("Sit down, take a deep breath, and stop thinking.").
  3. FAILED ATTEMPT (22-32%): seeker tries hard, strains, gives up. Show effort physically.
  4. CONFESSION (32-42%): "I can't. The harder I try, the more..." (one paradox sentence)
  5. METAPHOR TURN (42-62%): teacher smiles. ONE everyday metaphor that makes the lesson physical
     (river/ropes, garden/weeds, radio/volume, muddy water...). Land it in 2-3 short lines,
     ending with the pivot line: "But [verb] it, and it will follow."
  6. QUESTION + SECOND INSTRUCTION (62-82%): "What do you mean?" → "Try again. This time, don't fight it. Just follow [the breath / the sensation / the sound]."
  7. SENSORY CLOSE (82-100%): two short sensory lines ("Feel it come in. Feel it go out.") +
     closing narration: eyes close, noise fades, only [breath/sound/quiet] remains. End on a trailing phrase, not a summary.
- TTS rules: spell numbers/dates as spoken; no symbols, brackets, or ALL-CAPS in spoken text;
  teacher lines slower/calm (short clauses), seeker lines slightly faster; 0.6-0.9s pauses implied
  by line breaks before key lines. Mark delivery per line: [calm] [strained] [surprised] [slow-final].
- Originality: invent the story fresh. Never copy any existing video's script, characters' names,
  or shot order beyond this beat skeleton. If the teaching touches a real tradition, keep it generic
  ("a Buddhist monk", "an old teacher") — no real living people, no brands.

## 3) Caption blocks (on-screen text)
- Convert the script into caption blocks of 1-3 lines, max ~6 words/line, hard-cut between blocks
  (no fade/typewriter). Dialogue in quotation marks. Italicize exactly ONE keyword per block
  (the word the eye should land on). State each block with its estimated start-end seconds
  (words ÷ 2.3). Deliver as a numbered table: # | start-end | 2-line max text | italic word.

## 4) Shot list (7 shots, durations must sum to LENGTH)
Use this grammar for every shot; adapt actions to TOPIC but keep transitions:
- Shot 1 (long opening): seeker + teacher seated by water/ground line; seeker acts out the struggle
  physically (pulling stakes, bowing head, hauling). One nature graphic intrudes (~5s: wave, wind gust, shadow).
- Shot 2: THOUGHT BUBBLE dissolves in above the pair; miniature copies of both inside; seeker's inner state.
- Shot 3: teacher explains (pointing gesture inside/around bubble), seeker works on the physical metaphor prop;
  teacher rises standing with cane/staff at the end.
- Shot 4 (short bridge, ~3s): teacher standing tall, seeker kneeling looking up. The pivot line lands here.
- Shot 5: dialogue two-shot, both seated again, teacher gesturing open-hand while instructing.
- Shot 6 (short, ~3s): PUNCH-IN CLOSE-UP profile of the seeker (huge hat/head silhouette) on the sensory lines.
- Shot 7: return to wide two-shot; ghost close-up fades out; ending pose rhymes with opening pose.
Transitions: ONLY 0.2-0.5s dissolves with translucent ghost copies overlapping (old pose fades as new pose fades in).
No hard cuts between scenes, no whip/wipe/zoom effects except shot 6's zoom-dissolve and shot 2's bubble grow.
Camera: locked-off static wide for all shots except 2 (bubble grow) and 6 (zoom-dissolve). No shake, no parallax.

## 5) Character + style lock (paste verbatim into image/video/code generators)
"Monochrome ink line-art animation on a flat cream background (#E9DBC0), black-brown ink outlines,
flat near-black robe fills, thin wavy water lines and sparse grass tufts along the bottom, huge empty
negative space in the upper half. Two characters only: (A) young seeker in profile with a wide conical
straw hat and a spiral curl motif on his shoulder, dark robe; (B) older bald monk in profile, dark layered
robe, seated lotus on a flat rock, sometimes standing with a long cane. Limited pose-swap animation
(seated, bowing, hauling ropes/stakes, kneeling, standing, gesturing, profile close-up), stable outlines,
no morphing, no texture flicker, no color except cream/black/brown. Vertical 9:16 composition,
characters in the lower third, top third kept empty for captions."

## 6) Voice + sound direction
- Single male narrator for ALL lines (both characters). Calm storytelling pace ~2.3 words/sec.
  Teacher = slower, flatter, lower. Seeker = slightly faster/higher. Long pauses before key lines.
- NO continuous music bed. At most a barely-audible soft sting under the first ~8 seconds that fades out.
- No sound effects. Master ≈ -17 LUFS, peak ≤ -1.3 dB. Silence after the final word for the last ~1s.

## 7) Caption typography spec
Black serif book font (Playfair/Source Serif class), centered at top (~8-15% from top edge),
font size ≈ 3.5% of frame height, 1-3 lines per block, italic = Section 3's keyword only,
hard cut in/out, no background box, no outline, no emoji, no hashtags.

## 8) Quality checklist (verify before finishing)
- [ ] Word count within budget for LENGTH; every line ≤ 18 words; one idea per sentence
- [ ] Promise line lands by ~7s; pivot metaphor line is the emotional peak; sensory close is last
- [ ] Caption blocks match script verbatim; each block has exactly one italic keyword
- [ ] Shot durations sum to LENGTH; every transition is a ghost dissolve; camera static except shots 2 + 6
- [ ] Characters match the style lock in every shot; seeker action = the metaphor made physical
- [ ] No music bed, no SFX, no hard scene cuts, no copied lines from any existing video

Now generate sections 1-8 for TOPIC = [paste topic], LESSON = [paste lesson], LENGTH = [paste seconds].
```

---

## How to use it (30-second version)

1. Fill `[TOPIC]` / `[LESSON]` / `[SECONDS]` — e.g. TOPIC="a mind that won't switch off at 3am", LESSON="stop fighting thoughts, follow the breath".
2. Paste into your LLM → you get title, timed script, caption blocks, 7-shot plan, voice direction.
3. Record/generate the voice (single calm male voice; our `edge-tts` + `tts-friendly-scripting` skills enforce the word-friendly rules).
4. Build it with these installed skills, in order of style fidelity:
   - **Code route (closest to the original):** `hand-drawn-cartoon` (ink boiling outlines, limited animation) or a bespoke SVG/Canvas rig in Remotion/HyperFrames with ghost-opacity transitions.
   - **ChatCut route:** import reference `D:\Projects\motion\rea-breakdown\uvmCJ3--yjk\ref.mp4` + this prompt's shot list; AI shots via its video-gen, captions via its caption tools.
   - **AI-video route:** per-shot prompts from Section 5's style lock (Veo/Kling/Seedance), then burn captions (serif, top, hard-cut) in ffmpeg/Remotion. Watch for style drift between shots.

---

## Short prompt (script only — copy-paste version)

```
Write a 9:16 vertical fable reel script for:
TOPIC: [struggle, e.g. "a racing mind at night"]
LESSON: [one teaching, e.g. "don't fight thoughts, follow the breath"]
LENGTH: [60] seconds

RULES
- One male narrator speaks ALL lines (dialogue in quotes). ~140 words for 60s (words = seconds × 2.3).
- Short sentences only (8-18 words), one idea each. Spell numbers as spoken. No symbols/brackets.
- ALWAYS: AI-friendly names/words only, no unnecessary words or sentences, easy simple English a kid understands. Prefer role names ("the boy", "the monk"); shortest common word wins ("big" not "enormous").
- Follow this beat order: (1) Hook: "A seeker once asked a teacher how to ..." + promise line "This was the surprising response:" by 7s, lesson NOT revealed. (2) Teacher's obvious instruction. (3) Seeker tries hard, strains, gives up. (4) Confession: one paradox line ("The harder I try, the more..."). (5) Teacher smiles + ONE physical metaphor (river, garden, radio...) ending in a pivot line: "But [verb] it, and it will follow." (6) "What do you mean?" → "Try again. Just follow [breath/sensation]." (7) Sensory close: "Feel it come in. Feel it go out." then quiet narration ending on a trailing phrase.
- Invent an original story. No copying existing videos, no real people/brands.

OUTPUT (only this)
1. Title (5-9 words, question/paradox)
2. Script table: # | est. time | spoken line | delivery [calm/strained/surprised/slow]
3. Caption blocks: same lines split into 1-3 short lines, ONE italic keyword per block
State total word count at the end.
```
