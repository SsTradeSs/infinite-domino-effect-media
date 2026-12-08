# Domino Noir — video style, engine and playbook

> **Moved Dec 8, 2026:** everything for **reality.is.your.choice (RYC)** now lives in the private repo
> `SsTradeSs/ryc-store`: videos in `content/videos/`, the RYC engine files, house voice and takes in
> `content/engine/domino-noir/`, the Rox Remotion project in `content/engine/remotion-rox/`, and brand rules
> and presets in `brand/BRAND.md`. This repo keeps the shared engine and everything for the book account.
> RYC sections below are kept for reference only.

The house style for short vertical money videos, built by Samuel Spera with Claude in December 2026.
It powers two Instagram accounts:

| Account | What it is | Profile in the engine |
|---|---|---|
| **reality.is.your.choice** (new) | Money, taking back your reality, making what you want yours, becoming your own person, getting rich, and breaking out of the box society puts you in | `reality` |
| **The Infinite Domino Effect** (book account, also TikTok + YouTube) | Promotes the book by Samuel Spera, launched Dec 15, 2026 | `book` |

Everything needed to keep making these videos is in this folder. A new chat can pick up from here alone.

---

## 0. Starting a new chat

Paste this into a new Claude chat:

> I'm Samuel Spera. I run the Instagram page reality.is.your.choice. Add the GitHub repo
> SsTradeSs/infinite-domino-effect-media, read `tools/domino-noir/README.md` end to end, run
> `bash tools/domino-noir/setup.sh`, then render stills of `ryc_001_the_box` to confirm the engine works.
> After that, help me [plan the first 30 posts / write the next 5 videos / set up the account].

Rules that carry over to every chat:
- Every video follows the **four steps** (Section 3). No exceptions.
- Every on-screen number is real, current, and sourced on screen. Say "about" when a figure is rounded or projected.
- Design is minimal, realistic, not AI-looking.
- **Nothing is posted or scheduled without Samuel's explicit OK.** Rendering and pushing videos to the repo is fine.
- Never enter Samuel's passwords. He signs in himself.

---

## 1. The style in one paragraph

A charcoal stage with a faint dot grid, lit by one overhead spotlight. In the light: a single glowing white
figure, a few thin white lines that draw themselves on, and one big number. Small spaced-out caps label
everything. Pills (rounded tags) name ideas. Color appears only when it means something: red is money lost,
green is money gained or the way out, amber is a warning or policy, blue is the insight. The camera
pushes in slowly; scenes hand off with a soft zoom-fade. Words appear one at a time under the picture. A quiet
felt-piano loop and small tick/clack/whoosh sounds sit under a calm male voice. The last line always
leads back into the first, so the video loops.

### Where it came from
**Domino Noir = the Noir stage + Blueprint's drawing language.**

| Source | What we kept |
|---|---|
| Our **Blueprint** series (16 videos, Dec 2026) | Line art that draws itself on, callout leaders, the icon set, ledgers, the 100-person crowd grid, stamps, the domino chain, slow camera push, word-by-word captions with colored keywords |
| Reference reel: official_satorii (DgYCml7NZmE) | Racing dollar counter as the hook; spotlight cone on a glowing figure; dark silhouette for contrast |
| Reference reels: cryothum (DgX7xA3RqcV, DgVBMv0t3uW) | Phone/banking-app hook; pill labels; curve with a glowing tracer dot; light switch = choice; closing title card that restates the thesis |
| Reference reel: monoura_28 (DgXyu9gIhXf) | Machine metaphors (scales, gears, levers) in thin line art on black; zoom-out reveal |
| Reference reel: cryothum (DgISei7iDWy) | Huge statistic counters (globe, crowd); the crossed-out "advice" pill, used as our head fake |
| **Ours alone** | Dominoes that light up as they fall with the spotlight chasing them; the box (a wireframe cage with labelled walls that shatters); the backlit doorway end card; strict color meanings; the countdown/handle badge; loop-back last line |

---

## 2. Visual rules

**Canvas:** 1080×1920, 30 fps, H.264 (CRF 24, veryfast) + AAC 160k. Length **35–50 s** (sweet spot ~40 s).

