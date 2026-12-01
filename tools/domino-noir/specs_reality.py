"""reality.is.your.choice — Domino Noir specs.
Four steps: STAKES (a real number that stings) -> BIG QUESTION (why?) -> HEAD FAKE (cross out the obvious advice)
-> RE-HOOK (break the box, brand card, last line loops to the first)."""
import datetime
D = datetime.date
CHANNEL = 'reality'
HANDLE = '@reality.is.your.choice'
V = {}

# 001 ----------------------------------------------------------- the box (work, money, other people's opinions)
V['ryc_001_the_box'] = (D(2026, 12, 1), [
    # 1 STAKES
    dict(type='crowd', say="Only twenty-nine percent of American workers are actually engaged at work. The lowest in fifteen years.",
         cap="ONLY [29%|G] OF U.S. WORKERS ARE ENGAGED AT WORK. THE LOWEST IN [15 YEARS.|R]", pad=0.8,
         P=dict(lit=29, litcol='G', label='ENGAGED AT WORK', source='Gallup, U.S. employees, Q3 2026')),
    # 2 BIG QUESTION
    dict(type='box', say="So why do the other seventy-one percent stay? Because the box pays every Friday. And the walls are made of what people think.",
         cap="SO WHY DO THE OTHER [71%|R] STAY? THE BOX PAYS [EVERY FRIDAY.|W] THE WALLS ARE [WHAT PEOPLE THINK.|R]", pad=0.6,
         P=dict(title='71% NOT ENGAGED', walls=['STEADY CHECK', 'BILLS DUE FRIDAY', 'WHAT WILL THEY THINK', 'STAY IN YOUR LANE'], walls_f=0.36)),
    # 3 HEAD FAKE
    dict(type='xpill', say="Everyone says just quit. But quitting with no plan is the same box, with less money. The way out isn't a jump. It's a build.",
         cap="EVERYONE SAYS [JUST QUIT.|W] NO PLAN IS THE SAME BOX WITH [LESS MONEY.|R] THE WAY OUT IS [A BUILD.|G]", pad=0.6,
         P=dict(q='JUST QUIT', a='BUILD THE EXIT', a_col='G', strike=0.18, reveal=0.74)),
    dict(type='chainspot', say="One skill. One side income. A cushion. Then you choose.",
         cap="ONE SKILL. ONE SIDE INCOME. A CUSHION. THEN [YOU CHOOSE.|G]", pad=0.8,
         P=dict(labels=['ONE SKILL', 'ONE SIDE INCOME', 'A CUSHION', 'YOUR TERMS'], last_col='G')),
    dict(type='switch', say="Nobody is coming to flip the switch for you. You flip it.",
         cap="NOBODY IS COMING TO FLIP THE SWITCH. [YOU FLIP IT.|G]", pad=0.7,
         P=dict(off='WAITING FOR PERMISSION', on='YOUR MOVE', flip=0.78)),
    # 4 RE-HOOK
    dict(type='box', say="The walls were never locked.", cap="THE WALLS WERE [NEVER LOCKED.|G]", pad=1.0,
         P=dict(walls=['STEADY CHECK', 'BILLS DUE FRIDAY', 'WHAT WILL THEY THINK', 'STAY IN YOUR LANE'], walls_t=0.0, walls_stagger=0.0, **{'break': 0.55})),
    dict(type='door', say="Reality is your choice. Make yours.", cap="REALITY IS [YOUR CHOICE.|W] MAKE YOURS.", pad=1.6,
         P=dict(lines=['REALITY IS', 'YOUR CHOICE.'], handle=HANDLE, sub='FOLLOW FOR THE WAY OUT')),
])

# ================================================================ WEEK 1 (idea bank IDs 1-20)
# House voices: VOICE_OF[key] = 'dj' (RYC-London-DJ) or 'narrator' (RYC-Narrator).
# Narration comes from voices/lines/<key>/ (voices/make_lines.py); Kokoro is only the fallback.
VOICE_OF = {}

