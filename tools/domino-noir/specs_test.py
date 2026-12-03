"""Kitchen Table test series for the book account (Dec 2026). Renderer: wow.TableVideo (see wow.py, README section 12).
Structure per video: hook with "you" + a sourced number (0-2 s), the number made simple, the twist (it feels like
your fault but it's a chain, shown with a named household), one small free step, the closing line + book end card.
    python3 run.py specs_test stills t1_emergency_1000
    python3 run.py specs_test render t1_emergency_1000,t2_groceries_card,t3_gas_or_food"""
CHANNEL = "book"
import datetime
from wow import TableVideo
VIDEO = TableVideo
D = datetime.date
V = {}

CLOSE_SAY = ("If this felt like your life, share, like, and follow. I'm a finance student at Aurora University, "
             "and I wrote The Infinite Domino Effect so people can feel seen.")
CLOSE_CAP = ("IF THIS FELT LIKE [YOUR LIFE,|A] SHARE, LIKE, AND FOLLOW. I'M A FINANCE STUDENT AT AURORA UNIVERSITY, "
             "AND I WROTE [THE INFINITE|B] [DOMINO EFFECT|B] SO PEOPLE CAN [FEEL SEEN.|A]")

def end(prompt):
    return dict(type='k_end', say=CLOSE_SAY, cap=CLOSE_CAP, pad=0.75, P=dict(prompt=prompt))

# 1 ---------------------------------------------------------------- the $1,000 emergency
V['t1_emergency_1000'] = (D(2026, 12, 4), [
    dict(type='k_grid', say="Forty-three percent of Americans can't cover a thousand-dollar emergency from savings.",
         cap="[43%|R] OF AMERICANS CAN'T COVER A [$1,000|A] EMERGENCY FROM SAVINGS.", pad=0.15,
         P=dict(big='43%', sub=["CAN'T COVER A $1,000 EMERGENCY", 'FROM SAVINGS'], lit=43, foot='EACH DOMINO = 1 IN 100 AMERICANS',
                source='U.S. News survey, Jan 2026')),
    dict(type='k_odo', say="And savings fell from six point two percent to three point seven.",
         cap="AND SAVINGS FELL FROM [6.2%|W] TO [3.7%.|R]", pad=0.3,
         P=dict(title=['THE CUSHION', 'IS THINNER'], label='PERSONAL SAVINGS RATE', frm=6.2, to=3.7, d0='Q1 2024', d1='Q1 2026',
                roll0=0.3, roll1=0.85, source='BEA, personal saving rate, Q1 2024 vs. Q1 2026')),
    dict(type='k_chain', say="Your fault? No. It's a chain. Marcus and Tia's car repair hits the card. Minimums eat next month's groceries.",
         cap="[YOUR FAULT?|W] NO. IT'S A [CHAIN.|R] MARCUS AND TIA'S CAR REPAIR HITS THE CARD. MINIMUMS EAT NEXT MONTH'S [GROCERIES.|R]", pad=0.35,
         P=dict(names='Marcus & Tia', strike=0.1, chain=0.2, falls=[0.4, 0.57, 0.72, 0.88],
                labels=[['CAR REPAIR', '$1,000'], ['GOES ON', 'THE CARD'], ['MINIMUM', 'PAYMENT'], ["NEXT MONTH'S", 'GROCERIES']])),
    dict(type='k_buffer', say="Stop the first domino: twenty-five dollars, set aside. Or ask your issuer for a hardship plan.",
         cap="STOP THE [FIRST DOMINO:|G] [$25,|G] SET ASIDE. OR ASK YOUR ISSUER FOR A [HARDSHIP PLAN.|B]", pad=0.35,
         P=dict(title=['STOP THE', 'FIRST DOMINO.'], coins0=0.12, coins1=0.42, fall=0.5, hardship=0.64, buffer='$25 BUFFER',
                note_head='OR', note=['Ask your card issuer', 'about a hardship plan.'],
                labels=[['CAR REPAIR', '$1,000'], ['GOES ON', 'THE CARD'], ['MINIMUM', 'PAYMENT'], ["NEXT MONTH'S", 'GROCERIES']])),
    end('What was your last surprise bill? Just the number.'),
])

