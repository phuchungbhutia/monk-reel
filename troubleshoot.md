# Troubleshooting — Monk Reel

Every problem hit while building/running this skill, with cause and the fix that shipped.
Read this before debugging — most traps are environment-specific and repeat.

---

## 1. Setup & environment

### 1.1 `rea-video`/tools not on PATH in a fresh shell
- **Problem:** `The term 'rea-video' is not recognized...` after `pip install` succeeded.
- **Cause:** pip scripts dir not refreshed in the current shell session.
- **Fix:** open a new terminal, or run via the interpreter: `python -m rea_video ...`. Verify with `--help` before assuming install failed.

### 1.2 Multi-account `gh` — wrong account commits/pushes
- **Problem:** repo created under the wrong GitHub account on machines with two logged-in accounts.
- **Cause:** `gh` keeps multiple accounts; only one is active.
- **Fix:** run `gh auth status` first and confirm the **Active account**; switch with `gh auth switch` if needed. Never infer the owner from the machine username.

## 2. Dependencies

### 2.1 No manifest → "works on my machine"
- **Problem:** scripts import PIL/numpy/edge-tts with nothing declaring them.
- **Cause:** research scripts grew without a `requirements.txt`.
- **Fix:** this repo ships `requirements.txt` (Pillow, NumPy, edge-tts); CI installs it and byte-compiles every script.

## 3. Build & typecheck

### 3.1 Frame-count bug renders 720× too many frames
- **Problem:** `N = int(W * DUR * FPS)` → 172,800 frames for a 10s clip; render "hangs" for 20+ minutes and fills the disk with PNGs.
- **Cause:** width `W` (720) multiplied into the frame count by mistake.
- **Fix:** `N = int(DUR * FPS)` and assert `frames_written == DUR * FPS` before encoding. Kill runaways with `taskkill /PID <pid> /T /F` (kills the child Python too; a lone wrapper PID reports ≈0 CPU).

## 4. Runtime

### 4.1 ffmpeg `apad+atrim` (and `areverse` chains) deadlock — 0-byte output forever
- **Problem:** encode process runs indefinitely, output file stays **0 bytes** (`LastWriteTime` frozen). Occurs with `apad,atrim` and with `areverse,silenceremove,...,areverse` chains on this ffmpeg build.
- **Cause:** infinite padding + reverse-buffering starve timestamp EOF propagation.
- **Fix:** never chain `apad/atrim/areverse` for voice fitting. Trim heads with `silenceremove` only, speed-fit with `atempo`, and pad/truncate to duration **in Python** (numpy zeros) when mixing. Kill with `taskkill /PID <wrapper> /T /F`.

### 4.2 PowerShell mangles inline `python -c` and reports phantom failures
- **Problem:** parser errors on quotes/braces/backticks in one-liners; `NativeCommandError` with exit code 1 from `gh`/`ffmpeg` stderr even on success.
- **Cause:** PowerShell quoting rules; PowerShell surfaces native stderr as errors.
- **Fix:** write generators/checkers as **files** (`write` tool) and run the file. Judge `gh`/`ffmpeg` success by output text (e.g. `[new branch]`, probe results), not `$LASTEXITCODE` alone. No `&&` (use `;`), no heredocs.

### 4.3 PIL `ImageDraw` overwrites alpha — washes render ghost-pale
- **Problem:** ink figures come out near-transparent gray despite dark fill colours.
- **Cause:** `ImageDraw.polygon(..., fill=rgb+(alpha,))` **replaces** pixels including alpha; stacking translucent passes never accumulates (each pass resets alpha to the same low value).
- **Fix:** composite each wash pass on its own overlay with `Image.alpha_composite`, or draw the first pass near-opaque. Helper: `wash_poly()` in `scripts/render_v3.py`. Related: after compositing returns a *new* image, paste back into the caller's layer (`orig.paste(layer, (0,0), layer)`) or accepted draws silently vanish.

## 5. Media / pipeline