**Stage:** background `#0A0A0B`, dot grid every 38 px at 7% white, film grain 3.5%, radial vignette.
Overhead spotlight cone (`spotlight()`) with a soft floor pool. Dashed ground line at y = 1240 (scene space).

**Palette** (only these):

| Name | Hex | Meaning |
|---|---|---|
| White | `#F0F2F5` | neutral, the subject |
| Grey | `#8C949E` | labels, sources, "off" states |
| Red | `#FF4545` | money lost, the problem, the trap |
| Green | `#4DF28C` | money gained, the exit, the right move |
| Amber | `#FFBF4D` | warning, policy, "it depends" |
| Blue | `#3BA3FF` | the insight, the book (use sparingly) |

**Type:** Inter (bundled in `assets/fonts`, OFL).
- Big numbers and titles use Black.
- Captions use ExtraBold.
- Labels use Bold or SemiBold in caps, letter-spaced 2–4.
- Sources use Medium at 19 px, grey, all caps.

**Figures:** the glowing hero (`hero()`, rounded body plus head with a bloom). People in crowds are small pill figures. When a figure stands in front of light, it becomes a dark silhouette.

**Motion:**
- Lines draw on over 0.5–0.9 s.
- Counters ease out.
- Each scene has a slow 4–8% push.
- Scenes hand off with a 0.35 s cross-zoom.
- Key reveals are timed to the word that triggers them, using voice fractions (`at(P, 0.7)` = 70% through that line).

**Safe zones (Instagram/TikTok UI):**
- Scenes are scaled 0.9× toward y = 380, so the content band runs from about 270 to 1370.
- Captions sit at baseline y = 1450.
- The badge sits at y = 235.
- Keep anything important out of the right ~120 px below y = 1300 (the like/comment buttons) and below y = 1500.

**Badge (top center pill):**
- `book` shows the countdown: `OUT DEC 15 · N DAYS`, then `OUT TOMORROW`, then `OUT NOW`.
- `reality` shows the handle: `reality.is.your.choice`.

**Captions:**
- Captions build word by word, timed proportionally to word length across the voice clip.
- A chunk holds at most 4 words, or breaks at punctuation.
- Keywords are colored with `[words|R]` markup. Codes: R red, G green, A amber, B blue, W white.

**Sound:**
- Voice: Kokoro TTS, mono, 24 kHz.
- SFX: tick, whoosh, clack, thud, pop, rise, boom.
- A low drone ducks under the voice.
- A felt-piano arpeggio plays at 3.5%:
  - `book`: Am–F–C–G, 0.42 s steps
  - `reality`: Dm–B♭–F–C, 0.46 s steps
- Peak is normalized to −0.7 dBFS. Mean level is about −22 dB.

**Voice:**
- `reality`: `am_fenrir` at 0.98×.
- `book`: `am_michael` at 1.0×.
- Kokoro's other US male voices are am_puck, am_echo, am_eric, am_liam, am_onyx and am_adam. Change a voice in `CHANNELS` in `noir.py`.
- The surname fix ("Spera" said Speh-raa) happens automatically by replacing the phoneme `spˈiəɹə` with `spˈɛɹɑː`.

---

## 3. The four steps (storytelling method)

Every video, both accounts:

| Step | Job | Typical scenes | Time |
|---|---|---|---|
| **1. Stakes** | A real number that stings, inside 1.5 s. The viewer must feel it's about *them*. | `phone`, `crowd`, `globe`, `counter`, `spot` | 4–7 s |
| **2. The big question** | Ask the "why" the viewer is now asking. Name the trap. | `box`, `spot`, `split`, `scale`, `curve`, `ledger` | 5–10 s |
| **3. The head fake** | Cross out the obvious advice ("just quit", "spend less"), then show what actually works. Usually followed by the domino chain. | `xpill` → `chainspot` (or `switch`) | 10–15 s |
| **4. The re-hook** | Restate the thesis in one hard line, then the end card. The last spoken line points back to the first frame so the loop feels intentional. | `title`, `box` with `break`, then `door` (reality) or `pedestal` (book) | 6–10 s |

Script rules:
- Voice lines are short and spoken, about 8–25 words per scene.
- Numbers are spelled out in `say` and shown as digits in `cap`.
- No line should need the picture to make sense, and no picture should need the line.

