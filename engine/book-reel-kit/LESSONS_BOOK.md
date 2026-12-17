# Book reel lessons (snapshot) and where the kit covers each one

Source: `C:\Users\sam\Engine\lessons\LESSONS.md` (append-only, kept by the Hub). Snapshot taken Dec 17, 2026, 2 PM CT.
`kit.py lessons` reads the live file on SamPC (falls back to this snapshot) and prints every line for Infinite Domino Effect
or ALL (kinds reel, copy, ALL) plus every reel line from other projects. `kit.py gates` names the newest one it read.

## IDE lessons (logged Dec 17 from the pilot 1 Hub send-back and the v5 fresh-eyes review)

2026-12-17 | Infinite Domino Effect | DEV-8 | FAIL | reel | Pilot 1 v4 went to the Hub without facts file, direction card, copy check or fresh-eyes; minterpolate ghosted the first 1.5 s; mastered at -16.9 LUFS; disclaimer not on the dark plate; wide shot at 15-17 s too dim | Start every book reel from the book reel kit (DEV-36): prerequisites first, master to -14 LUFS / -1.0 dBTP, no blended frames in the first 1.5 s, disclaimer + AI-voice plates, no shot under 80/255 mean luma
2026-12-17 | Infinite Domino Effect | DEV-8 | FAIL | reel | Pilot 1 v5 fresh-eyes 3.67: dominoes only lean 25 deg, labels unreadable at phone size, toy-like wide room, house slide unclear, a one-frame flash at a cut | Never minterpolate across cuts or fast moves; grade per shot by source frame; label text at least 40 px cap height at 1080 wide; every development the narration names must read on a phone

## Lessons from other projects that apply to every reel

2026-12-16 | RYC | DEV-20 | FAIL | reel | Caption line ran wider than the frame; captions sat over bright windows | Check caption width against the 9:16 safe area and add a scrim on bright plates
2026-12-16 | RYC | DEV-20 | FAIL | reel | A prop (grey head disc) covered captions; a caption was invisible on the background | Check every caption for overlap and contrast frame by frame before submit
2026-12-16 | Website Design | DEV-23 | FAIL | ALL | Sent for review before the fresh-eyes re-score after fixes | Every fix round gets a new fresh-eyes score before it goes to the Hub
2026-12-16 | Side Income | DEV-26 | FAIL | ALL | Sent without copy-check output, fresh-eyes score or facts file | The three prerequisites go on the card first, or the Hub returns it unscored
2026-12-17 | RYC | DEV-20 | FAIL | reel | Script said "vacuum lost its suction" while the screen showed a near-black wide shot | What the narration says must be on screen at that moment
2026-12-17 | RYC | DEV-20 | FAIL | reel | Reels opened on a bare date or place ("1967.", "2008.", "Queens.") for 1.3-2 s | No reel opens on a bare date or place: open on the conflict line within 2 s
2026-12-17 | RYC | DEV-20 | FAIL | reel | 3D "$5,000" prop clipped by frame top; true peak -0.7 dBTP | Keep props inside the safe area; true peak <= -1.0 dBTP
2026-12-17 | RYC | DEV-20 | SAM-BACK | reel | Sam withdrew 6 passes: blockout look, money only as 3D numbers, static holds, 6-8 s static end card, same template on all 10 | Script-tied money moment (cash rain / growing pile), an effect per beat, real materials, no hold > 1.5 s, end card < 4 s, each reel its own look
2026-12-17 | ALL | DEV-2 | SAM-BACK | ALL | Review items were sent as card numbers or SamPC paths | Send Sam the item itself in chat: file, screenshots or an iPhone link
2026-12-17 | RYC | DEV-24 | FAIL | page | v44 posted 0 FAIL copy check while its LOOK list still had unsourced numbers | Read the LOOK lines, not just the FAIL count: every number on a page is in facts.md with a source or is cut before submit

(RYC-only reel lessons, such as the real-product-photo end card and masked swearing, are left out: they don't fit the book.
The last line is a page lesson; it is kept because the same LOOK-line trap applies to the book's numbers.)

## Coverage: which kit step stops each lesson coming back

| Lesson | Kit step | Automatic? |
|---|---|---|
| Pilot 1 sent without prerequisites | `gates`: facts file, direction card (Sam OK), copy check output, fresh-eyes + Sam's four areas; NOT READY until all are there | yes |
| Ghosting in the first 1.5 s | `check-video` "ghosting, first 1.5 s" (blend detector: FAILs pilot 1 v4 at 0.80-0.93 s, passes v5) + opening strip | yes |
| -16.9 LUFS | `kit.py master` (loudness.json: -14 LUFS, TP <= -1.0 dBTP) + `check-video` measures the final MP4 | yes |
| Disclaimer not on the dark plate | `plates.end_plate` + `check-video` "disclaimer plate" and "AI-voice plate" | yes |
| Dim wide shot | `check-video` "dim shots" (any shot under 80/255 FAILs: v4's wide shot is 73, v5's 121) + "darker than the rest" LOOK | yes |
| Dominoes lean only, labels unreadable, toy-like room | direction card "Never" line + contact sheet; label size is a hand check | eye check |
| Never minterpolate across cuts or fast moves | "ghosting, rest of the video" LOOK lists suspect frames | partly |
| Caption wider than the frame / over bright plates; prop over captions | compose keeps captions at y 1320 inside 270-1370; contact sheet | eye check |
| Fresh-eyes before every Hub round | `gates` reads fresh-eyes.json; a new file per fix round | yes |
| Narration not on screen | `lint` runs storycheck.py: every narration word needs an on-screen development | yes (text); picture on the contact sheet |
| Bare date or place hook | `lint` "hook": first development at 0 s, first line not a bare date or place | yes |
| True peak / props clipped | loudness check on the MP4; props on the contact sheet | audio yes |
| Blockout look, static holds, long end card, one template | `check-video` "static holds" (frozen > 1.5 s FAILs, slow creep is a LOOK), "end card length" (< 4 s); direction card "this episode's own look" | mostly |
| Send the item itself to Sam | GATES.md says so; contact sheet and strip are files to attach | process |
| Unsourced numbers hiding in LOOK lines | `lint` "numbers in the facts file": every $ and % in narration, screen text and post copy must be in facts.md | yes |
