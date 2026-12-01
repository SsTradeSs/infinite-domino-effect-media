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