---

## 4. Scene library

Call a scene as `dict(type=..., say=..., cap=..., pad=..., P=dict(...))`. Fractions such as `break=0.55` are
positions within that scene's voice line.

**Noir scenes** (in `noir.py`):

| type | Shows | Key params |
|---|---|---|
| `phone` | Banking-app screen; number counts up/down; sparkline; rows | `app, label, frm, to, sub, rows[(txt,val)], pill, source` |
| `spot` | Hero in spotlight, coins float away, counter | `counter=(label, frm, to), pill, n_coins` |
| `curve` | Chart drawing on with a glowing tracer + live counter | `frm, to, dec, label, xl, xr, shape='down'/'up', col, source` |
| `scale` | Balance scale tipping (taxes vs. paycheck, prices vs. $1) | `left=(label, col), right=(label, col), tilt, title` |
| `split` | Two stacked scenarios with icons + counters | `top/bot = dict(tag, icon, label, frm, to, col), mid, source` |
| `xpill` | Head fake: advice pill gets struck + X'd, answer pill appears | `q, a, a_col, strike, reveal` |
| `globe` | Rotating wireframe globe + giant counter | `label, frm, to, pill` |
| `chainspot` | **Signature.** Dominoes light up as they tip; spotlight rides the front | `labels[4–6], last_col` |
| `title` | Thesis card + big number | `lines[2], big, big_label, big_col` |
| `box` | **reality signature.** Hero inside a wireframe cage with labelled walls; can shatter | `walls[≤4], title, walls_f (fraction) or walls_t/walls_stagger (s), break` |
| `switch` | Dark room, hero beside a light switch that flips ON | `off, on, flip, on_col` |
| `door` | **reality end card.** Backlit doorway, silhouette walks in, brand title + handle | `lines, handle, sub` |
| `pedestal` | **book end card.** Cover on a lit plinth, "OUT DEC 15" | `out, pill` |

**Blueprint scenes** (in `bp.py`, automatically lit with a soft spotlight on the Noir stage):

| type | Shows | Key params |
|---|---|---|
| `crowd` | 100-person grid; N light up; counter | `lit, litcol, label, source, top, seed` |
| `counter` | Big animated number with icon | `frm, to, pre, suf, dec, top, bottom, source, icon, col` |
| `bars` | Bar chart (supports negatives and a "?" bar) | `bars, unit '$'/'%', sign, max` |
| `ledger` | Monthly ledger with running balance + stamp | `title, rows[(label, amount)], tag, stamp, bal_label` |
| `stamp` | Question gets struck, a stamp slams in | `q, s, icon / 'seated', s_col` |
| `chain` / `break` | Blueprint domino chain / chain with one domino stopped | `labels`, `idx, label` |
| `icon` | One big icon with callouts | `icon, callouts[(text, col)], title, sub, source` |
| `house` | House cross-section with callouts | `callouts, heat` |
| `compare` | Two households side by side with cushion bars | `event, icon, left, right` |
| `chat` | Phone chat thread | `msgs, header, source` |
| `timeline` | 12-month line | `vals×12, title, label, line_label` |
| `flow` | Vertical flow of icon nodes (e.g. where a tariff goes) | `nodes[(icon, label, sub, col)], title, source` |
| `book` | Blueprint book card (older style) | none |

**Icons** (`icon(c, name, ...)`): gift, tag, thermo, phone, cart, envelope, card, health, board, calendar, car, crate, store, table, house, chat.

To add a scene, write `def sc_<name>(c, t, d, P, fx=None)` in `noir.py` above the registration loop. When
`fx` is not None, append `(sound, time_s, gain)` events and return. Otherwise draw at scene time `t` (0..`d`).

### 4b. The Reel cut (layer 3, `reel.py`): current reality.is.your.choice style, Dec 2026

Samuel asked for the animation to go further toward the reference reels. The Reel cut changes the pacing,
not the look:

- **One continuous take.** Each video is one London DJ narration (`voices/takes/<key>.wav`). Pictures cut
  under her words, so there are no silent gaps. Beat times come from `voices/align.py`.
- **Beats, not scenes.** 8–13 beats a video, a new picture every 2–3 s. Each beat's `say` is the slice of
  narration it sits under; joined together, the beats must equal the take (`python3 run_reel.py check all`).
