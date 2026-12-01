# House voice — reality.is.your.choice

Every video is narrated by **RYC-London-DJ**: an original, AI-generated voice made on Higgsfield
(Seed Audio 1.0, Dec 1 2026) from a written description and saved as a custom voice in Samuel's
Higgsfield account. It is not a clone of any real person or character.

| Voice | Higgsfield name | Use for | Reference take |
|---|---|---|---|
| London DJ | `RYC-London-DJ` | **All videos** | `ryc_london_dj_reference.mp3` |
| ~~Narrator~~ | `RYC-Narrator` | Retired Dec 1 2026 (Samuel didn't like it). Kept only for reference. | `ryc_narrator_reference.mp3` |

## Voicing a video (one call per video)

1. higgsfield.ai → Audio → Text to Speech → voice picker → `RYC-London-DJ`.
2. Model: **ElevenLabs v4** (about 2–3 credits for a whole 30–45 s script).
3. Paste the video's `say` lines joined with spaces, generate, and download the MP3
   (the Higgsfield connector's `show_generations` lists the cloudfront URLs, newest first).
4. **Reel cut (current house style):** time the whole take against the beats:
   `python3 voices/align.py specs_reel <key> raw.mp3`
   This polishes the take, saves it as `voices/takes/<key>.wav`, and writes `voices/takes/<key>.json`
   with each beat's start/end from faster-whisper word timestamps. Read the printed transcript per beat.
   Then `python3 run_reel.py render <key>` → `out/reel/<key>.mp4`.
5. Older scene-per-sentence cut (layer 2): `python3 voices/make_lines.py specs_reality <key> dj raw.mp3`
   splits the take into `voices/lines/<key>/vo<i>.wav`, used by `python3 run.py specs_reality render <key>`.

## Writing for her

Fast, bright, cheeky London radio host. Short hype bursts, contractions and slang
("right, you lot", "nah", "mate", "yeah?"), second person. Motivating, never cringe; energy comes
from rhythm, not shouting. About 70–110 words a video, 8–13 beats (a new picture every 2–3 s), four steps
(stakes → big question → head fake → re-hook). Numbers are spelled out in `say` and shown as digits
in `cap`.

## Mix

The polish script caps pauses at 0.5 s, EQs, de-esses, compresses and normalises to −16 LUFS.
No reverb. Keep any music bed about 12 dB under the voice.