### 5.1 Aggressive pause-trim destroys calm narration pacing
- **Problem:** a 63.5s calm read trims to 47.0s — the breath pauses that carry the fable are gone.
- **Cause:** documentary pause-trimmer rules (pause → 0.10 + 0.30×) applied to fable pacing.
- **Fix:** for monk reels, keep natural pauses; fit duration with `atempo` (±10%) and Python-side padding. Reserve aggressive trims for dense explainers.

### 5.2 Donghua grade banding on cream paper
- **Problem:** `eq=contrast=1.35` turns soft mist bands into hard horizontal stripes and paper gray.
- **Cause:** contrast crush amplifies faint mist rectangles in the source frames.
- **Fix:** contrast ≈ **1.18**, brightness 0.0, gamma 0.98 for cream-paper sources (skill's 1.35 tip is for saturated colour clips). Re-check a close-up still after every grade change.

### 5.3 Accent overlay bleeds over the close-up robe
- **Problem:** beat ripples draw across the giant robe in the punch-in close-up shot.
- **Cause:** accent overlay applied uniformly to every frame.
- **Fix:** scope overlays per shot — skip pond ripples during the close-up segment (`seg != 12` guard in `render_full.py`).

### 5.4 Floating heads at final resolution
- **Problem:** at 1080×1920 the monk's head visibly detaches from his robe (17px gap).
- **Cause:** head centre placed one radius above the robe top in 720p design space.
- **Fix:** overlap geometry deliberately (`hy = sh - 30` for r=25 heads) and always QA a full-resolution still, not just contact tiles.

## 6. QA & finishing

### 6.1 Loudness overshoot after `loudnorm`
- **Problem:** single-pass `loudnorm` lands ≈1 dB off target with true-peak surprises on AAC.
- **Cause:** loudnorm is measurement-based; AAC encoding adds overshoot.
- **Fix:** master to I=−17 with TP=−1.5 headroom, then **measure the encoded file** (`loudnorm=print_format=json`) and re-encode if TP > −1.0. Targets here: −17.3…−17.9 LUFS, TP ≤ −1.4 typical.

### 6.2 Proportional caption timing drifts from speech
- **Problem:** caption blocks placed by word-count proportion can sit ~0.5s off the actual line starts after `atempo`.
- **Cause:** pauses are not word-proportional.
- **Fix:** acceptable for fable pacing at ±0.5s; for word-accurate sync, run forced alignment (see the `tts-friendly-scripting` skill) and rebuild boundaries from word timestamps.

### 6.3 HyperFrames rig QA: teal keyword contrast + safe-area sizing
- **Problem:** `npx hyperframes check` fails contrast on teal keywords (`#0096A5` on cream = 2.55:1, need 3:1) and warns caption lines spill past TikTok/Shorts safe areas.
- **Cause:** accent teal chosen for the pond is too light for small text on pale paper; 60px caption lines are near full-bleed width.
- **Fix:** deepen keyword-only teal to `#008896` (≥3:1; pond graphic keeps the brighter teal), drop caption base to 52px / keyword 58px. Gate: `npx hyperframes check` must pass with 0 errors before snapshot review.

### 6.4 SVG gesture rotation sign (arm raises across the body instead of up)
- **Problem:** teacher's raised-hand gesture rotates the arm across his torso instead of lifting it.
- **Cause:** SVG y-down coordinates — rotating a down-pointing arm group by −58° swings the opposite way from intent.
- **Fix:** raise with a large **positive** rotation (≈+125° around the shoulder `svgOrigin`) for a down-left arm; verify with a mid-gesture snapshot (`--at` the gesture hold), not just the endpoints.

## 7. Publishing & repo

### 7.1 Media binaries creep into git
- **Problem:** a 180 MB MP4 or 1,440 frame PNGs nearly get committed.
- **Cause:** render outputs live next to sources by default.
- **Fix:** `.gitignore` excludes all media + frame dirs; `scripts/ci_check.py` fails CI if any media file is tracked. Attach finished reels as **Release assets**, never commit them.

---
*Last updated 2026-12-15 alongside the first full 60s Version-B build. Add an entry whenever a problem costs more than 15 minutes to diagnose.*
