# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Full 60s Route-R composition (`hyperframes-full/index.html`, replaces the 10s proof): articulated SVG rigs with smooth arm/head arcs (strain lean, thought-bubble hands-up, pond point + splash burst, standing/cane pivot, raised-hand instruction, breath close-up, ghost-fade ending), parallax mist layers, boiling-ink filters, blinking/breathing idles. Earshot-generated SFX (water plips on beats, brush swishes, slap splash) in the v2 audio mix.

## [1.1.0] - 2026-12-15

### Added
- **Route R — HyperFrames ink-rig animation (preferred):** boiling-outline SVG rigs (head/arms/body parts) with anticipation, overshoot/settle, breathing + blink idles, in `hyperframes-proof/index.html` (opening 10s proof, same script/audio as the PIL samples).
- Automatic publish-pack generation after each **full final** render (title options, short + full description, hashtags, tags) saved beside the video as `publish-<slug>.md` — rule in `SKILL.md`, template in `reference/PUBLISH-PACK.md`.
- `troubleshoot.md` entries from the rig build: HyperFrames teal-contrast/safe-area tuning (§6.3) and SVG gesture-rotation sign (§6.4).

### Changed
- `SKILL.md` workflow now presents both animation routes (R: HyperFrames rigs, preferred · P: PIL reference renderer) sharing one script/caption/audio pipeline.
- `README.md` features, file tree, and deployment workflow updated for Route R.

## [1.0.0] - 2026-12-15

### Added
- Initial release: `monk-reel` agent skill (`SKILL.md`) for 60s ink-wash monk fable reels in the locked Version-B donghua-accent style.
- Story/script generation prompts — master prompt and short script-only prompt in `prompt/STORY-SCRIPT-PROMPT.md`, with the permanent rule: AI-friendly names/words only, no unnecessary words or sentences, easy simple English for kids.
- Measured reference breakdown of the source reel (`reference/BREAKDOWN.md`): 7 shots, ghost-dissolve grammar, top serif captions, single male narrator, voice-only audio after a faint intro sting.
- Publish-pack template and flagship worked example (`reference/PUBLISH-PACK.md`): title options, short/full description, hashtags, tags for *"Why Does Fighting Your Mind Keep You Awake?"*.
- Reference renderers: `scripts/render_full.py` (full 60s: bubble scene, pond splash, punch-in close-up, ghost ending, 72 BPM music + SFX mix), `scripts/render_v3.py` (10s inkwash-accent sample), `scripts/render_samples.py` (original 10s A/B samples + audio helpers), `scripts/make_ass.py` (dual-font ASS captions: Bahnschrift base, Georgia teal-italic keywords).
- Donghua Mode-A grade pipeline (ffmpeg `colorhold` teal isolation, ink contrast, animated grain, 1080×1920) and CI gate (`scripts/ci_check.py` + `.github/workflows/lint.yml`).
- `README.md` (templated), `troubleshoot.md` (ffmpeg `apad` deadlock, PIL alpha-overwrite washes, frame-count bug, grade banding, head-overlap fix), MIT `LICENSE`, `.gitignore` no-media policy — **no video/audio/frame files are ever committed**.

[Unreleased]: https://github.com/phuchungbhutia/monk-reel/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/phuchungbhutia/monk-reel/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/phuchungbhutia/monk-reel/releases/tag/v1.0.0
