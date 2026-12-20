# Book reel kit (DEV-36)

Start every Infinite Domino Effect reel here (DEV-8 Wave 4 episodes and the TikTok ad cuts). The kit wires a reel the same
way each time, so the Hub reviews the reel and not the setup. It is RYC's reel kit (DEV-35, ryc-store
`content/system/story3d/kit`) adapted for the book: the Domino House scene instead of product reels, the money-content
guardrails, Sam's cloned voice, and the disclaimer plate instead of a product photo end card.

## What the card asked for, and where it is

| DEV-36 item | Where |
|---|---|
| Disclaimer plate template | `plates.py`: `end_plate()` draws one dark plate (OUT NOW / Link in bio / Paperback · Hardcover · Kindle / Education, not financial advice), all inside y 270-1370. No AI-voice line on screen (Sam, Dec 20): `check-video` fails a video that shows one; the disclosure goes in the post copy (checked by `lint`) and the platform AI labels. `example_tag()` labels book numbers as the book's worked example. `python plates.py preview out.png --bg frame.jpg` shows it. |
| Loudness preset -14 LUFS, true peak <= -1.0 dBTP | `loudness.json` + `kit.py master MIX.wav OUT.wav` (gain to -14, 4x-oversampled limiter at -2 dBTP, level only). `check-video` re-measures the final MP4, because AAC can add peak. |
| Ghosting check for the first 1.5 s | `kit.py check-video`: a frame that sits halfway between its neighbours while the picture moves is a blend (real renders score about 0.5, minterpolate blends 0.1-0.25). Any in 0-1.5 s FAILs; later ones are listed as a LOOK. Plus `opening_strip.jpg` (every frame of 0-1.5 s). |
| Dim-shot check | `kit.py check-video`: splits at cuts and FAILs any shot under 80/255 mean luma; a shot under 75% of the median shot is a LOOK. |
| IDE lessons from LESSONS.md | `LESSONS_BOOK.md` (snapshot + which kit step covers each); `kit.py lessons` reads the live file on SamPC. The two IDE lines were logged Dec 17 from the pilot 1 send-back. |

Also wired in (from the RYC kit and the Engine): templates for the facts file, direction card (with Adopt/Adapt/Improve
and a story table written from `episodes.json`), screen text, post copy and the fresh-eyes score (the 9 book areas +
Sam's four areas); `lint` for the script-level gates; `gates` for one GATES.md block to paste on DEV-8.

## Use it

```
cd engine/book-reel-kit
python kit.py new pilot2 --title "The Saturday Shift" --chapter "Ch 11" --idea 11
#   Engine folder in /mnt/project-files/videos/wave4/pilot2/engine (kept out of this public repo) + stub in episodes.json
# fill facts.md, the direction card (Sam's 2-minute OK), the script; voice it with Sam's clone FIRST (one take, lineqc)
# write the episode's story list to the voice's word times, then:
python kit.py build pilot2        # story table on the direction card, narration into screen-text.md
python kit.py lint pilot2         # storycheck, hook, approved quotes, no advice words, numbers in facts, guardrails
# render frames through gpuq on SamPC; compose with plates.end_plate + kit.master (see compose_pilot1_v5.py)
python kit.py gates pilot2 --video /mnt/project-files/videos/wave4/pilot2/pilot2-v1.mp4
```

`gates` exits 0 only when the block says READY FOR HUB REVIEW. Then DEV-8 gets the block, the contact sheet, the opening
strip, the copy check and the fresh-eyes score, the "Hub review" label, and a ring. Sam gets the video itself in chat, never
a path.

`kit.py check-video ANY.mp4` runs only the video checks on any reel.

## Dry run (Dec 17)

| Check | Pilot 1 v4 (sent back by the Hub) | Pilot 1 v5 (after fixes) |
|---|---|---|
| Loudness | FAIL -16.9 LUFS, TP -1.6 | PASS -14.2 LUFS, TP -1.7 |
| Ghosting 0-1.5 s | FAIL 3 blended frames at 0.80-0.93 s | PASS 0 |
| Dim shots | FAIL wide shot 14.97-17.03 s at 73/255 | PASS darkest 91/255 |
| Disclaimer plate / AI plate | FAIL / FAIL | PASS (2.2 s) / PASS |
| Static holds | PASS (slow creep LOOKs) | PASS; LOOK 0-3.3 s barely moving (the fresh-eyes hook note) |

The kit catches every machine-checkable item the Hub sent back on v4, and passes v5. `lint pilot1` also found one real gap:
the post copy's "86%" is not in pilot 1's facts.md (the math is only in post-copy.md's notes).

## Needs

Python 3.10+, numpy, Pillow, ffmpeg and ffprobe on PATH. The Inter fonts in `tools/domino-noir/assets/fonts`.
`/mnt/project-files/book/theme-map.md` for the approved quotes (set `IDE_BOOK` elsewhere). Renders only through
`C:\Users\sam\RenderPipeline\gpuq.py`. Voice audio never goes in this repo. Nothing here posts, publishes or spends.
