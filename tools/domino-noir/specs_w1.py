"""Kitchen Table, wave 1 (book account): 19 new videos for Dec 4-10, 2026 (3 a day at 8:00, 12:30, 18:30 CT).
t1_emergency_1000 (Dec 4, 8:00) and t2_groceries_card (Dec 5, 8:00) from specs_test.py fill the other two slots;
t3_gas_or_food is held for Dec 11. Renderer: wow.TableVideo at 1.12x voice (copy is trimmed instead of sped up).
Every on-screen number comes from the verified fact list in the brief; households are labelled as illustrative.
The comment prompt is now spoken at the start of the end card, and the closing line is the short version.
    python3 run.py specs_w1 stills w1_02_paycheck_63
    python3 run.py specs_w1 render w1_02_paycheck_63
    python3 manifest_w1.py      # writes out/w1_manifest.json"""
CHANNEL = "book"
import datetime
from wow import TableVideo, tx, INK, INK2, RED
D = datetime.date
V = {}
META = {}


class W1Video(TableVideo):
    """TableVideo at 1.12x. A scene may set P['_illus'] = text for a small footnote (e.g. 'ILLUSTRATIVE EXAMPLE')."""
    def __init__(self, key, date, scenes, workdir, channel='book', speed=1.12):
        super().__init__(key, date, scenes, workdir, channel, speed=speed)

    def render_scene(self, c, i, T, dy=0.):
        super().render_scene(c, i, T, dy)
        note = self.scenes[i].get('P', {}).get('_illus')
        if note:
            c.save(); c.translate(0, dy)
            tx(c, note.upper(), 540, 1342, 19, INK2, 0.95, 'SemiBold', 'center', track=2)
            c.restore()

VIDEO = W1Video
ILL = 'Illustrative example household'
GI = 'General info, not financial advice'


def end(prompt):
    say = f"{prompt} I'm a finance student at Aurora University, and I wrote The Infinite Domino Effect. Share it, like it, and follow."
    cap = (f"[{prompt.upper()}|A] I'M A FINANCE STUDENT AT AURORA UNIVERSITY, AND I WROTE [THE INFINITE|B] [DOMINO EFFECT.|B] "
           "SHARE IT, LIKE IT, AND FOLLOW.")
    return dict(type='k_end', say=say, cap=cap, pad=0.8, P=dict(prompt=prompt, note_t=0.3))


def add(key, date, slot, title, caption, sources, verify, scenes):
    V[key] = (date, scenes)
    META[key] = dict(date=str(date), slot=slot, title=title, caption=caption, sources=sources, verify=verify)


# 02 ------------------------------------------------------------ Dec 4 12:30 · paycheck to paycheck (jobs report day)
add('w1_02_paycheck_63', D(2026, 12, 4), '12:30',
    "63% of Americans live paycheck to paycheck. It's timing, not willpower.",
    "Today's jobs report counts jobs. It can't tell you if your paycheck lasts. 63% of Americans live paycheck to paycheck. "
    "One free fix: move a due date. How many days does your paycheck last? #paychecktopaycheck #personalfinance #moneytips #budgeting #theinfinitedominoeffect",
    ['CNBC / SurveyMonkey, Jul 2026 (63% paycheck to paycheck)', 'BLS release calendar (jobs report Dec 4)'],
    ['Jobs report actually released Dec 4 (BLS schedule) - the video only says "today\'s jobs report", no results'],
    [
    dict(type='k_flip', say="Sixty-three percent of Americans live paycheck to paycheck.",
         cap="[63%|R] OF AMERICANS LIVE [PAYCHECK TO PAYCHECK.|R]", pad=0.25,
         P=dict(mode='single', title=['LIVING PAYCHECK', 'TO PAYCHECK'], label='SHARE OF AMERICANS', value='63%',
                sub=['ABOUT 6 IN 10 OF US'], source='CNBC / SurveyMonkey, Jul 2026')),
    dict(type='k_cal', say="Today's jobs report counts jobs. It can't tell you if your paycheck lasts.",
         cap="TODAY'S [JOBS REPORT|A] COUNTS JOBS. IT CAN'T TELL YOU IF YOUR [PAYCHECK LASTS.|R]", pad=0.3,
         P=dict(big='DEC 4', big_col='A', sub=['JOBS REPORT DAY'], today=4, marks=[(4, 'JOBS', 'A', 0.1)],
                notes=[(['Does mine', 'make it to', 'payday?'], 800, 1150, 0.6)], source='BLS release calendar')),
    dict(type='k_note', say="Just spend less? Often it's timing. The bills land before the paycheck does.",
         cap="[JUST SPEND LESS?|W] OFTEN IT'S [TIMING.|A] THE BILLS LAND BEFORE THE [PAYCHECK|G] DOES.", pad=0.3,
         P=dict(q=['Just spend less.'], a=['Bills land before', 'the paycheck does.'], ahead='THE REAL PROBLEM', a_col='W',
                strike=0.08, reveal=0.45)),
    dict(type='k_list', say="Free step: list every bill and its due date. Then ask one company to move yours to after payday.",
         cap="FREE STEP: LIST EVERY BILL AND ITS [DUE DATE.|A] THEN ASK ONE COMPANY TO MOVE YOURS TO [AFTER PAYDAY.|G]", pad=0.35,
         P=dict(title=['MOVE ONE', 'DUE DATE.'], items=[['List every bill', 'and its due date.'], ['Ask one company to', 'move it after payday.']],
                at=[0.08, 0.5])),
    end("How many days does your paycheck last?"),
])

# 03 ------------------------------------------------------------ Dec 4 18:30 · $1.29T card debt
add('w1_03_card_debt_129t', D(2026, 12, 4), '18:30',
    "Americans owe $1.29 trillion on credit cards. Here's the chain behind it.",
    "Americans owe $1.29 trillion on credit cards (NY Fed, Q3 2026). It's not a shopping problem. It's a chain. "
    "Which card would you pay off first? #creditcarddebt #debtfree #personalfinance #moneytips #theinfinitedominoeffect",
    ['New York Fed, Household Debt and Credit, Q3 2026 ($1.29T)'],
    [],
    [
    dict(type='k_bill', say="Americans owe one point two nine trillion dollars on credit cards.",
         cap="AMERICANS OWE [$1.29 TRILLION|R] ON CREDIT CARDS.", pad=0.25,
         P=dict(kind='statement', title=['AMERICANS OWE'], doc='STATEMENT', head='U.S. CREDIT CARD BALANCES', big='$1.29T',
                sub=['ON CREDIT CARDS, Q3 2026'], rows=['MINIMUM PAYMENT DUE', 'PURCHASE APR', 'INTEREST CHARGED'], circle_f=0.55,
                source='New York Fed, Household Debt and Credit, Q3 2026')),
    dict(type='k_chain', say="Stop shopping? It's a chain. Ashley and Mike pay rent, put groceries on the card, pay the minimum. The balance barely moves.",
         cap="[STOP SHOPPING?|W] IT'S A [CHAIN.|R] ASHLEY AND MIKE PAY RENT, PUT GROCERIES ON THE CARD, PAY THE MINIMUM. THE BALANCE [BARELY MOVES.|R]", pad=0.35,
         P=dict(t1='STOP SHOPPING?', names='Ashley & Mike', strike=0.04, chain=0.13, falls=[0.3, 0.48, 0.66, 0.85], _illus=ILL,
                labels=[['RENT', 'PAID'], ['GROCERIES', 'ON THE CARD'], ['MINIMUM', 'PAYMENT'], ['BALANCE', 'BARELY MOVES']])),
    dict(type='k_list', say="Free step: write down each card's APR. Pay every minimum, and put any extra on the highest rate.",
         cap="FREE STEP: WRITE DOWN EACH CARD'S [APR.|A] PAY EVERY MINIMUM, AND PUT ANY EXTRA ON THE [HIGHEST RATE.|G]", pad=0.35,
         P=dict(style='legal', title=['ONE CARD', 'AT A TIME.'], items=[["Write down each", "card's APR."], ['Pay every minimum.', 'Extra goes to the', 'highest APR.']],
                at=[0.08, 0.45])),
    end("Which card would you pay off first?"),
])