# 003 Dumb in Motion ------------------------------------------- DJ · Morning Motion
VOICE_OF['ryc_003_dumb_in_motion'] = 'dj'
V['ryc_003_dumb_in_motion'] = (D(2026, 12, 7), [
    dict(type='counter', say="Right, you lot! Across ninety-four tests, one tiny if-then plan made people way more likely to hit their goals.",
         cap="RIGHT, YOU LOT! ACROSS [94 TESTS,|B] ONE TINY [IF-THEN PLAN|G] MADE PEOPLE WAY MORE LIKELY TO HIT THEIR GOALS.", pad=0.6,
         P=dict(frm=0, to=94, suf=' TESTS', top='ONE IF-THEN PLAN', bottom='MEDIUM-TO-LARGE BOOST TO GOALS', col='G',
                source='GOLLWITZER & SHEERAN, META-ANALYSIS, 2006')),
    dict(type='box', say="So why are you still just planning? 'Cause planning feels safe. Nobody can judge a plan.",
         cap="SO WHY ARE YOU STILL [JUST PLANNING?|R] 'CAUSE PLANNING FEELS SAFE. NOBODY CAN [JUDGE A PLAN.|W]", pad=0.5,
         P=dict(title='STUCK IN THE PLAN', walls=['ONE MORE VIDEO', 'PERFECT TIMING', 'WHAT IF IT FLOPS', 'NOT READY YET'], walls_f=0.3)),
    dict(type='xpill', say="Everyone says plan it perfectly first. Nah. A dumb plan in motion beats a perfect plan in your head.",
         cap="EVERYONE SAYS [PLAN IT PERFECTLY.|W] NAH. A DUMB PLAN [IN MOTION|G] BEATS A PERFECT PLAN [IN YOUR HEAD.|R]", pad=0.5,
         P=dict(q='PLAN IT PERFECTLY', a='START IT UGLY', a_col='G', strike=0.32, reveal=0.55)),
    dict(type='split', say="A photo teacher split his class. One perfect photo, or as many as possible. The best shots? The quantity group.",
         cap="A PHOTO TEACHER SPLIT HIS CLASS. [ONE PERFECT PHOTO,|W] OR [AS MANY AS POSSIBLE.|G] THE BEST SHOTS? [THE QUANTITY GROUP.|G]", pad=0.6,
         P=dict(top=dict(tag='QUALITY GROUP', icon='phone', label='PHOTOS SUBMITTED', frm=0, to=1, pre='', col='W'),
                bot=dict(tag='QUANTITY GROUP', icon='phone', label='PHOTOS SUBMITTED', frm=0, to=100, pre='', suf='+', col='G'),
                mid='BEST WORK: QUANTITY', source="JERRY UELSMANN'S CLASS, VIA ART & FEAR / ATOMIC HABITS")),
    dict(type='chainspot', say="So write one line. If it's seven p.m., I open the laptop. Then do it again tomorrow.",
         cap="SO WRITE ONE LINE. [IF IT'S 7 P.M.,|B] I OPEN THE LAPTOP. THEN DO IT [AGAIN TOMORROW.|G]", pad=0.6,
         P=dict(labels=['7 P.M.', 'OPEN LAPTOP', 'ONE REP', 'AGAIN', 'MOMENTUM'], last_col='G')),
    dict(type='switch', say="Nobody's flipping that switch for you. You flip it.",
         cap="NOBODY'S FLIPPING THAT SWITCH FOR YOU. [YOU FLIP IT.|G]", pad=0.6,
         P=dict(off='STILL PLANNING', on='IN MOTION', flip=0.72)),
    dict(type='door', say="Reality is your choice. Get moving.", cap="REALITY IS [YOUR CHOICE.|W] GET MOVING.", pad=1.6,
         P=dict(lines=['REALITY IS', 'YOUR CHOICE.'], handle=HANDLE, sub='FOLLOW FOR DAILY MOTION')),
])

# 007 Autopilot: the 95% myth ---------------------------------- Narrator · Power Hour
VOICE_OF['ryc_007_the_95_myth'] = 'narrator'
V['ryc_007_the_95_myth'] = (D(2026, 12, 8), [
    dict(type='crowd', say="Forty-three percent of what you did today... you did not decide.",
         cap="[43%|R] OF WHAT YOU DID TODAY... YOU [DID NOT DECIDE.|W]", pad=0.7,
         P=dict(lit=43, litcol='R', label='ACTIONS DONE ON HABIT', source='WOOD, QUINN & KASHY, 2002 · DIARY STUDY')),
    dict(type='box', say="They tell you it is ninety-five percent. That you were programmed before the age of seven.",
         cap="THEY TELL YOU IT IS [95%.|A] THAT YOU WERE [PROGRAMMED|R] BEFORE THE AGE OF SEVEN.", pad=0.6,
         P=dict(title='THE STORY YOU WERE SOLD', walls=['95% SUBCONSCIOUS', 'PROGRAMMED AT 7', 'IT IS WHO I AM', 'CANNOT CHANGE'], walls_f=0.3, wall_col='A')),
    dict(type='xpill', say="There is no study behind that number. And affirmations will not move a habit. Habits answer to cues.",
         cap="THERE IS [NO STUDY|R] BEHIND THAT NUMBER. AFFIRMATIONS WILL NOT MOVE A HABIT. HABITS ANSWER TO [CUES.|G]", pad=0.6,
         P=dict(q='REPEAT AFFIRMATIONS', a='CHANGE THE CUE', a_col='G', strike=0.45, reveal=0.86)),
    dict(type='chainspot', say="Move the phone. Change the room. Repeat. The habit follows.",
         cap="MOVE THE PHONE. CHANGE THE ROOM. REPEAT. [THE HABIT FOLLOWS.|G]", pad=0.7,
         P=dict(labels=['MOVE THE CUE', 'CHANGE THE ROOM', 'REPEAT', 'NEW DEFAULT'], last_col='G')),
    dict(type='switch', say="You do not need a new mind. You need a new default.",
         cap="YOU DO NOT NEED A NEW MIND. YOU NEED [A NEW DEFAULT.|G]", pad=0.7,
         P=dict(off='AUTOPILOT', on='YOUR DESIGN', flip=0.7)),
    dict(type='door', say="Reality is your choice. Decide what you repeat.", cap="REALITY IS [YOUR CHOICE.|W] DECIDE WHAT YOU REPEAT.", pad=1.8,
         P=dict(lines=['REALITY IS', 'YOUR CHOICE.'], handle=HANDLE, sub='FOLLOW FOR THE WAY OUT')),
])