- **Words in the world.** Pills and ticking readouts carry the key words. The subtitle bar is off
  (`ReelVideo.CAPTIONS = True` brings it back, word-timed from the take).
- **Specs:** `specs_reel.py` → `B(type, say, **P)`; render with `python3 run_reel.py render <key>` → `out/reel/<key>.mp4`.

New scenes (all Noir and Blueprint scenes still work inside a Reel):

| type | Shows | Key params |
|---|---|---|
| `stat` | Big ticking readout over the hero holding a prop | `label, frm, to, pre, suf, dec, col, pill, sub, prop, hero, source, done` |
| `gauge` | Semicircle meter, needle swings (red→green) | `title, left, right, frm, to (0..1), marks, mark, marks_label, colour, swing` |
| `ring` | Progress ring with % readout | `title, label, frm, to, target, prop, col` |
| `desk` | Seated worker at a monitor; camera pushes into the screen | `screen=dict(kind number/bar/type/rows/text/chart, …), zoom, pill, window` |
| `desks` | Two floors of six workers; all but one fade | `pill, fade, keep, counter` |
| `dash` | Phone dashboard: header, ticking total, order cards slide in | `header, frm, to, sub, rows[(txt,val)], tag, source` |
| `versus` | Split screen, two lives side by side | `left/right = dict(tag, frm/to or value, sub, prop, lit, at, col), title` |
| `windows` | Two browser windows (locked vs shop) over two people + year slider | `years, left/right = dict(kind lock/tiles/text, …)` |
| `flip` | Flip-clock digits/letters | `frm, to, sub, side, prop, flip` |
| `cycle` | Sun/moon orbit the hero; ×N counter | `label, n, bubble, pill` |
| `years` | Year (or day) timeline; the same thought bubble repeats | `years, bubble, walk, stop, pill, counter_label` |
| `tracer` | Two nodes joined by a sparkle tracer; checkboxes; battery | `left, right, right_label, checks, battery=(from,to,label), link` |
| `goal` | Hero, dotted arc of coins, prize on a pedestal, optional pole + notes | `prize, progress, pole, note_l, note_r` |
| `pick` | Crowd grid; a coin arcs to the one buyer; counter | `label, frm, to, suf, pill, fly, target` |
| `gears` | Hero inside turning gears, icons wired to its hands | `pill, spokes[icons]` |
| `loop` | Rat-race loop vs a staircase | `left_tag, right_tag, left_sub, right_sub, climb` |
| `magnet` | Magnet pulls coins off the ground | `label, sub, pull` |
| `notify` | Phone on a stand pinging; badge count | `pill, n, icon` |
| `couch` | Armchair under string lights (comfort, waiting) | `pill, label, frm, to` |
| `word` | Big punchline over the hero | `lines, col, pill` |

Extra icons (`ico`): box, check, xbox, lock, battery, brain, bubble, clock, gear, crown, rocket, dollar,
laptop, mask, book, watch, cap, star, target, camera, eye (plus all `icon()` names).

---

## 5. reality.is.your.choice — channel playbook

### Positioning
**Promise:** your reality is mostly a set of defaults someone else picked. This page shows the math and the
mechanics, so you can choose your own.

**Audience:** 18–35 and early in their careers. They feel boxed in by a job, family expectations, debt, or
"what will people think", and they want money and freedom without guru fluff.

### Tone
- Talk to one person, as "you". Keep it calm, direct and a little dark. Never yell.
- Respect the people in the box. Name the box, not the person.
- **Never:** promise income, say "quit your job tomorrow", pick stocks or crypto, push get-rich-quick, or make unsourced claims. These videos are education, not personal financial advice.
- Every statistic needs an on-screen source (publisher plus period). Rounded or projected numbers get "about".

