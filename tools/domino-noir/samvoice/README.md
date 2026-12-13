# Sam's cloned narration voice (Chatterbox, MIT) + cold-open assembly

Used for all book videos from Dec 14, 2026. Python 3.11 venv: `chatterbox-tts==0.1.7 faster-whisper "setuptools<81"`
(model weights come from Hugging Face). Put `ref_intro.wav` (first 10 s of Sam's sample) and `sam.wav` (full sample)
beside samvoice.py, or set SAM_REF / SAM_FULL.

1. `python samvoice.py lines.json OUTDIR` - narration, sentence groups, several takes each, Whisper word check,
   glitch/pace/voice-match checks, polish (see the docstring). Report in OUTDIR/report.txt.
2. `python3 render_with_voice.py <specs_mix key> <dir with vo0..> out.mp4` - story without the old end scene.
3. `python3 make_hook.py hook.png "LINE" "LINE" "*RED LINE*"` - hook card.
4. `INTRO=... OUTRO=... CARD=... bash coldopen.sh content.mp4 HOOK_END end.wav OUT.mp4` - hook, fast intro, story,
   end card with closing line, loop back to frame 0. HOOK_END = 0.08 + `hook_end.py vo0.wav`.
build_all.sh does steps 2-4 for the Dec 14-16 batch. Paths inside are for the cloud container (/home/user/vc).
