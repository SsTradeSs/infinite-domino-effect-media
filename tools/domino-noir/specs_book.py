"""Book account (The Infinite Domino Effect) — Domino Noir specs. Four steps: stakes -> big question -> head fake -> re-hook (+ book)."""
CHANNEL = "book"
import datetime
D = datetime.date
V = {}

# TEST ------------------------------------------------------------ value of the dollar (seasonal: holiday list)
d = D(2026, 12, 1)
V['noir_test_dollar'] = (d, [
    # 1 STAKES — banking-app hook
    dict(type='phone', say="Your bank says you have ten thousand dollars. The store says you have seventy-seven hundred.",
         cap="YOUR BANK SAYS [$10,000.|W] THE STORE SAYS [$7,700.|R]", pad=0.9,
         P=dict(app='MY BANK', label='WHAT YOUR $10,000 BUYS', frm=10000, to=7690, sub='MEASURED IN 2020 PRICES',
                rows=[('Balance shown', '$10,000'), ('Buying power lost', '−$2,310')], pill='YOU SPENT $0',
                source='BLS Consumer Price Index, 2020 → 2026')),
    # 2 BIG QUESTION
    dict(type='spot', say="So where did twenty-three hundred dollars go, if you never spent a cent?",
         cap="WHERE DID [$2,300|R] GO IF YOU NEVER SPENT [A CENT?|A]", pad=0.7,
         P=dict(n_coins=9, counter=('GONE WITHOUT SPENDING', 0, -2310), pill='NO PURCHASES  ·  NO FEES')),
    # data beat — tracer curve
    dict(type='curve', say="A dollar from 2020 buys about seventy-seven cents of stuff today.",
         cap="A [2020|W] DOLLAR BUYS ABOUT [77¢|R] OF STUFF TODAY.", pad=0.6,
         P=dict(frm=1.00, to=0.77, dec=2, label='ONE 2020 DOLLAR, TODAY', xl='2020', xr='2026', shape='down', col='R',
                source='BLS CPI-U  ·  2020 average vs. 2026')),
    # machine metaphor — scale
    dict(type='scale', say="Prices climbed about thirty percent. Your dollar stayed a dollar.",
         cap="PRICES CLIMBED ABOUT [30%.|R] YOUR DOLLAR STAYED [A DOLLAR.|W]", pad=0.6,
         P=dict(left=('PRICES\n+30%', 'R'), right=('YOUR\n$1', 'W'), tilt=16, title='SINCE 2020')),
    # seasonal split
    dict(type='split', say="Same holiday gift list. A hundred dollars in 2020. About a hundred thirty this December.",
         cap="SAME GIFT LIST. [$100|W] IN 2020. ABOUT [$130|R] THIS DECEMBER.", pad=0.8,
         P=dict(top=dict(tag='2020', icon='gift', label='SAME GIFT LIST', frm=100, to=100, col='W'),
                bot=dict(tag='DEC 2026', icon='gift', label='SAME GIFT LIST', frm=100, to=130, col='R'),
                mid='+$30 FOR NOTHING NEW')),
    # 3 HEAD FAKE
    dict(type='xpill', say="Everyone says spend less. But cutting back on a shrinking dollar just shrinks you slower. Give every dollar a job.",
         cap="EVERYONE SAYS [SPEND LESS.|W] BUT CUTTING BACK JUST SHRINKS YOU [SLOWER.|R] GIVE EVERY DOLLAR [A JOB.|G]", pad=0.8,
         P=dict(q='JUST SPEND LESS', a='GIVE EVERY DOLLAR A JOB', a_col='G', strike=0.24, reveal=0.72)),
    dict(type='chainspot', say="Money with a job keeps moving. One small move tips the next.",
         cap="MONEY WITH A JOB KEEPS MOVING. ONE SMALL MOVE TIPS [THE NEXT.|B]", pad=1.0,
         P=dict(labels=['ONE SMALL MOVE', 'A BETTER HABIT', 'MONEY WITH A JOB', 'MOMENTUM'])),
    # 4 RE-HOOK
    dict(type='title', say="Your money is never still. It's working, or it's shrinking.",
         cap="YOUR MONEY IS NEVER STILL. IT'S WORKING, OR IT'S [SHRINKING.|R]", pad=0.7,
         P=dict(lines=['YOUR MONEY IS', 'NEVER STILL.'], big='$0.77', big_label='WHAT YOUR 2020 DOLLAR BUYS', big_col='R')),
    dict(type='pedestal', say="The Infinite Domino Effect, by Samuel Spera. Out December fifteenth. Now go check that balance again.",
         cap="THE INFINITE DOMINO EFFECT. OUT [DEC 15.|B] NOW CHECK THAT BALANCE AGAIN.", pad=1.4,
         P=dict(out='OUT DEC 15')),
])