### Content pillars (rotate them)
1. **The Box.** The walls: the 9–5 script, family expectations, "stay in your lane", status spending. Show who built each wall and where the door is.
2. **Money Math.** Inflation and the value of the dollar, taxes, tariffs, interest, wages vs. prices. Pull this week's real numbers.
3. **Make It Yours.** Ownership: skills, assets, side income, owning your time vs. renting it out.
4. **Become Your Own Person.** Identity, standards, discipline, saying no, choosing your circle.
5. **Getting Rich, Honestly.** Compounding, income vs. wealth, how fortunes are actually built. Debunk shortcuts.
6. **Reality Check (trending).** Turn a stat or story from this week into a 40-second breakdown. Use seasonal hooks: holidays, New Year, tax season, back to school.

### Recurring series (names build habit)
- **Reality Check #N:** one stat, why it's true, the head fake, the exit.
- **The Box:** one wall per episode, built and then broken.
- **The Price of Permission:** what waiting for someone's OK costs in dollars and years.
- **Rich vs. Looks Rich:** `split` comparisons.
- **Rewrite the Script:** the default life script vs. yours, as a `chainspot`.

### Hook bank
- "Only 29% of American workers are actually engaged at work."
- "Your bank says $10,000. The store says $7,700."
- "This is the box. You've been in it since you were 18."
- "Nobody is coming to flip the switch for you."
- "Here's what 'stable' actually costs you."
- "Your paycheck went up. You still got poorer."
- "The walls aren't your boss. They're what people will think."
- "One decision at 22 costs most people about [real number] by 40."
- "Rich people don't ask permission. They ask for terms."
- "Everyone says save more. That's the trap."
- "You're not bad with money. You were handed a script."
- "This tax hits you before you ever see your paycheck."
- "Here's where your tariff dollar actually goes."
- "The 1% don't have more time. They own more of theirs."
- "Reality is a default setting. Here's how to change it."

### Instagram caption formula
```
[Hook restated, ≤125 characters, because only that much shows before "more"]

[2–3 short lines: the twist, then the exit]

Send this to someone still in the box.
#money #mindset #personalfinance #financialfreedom #selfimprovement
```
- Use **five hashtags or fewer** (Instagram is moving to a 5-per-post cap).
- Put **sources in the first comment**.
- Label posts as AI-generated (`isAiGenerated: true`).

### Cadence and review
- Start with 1 Reel a day at a consistent time for 30 days.
- Each week, check 3-second hold, average watch time, shares and saves. Keep the hooks and pillars that win and cut the rest.
- Pin the three best posts.

### Account setup checklist (Samuel)
1. Create the account `reality.is.your.choice`, or confirm you own it. Switch it to a **Professional → Creator** account.
2. **Name field** (searchable): "Reality Is Your Choice | Money & Freedom".
3. **Bio:** "Your reality is a default setting. / Money, mindset, and the way out of the box. / New breakdown daily."
4. **Profile picture:** the glowing doorway on black. Render the `door` scene and crop it square.
5. **Connect the account to Buffer** as a new Instagram channel. Check that the Buffer plan has a free channel slot. Then give the new channel ID to Claude.
6. **Decide** whether the page should mention the book (for example a soft `pedestal` card in roughly 1 of 7 videos) or stay fully separate.

---

## 6. Book account (The Infinite Domino Effect)

- **Launch:** Dec 15, 2026. Every video shows the countdown badge, and the end card is `pedestal`.
- **Already scheduled in Buffer:**
  - 168 earlier videos.
  - 48 Blueprint posts in a 3:30 pm CT slot on Dec 2–14, Dec 29, Dec 31 and Jan 2. They stay as they are.
- New book videos use Domino Noir from now on (`specs_book.py`, test: `noir_test_dollar`).
- **Buffer organization:** `6b04c1a03d4d0951e8a062ce`. Book channels:

| Platform | Channel ID |
|---|---|
| TikTok | `6b0513018541f09ecb834994` |
| Instagram | `6b050b128541f09ecb82e0ce` |
| YouTube | `6b050c868541f09ecb8302e3` |

---

## 7. Production pipeline

