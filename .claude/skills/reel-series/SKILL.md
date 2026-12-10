---
name: reel-series
description: Lessons and scripts from making Vinit's AI-inference Instagram Reel series (ep00 onward) with HyperFrames - the narrator voice (stock Kokoro male, not his cloned voice), pronunciations, retiming scenes to the voice, sound levels, this cloud environment's network quirks, and the delivery checklist. Read it before starting or changing any episode in videos/, and before any voiceover work for Vinit.
---

# Vinit's reel series: what ep00 taught us

Read `/hyperframes` first for the render contract; this file holds only what is specific to this series and this environment. Add to it whenever an episode teaches something new.

## The series
- Instagram Reel, 1080×1920, 30 fps, **up to ~85 s is fine** (Vinit, ep02: "even if it's 79 seconds, that's fine"). Keep the facts and a natural pace rather than cutting to hit 60. Aim for 60–80 s. One folder per episode: `videos/epNN-<slug>/` with STORYLINES.md → SPEC.md → SCRIPT.md, then index.html + `compositions/` (one scene per script line).
- Look carried over from ep00 (keep it unless Vinit asks): sand ground #E6D8BF with a 4% navy grid, ink navy #14213D, one green accent #00C46A, Inter 900 titles at x=90, engineering line art, the endless zoom through a green dot at (540,760). Handle on the end card: **@vr_waingankar**. Photo: `videos/ep00-series-intro/assets/vinit.jpg`.
- Vinit is a **Senior AI Architect and Tech Lead** (name card: "Sr AI Architect · Tech Lead"). His name is spelled **Vinit** on screen but said **"Vineeth"** (vi-NEETH).
- Vinit follows on his iPhone: keep replies short, send files with SendUserFile, and send A/B samples when a choice is his to make (he picked the voice from three samples).

## Environment gotchas (cloud session)
- **GSAP**: the jsdelivr CDN is blocked. Copy the vendored `assets/vendor/gsap.min.js` from ep00.
- **Hugging Face**: huggingface.co resolves, but weights come from `*.hf.co` CDNs (`cas-server.xethub.hf.co`, `us.aws.cdn.hf.co`), which must be in the environment's allowed domains. If downloads 403, tell Vinit to add `*.hf.co` (environment settings → Network access) and stop.
- **PyTorch CPU index** (download.pytorch.org) is blocked: install from plain PyPI (`uv pip install chatterbox-tts`; it pulls the CUDA wheel, which still runs on CPU, ~3 GB).
- `pip install git+https://github.com/...` is refused by the permission classifier. Use PyPI packages only. `melotts` on PyPI is broken (sdist missing requirements.txt).
- Chatterbox imports `perth`, which needs `pkg_resources`: `uv pip install "setuptools<81"`, or the watermarker is None and loading fails.
- `npx hyperframes transcribe` can't fetch its whisper model (node can't reach the HF CDN). Fetch it in Python and copy it in:
  `hf_hub_download('ggerganov/whisper.cpp', 'ggml-small.en.bin')` → `~/.cache/hyperframes/whisper/models/`.
- Use Python 3.11 venvs in the scratchpad (`uv venv -p 3.11`); run scripts with `python -I`.
- Background "wait then run" loops: never `pgrep -f "<pattern>"` with a pattern that also appears in the waiting command itself. It matches itself and waits forever (cost us ~20 min). Wait on a PID or an output file instead, or just run jobs one after another.

## Script structure: Minto Pyramid (required for every episode, from ep07 on)
Vinit's rule: every video follows Barbara Minto's Pyramid Principle. **Answer first, then the reasoning.** Write the pyramid before any VO line, in `PYRAMID.md` (template: `PYRAMID_TEMPLATE.md` in this skill), and build the script from it.

**The pyramid**
- **Answer (apex):** the episode's main point in one sentence: a recommendation or a claim, not a topic ("Put static content first, and prefix caching computes your system prompt once", not "About prefix caching").
- **Key points (3–5):** each one answers the "why?" or "how?" the answer raises (vertical logic). They must be **MECE**: no overlap, no gaps. They must also be **the same kind of idea**, ordered by time (steps), structure (parts), or importance (biggest first) (horizontal logic). Say which ordering you used.
- **Evidence:** under each key point, the facts, numbers and examples from the source, never invented.

**SCQA opening.** It maps onto the series opening, which stays: hook → name card → recap.
| Beat | Job | Where |
| --- | --- | --- |
| **C**omplication (as the hook) | what goes wrong or changed, in one tense line on frame 0 | hook scene |
| (name card) | "Hi, I'm Vineeth…" | intro scene |
| **S**ituation | the context everyone agrees on, usually the previous episode's point | recap scene |
| **Q**uestion | the question the complication raises, said and shown as a title | its own short scene |
| **A**nswer | the apex sentence, said within the first ~20 s and shown as an answer card | its own scene |

