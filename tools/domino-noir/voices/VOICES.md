# House voices — reality.is.your.choice

Both voices are original, AI-generated voices made on Higgsfield (Seed Audio 1.0, Dec 1 2026)
from written descriptions. They are saved as custom voices in Samuel's Higgsfield account.
They are not clones of any real actor or character.

| Voice | Higgsfield name | Use for | Reference take |
|---|---|---|---|
| London DJ | `RYC-London-DJ` | Morning Motion, hype/upbeat lines, Day One | `ryc_london_dj_reference.mp3` |
| Narrator | `RYC-Narrator` | Power Hour, Long Game, The Laws, Autopilot | `ryc_narrator_reference.mp3` |

## Making a line

1. higgsfield.ai → Audio → Text to Speech → pick the voice from the voice picker.
2. Model: **ElevenLabs v4** (best match to the saved voice, about 0.7–0.9 credits a line).
   Qwen Audio 3.0 TTS is cheaper (about 0.1) but drifts further from the original.
3. Write the line in the character's style (below), generate, download the MP3.
4. Polish: `python3 voice_polish.py dj raw.mp3 out.wav` or `python3 voice_polish.py narrator raw.mp3 out.wav`.
   The saved narrator voice comes out higher than the original take, so the script pitches it down
   3 semitones by default (`--semitones`) and adds the rasp layer (`--grit`).

## Writing for each voice

**London DJ** — fast, bright, cheeky London radio host. Short hype bursts, contractions and slang
("you lot", "right", "lemme", "let's get it"), second person, a quick laugh (`[laughs]` works on
ElevenLabs v4). Motivating, never cringe; energy from rhythm, not shouting.

**Narrator** — ancient strategist. Calm dominance, slow, long pauses (`...`). Formal: no contractions,
no slang. Declarative statements, parallel structure, universal terms ("the world", "reality").
Imperatives delivered calmly. Example: "The crowd does not choose its path. It inherits one."

## Mix

Voice is normalised to −16 LUFS by the polish script; keep the music bed about 12 dB under it.
No reverb on either voice.