```bash
# 1. one-time setup (ffmpeg, Python packages, voice models ~340 MB)
bash tools/domino-noir/setup.sh

# 2. write or edit a spec (Section 8), then preview stills (~1 min)
cd tools/domino-noir
python3 run.py specs_reality stills ryc_002_my_new_video
#    → build/<key>/sheet_0.png … two frames per scene; read every sheet

# 3. render (~3.5 min per 45 s video on 2 CPU cores; run two at a time at most)
python3 run.py specs_reality render ryc_002_my_new_video
#    → out/<key>.mp4

# 4. verify
ffprobe -v error -show_entries format=duration -of csv=p=0 out/<key>.mp4
#    pull frames with ffmpeg -ss <t> to spot-check

# 5. publish the file so Buffer can fetch it
cp out/<key>.mp4 ../../videos/reality/
git add ../../videos/reality/<key>.mp4 && git commit -m "Add <key>" && git -c push.negotiate=true push
#    raw URL: https://raw.githubusercontent.com/SsTradeSs/infinite-domino-effect-media/main/videos/reality/<key>.mp4
```

### Scheduling in Buffer (only after Samuel says yes)
- Call `create_post` with `mode: customScheduled`.
- Set `dueAt` in Central time with offset `-06:00`.
- Attach the raw video URL.
- Metadata by platform:
  - Instagram: `{instagram: {type: 'reel', shouldShareToFeed: true, isAiGenerated: true, firstComment: '<sources>'}}`
  - TikTok: `{tiktok: {isAiGenerated: true}}`
  - YouTube: `{youtube: {type: 'short', title, categoryId: '22', privacy: 'public', madeForKids: false, isAiGenerated: true}}`

---

## 8. Writing a spec

```python
# specs_reality.py
V['ryc_002_example'] = (D(2026, 12, 2), [
    dict(type='crowd', say="Spoken line, numbers spelled out.", cap="ON-SCREEN [KEYWORD|R] WORDS.", pad=0.8,
         P=dict(lit=29, litcol='G', label='WHAT THE LIT PEOPLE ARE', source='Publisher, period')),
    dict(type='box', say="...", cap="...", P=dict(title='...', walls=['...', '...', '...', '...'], walls_f=0.36)),
    dict(type='xpill', say="...", cap="...", P=dict(q='OBVIOUS ADVICE', a='THE REAL MOVE', a_col='G', strike=0.2, reveal=0.7)),
    dict(type='chainspot', say="...", cap="...", P=dict(labels=['STEP', 'STEP', 'STEP', 'RESULT'])),
    dict(type='box', say="The walls were never locked.", cap="...", P=dict(walls=[...], walls_t=0, walls_stagger=0, **{'break': 0.55})),
    dict(type='door', say="Reality is your choice. Make yours.", cap="...", pad=1.6,
         P=dict(lines=['REALITY IS', 'YOUR CHOICE.'], handle=HANDLE, sub='FOLLOW FOR THE WAY OUT')),
])
```
- `pad` is the hold after the voice ends, in seconds. Use 0.6–1.0 normally and 1.4–1.8 on the end card.
- The date drives only the book countdown badge.
- Keep `cap` close to `say`. Captions are timed by word length, so very different wording drifts.

---

## 9. Files

| File | What it is |
|---|---|
| `bp.py` | Layer 1: primitives (`paint, stroke, line, rect, text, wrap, person, icon, callout, stamp`), Blueprint scenes, base `Video` (voice, captions, audio mix, ffmpeg render) |
| `noir.py` | Layer 2: Noir stage, Noir and reality scenes, `CHANNELS`, `NoirVideo` (safe-zone layout, badge, piano) |
| `run.py` | CLI: `python3 run.py <specs module> stills\|render <keys\|all>` |
| `specs_reality.py` | reality.is.your.choice videos (`CHANNEL = 'reality'`) |
| `specs_book.py` | Book-account Domino Noir videos (`CHANNEL = 'book'`) |
| `setup.sh` | Installs ffmpeg, Python packages and the Kokoro voice models into `models/` |
| `assets/` | Inter fonts (OFL) and the book cover |
| `../blueprint/` | The original Blueprint renderer and its 16 specs (kept for reference) |
| `../../videos/` | Published MP4s: `blueprint/`, `noir/`, `reality/` |

Environment overrides: `DN_MODELS` (voice model folder), `DN_FONTS`, `DN_COVER`.

---

## 10. Lessons learned (save the next chat the pain)