# 05 ------------------------------------------------------------ Dec 5 12:30 · 22% don't think they'll pay it off
add('w1_05_min_payment_22', D(2026, 12, 5), '12:30',
    "22% of card debtors don't think they'll pay it off. Read this box tonight.",
    "22% of people with card debt don't think they'll pay it off (Bankrate 2026). The minimum payment loop is why it feels endless. "
    "Do you pay more than the minimum? Yes or no. #creditcards #debtpayoff #personalfinance #moneytips #theinfinitedominoeffect",
    ['Bankrate, 2026 (22% don\'t think they\'ll pay it off)', 'Minimum payment warning box: general info (CARD Act statement disclosure)'],
    [],
    [
    dict(type='k_grid', say="Twenty-two percent of people with card debt don't think they'll pay it off.",
         cap="[22%|R] OF PEOPLE WITH CARD DEBT DON'T THINK THEY'LL [PAY IT OFF.|R]", pad=0.2,
         P=dict(big='22%', sub=["OF CARD DEBTORS DON'T THINK", "THEY'LL PAY IT OFF"], lit=22, seed=8,
                foot='EACH DOMINO = 1 IN 100 CARD DEBTORS', source='Bankrate, 2026')),
    dict(type='k_ring', say="Ashley and Mike pay the minimum. A lot of it is interest. The balance barely moves. New statement, same loop.",
         cap="ASHLEY AND MIKE PAY THE [MINIMUM.|A] A LOT OF IT IS [INTEREST.|R] THE BALANCE BARELY MOVES. NEW STATEMENT, [SAME LOOP.|R]", pad=0.6,
         P=dict(names='ASHLEY & MIKE', start=0.08, end=0.8, _illus=ILL, center=['SAME', 'LOOP.'],
                labels=[['MINIMUM', 'PAYMENT'], ['A LOT OF IT', 'IS INTEREST'], ['BALANCE', 'BARELY MOVES'], ['NEW', 'STATEMENT']])),
    dict(type='k_print', say="Just pay the minimum? Tonight, find the minimum payment warning on your statement. It shows how long that takes.",
         cap="[JUST PAY THE MINIMUM?|W] TONIGHT, FIND THE [MINIMUM PAYMENT WARNING|A] ON YOUR STATEMENT. IT SHOWS [HOW LONG|G] THAT TAKES.", pad=0.4,
         P=dict(t1='JUST THE MINIMUM?', strike=0.1, print0=0.2, print1=0.85, length=600, source=GI,
                lines=[(64, 'YOUR STATEMENT', 34, 'MonoB', 'I'), (104, 'FIND THIS BOX:', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
                       (210, 'MINIMUM PAYMENT', 40, 'MonoB', 'A'), (262, 'WARNING', 40, 'MonoB', 'A'), (300, '---', 0, '', ''),
                       (360, 'IT SHOWS HOW LONG', 28, 'MonoB', 'I'), (400, 'MINIMUMS WOULD TAKE', 28, 'MonoB', 'I'),
                       (440, 'TO PAY IT OFF', 28, 'MonoB', 'I'), (500, '---', 0, '', ''), (556, '** READ IT TONIGHT **', 30, 'MonoB', 'G')])),
    end("Do you pay more than the minimum? Yes or no."),
])

# 06 ------------------------------------------------------------ Dec 5 18:30 · 31% put transportation on a card
add('w1_06_car_on_card_31', D(2026, 12, 5), '18:30',
    "31% of Americans put transportation on a credit card. One repair starts it.",
    "31% of Americans have put transportation costs on a credit card (CNBC/SurveyMonkey, Apr 2026). One repair, then gas, then the minimum. "
    "What's your car costing you this month? #carrepair #creditcards #personalfinance #moneytips #theinfinitedominoeffect",
    ['CNBC / SurveyMonkey, Apr 2026 (31% transportation on a card)'],
    [],
    [
    dict(type='k_grid', say="Thirty-one percent of Americans put transportation costs on a credit card.",
         cap="[31%|R] OF AMERICANS PUT [TRANSPORTATION|A] COSTS ON A CREDIT CARD.", pad=0.2,
         P=dict(big='31%', sub=['PUT TRANSPORTATION COSTS', 'ON A CREDIT CARD'], lit=31, seed=3,
                foot='EACH DOMINO = 1 IN 100 AMERICANS', source='CNBC / SurveyMonkey, Apr 2026')),
    dict(type='k_chain', say="Bad planning? No. Ashley and Mike's repair hits the card. The minimum eats the gas money. So gas hits the card too.",
         cap="[BAD PLANNING?|W] NO. ASHLEY AND MIKE'S [REPAIR|A] HITS THE CARD. THE MINIMUM EATS THE GAS MONEY. SO GAS HITS [THE CARD TOO.|R]", pad=0.35,
         P=dict(t1='BAD PLANNING?', names='Ashley & Mike', strike=0.04, chain=0.12, falls=[0.3, 0.48, 0.68], terminal=True,
                term_label=['CARD HITS', 'ITS LIMIT'], _illus=ILL,
                labels=[['CAR', 'NEEDS REPAIR'], ['REPAIR', 'ON THE CARD'], ['GAS', 'ON THE CARD']])),
    dict(type='k_buffer', say="Stop the first domino: a car fund, even ten dollars a payday. And get a written estimate before any repair.",
         cap="STOP THE [FIRST DOMINO:|G] A [CAR FUND,|G] EVEN $10 A PAYDAY. AND GET A [WRITTEN ESTIMATE|B] BEFORE ANY REPAIR.", pad=0.35,
         P=dict(title=['A CAR FUND,', 'NOT THE CARD.'], coins0=0.1, coins1=0.4, fall=0.48, hardship=0.62, buffer='CAR FUND',
                note_head='AND', note=['Get a written', 'estimate first.'],
                labels=[['CAR', 'NEEDS REPAIR'], ['REPAIR', 'ON THE CARD'], ['GAS', 'ON THE CARD']])),
    end("What's your car costing you this month?"),
])

# 07 ------------------------------------------------------------ Dec 6 8:00 · medical debt
add('w1_07_medical_debt', D(2026, 12, 6), '8:00',
    "About 1 in 4 Americans has medical debt. Ask these two questions first.",
    "26.6% of Americans have medical debt (Urban Institute). 51% of them skipped care (KFF). Before you pay, ask two questions. "
    "Ever skipped care because of cost? Yes or no. #medicaldebt #healthcare #personalfinance #moneytips #theinfinitedominoeffect",
    ['Urban Institute, via Axios, Oct 2026 (26.6% medical debt)', 'KFF (51% with medical debt skipped care)'],
    [],
    [
    dict(type='k_bill', say="About one in four Americans has medical debt. Twenty-six point six percent.",
         cap="ABOUT [1 IN 4|R] AMERICANS HAS [MEDICAL DEBT.|R] 26.6%.", pad=0.25,
         P=dict(kind='medical', title=['ABOUT 1 IN 4'], title_col=RED, doc='STATEMENT OF SERVICES', head='AMERICANS WITH MEDICAL DEBT',
                big='26.6%', sub=[], rows=['EMERGENCY VISIT', 'LAB WORK', 'AMOUNT DUE'], circle_f=0.75, stamp='MEDICAL DEBT', stamp_f=0.4,
                source='Urban Institute, via Axios, Oct 2026')),
    dict(type='k_note', say="Skip care to save money? Fifty-one percent with medical debt did. Ask the hospital first.",
         cap="[SKIP CARE|W] TO SAVE MONEY? [51%|R] WITH MEDICAL DEBT DID. ASK THE [HOSPITAL|G] FIRST.", pad=0.3,
         P=dict(q=['Skip care to', 'save money.'], a=['51% with medical debt', 'skipped care.', 'Ask first.'], ahead='WHAT THE DATA SAYS', a_col='R',
                strike=0.1, reveal=0.4, source='KFF')),
    dict(type='k_list', say="Free step: ask for an itemized bill, and ask about the hospital's financial assistance policy.",
         cap="FREE STEP: ASK FOR AN [ITEMIZED BILL,|A] AND ASK ABOUT THE HOSPITAL'S [FINANCIAL ASSISTANCE|G] POLICY.", pad=0.35,
         P=dict(style='index', title=['TWO QUESTIONS.'], head='BEFORE YOU PAY',
                items=[['"Can I get an', 'itemized bill?"'], ['"Do you have financial', 'assistance?"']], at=[0.08, 0.45])),
    end("Ever skipped care because of cost? Yes or no."),
])

# 08 ------------------------------------------------------------ Dec 6 12:30 · BNPL groceries
add('w1_08_bnpl_groceries', D(2026, 12, 6), '12:30',
    "29% of BNPL users financed groceries. 47% paid late. Here's the loop.",
    "29% of buy now, pay later users have financed groceries, and 47% paid late (LendingTree 2026). Four small payments stack fast. "
    "Have you ever used BNPL for food? #buynowpaylater #groceries #personalfinance #moneytips #theinfinitedominoeffect",
    ['LendingTree, 2026 (29% financed groceries; 47% paid late)'],
    [],
    [
    dict(type='k_deal', say="Twenty-nine percent of buy now, pay later users have financed groceries.",
         cap="[29%|R] OF BUY NOW, PAY LATER USERS HAVE FINANCED [GROCERIES.|R]", pad=0.25,
         P=dict(big='29%', sub=['OF BNPL USERS HAVE', 'FINANCED GROCERIES'], lit=[2, 5, 8], stamp='PAY IN 4', stamp0=0.35,
                head='GROCERY', source='LendingTree, 2026')),
    dict(type='k_print', say="Just small payments? Forty-seven percent of users paid late.",
         cap="[JUST SMALL PAYMENTS?|W] [47%|R] OF USERS [PAID LATE.|R]", pad=0.3,
         P=dict(t1='SMALL PAYMENTS?', strike=0.12, print0=0.25, print1=0.9, length=560, source='LendingTree, 2026',
                lines=[(64, 'BUY NOW, PAY LATER', 32, 'MonoB', 'I'), (104, 'WHO PAID LATE?', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
                       (300, '47%', 170, 'MonoB', 'R'), (362, 'OF BNPL USERS', 28, 'MonoB', 'I'), (402, 'PAID LATE', 28, 'MonoB', 'I'),
                       (440, '---', 0, '', ''), (500, '** SMALL ADDS UP **', 30, 'MonoB', 'R')])),
    dict(type='k_ring', say="Marcus and Tia split groceries into four payments, then the next order. Payments stack. One miss, a late fee.",
         cap="MARCUS AND TIA SPLIT GROCERIES INTO [FOUR PAYMENTS,|A] THEN THE NEXT ORDER. [PAYMENTS STACK.|R] ONE MISS, A [LATE FEE.|R]", pad=0.6,
         P=dict(names='MARCUS & TIA', start=0.08, end=0.82, _illus=ILL,
                labels=[['GROCERIES', 'IN 4 PAYMENTS'], ['NEXT ORDER', '4 MORE'], ['PAYMENTS', 'STACK UP'], ['ONE MISS', 'A LATE FEE']])),
    dict(type='k_cal', say="Free step: put every BNPL due date on one calendar, with a reminder the day before.",
         cap="FREE STEP: PUT EVERY [BNPL DUE DATE|A] ON ONE CALENDAR, WITH A [REMINDER|G] THE DAY BEFORE.", pad=0.35,
         P=dict(big='ONE CALENDAR', big_size=96, big_col='G', sub=['EVERY DUE DATE, ONE PLACE'], today=6,
                marks=[(11, 'DUE', 'R', 0.25), (21, 'DUE', 'R', 0.35), (25, 'DUE', 'R', 0.45)],
                notes=[(['Reminder:', 'the day before.'], 780, 1150, 0.6)], source=GI)),
    end("Have you ever used BNPL for food?"),
])

# 09 ------------------------------------------------------------ Dec 6 18:30 · ACA coverage drop
add('w1_09_aca_coverage', D(2026, 12, 6), '18:30',
    "About 5 million Americans dropped ACA coverage. Check this before you do.",
    "ACA enrollment fell from a 24.2M peak to 19.2M, and 2027 benchmark premiums are up 13% on average before subsidies (KFF). "
    "Did your premium go up for 2027? #healthinsurance #ACA #personalfinance #moneytips #theinfinitedominoeffect",
    ['NPR and KFF (about 5M dropped; 24.2M peak to 19.2M)', 'KFF (2027 benchmark premiums +13% average, before subsidies)'],
    ['HealthCare.gov open enrollment for 2027 still open on the post date (the step says to check it)'],
    [
    dict(type='k_flip', say="About five million Americans dropped ACA coverage.",
         cap="ABOUT [5 MILLION|R] AMERICANS DROPPED [ACA COVERAGE.|R]", pad=0.6,
         P=dict(mode='change', title=['ABOUT 5 MILLION', 'DROPPED COVERAGE.'], label='ACA MARKETPLACE ENROLLMENT',
                frm='24.2M', to='19.2M', flip=0.45, to_col='R', d0='PEAK', d1='2026', source='NPR and KFF')),
    dict(type='k_bill', say="And twenty twenty-seven premiums are up thirteen percent on average.",
         cap="AND [2027|W] PREMIUMS ARE UP [13%|R] ON AVERAGE.", pad=0.25,
         P=dict(kind='letter', title=['AND FOR 2027'], doc='PREMIUM NOTICE', head='BENCHMARK PREMIUMS, 2027',
                big='+13%', sub=['AVERAGE, BEFORE SUBSIDIES'], rows=['PLAN YEAR 2027', 'MONTHLY PREMIUM'], circle_f=0.6,
                source='KFF')),
    dict(type='k_chain', say="Just pay it? Ashley and Mike's premium goes up. They drop coverage. One ER visit. The bill hits the card.",
         cap="[JUST PAY IT?|W] ASHLEY AND MIKE'S PREMIUM GOES UP. THEY [DROP COVERAGE.|R] ONE ER VISIT. THE BILL HITS [THE CARD.|R]", pad=0.35,
         P=dict(t1='JUST PAY IT?', names='Ashley & Mike', strike=0.04, chain=0.12, falls=[0.25, 0.45, 0.62, 0.82], _illus=ILL,
                labels=[['PREMIUM', 'GOES UP'], ['COVERAGE', 'DROPPED'], ['ONE', 'ER VISIT'], ['BILL', 'ON THE CARD']])),
    dict(type='k_list', say="Free step: before you drop coverage, check HealthCare dot gov for a lower-cost plan.",
         cap="FREE STEP: BEFORE YOU DROP COVERAGE, CHECK [HEALTHCARE.GOV|B] FOR A [LOWER-COST PLAN.|G]", pad=0.35,
         P=dict(title=['BEFORE YOU', 'DROP IT.'], items=[['Check HealthCare.gov', 'for a lower-cost plan.']], at=[0.15])),
    end("Did your premium go up for 2027?"),
])

# 10 ------------------------------------------------------------ Dec 7 8:00 · rent / mortgage
add('w1_10_rent_49', D(2026, 12, 7), '8:00',
    "49% struggle to pay rent or mortgage. 67% of Gen Z. It's not the latte.",
    "49% of Americans struggle to pay rent or mortgage, and 67% of Gen Z (Redfin, Feb 2026). It's the rent, not the latte. "
    "What share of your pay goes to rent? #rent #genz #personalfinance #moneytips #theinfinitedominoeffect",
    ['Redfin survey, Feb 2026 (49% overall; 67% of Gen Z)'],
    [],
    [
    dict(type='k_cards', say="Forty-nine percent of Americans struggle to pay rent or mortgage. For Gen Z, sixty-seven percent.",
         cap="[49%|R] OF AMERICANS STRUGGLE TO PAY RENT OR MORTGAGE. FOR GEN Z, [67%.|R]", pad=0.25,
         P=dict(title='RENT OR MORTGAGE', second=0.6, instant=True,
                top=('49%', 'STRUGGLE TO PAY IT', (0.30, 0.12, 0.11)), bot=('67%', 'OF GEN Z STRUGGLE', (0.11, 0.14, 0.27)),
                source='Redfin survey, Feb 2026')),
    dict(type='k_note', say="Skip the lattes? It's the rent, not the latte.",
         cap="[SKIP THE LATTES?|W] IT'S THE [RENT,|R] NOT THE LATTE.", pad=0.35,
         P=dict(q=['Skip the lattes.'], a=["It's the rent,", 'not the latte.'], ahead='THE BIG DOMINO', a_col='R', strike=0.12, reveal=0.45)),
    dict(type='k_ring', say="Ashley and Mike: rent, then food on the card, then interest, then rent again.",
         cap="ASHLEY AND MIKE: [RENT,|R] THEN FOOD ON THE CARD, THEN [INTEREST,|R] THEN RENT AGAIN.", pad=0.55,
         P=dict(names='ASHLEY & MIKE', start=0.08, end=0.85, _illus=ILL,
                labels=[['RENT', 'DUE THE 1ST'], ['FOOD', 'ON THE CARD'], ['INTEREST', 'ADDS UP'], ['RENT', 'DUE AGAIN']])),
    dict(type='k_list', say="Free step: if rent will be late, tell your landlord before it's due, and get any plan in writing.",
         cap="FREE STEP: IF RENT WILL BE LATE, TELL YOUR [LANDLORD|A] BEFORE IT'S DUE, AND GET ANY PLAN [IN WRITING.|G]", pad=0.35,
         P=dict(style='legal', title=['BEFORE IT', 'IS LATE.'], items=[['Tell your landlord', "before it's due."], ['Get any plan', 'in writing.']],
                at=[0.1, 0.6])),
    end("What share of your pay goes to rent?"),
])

# 11 ------------------------------------------------------------ Dec 7 12:30 · student loans in default
add('w1_11_student_default', D(2026, 12, 7), '12:30',
    "5.5 million student loan borrowers are in default. Open the letters.",
    "5.5 million student loan borrowers are in default. Default doesn't start with a big decision. It starts with rent coming first. "
    "Do you have student loans? Yes or no. #studentloans #studentdebt #personalfinance #moneytips #theinfinitedominoeffect",
    ['NPR and AEI, 2026 (5.5M borrowers in default)'],
    ['5.5M in default is still the latest figure on the post date; StudentAid.gov options unchanged (the video names no plan)'],
    [
    dict(type='k_bill', say="Five and a half million student loan borrowers are in default.",
         cap="[5.5 MILLION|R] STUDENT LOAN BORROWERS ARE IN [DEFAULT.|R]", pad=0.25,
         P=dict(kind='letter', title=['STUDENT LOANS'], doc='NOTICE', head='BORROWERS IN DEFAULT', big='5.5M',
                sub=['STUDENT LOAN BORROWERS'], rows=['ACCOUNT STATUS', 'NEXT STEPS'], stamp='DEFAULT', stamp_f=0.75, circle_f=0.3,
                source='NPR and AEI, 2026')),
    dict(type='k_note', say="Ignore the letters? That's how default sneaks up. Open them.",
         cap="[IGNORE THE LETTERS?|W] THAT'S HOW [DEFAULT|R] SNEAKS UP. [OPEN THEM.|G]", pad=0.3,
         P=dict(q=['Ignore the letters.'], a=['Open them.', 'Then make one call.'], strike=0.1, reveal=0.6)),
    dict(type='k_chain', say="Lazy? It's a chain. Marcus and Tia pay rent first. Loan payments get missed. Then default.",
         cap="[LAZY?|W] IT'S A [CHAIN.|R] MARCUS AND TIA PAY [RENT|A] FIRST. LOAN PAYMENTS GET MISSED. THEN [DEFAULT.|R]", pad=0.35,
         P=dict(t1='LAZY?', names='Marcus & Tia', strike=0.03, chain=0.14, falls=[0.32, 0.5, 0.66, 0.86], _illus=ILL,
                labels=[['LOAN', 'PAYMENT DUE'], ['RENT', 'COMES FIRST'], ['PAYMENTS', 'MISSED'], ['LOAN', 'IN DEFAULT']])),
    dict(type='k_list', say="Free step: log in at Student Aid dot gov, find your servicer, and ask what options you qualify for.",
         cap="FREE STEP: LOG IN AT [STUDENTAID.GOV,|B] FIND YOUR SERVICER, AND ASK WHAT [OPTIONS|G] YOU QUALIFY FOR.", pad=0.35,
         P=dict(style='index', title=['ONE LOGIN.'], items=[['Log in at', 'StudentAid.gov.'], ['Find your servicer.', 'Ask what you', 'qualify for.']],
                at=[0.08, 0.45])),
    end("Do you have student loans? Yes or no."),
])

# 12 ------------------------------------------------------------ Dec 7 18:30 · bankruptcy filings
add('w1_12_bankruptcy', D(2026, 12, 7), '18:30',
    "Personal bankruptcy filings are up 12%. It rarely starts with one bad choice.",
    "581,570 personal bankruptcy filings in the year to June 30, 2026, up 12% (U.S. Courts). Before paying anyone to fix your debt, talk to a nonprofit counselor. "
    "Do you know someone who had to file? No names. #bankruptcy #debt #personalfinance #moneytips #theinfinitedominoeffect",
    ['U.S. Courts, 12 months ending Jun 30, 2026 (581,570 personal filings, +12%)'],
    [],
    [
    dict(type='k_flip', say="Almost five hundred eighty-two thousand personal bankruptcy filings in one year. Up twelve percent.",
         cap="ALMOST [582,000|R] PERSONAL BANKRUPTCY FILINGS IN ONE YEAR. UP [12%.|R]", pad=0.3,
         P=dict(mode='single', title=['BANKRUPTCY', 'FILINGS ARE UP.'], label='PERSONAL FILINGS, 12 MONTHS', value='581,570',
                tagline='YEAR ENDING JUNE 30, 2026', stamp='+12%', stamp_f=0.85, source='U.S. Courts, year ending Jun 30, 2026')),
    dict(type='k_chain', say="Gave up? No. Ashley and Mike's hours get cut. Bills go on the cards. The cards max out. Then the filing.",
         cap="[GAVE UP?|W] NO. ASHLEY AND MIKE'S [HOURS|A] GET CUT. BILLS GO ON THE CARDS. THE CARDS MAX OUT. THEN [THE FILING.|R]", pad=0.35,
         P=dict(t1='GAVE UP?', names='Ashley & Mike', strike=0.03, chain=0.1, falls=[0.25, 0.45, 0.63, 0.83], _illus=ILL,
                labels=[['HOURS', 'CUT'], ['BILLS', 'ON THE CARDS'], ['CARDS', 'MAXED OUT'], ['BANKRUPTCY', 'FILING']])),
    dict(type='k_list', say="Free step: before paying anyone to fix your debt, talk to a nonprofit credit counselor.",
         cap="FREE STEP: BEFORE PAYING ANYONE TO [FIX YOUR DEBT,|R] TALK TO A [NONPROFIT CREDIT COUNSELOR.|G]", pad=0.35,
         P=dict(style='legal', title=['TALK FIRST.'], head='BEFORE YOU PAY ANYONE',
                items=[['Talk to a nonprofit', 'credit counselor.']], at=[0.35])),
    end("Do you know someone who had to file? No names."),
])

# 13 ------------------------------------------------------------ Dec 8 8:00 · Fed week (before the decision)
add('w1_13_fed_week', D(2026, 12, 8), '8:00',
    "The Fed decides on rates tomorrow. Here's how it reaches your card.",
    "The Fed's rate decision is tomorrow, Dec 9. Most card rates are variable and usually move with it. "
    "Today, find your APR. Do you know your APR? Type it. #federalreserve #interestrates #creditcards #personalfinance #theinfinitedominoeffect",
    ['Federal Reserve FOMC calendar (decision Dec 9)', 'New York Fed, Q3 2026 ($1.29T card balances)'],
    ['FOMC decision still scheduled for Dec 9 (meeting Dec 8-9); post must go out before the announcement and states no outcome'],
    [
    dict(type='k_cal', say="Tomorrow the Fed decides on rates, and Americans owe one point two nine trillion on cards.",
         cap="TOMORROW THE [FED|R] DECIDES ON RATES, AND AMERICANS OWE [$1.29 TRILLION|R] ON CARDS.", pad=0.25,
         P=dict(big='DEC 9', sub=['FED RATE DECISION', '$1.29T OWED ON U.S. CARDS'], today=8, marks=[(9, 'FED', 'R', 0.15)],
                source='Federal Reserve calendar · New York Fed, Q3 2026')),
    dict(type='k_note', say="Think the Fed doesn't touch you? Most card rates are variable. They usually move with the Fed.",
         cap="THINK THE FED [DOESN'T TOUCH YOU?|W] MOST CARD RATES ARE [VARIABLE.|A] THEY USUALLY MOVE [WITH THE FED.|R]", pad=0.3,
         P=dict(q=["The Fed doesn't", 'affect me.'], a=['Variable card APRs', 'usually move with it.'], ahead='HOW IT REACHES YOU', a_col='R',
                strike=0.15, reveal=0.5)),
    dict(type='k_phone', say="Free step: today, find your APR in your app. If it's high, call and ask for a lower rate.",
         cap="FREE STEP: TODAY, FIND YOUR [APR|A] IN YOUR APP. IF IT'S HIGH, CALL AND ASK FOR A [LOWER RATE.|G]", pad=0.3,
         P=dict(circle=0.3, call=0.6, head1='TODAY', note1=['Find your APR.', 'Write it down.'],
                head2='THEN CALL', note2=['"Can you lower', 'my rate?"'])),
    end("Do you know your APR? Type it."),
])

# 14 ------------------------------------------------------------ Dec 8 12:30 · heating bills
add('w1_14_heating_bill', D(2026, 12, 8), '12:30',
    "1 in 6 households is behind on utility bills. Call before you fall behind.",
    "1 in 6 households is behind on utility bills, and average winter heating is projected around $1,030 (NEADA). "
    "Call your utility early and ask about a payment plan and LIHEAP. Heat or something else? Which one gave? #heatingbill #utilities #personalfinance #moneytips #theinfinitedominoeffect",
    ['NEADA (1 in 6 households behind; average winter heating about $1,030, projected)'],
    [],
    [
    dict(type='k_bill', say="One in six households is behind on utility bills. Average winter heating: about one thousand thirty dollars.",
         cap="[1 IN 6|R] HOUSEHOLDS IS BEHIND ON UTILITY BILLS. AVERAGE WINTER HEATING: ABOUT [$1,030.|R]", pad=0.25,
         P=dict(kind='utility', title=['1 IN 6 HOUSEHOLDS', 'IS BEHIND.'], title_col=[RED, INK],
                doc='ENERGY BILL', head='AVG. WINTER HEATING, PROJECTED', big='$1,030', big_col='W', circle_f=0.7,
                stamp='PAST DUE', stamp_f=0.3, stamp_y=1040, source='NEADA, winter heating outlook')),
    dict(type='k_chain', say="Turn it down? Ashley and Mike did. A cold snap still brings a big bill. It's paid late. A fee gets added.",
         cap="[TURN IT DOWN?|W] ASHLEY AND MIKE DID. A [COLD SNAP|A] STILL BRINGS A BIG BILL. IT'S PAID LATE. A [FEE|R] GETS ADDED.", pad=0.35,
         P=dict(t1='TURN IT DOWN?', t2='THEY DID.', names='Ashley & Mike', strike=0.05, chain=0.15, falls=[0.3, 0.52, 0.7, 0.86], _illus=ILL,
                labels=[['COLD SNAP', 'BIG BILL'], ['BILL', 'PAID LATE'], ['LATE FEE', 'ADDED'], ['NEXT BILL', 'BIGGER']])),
    dict(type='k_list', say="Free step: call your utility before you fall behind. Ask about a payment plan and lie heap help.",
         cap="FREE STEP: CALL YOUR UTILITY [BEFORE|G] YOU FALL BEHIND. ASK ABOUT A [PAYMENT PLAN|G] AND [LIHEAP|B] HELP.", pad=0.35,
         P=dict(style='index', title=['CALL EARLY.'], items=[['Call before you', 'fall behind.'], ['Ask: payment plan?', 'LIHEAP help?']],
                at=[0.08, 0.45])),
    end("Heat or something else? Which one gave?"),
])

# 15 ------------------------------------------------------------ Dec 8 18:30 · 401(k) hardship withdrawals
add('w1_15_hardship_401k', D(2026, 12, 8), '18:30',
    "6% of 401(k) savers took a hardship withdrawal. It's a chain, not a choice.",
    "6% of 401(k) savers took a hardship withdrawal (Vanguard). No savings, one emergency, and retirement pays. Ask about every option first. "
    "Would you ever touch your 401(k)? Why? #401k #retirement #personalfinance #moneytips #theinfinitedominoeffect",
    ['Vanguard, 2025 plan data (6% hardship withdrawals)'],
    [],
    [
    dict(type='k_flip', say="Six percent of 401(k) savers took a hardship withdrawal.",
         cap="[6%|R] OF 401(K) SAVERS TOOK A [HARDSHIP WITHDRAWAL.|R]", pad=0.3,
         P=dict(mode='single', title=['RAIDING', 'THE 401(K).'], label='HARDSHIP WITHDRAWALS', value='6%',
                sub=['OF 401(K) SAVERS TOOK ONE'], source='Vanguard, 2025 plan data')),
    dict(type='k_chain', say="Irresponsible? It's a chain. Marcus and Tia have no savings. An emergency hits. The 401(k) pays. Retirement shrinks.",
         cap="[IRRESPONSIBLE?|W] IT'S A [CHAIN.|R] MARCUS AND TIA HAVE [NO SAVINGS.|A] AN EMERGENCY HITS. THE 401(K) PAYS. [RETIREMENT SHRINKS.|R]", pad=0.35,
         P=dict(t1='IRRESPONSIBLE?', names='Marcus & Tia', strike=0.03, chain=0.12, falls=[0.32, 0.5, 0.68, 0.86], _illus=ILL,
                labels=[['NO', 'SAVINGS'], ['EMERGENCY', 'HITS'], ['401(K)', 'TAPPED'], ['RETIREMENT', 'SHRINKS']])),
    dict(type='k_list', say="Free step: before you withdraw, ask your plan about every option. And ask the creditor for a hardship plan.",
         cap="FREE STEP: BEFORE YOU WITHDRAW, ASK YOUR PLAN ABOUT [EVERY OPTION.|G] AND ASK THE CREDITOR FOR A [HARDSHIP PLAN.|B]", pad=0.35,
         P=dict(title=['ASK TWICE.'], head='BEFORE YOU WITHDRAW', items=[['Ask your plan about', 'every option.'], ['Ask the creditor for', 'a hardship plan.']],
                at=[0.08, 0.55])),
    end("Would you ever touch your 401(k)? Why?"),
])

# 16 ------------------------------------------------------------ Dec 9 8:00 · Fed decision day (posted before 1 p.m. CT)
add('w1_16_fed_decision_day', D(2026, 12, 9), '8:00',
    "The Fed announces its rate decision today at 1 p.m. CT. Do this first.",
    "The Fed announces its rate decision today at 1 p.m. Central. Fed rate, prime rate, your card's APR: it's a chain. "
    "Write your APR down before the news. Do you carry a balance? Yes or no. #federalreserve #interestrates #creditcards #personalfinance #theinfinitedominoeffect",
    ['Federal Reserve FOMC calendar (decision Dec 9, statement 2:00 p.m. ET)'],
    ['FOMC statement still due Dec 9 at 2:00 p.m. ET / 1:00 p.m. CT; the 8:00 a.m. post must go out before it and states no outcome'],
    [
    dict(type='k_flip', say="Today at one p.m. Central, the Fed announces its rate decision.",
         cap="TODAY AT [1 P.M. CENTRAL,|A] THE FED ANNOUNCES ITS [RATE DECISION.|R]", pad=0.3,
         P=dict(mode='rows', title=['FED DECISION', 'TODAY.'], rows=[('DEC 9  ·  RATE DECISION', '1:00 PM'), ('TIME ZONE', 'CENTRAL')],
                marks=[0.3, 0.6], source='Federal Reserve FOMC calendar (2:00 p.m. ET)')),
    dict(type='k_chain', say="Just news? It's a chain. The Fed's rate moves the prime rate. Prime moves variable card APRs. That moves your interest.",
         cap="[JUST NEWS?|W] IT'S A [CHAIN.|R] THE FED'S RATE MOVES THE [PRIME RATE.|A] PRIME MOVES VARIABLE CARD APRS. THAT MOVES [YOUR INTEREST.|R]", pad=0.35,
         P=dict(t1='JUST NEWS?', names='Your card', strike=0.04, chain=0.12, falls=[0.3, 0.5, 0.68, 0.86],
                labels=[['FED', 'RATE'], ['PRIME', 'RATE'], ['YOUR CARD', 'APR'], ['YOUR', 'INTEREST']])),
    dict(type='k_print', say="Free step: write down your APR today. Compare it on your next statement.",
         cap="FREE STEP: WRITE DOWN YOUR [APR|A] TODAY. COMPARE IT ON YOUR [NEXT STATEMENT.|G]", pad=0.4,
         P=dict(t1='', strike=99, print0=0.1, print1=0.75, length=560, source=GI,
                lines=[(64, 'BEFORE 1 PM CT', 34, 'MonoB', 'I'), (104, 'TODAY:', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
                       (210, 'MY APR:', 44, 'MonoB', 'A'), (262, '________', 44, 'MonoB', 'I'), (300, '---', 0, '', ''),
                       (360, 'NEXT STATEMENT:', 28, 'MonoB', 'I'), (400, 'DID IT MOVE?', 28, 'MonoB', 'I'),
                       (440, '---', 0, '', ''), (500, '** WRITE IT DOWN **', 30, 'MonoB', 'G')])),
    end("Do you carry a balance? Yes or no."),
])

# 17 ------------------------------------------------------------ Dec 9 12:30 · SNAP / food help
add('w1_17_snap_food', D(2026, 12, 9), '12:30',
    "SNAP is down more than 5 million people. Food help still exists for this.",
    "SNAP participation fell by more than 5 million people by June 2026. If groceries are going on the card, local food help exists for exactly this. "
    "Has food gotten harder this year? Yes or no. #snap #foodbank #groceries #personalfinance #theinfinitedominoeffect",
    ['SNAP participation data, Jun 2026, as reported by Axios (down more than 5M)'],
    ['Confirm the "down more than 5M by June 2026" SNAP figure and its baseline before posting'],
    [
    dict(type='k_flip', say="SNAP is down more than five million people as of June.",
         cap="[SNAP|W] IS DOWN MORE THAN [5 MILLION|R] PEOPLE AS OF JUNE.", pad=0.3,
         P=dict(mode='single', title=['FOOD HELP', 'IS SHRINKING.'], label='FEWER PEOPLE ON SNAP', value='5M+',
                tagline='AS OF JUNE 2026', source='SNAP participation, Jun 2026, via Axios')),
    dict(type='k_chain', say="Lazy? No. Marcus and Tia's benefits end. Groceries go on the card. The balance climbs. Rent gets squeezed.",
         cap="[LAZY?|W] NO. MARCUS AND TIA'S [BENEFITS END.|R] GROCERIES GO ON THE CARD. THE BALANCE CLIMBS. [RENT|R] GETS SQUEEZED.", pad=0.35,
         P=dict(t1='LAZY?', names='Marcus & Tia', strike=0.03, chain=0.1, falls=[0.22, 0.45, 0.64, 0.84], _illus=ILL,
                labels=[['BENEFITS', 'END'], ['GROCERIES', 'ON THE CARD'], ['BALANCE', 'CLIMBS'], ['RENT', 'SQUEEZED']])),
    dict(type='k_map', say="Free step: find your nearest food bank and fit it into one trip. Or call two-one-one.",
         cap="FREE STEP: FIND YOUR NEAREST [FOOD BANK|G] AND FIT IT INTO [ONE TRIP.|G] OR CALL [211.|B]", pad=0.35,
         P=dict(title=['FIND FOOD HELP'], sub='ONE TRIP: PANTRY, THEN STORE', loop=0.1, sticky=0.62,
                pins=[('HOME', 250, 1130), ('WORK', 840, 700), ('FOOD BANK', 640, 900), ('STORE', 360, 760)],
                note_head='OR CALL', note=['211 for local', 'food help.'])),
    end("Has food gotten harder this year? Yes or no."),
])

# 18 ------------------------------------------------------------ Dec 9 18:30 · Pew 44% necessity
add('w1_18_necessity_44', D(2026, 12, 9), '18:30',
    "44% had trouble affording a basic necessity this year. It's not just you.",
    "44% of Americans had trouble affording a basic necessity in the past year (Pew, Oct 2026). Almost half the country. "
    "One free call can help: 211. Which bill gave first for you? #costofliving #youarenotalone #personalfinance #moneytips #theinfinitedominoeffect",
    ['Pew Research Center, Oct 2026 (44% trouble affording a necessity)'],
    [],
    [
    dict(type='k_grid', say="Forty-four percent of Americans had trouble affording a basic necessity this past year.",
         cap="[44%|R] OF AMERICANS HAD TROUBLE AFFORDING A [BASIC NECESSITY|R] THIS PAST YEAR.", pad=0.2,
         P=dict(big='44%', sub=['HAD TROUBLE AFFORDING', 'A BASIC NECESSITY'], lit=44, seed=12,
                foot='EACH DOMINO = 1 IN 100 AMERICANS', source='Pew Research Center, Oct 2026')),
    dict(type='k_print', say="Think it's just you? That's almost half the country.",
         cap="[THINK IT'S JUST YOU?|W] THAT'S ALMOST [HALF THE COUNTRY.|R]", pad=0.35,
         P=dict(t1="JUST YOU?", strike=0.15, print0=0.25, print1=0.9, length=600, source='Pew Research Center, Oct 2026',
                lines=[(64, 'THIS PAST YEAR', 34, 'MonoB', 'I'), (104, 'TROUBLE AFFORDING', 28, 'Mono', 'I'), (140, 'A NECESSITY', 28, 'Mono', 'I'),
                       (176, '---', 0, '', ''), (336, '44%', 170, 'MonoB', 'R'), (398, 'OF AMERICANS', 28, 'MonoB', 'I'),
                       (436, '---', 0, '', ''), (500, '** NOT JUST YOU **', 30, 'MonoB', 'R')])),
    dict(type='k_ring', say="Ashley and Mike: insurance is due, food goes on the card, the card nears its limit, the meds wait.",
         cap="ASHLEY AND MIKE: [INSURANCE|A] IS DUE, FOOD GOES ON THE CARD, THE CARD NEARS ITS LIMIT, [THE MEDS WAIT.|R]", pad=0.55,
         P=dict(names='ASHLEY & MIKE', start=0.08, end=0.85, _illus=ILL, center=['ONE BILL', 'TIPS THE', 'NEXT.'],
                labels=[['CAR', 'INSURANCE DUE'], ['FOOD', 'ON THE CARD'], ['CARD', 'NEAR LIMIT'], ['MEDS', 'PUT OFF']])),
    dict(type='k_list', say="Free step: call two-one-one. Ask what local help exists for food, rent, or utilities.",
         cap="FREE STEP: CALL [211.|B] ASK WHAT [LOCAL HELP|G] EXISTS FOR FOOD, RENT, OR UTILITIES.", pad=0.35,
         P=dict(style='legal', title=['ONE CALL.'], head='DIAL 2-1-1',
                items=[['Ask what local help', 'exists for food, rent,', 'or utilities.']], at=[0.25])),
    end("Which bill gave first for you?"),
])

# 19 ------------------------------------------------------------ Dec 10 8:00 · CPI day (no figures stated)
add('w1_19_cpi_day', D(2026, 12, 10), '8:00',
    "The November inflation report is out today. Your receipts are your number.",
    "Today's November inflation report is one national number. The savings cushion already fell from 6.2% to 3.7% (BEA). "
    "Compare two receipts and circle what went up. What got more expensive for you this month? #inflation #cpi #groceries #personalfinance #theinfinitedominoeffect",
    ['BLS release calendar (November CPI, Dec 10)', 'BEA personal saving rate, Q1 2024 vs Q1 2026 (6.2% to 3.7%)'],
    ['November CPI actually released Dec 10 (BLS schedule) - video states no CPI figure; do not add one in the caption'],
    [
    dict(type='k_cal', say="Today's inflation report shows how fast prices rose in November.",
         cap="TODAY'S [INFLATION REPORT|A] SHOWS HOW FAST PRICES ROSE IN NOVEMBER.", pad=0.25,
         P=dict(big='DEC 10', big_col='A', sub=['NOVEMBER INFLATION REPORT'], today=10, marks=[(10, 'CPI', 'A', 0.1)],
                source='BLS release calendar')),
    dict(type='k_flip', say="And the savings rate fell from six point two percent to three point seven.",
         cap="AND THE [SAVINGS RATE|W] FELL FROM 6.2% TO [3.7%.|R]", pad=0.5,
         P=dict(mode='change', title=['THE CUSHION', 'GOT THINNER.'], label='PERSONAL SAVINGS RATE', frm='6.2%', to='3.7%',
                flip=0.6, to_col='R', d0='Q1 2024', d1='Q1 2026', source='BEA, personal saving rate, Q1 2024 vs. Q1 2026')),
    dict(type='k_note', say="One national number? Your receipts are your real inflation rate.",
         cap="[ONE NATIONAL NUMBER?|W] YOUR [RECEIPTS|G] ARE YOUR REAL INFLATION RATE.", pad=0.3,
         P=dict(q=['One number', 'says it all.'], a=['Your receipts are', 'your inflation rate.'], ahead='YOUR NUMBER', a_col='G',
                strike=0.12, reveal=0.45)),
    dict(type='k_list', say="Free step: find one grocery receipt from last month. Compare it to this month's, and circle what went up.",
         cap="FREE STEP: FIND ONE [GROCERY RECEIPT|A] FROM LAST MONTH. COMPARE IT TO THIS MONTH'S, AND [CIRCLE|R] WHAT WENT UP.", pad=0.35,
         P=dict(style='index', title=['TWO RECEIPTS.'], items=[["Last month's", 'grocery receipt.'], ["Compare to this", "month's. Circle", 'what went up.']],
                at=[0.08, 0.45])),
    end("What got more expensive for you this month?"),
])

# 20 ------------------------------------------------------------ Dec 10 12:30 · Jan 1 minimum wages
add('w1_20_jan1_wages', D(2026, 12, 10), '12:30',
    "Minimum wage rises Jan 1 in CA, CT and WA. Give the raise a job on day one.",
    "Jan 1, 2027 minimum wages: California $17.40, Connecticut $17.48, Washington $17.73. A raise only helps if the new dollars have a job. "
    "What would your raise go to first? #minimumwage #raise #personalfinance #moneytips #theinfinitedominoeffect",
    ['State minimum wages effective Jan 1, 2027 (CA $17.40, CT $17.48, WA $17.73), via Rocket Lawyer'],
    ['Jan 1, 2027 rates for CA, CT and WA unchanged (check each state labor department page)'],
    [
    dict(type='k_flip', say="January first, minimum wage rises. California, seventeen forty. Connecticut, seventeen forty-eight. Washington, seventeen seventy-three.",
         cap="JANUARY 1, MINIMUM WAGE RISES. CALIFORNIA, [$17.40.|G] CONNECTICUT, [$17.48.|G] WASHINGTON, [$17.73.|G]", pad=0.3,
         P=dict(mode='rows', title=['JAN 1, 2027.'], title_col=[(0.13, 0.12, 0.11)],
                rows=[('CALIFORNIA', '$17.40'), ('CONNECTICUT', '$17.48'), ('WASHINGTON', '$17.73')], marks=[0.3, 0.58, 0.85],
                source='State minimum wages effective Jan 1, 2027, via Rocket Lawyer')),
    dict(type='k_note', say="Will a raise fix it? Only if those dollars get a job on day one.",
         cap="[WILL A RAISE FIX IT?|W] ONLY IF THOSE DOLLARS GET [A JOB|G] ON DAY ONE.", pad=0.3,
         P=dict(q=['A raise', 'fixes it.'], a=['Only if the new dollars', 'get a job on day one.'], ahead='THE CATCH', a_col='G',
                strike=0.12, reveal=0.45)),
    dict(type='k_buffer', say="Free step: send the extra to a small buffer first, so the next surprise doesn't hit the card.",
         cap="FREE STEP: SEND THE EXTRA TO A [SMALL BUFFER|G] FIRST, SO THE NEXT SURPRISE DOESN'T HIT [THE CARD.|R]", pad=0.35,
         P=dict(title=['GIVE THE RAISE', 'A JOB.'], coins0=0.1, coins1=0.45, fall=0.55, hardship=0.72, buffer='RAISE BUFFER',
                note_head='OR', note=['Put it toward your', 'highest-rate card.'],
                labels=[['SURPRISE', 'BILL'], ['GOES ON', 'THE CARD'], ['MINIMUM', 'PAYMENT'], ["NEXT MONTH'S", 'GROCERIES']])),
    end("What would your raise go to first?"),
])

# 21 ------------------------------------------------------------ Dec 10 18:30 · week 1 recap
add('w1_21_week_recap', D(2026, 12, 10), '18:30',
    "This week in numbers: $1.29T, 63%, 44%, 1 in 4. It's not just you.",
    "$1.29T on cards. 63% paycheck to paycheck. 44% struggled with a necessity. About 1 in 4 with medical debt. 6% tapped a 401(k). "
    "Which number hit closest to home? #personalfinance #costofliving #youarenotalone #moneytips #theinfinitedominoeffect",
    ['New York Fed, Q3 2026 ($1.29T)', 'CNBC / SurveyMonkey, Jul 2026 (63%)', 'Pew Research Center, Oct 2026 (44%)',
     'Urban Institute via Axios (26.6% medical debt)', 'Vanguard, 2025 plan data (6% hardship withdrawals)'],
    [],
    [
    dict(type='k_cards', say="One point two nine trillion dollars on cards. Sixty-three percent paycheck to paycheck.",
         cap="[$1.29 TRILLION|R] ON CARDS. [63%|R] PAYCHECK TO PAYCHECK.", pad=0.25,
         P=dict(title='THIS WEEK, IN NUMBERS', second=0.5, instant=True,
                top=('$1.29T', 'OWED ON U.S. CREDIT CARDS', (0.10, 0.24, 0.19)), bot=('63%', 'LIVE PAYCHECK TO PAYCHECK', (0.30, 0.12, 0.11)),
                source='New York Fed, Q3 2026 · CNBC / SurveyMonkey, Jul 2026')),
    dict(type='k_print', say="Just you? Forty-four percent struggled with a necessity. About one in four has medical debt. Six percent tapped a 401(k).",
         cap="[JUST YOU?|W] [44%|R] STRUGGLED WITH A NECESSITY. ABOUT [1 IN 4|R] HAS MEDICAL DEBT. [6%|R] TAPPED A 401(K).", pad=0.4,
         P=dict(t1='JUST YOU?', strike=0.06, print0=0.15, print1=0.88, length=640,
                source='Pew, Oct 2026 · Urban Institute via Axios · Vanguard, 2025 data',
                lines=[(64, 'THIS WEEK', 34, 'MonoB', 'I'), (104, 'IN NUMBERS', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
                       (210, '44%  NECESSITY', 34, 'MonoB', 'R'), (262, 'TROUBLE', 26, 'MonoB', 'I'), (330, '26.6%  MEDICAL', 34, 'MonoB', 'R'),
                       (382, 'DEBT', 26, 'MonoB', 'I'), (450, '6%  401(K)', 34, 'MonoB', 'R'), (502, 'HARDSHIP', 26, 'MonoB', 'I'),
                       (540, '---', 0, '', ''), (600, '** NOT JUST YOU **', 30, 'MonoB', 'R')])),
    dict(type='k_list', say="Free step: pick the one bill that worries you most, and make one call about it this week.",
         cap="FREE STEP: PICK THE [ONE BILL|A] THAT WORRIES YOU MOST, AND MAKE [ONE CALL|G] ABOUT IT THIS WEEK.", pad=0.35,
         P=dict(style='legal', title=['ONE DOMINO.'], items=[['Pick the one bill', 'that worries you most.'], ['Make one call', 'about it this week.']],
                at=[0.08, 0.5])),
    end("Which number hit closest to home?"),
])