**Body and close**
- One scene, or a short group of scenes, per key point, in the pyramid's order. Each opens on the point stated as a claim (title), then shows its evidence.
- A small **pyramid map** (apex plus 3–5 boxes) is the series navigation device. It appears after the Answer and returns at each key point with that box lit, so the viewer always knows where they are. Keep it small and inside the 168–1330 px band; it's a map, not a docked logo.
- **Close:** restate the answer in one line (the "so what"), then the end card for the next episode.
- Checks before writing lines: Does every key point answer the apex's why/how? Is any point overlapping another (not ME) or missing (not CE)? Are there 3–5 points at each level? Is the answer said before the first key point?

**Example (architecture proposal):** Answer: "Move inference to vLLM on our own GPUs." → Why: 40% cheaper · lower p95 latency · no vendor lock-in → Evidence: a benchmark for each.

## Voiceover: Vinit's own recordings (from Dec 2026)
Vinit records every episode himself, reading `videos/RECORDING_SCRIPTS.md` (the Minto-format scripts for Ep 0–8). He sends one `.m4a` per episode, with ~1 s of silence at the start and ~1 s pauses between numbered lines.
- Never commit the raw recording. Put the cleaned voice in `assets/vo.m4a`.
- Split on the pauses (ffmpeg `silencedetect`), trim each line, transcribe each line on its own to check it against the script and get word times, then rebuild with `build_vo.py`-style gaps and `loudnorm=I=-16:TP=-1.5:LRA=9`. Keep his natural pace: no tempo changes beyond ±3%.
- If a line is missing or garbled, ask him to re-record just that line. Never patch it with TTS.
- Kokoro (below) is now only the fallback and the scratch voice for timing drafts.

## Voiceover: stock male narrator (fallback; series voice ep01–ep06)
**Don't clone Vinit's voice.** He tried it (Chatterbox, several settings) and it didn't sound good; he asked for a default male voice.
Use **Kokoro** (Apache-2.0, PyPI `kokoro>=0.9.4`, weights `hexgrad/Kokoro-82M`), voice **`am_michael`**, speed **0.95** (`scripts/kokoro_vo.py`). It runs in seconds on CPU, and the shared `en_core_web_sm` download works.

1. **Pronunciation overrides** (Kokoro markup `[word](/phonemes/)`; check with `KPipeline(lang_code="a").g2p("word")[0]`):
   | Word | In the TTS line | Why |
   | --- | --- | --- |
   | Vinit | `[Vineeth](/vɪnˈiθ/)` | plain "Vineeth" is stressed VIN-eeth; he wants vi-NEETH |
   | CUDA | `[CUDA](/kˈudə/)` | otherwise spelled out C-U-D-A |
   | vLLM, SGLang, KV, Hopper, Blackwell, quantization | write as-is | Kokoro gets these right (SGLang → S-G-Lang) |
   Add new terms here as episodes need them.
2. **Verify every line**: transcribe each clip on its own and compare with the script. All 11 ep00 lines were clean first time (whisper writes the name as "Veneeth", which is right).
3. **Length**: Kokoro at 1.0 ran 48 s for the ep00 script. Speed 0.95 plus 0.45 s pauses (1.0 after the hook, 0.9 after a dense line, 0.8–1.1 before the payoff and the end card) landed at 58 s.
4. **Assemble** (`scripts/build_vo.py`): trim each clip's edge silence
   (`silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,` same again`,areverse`), join with pauses, then `loudnorm=I=-16:TP=-1.5:LRA=9` → AAC 192k `assets/vo.m4a`.

### If voice cloning ever comes back (history from ep00)
Chatterbox (MIT) via `scripts/clone_voice.py`: the raw sample is never committed and is used for tone only; use a pause-free reference; Vinit preferred `cfg_weight=0.3, exaggeration=0.6`. Chatterbox misreads acronyms (spell them out: `vee-ell-ell-em`, `ess-jee-lang`), slurs contractions, drifts to an American accent, and needs 1.5–2 min per line on CPU with retakes.