- **Reading Instagram reels:** WebFetch is blocked by robots.txt. Open the reel in the browser instead, seek the `<video>` element with JavaScript, draw frames to a canvas, and lay them out as a contact sheet.
- **Draw-on lines:** `skia.TrimPathEffect.Make()` returns None at 0, so clamp it to at least 1e-3. This is already handled in `paint()`.
- **Callouts:** labels must wrap and shrink so they stay within x 90–990. `callout()` does this.
- **Negative bars** need the mid-baseline mode, and a zero balance shows "$0", not "−$0".
- **"#1" in a caption** becomes a hashtag on Instagram. Write "No. 1".
- **Voice cache:** each `build/<key>/vo<i>.wav` is reused while voice + speed + line are unchanged, so edit one line and only that line re-voices.
- **Reveal timing:** tie reveals to the word with voice fractions (`strike`, `reveal`, `flip`, `break`, `walls_f`), not fixed seconds.
- **Buffer counts:** check the queue before claiming how many posts a day are scheduled.
- **Pacing:** keep videos under about 50 s. Every scene over 9 s should be split or cut.

---

## 11. Status (Dec 1, 2026)

- **Domino Noir is final.** Both accounts use it for all new videos.
- **reality.is.your.choice:** the sample `ryc_001_the_box` is rendered (`videos/reality/`). It has not been posted, and the account is not yet connected to Buffer.
- **Book account:** the Blueprint and earlier posts stay scheduled as they are. The Domino Noir test `noir_test_dollar` is in `videos/noir/` and not scheduled.
- **Next:** set up the account (Section 5 checklist), approve a first batch of topics, then render and schedule them.

---

## 12. Kitchen Table (test series, Dec 2026)

A second visual language for the book account, built because the charcoal Noir stage started to feel stale.
Files: `wow.py` (scenes + `TableVideo` renderer), `specs_test.py` (three test videos), `peek.py` (frame checker).
Nothing in `noir.py`, `bp.py` or the existing specs changed; `run.py` only gained an optional `VIDEO = ...` hook in a specs module.

**The look.** One cream paper tabletop, lit from the upper left, the same world as the book cover: ivory dominoes
with real pips, thermal receipts, sticky notes, coins, a phone, pump price wheels, a plate. Everything casts a soft
two-layer shadow and is *set down* with weight (`drop()`: lift, scale and shadow settle). Ink type (Inter Black) for
numbers, a serif italic (Liberation Serif) for the author's own words and sticky notes, DejaVu Sans Mono for
receipts and wheels. Captions are ink with highlighter swipes on keywords (`[word|R/G/A/B]`; `W` = plain ink).
The countdown badge is a small red-bordered paper ticket. Scenes hand off with a motion-blurred vertical whip pan
across the table (`tr='whip'`, default) or a hard match cut (`tr='cut'`). A scene can set `P['_dark']` (0..1) to
darken the caption band (used by the dashboard moment).

Palette: paper `#ECE5D8`, ink `#211F1C`, cover red `#B82B24` (money lost), green `#267D4A` (the way out),
amber `#DB8F1A`, blue `#265CA3`, ivory dominoes, sticky yellow.

**Pacing.** `TableVideo` speaks at 1.18x and trims punctuation pauses to 0.14 s (`MAXGAP`), so ~90 spoken words fit
in about 32 s. Scene 0 starts at t = 0, so the hook number is on screen in frame 0.