# 2 ---------------------------------------------------------------- groceries on the card
V['t2_groceries_card'] = (D(2026, 12, 5), [
    dict(type='k_deal', say="Four in ten Americans have put groceries on a credit card.",
         cap="[4 IN 10|R] AMERICANS HAVE PUT GROCERIES ON A [CREDIT CARD.|R]", pad=0.25,
         P=dict(big='4 IN 10', sub=['AMERICANS HAVE PUT', 'GROCERIES ON A CREDIT CARD'], lit=[1, 4, 5, 8], stamp='CARD', stamp0=0.3,
                source='CNBC / SurveyMonkey, Apr 2026')),
    dict(type='k_cards', say="Thirty-nine percent for groceries or essentials. Thirty-one for transportation.",
         cap="[39%|R] FOR GROCERIES OR ESSENTIALS. [31%|A] FOR TRANSPORTATION.", pad=0.2,
         P=dict(title='WHAT WENT ON THE CARD', second=0.55,
                top=('39%', 'GROCERIES OR ESSENTIALS', (0.10, 0.24, 0.19)), bot=('31%', 'TRANSPORTATION COSTS', (0.11, 0.14, 0.27)),
                source='CNBC / SurveyMonkey, Apr 2026')),
    dict(type='k_print', say="Bad with money? A third of card debtors blame everyday costs.",
         cap="[BAD WITH MONEY?|W] A THIRD OF CARD DEBTORS BLAME [EVERYDAY COSTS.|R]", pad=0.35,
         P=dict(strike=0.16, print0=0.25, print1=0.9, length=640,
                lines=[(64, 'CARD DEBT', 34, 'MonoB', 'I'), (104, 'WHAT CAUSED IT?', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
                       (300, '33%', 170, 'MonoB', 'R'), (362, 'OF CARD DEBTORS SAY', 28, 'MonoB', 'I'),
                       (402, 'DAY-TO-DAY EXPENSES', 28, 'MonoB', 'I'), (442, 'CAUSED THEIR DEBT', 28, 'MonoB', 'I'), (482, '---', 0, '', ''),
                       (526, 'SOURCE: BANKRATE 2026', 24, 'Mono', 'I'), (592, '** NOT A SPLURGE **', 30, 'MonoB', 'R')])),
    dict(type='k_ring', say="Ashley and Mike: groceries on the card. The balance grows. Interest eats next month's groceries.",
         cap="ASHLEY AND MIKE: GROCERIES ON [THE CARD.|R] THE BALANCE GROWS. [INTEREST|R] EATS NEXT MONTH'S [GROCERIES.|R]", pad=0.78,
         P=dict(names='ASHLEY & MIKE', start=0.1, end=0.8,
                labels=[['GROCERIES', 'ON THE CARD'], ['BALANCE', 'GROWS'], ['INTEREST', 'ADDS UP'], ["NEXT MONTH'S", 'GROCERIES']],
                center=['AND', 'AGAIN.'])),
    dict(type='k_phone', say="Tonight, find your APR in your app. Then call and ask for a lower rate.",
         cap="TONIGHT, FIND YOUR [APR|A] IN YOUR APP. THEN CALL AND ASK FOR A [LOWER RATE.|G]", pad=0.2,
         P=dict(circle=0.28, call=0.56, head1='TONIGHT', note1=['Find your APR.', 'Know the cost.'],
                head2='THEN CALL', note2=['"Can you lower', 'my rate?"'])),
    end('Card, cash, or skipped it?'),
])

# 3 ---------------------------------------------------------------- gas or food
V['t3_gas_or_food'] = (D(2026, 12, 11), [
    dict(type='k_pump', say="This was the most expensive November for gas on record.",
         cap="THIS WAS THE MOST EXPENSIVE [NOVEMBER|R] FOR GAS [ON RECORD.|R]", pad=0.25,
         P=dict(mode='hook', title=['THE MOST EXPENSIVE', 'NOVEMBER FOR GAS', 'ON RECORD.'], to=4.00, stamp='TOPPED $4',
                foot='NATIONAL AVERAGE TOPPED $4, A NOVEMBER FIRST', source='AAA, November 2026')),
    dict(type='k_pump', say="November twenty-fourth: three sixty-one a gallon. Last December: two eighty-nine.",
         cap="NOVEMBER 24: [$3.61|R] A GALLON. LAST DECEMBER: [$2.89.|W]", pad=0.35,
         P=dict(mode='compare', title=['SAME GALLON.'], roll0=0.05, roll1=0.45,
                rows=[('DEC 18, 2025', 2.89, 2.89), ('NOV 24, 2026', 2.89, 3.61)], source='AAA national average, regular')),
    dict(type='k_plate', tr='cut', say="Today I had to decide between gas and eating something.",
         cap="TODAY I HAD TO DECIDE BETWEEN [GAS|A] AND [EATING SOMETHING.|R]", pad=0.35,
         P=dict(lights=0.42, sweep0=0.45, sweep1=0.85, quote=['“Today I had to decide between', 'gas and eating something.”'],
                by='SAMUEL, TODAY', full='TANK: FULL', left="WHAT'S LEFT TO EAT")),
    dict(type='k_chain', say="Marcus and Tia: gas squeezes groceries. Groceries hit the card. The card hits its limit.",
         cap="MARCUS AND TIA: [GAS|A] SQUEEZES GROCERIES. GROCERIES HIT THE CARD. THE CARD HITS [ITS LIMIT.|R]", pad=0.45,
         P=dict(names='Marcus & Tia', t1='BAD BUDGETING?', t2="IT'S A CHAIN.", strike=0.04, chain=0.14, falls=[0.28, 0.5, 0.74],
                terminal=True, term_label=['CARD HITS', 'ITS LIMIT'],
                labels=[['GAS BILL', 'GOES UP'], ['GROCERIES', 'SQUEEZED'], ['GROCERIES', 'ON THE CARD']])),
    dict(type='k_map', say="Batch errands into one trip. Need food help? Local assistance is there for this.",
         cap="BATCH ERRANDS INTO [ONE TRIP.|G] NEED FOOD HELP? [LOCAL ASSISTANCE|B] IS THERE FOR THIS.", pad=0.25,
         P=dict(title=['ONE-TRIP RULE'], sub='BATCH ERRANDS INTO ONE LOOP', loop=0.05, sticky=0.5,
                pins=[('HOME', 250, 1130), ('WORK', 840, 700), ('STORE', 640, 900), ('PHARMACY', 360, 760)],
                note_head='IF YOU NEED IT', note=['Apply for local', 'food assistance.'])),
    end('Gas or groceries this week?'),
])
