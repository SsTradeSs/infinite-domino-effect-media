"""Kitchen Table, tonight (book account): two videos for Thu Dec 3, 2026 at 20:00 and 21:30 CT.
Renderer: wow2.W2Video at 1.12x (badge OUT DEC 15 · 12 DAYS, end card stamp OUT DEC 15).
Same rules as waves 1-3: only verified facts, sources on screen, households illustrative and labelled,
comment prompt spoken at the start of the end card, short closing line.
    python3 peek.py specs_tonight w0_01_twelve_days every:3
    python3 run.py specs_tonight render w0_01_twelve_days"""
CHANNEL = "book"
import datetime
import wow2
from wow2 import W2Video
from wow import RED, INK
from specs_w2 import at, end, S, ILL, GI

D = datetime.date
V = {}
META = {}
VIDEO = W2Video

# Dec 1, 2026 is a Tuesday: tear-off calendar weekdays for Dec 2-3.
wow2._DOW.update({2: 'WEDNESDAY', 3: 'THURSDAY'})


def add(key, date, slot, title, caption, sources, verify, scenes, note=''):
    V[key] = (date, scenes)
    META[key] = dict(date=str(date), slot=slot, title=title, caption=caption, sources=sources, verify=verify, note=note)


d = D(2026, 12, 3)

# 01 ------------------------------------------------------------ Dec 3 20:00 · countdown: 12 days, 43% can't cover $1,000
s1 = "Forty-three percent of Americans can't cover a thousand-dollar emergency. My book is out in twelve days."
s2 = "Need a whole new budget first? No. Marcus and Tia's car bill goes on the card. Then the minimum. Then rent comes up short."
s3 = "Free step: tonight, write down the three bills due this month. Circle the one that would tip the rest."
add('w0_01_twelve_days', d, '20:00',
    "12 days to my book. 43% can't cover $1,000. Name your first domino tonight.",
    "12 days until The Infinite Domino Effect is out. 43% of Americans can't cover a $1,000 emergency (U.S. News, Jan 2026). "
    "Tonight: list 3 bills due this month, circle the one that tips the rest. Which bill is your first domino? "
    "#emergencyfund #budgeting #personalfinance #theinfinitedominoeffect",
    ["U.S. News survey, Jan 2026 (43% can't cover $1,000)"],
    [],
    [
    S('k_tear', s1, "[43%|R] OF AMERICANS [CAN'T COVER|R] A [$1,000|R] EMERGENCY. MY BOOK IS OUT IN [TWELVE DAYS.|B]", 0.35,
      title=["43% CAN'T COVER", 'A $1,000 BILL.'], title_col=[RED, INK], frm=2, to=3, tear=at(s1, 'My book', -0.04),
      extra='12 DAYS TO THE BOOK', extra_col='B', source="U.S. News survey, Jan 2026  ·  43% can't cover $1,000"),
    S('k_chain', s2, "[NEED A WHOLE NEW BUDGET FIRST?|W] NO. MARCUS AND TIA'S [CAR BILL|A] GOES ON THE CARD. THEN THE [MINIMUM.|R] THEN RENT COMES UP [SHORT.|R]", 0.35,
      t1='NEW BUDGET FIRST?', names='Marcus & Tia', strike=0.03, chain=at(s2, 'No.'), _illus=ILL,
      falls=[at(s2, 'car bill'), at(s2, 'on the card'), at(s2, 'the minimum'), at(s2, 'rent')],
      labels=[['CAR', 'BILL'], ['ON THE', 'CARD'], ['THEN THE', 'MINIMUM'], ['RENT', 'SHORT']]),
    S('k_list', s3, "FREE STEP: TONIGHT, WRITE DOWN THE [THREE BILLS|A] DUE THIS MONTH. [CIRCLE THE ONE|G] THAT WOULD TIP THE REST.", 0.35,
      style='legal', title=['NAME YOUR', 'FIRST DOMINO.'], head='TONIGHT',
      items=[['Write the 3 bills', 'due this month.'], ['Circle the one', 'that tips the rest.']],
      at=[at(s3, 'write'), at(s3, 'Circle')]),
    end("Which bill is your first domino this month?", d),
    ],
    note='Countdown post (12 days). New head fake (new budget first?) and new step (3 bills due this month, circle one). '
         'Related but different from w3_09 (that step checks 3 card statements).')

# 02 ------------------------------------------------------------ Dec 3 21:30 · Thursday night: BNPL 47% late / 29% groceries
s1 = "Forty-seven percent of buy now, pay later users have paid late. Twenty-nine percent financed groceries."
s2 = "Just forgetful? Ashley and Mike's groceries go on a pay-later plan. The car repair goes on the card. Both are due the same week. Late fee."
s3 = "Free step: tonight, list every due date before your next payday. Set a reminder two days early."
add('w0_02_thursday_due_dates', d, '21:30',
    "47% of pay-later users paid late. Thursday night, list every due date.",
    "47% of buy now, pay later users have paid late, and 29% financed groceries (LendingTree 2026). "
    "Tonight: list every due date before payday, set a reminder 2 days early. "
    "How many due dates hit before payday? #buynowpaylater #budgeting #personalfinance #moneytips #theinfinitedominoeffect",
    ['LendingTree BNPL survey, 2026 (29% financed groceries; 47% paid late)'],
    [],
    [
    S('k_cards', s1, "[47%|R] OF BUY NOW, PAY LATER USERS HAVE [PAID LATE.|R] [29%|R] FINANCED [GROCERIES.|R]", 0.3,
      title='THURSDAY NIGHT CHECK', second=at(s1, 'Twenty-nine'), instant=True,
      top=('47%', 'OF BNPL USERS HAVE PAID LATE', (0.30, 0.12, 0.11)), bot=('29%', 'FINANCED GROCERIES', (0.11, 0.14, 0.27)),
      source='LendingTree BNPL survey, 2026'),
    S('k_chain', s2, "[JUST FORGETFUL?|W] ASHLEY AND MIKE'S [GROCERIES|A] GO ON A PAY-LATER PLAN. THE [CAR REPAIR|A] GOES ON THE CARD. BOTH DUE THE [SAME WEEK.|R] [LATE FEE.|R]", 0.35,
      t1='JUST FORGETFUL?', names='Ashley & Mike', strike=0.03, chain=at(s2, 'Ashley'), _illus=ILL,
      falls=[at(s2, 'groceries'), at(s2, 'The car'), at(s2, 'Both'), at(s2, 'Late fee')],
      labels=[['GROCERIES', 'PAY LATER'], ['CAR REPAIR', 'ON THE CARD'], ['SAME WEEK', 'DUE'], ['LATE', 'FEE']]),
    S('k_cal', s3, "FREE STEP: TONIGHT, LIST [EVERY DUE DATE|A] BEFORE YOUR NEXT PAYDAY. SET A [REMINDER|G] TWO DAYS EARLY.", 0.4,
      big='DUE DATES', big_size=104, big_col='A', sub=['BEFORE YOUR NEXT PAYDAY'], today=3,
      marks=[(7, 'REMIND', 'G', at(s3, 'Set')), (9, 'DUE', 'R', at(s3, 'every due')), (18, 'PAYDAY', 'A', at(s3, 'next payday'))],
      notes=[(['2 days', 'early.'], 790, 1160, at(s3, 'two days'))], source=GI + '  ·  example dates'),
    end("How many due dates hit before your next payday?", d),
    ],
    note='Thursday-night check. Same BNPL facts as w1_08, new angle (stacked due dates) and new step (list due dates, reminder 2 days early).')