| type | Shows | Key params |
|---|---|---|
| `k_grid` | Hook: macro shot of one domino, camera pulls out to 100 dominoes; N fall and turn red | `big, sub[2], lit, foot, source` |
| `k_odo` | Mechanical counter wheels roll a rate down; paper date tag flips | `title, label, frm, to, d0, d1, roll0, roll1, source` |
| `k_chain` | Cover-style side-view chain with paper tags; head-fake title struck in red marker; optional card terminal that flips to DECLINED | `t1, t2, strike, chain, names, labels[[l1,l2]], falls[fractions], terminal, term_label` |
| `k_buffer` | Coins stack up; the first domino tips and is caught by the stack; the rest get green checks; sticky note | `title, coins0, coins1, fall, hardship, buffer, note_head, note, labels` |
| `k_deal` | Hook: 10 receipts dealt onto the table, N stamped CARD | `big, sub, lit[idx], stamp, stamp0, source` |
| `k_cards` | Two generic cards slide in with embossed stats | `title, top/bot=(big, line, rgb), second, source` |
| `k_print` | Head fake struck, then a thermal printer feeds a receipt up with the answer and tears it off | `t1, strike, print0, print1, length, lines[(y, text, size, face, colour)]` |
| `k_ring` | Top-down ring of 18 dominoes falls all the way round, resets itself and starts again | `names, labels[4], start, end, center` |
| `k_phone` | Card app: marker circles the APR row, then the screen slides to a call; two sticky notes | `circle, call, head1, note1, head2, note2` |
| `k_pump` | `mode='hook'`: pump price wheels slot-spin and land on the price + stamp. `mode='compare'`: two price rows, the second rolls up | `title, to, stamp, foot, source` / `rows[(label, frm, to)]` |
| `k_plate` | Dark dashboard fuel gauge; lights come up and the gauge is a plate; the needle sweeps to F and eats the pie | `quote, by, lights, sweep0, sweep1, left` |
| `k_map` | Paper map: separate errand trips fade, one green loop is drawn; sticky note | `title, sub, pins[(label,x,y)], loop, sticky, note_head, note` |
| `k_end` | Book cover dropped on the table, OUT DEC 15 stamp, sticky note with the comment prompt | `prompt` |

Commands:
```bash
python3 peek.py specs_test t3_gas_or_food every:1.5          # contact sheet every 1.5 s -> build/<key>/peek.png
python3 run.py specs_test stills t1_emergency_1000
python3 run.py specs_test render t1_emergency_1000,t2_groceries_card,t3_gas_or_food   # ~6-8 min each on 2 cores
```
Rendering is heavier than Noir (blurred shadows, paper texture): run at most two renders at once on 2 cores.

---

## 13. Wave 2 (Dec 11–17, 2026)

Files: `wow2.py` (new scenes + `W2Video`), `specs_w2.py` (20 videos), `manifest_w2.py` -> `out/w2_manifest.json`.
`w2_01_gas_or_food` is a copy of the approved `t3_gas_or_food`. Renders took about 4 min each, two at a time.

- **Badge:** `W2Video` reads `OUT DEC 15 · N DAYS`, then `OUT TOMORROW · DEC 15` (Dec 14), `OUT TODAY · DEC 15` (Dec 15), then `OUT NOW`.
- **End card:** `k_end2` stamps OUT DEC 15 / OUT TOMORROW / OUT TODAY / OUT NOW (green from launch day) and says "link in bio" from Dec 15.
  `end(prompt, date, long=True)` uses the fuller closing line (launch eve and launch day).
- **New scenes:** `k_gift` (gift boxes + stamps, hook), `k_env` (cash into a labelled envelope, step), `k_text` (family group chat, step),
  `k_tear` (tear-off desk calendar, countdown hook), `k_launch` (cover at frame 0 with OUT TODAY stamp).
- `k_cal` gained `book=False` to hide the blue BOOK label on the 15th when that cell is marked.
- `specs_w2.at(say, phrase)` returns the voice fraction where a phrase starts, so reveals land on the word.
- Avoid `k_odo` for real stats: it rolls through in-between numbers. Use `k_flip mode='change'`.

---

## 14. Wave 3 (Dec 18–25, 2026)

Files: `wow3.py` (new `k_ask` scene + weekdays for the tear-off calendar through Dec 31; `W3Video` = `W2Video`), `specs_w3.py` (24 videos),
`manifest_w3.py` -> `out/w3_manifest.json`. Renders took about 3 min each, two at a time.

- **Post-launch:** badge and end card read OUT NOW with "link in bio". Dec 25 posts use `end(prompt, date, xmas=True)`:
  closing line "Merry Christmas, from my table to yours." (no "link in bio" spoken; the card still shows OUT NOW).
- **`k_ask`:** index card with the comment question (speech-bubble tab), stakes number under it from frame 0, amber underline on the spoken word.
  Used for the "a question we ask every video" posts; no commenters are shown or invented.
- Final titles/captions live in `_FINAL` at the bottom of `specs_w3.py` (trimmed to 80 / 300 chars).
- `k_text` with a `note` puts the sticky on the phone's corner: leave `note` out.
- Winter solstice 2026 is Mon Dec 21, 2:50 p.m. CT.