## Retime the film to the voice
- The voice is the clock. `scripts/retime_to_vo.py <project> <layout.json>` sets each scene to start **0.15 s before its line** (frame-snapped), the root duration to the VO length, each camera exit at duration − 0.5 s, and the dot's travel to finish before the exit. It also moves the SFX and adds the `<audio id="vo">`. It can be re-run after VO changes.
- **Word-synced beats are manual.** Take word times from **per-line** transcripts plus the layout's line starts. The whole-file transcript drifts ±0.5 s. Beat at scene time = word time in clip + (line start − scene start ≈ 0.14 s). ep00 synced beats: GPU names highlight on "Hopper"/"Blackwell"; software stack layers drop on "CUDA", "vLLM", "SGLang" (function stagger `(i) => [...][i]`); end-card follow line on "Follow"; the "chapter 0" subline on "chapter zero".
- A line that is long relative to its visuals leaves dead air: add a beat (ep00 added a small scale punch on "Inference"), or lengthen the pause instead of stretching the line.

## Episode log
- **ep00** series intro (storyline A, endless zoom). **ep01** Chapter 0: Inference (A + B + C mix: stall → stack rebuilds → runtime stack → six dials). **ep02** Batching (grid + bus hook + two clocks, 80 s). **ep03** Continuous batching, in depth (padded grid → 693 → ragged row → block-diagonal mask → token budget M, 83 s). **ep04** Asynchronous batching (kitchen hook → CPU/GPU lanes → streams/events → slots A/B → carry-over → two stopwatches, 85 s; source: HF blog continuous_async). **ep05** Caching overview (barista hook → three-floor building KV/prefix/semantic → use-case table, 86 s). Caching is a mini-series from one article (Machine Learning Mastery, Bala Priya C): **ep06 KV caching** (done, 73 s: re-read hook → Q/K/V → attention → recompute vs load 99), **ep07 prefix caching**, **ep08 semantic caching**, one concept each, with the plan in `videos/ep05-caching/STORYLINES.md`. Bonus episodes: **bonus-nondeterminism** (batch invariance, 91 s) and **bonus-gsq-rco** (GSQ + RCO quantization, 95 s; MindStudio blog on Das Lab's work), both in Minto format with Kokoro VO pending Vinit's review. After that come quantization, speculation, parallelism and disaggregation.
- When Vinit just says "go" for a planned episode, skip the storyline round: write PYRAMID.md, build the usual mix (complication hook, answer card, one scene group per key point with the pyramid map, answer restated) and send the render.
- Long sources become mini-series: a high-level overview episode first, then one concept per episode (Vinit's rule from ep05).
- Storylines still differ in device, form and look, but every storyline uses the same Minto pyramid (above). Write the apex and key points into STORYLINES.md once, above the options.
- Vinit tends to answer "Mix" to the three storylines: keep the clearest one as the spine, the most visual opener as the hook, and the bold one as the ending.
- **Episode opening (Vinit's rule from ep01):** hook → his intro (same name card as ep00: photo, "Vinit", "Sr AI Architect · Tech Lead", spoken "Hi, I'm Vineeth, a senior AI architect and tech lead.") → a 2–3 s recap of the previous episode → the topic. Budget ~10 s for these three.
- The name reads cleanest at speed 0.95: at 1.04 whisper heard "Vanith", so generate the name line at 0.95 even when the rest runs faster.
- Script length: Kokoro `am_michael` at 1.0 speaks ≈ 2.4 words/s. About **130 words** is ~60 s of narration and **~180 words** is ~80 s. ep01's first draft (~180 words) ran 77 s.
- Vinit sends source text from a book (Baseten's on inference). Paraphrase it, keep only its facts, and drop first-person company anecdotes.
- When Vinit says "mix with more of X", keep X's spine and borrow one device each from the others.

## Build lessons (bonus episodes)
- **Never give an element the id `<scene>-big`** either: `BIG()` already uses it for the faint background letter, so `#ans-big` restyled that letter (small, green, pulsing) in both bonus answer scenes. Name headline divs `-hd`. Reserved ids per scene: `<scene>-w`, `<scene>-big`, `<scene>-kick`.
- A source site that WebFetch can't resolve (mindstudio.ai): add the host with update_environment, then plain `curl` plus `scratchpad/html2txt.py` (run with `python -I`). Skip the page's ads and product promos.
- Kokoro: `[Das](/dˈɑs/)` (else "duz"), `[Qwen](/kwˈɛn/)` (else "Q-wen"), `[Riemannian](/ɹimˈɑniən/)`. GSQ, RCO, GPTQ, ISTA are spelled out correctly as written.
- The first full draft of a Minto script with 4 points runs long (~107 s for 250 words). Budget ~215 words for ~90 s, and keep secondary facts (VRAM, build sizes, model name) on screen only.

## Build lessons (ep05)
- A blocked source site: add the exact host to the environment with update_environment (get_environment first). WebFetch may still fail to resolve; plain `curl` (no spoofed User-Agent) works, then extract the text locally with a small HTML-to-text script run with `python -I`.
- `data-layout-ignore` on small repeated cell labels clears text-hold and type-floor noise, but the check then ignores their motion too: add a caption so a scene doesn't read as "nothing changes".
- White text on the red hatch fails contrast. Use navy text on a light red (#F6D5CE) with a red border.

## Build lessons (ep04)
- Vinit may send just a URL. Fetch it with WebFetch, ask for a faithful summary with exact numbers, and treat that as the notes.
- Reveal labelled blocks with a clip-path wipe, not `scaleX`: scaling squashes their text below the 28 px floor.
- Kokoro + whisper: "[CUDA](/kˈudə/) graph" transcribes as "coup de grâce". Say "captured graph" and put "CUDA graphs" on screen.
- A dense explainer over 85 s: move exact figures (batch size, token counts, before/after seconds) to the screen and speak the headline number only.

## Build lessons (ep03)
- **Never give an element the id `<scene>-w`**: that's the scene wrapper `scene()` creates, so `#decode-w` hit the wrapper and the label's clip reveal blanked the whole scene. Name labels `-wl`, `-lb` and so on.
- A later `fromTo` on the same element re-renders its from-state at creation, undoing an earlier hide (e.g. `scale: 0`). Use `tl.to` for pulses on elements that animate in earlier.
- Counting numbers: `tl.fromTo(el, { textContent: 0 }, { textContent: 693, snap: { textContent: 1 } })` is deterministic and seek-safe.
- A label carried across a match cut still triggers the check's text-hold warning. Repeating it in the next scene is fine; ignore that warning.

## Build lessons (ep02)
- Start a new episode by copying `videos/ep02-batching/{gen_scenes.py,build_index.py}`. Both import the shared look from `scripts/reel_lib.py` (BASE CSS, `gpu()`, `gauge()`, `scene()`, `ENTER`, `EXIT`, `BIG`). Keep the VO text in `vo_lines.py` and the layout in `vo_layout.json` inside the episode folder.
- Children of a `.pn` panel are positioned relative to the panel. Don't reuse page coordinates for them (ep02's chat tokens rendered off-screen that way).
- Check SFX files for leading silence. `error.mp3` starts with 0.6 s of silence, and check flags it.
- The recurring name line ("Hi, I'm Vineeth…") is identical every episode: generate it at 0.95 and reuse it.

## Build lessons (ep01)
- `videos/ep01-inference/gen_scenes.py` generates every scene from one shared CSS and helper set (GPU card, gauge, stack layers). Copy it for the next episode and change the scene bodies.
- **SVG gauge needles**: set the start with `tl.set(sel, { rotation, svgOrigin: "200 200" }, 0)`, then `tl.to(..., { rotation, svgOrigin })`. A `fromTo` whose from-state lacks `svgOrigin` rotates around the wrong point and the needle vanishes.
- **Hidden-at-start elements**: put `opacity:0` inline in the markup, not `tl.set(..., 0)` (lint: a set at 0 doesn't render on frame 0).
- **Green text on sand fails contrast** (1.6:1). Use a green underline bar or highlight (`.g`) instead of coloured text.
- "One frame that rebuilds" across scenes: give the scenes identical element positions and render earlier layers statically, with no entrance/exit zoom between them. That makes hard match cuts.
- Keep slider and track geometry inside its panel's inner width (900 px panel → ≤ 860 px of content).

## Craft rules `hyperframes check` enforced on ep00
- Text must stay on screen at least **0.5 s + 0.3 s per word** (5 words → 2.0 s, 7 → 2.6 s). The hook's input text and the answer bubble both tripped it: start text earlier or give the scene more room in the VO.
- Nothing may stay still for more than **3 s**: add a beat or use `data-hold` deliberately.
- Short layer drops passing over a title raise only an info-level overlap note; that's fine.

## Sound under voice
Whooshes 0.2 (three takes rotated, one per dive, 0.35 s before each cut), send click 0.4, riser 0.22 into impact 0.35 on the answer, end-card pop 0.3, VO 1.0. Final mix measured ≈ −16 LUFS. No music source is available in this environment.

## Delivery checklist
1. `npx hyperframes@<pinned> check --json`: 0 errors, and weigh each warning.
2. `snapshot --review` and look at both beat sheets (thumbnail, name card, every chapter mid-frame, answer, end card); update `REVIEW.md`.
3. `render -q delivery -o renders/epNN-final.mp4` (~2 min for 60 s), then ffprobe the duration and size.
4. SendUserFile the MP4 to Vinit, mentioning anything to listen for (names, acronyms).
5. Commit (VO, transcript, compositions, index, REVIEW.md, render; never the raw sample) and `git push -u origin master`.
