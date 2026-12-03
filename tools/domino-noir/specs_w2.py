"""Kitchen Table, wave 2 (book account): 20 new videos for Dec 11-17, 2026 (3 a day at 8:00, 12:30, 18:30 CT).
Dec 11 8:00 is the approved t3_gas_or_food (copied as w2_01 by manifest_w2.py). Renderer: wow2.W2Video at 1.12x.
Same rules as wave 1: every number comes from the verified list in the brief or from a 2026 source checked on
Dec 3, 2026 (named on screen and in META['verify']); households are illustrative and labelled; the comment
prompt is spoken at the start of the end card; the end card stamp follows the post date
(OUT DEC 15 -> OUT TOMORROW -> OUT TODAY -> OUT NOW). Dec 14 and Dec 15 carry the launch moments.
    python3 run.py specs_w2 stills w2_02_holiday_trillion
    python3 run.py specs_w2 render w2_02_holiday_trillion
    python3 manifest_w2.py      # writes out/w2_manifest.json"""
CHANNEL = "book"
import datetime
from wow2 import W2Video
from wow import RED, INK
D = datetime.date
V = {}
META = {}
VIDEO = W2Video
ILL = 'Illustrative example household'
GI = 'General info, not financial advice'
LAUNCH = D(2026, 12, 15)


def at(say, phrase, off=0.0):
    """Fraction of the voice line where `phrase` starts (same word-length weighting as the captions)."""
    words = say.split(); target = phrase.split()
    wts = [len(w) + 3 for w in words]; tot = sum(wts)
    for i in range(len(words)):
        if [w.strip('.,?!:;"\'').lower() for w in words[i:i + len(target)]] == [w.strip('.,?!:;"\'').lower() for w in target]:
            return round(min(0.97, max(0.0, sum(wts[:i]) / tot + off)), 3)
    raise ValueError(f'{phrase!r} not in {say!r}')


def end(prompt, date, long=False):
    """End card. The spoken comment prompt comes first, then a short closing line that fits the post date."""
    days = (LAUNCH - date).days
    when = {1: 'out tomorrow', 0: 'out today'}.get(days, 'out now' if days < 0 else None)
    if long:   # launch moments: Samuel's fuller closing line
        say = (f"{prompt} I'm a finance student at Aurora University. I wrote The Infinite Domino Effect because I watched "
               f"credit cards, car payments, and medical bills crush people, and I've been there too. It's {when}.")
        cap = (f"[{prompt.upper()}|A] I'M A FINANCE STUDENT AT AURORA UNIVERSITY. I WROTE [THE INFINITE|B] [DOMINO EFFECT|B] BECAUSE I WATCHED "
               f"CREDIT CARDS, CAR PAYMENTS, AND MEDICAL BILLS [CRUSH PEOPLE,|R] AND I'VE BEEN THERE TOO. IT'S [{when.upper()}.|G]")
        if days <= 0: say += " Link in bio."; cap += " [LINK IN BIO.|G]"
    elif when is None:
        say = f"{prompt} I'm a finance student at Aurora University, and I wrote The Infinite Domino Effect. Share it, like it, and follow."
        cap = (f"[{prompt.upper()}|A] I'M A FINANCE STUDENT AT AURORA UNIVERSITY, AND I WROTE [THE INFINITE|B] [DOMINO EFFECT.|B] "
               "SHARE IT, LIKE IT, AND FOLLOW.")
    elif days == 1:
        say = f"{prompt} I'm a finance student at Aurora University. My book, The Infinite Domino Effect, is out tomorrow. Share it and follow."
        cap = (f"[{prompt.upper()}|A] I'M A FINANCE STUDENT AT AURORA UNIVERSITY. MY BOOK, [THE INFINITE|B] [DOMINO EFFECT,|B] IS "
               "[OUT TOMORROW.|G] SHARE IT AND FOLLOW.")
    else:
        say = f"{prompt} I'm a finance student at Aurora University. The Infinite Domino Effect is {when}. Link in bio."
        cap = (f"[{prompt.upper()}|A] I'M A FINANCE STUDENT AT AURORA UNIVERSITY. [THE INFINITE|B] [DOMINO EFFECT|B] IS "
               f"[{when.upper()}.|G] [LINK IN BIO.|G]")
    stamp = {1: 'OUT TOMORROW', 0: 'OUT TODAY'}.get(days, 'OUT NOW' if days < 0 else 'OUT DEC 15')
    foot = 'SHARE  ·  LIKE  ·  FOLLOW' if days >= 1 else 'LINK IN BIO  ·  SHARE  ·  FOLLOW'
    return dict(type='k_end2', say=say, cap=cap, pad=0.8, P=dict(prompt=prompt, note_t=0.3, stamp=stamp, foot=foot))


def S(type_, say, cap, pad=0.3, **P):
    return dict(type=type_, say=say, cap=cap, pad=pad, P=P)


def add(key, date, slot, title, caption, sources, verify, scenes):
    V[key] = (date, scenes)
    META[key] = dict(date=str(date), slot=slot, title=title, caption=caption, sources=sources, verify=verify)


NW = 'NerdWallet / Harris Poll, Sept 2026'
CI = 'The College Investor survey, Nov 2026'
PH = 'The Penny Hoarder, State of Holiday Spending, Nov 2026'

# 02 ------------------------------------------------------------ Dec 11 12:30 · $1 trillion holiday, 74% on a card
d = D(2026, 12, 11)
s1 = "Americans are expected to spend over a trillion dollars this holiday season. Seventy-four percent of holiday spenders will use a credit card."
s2 = "Just skip the gifts? Most people won't. So pick your number before the store picks it for you."
s3 = "Free step: write one gift total on an envelope. Put the cash in. When it's empty, you're done."
add('w2_02_holiday_trillion', d, '12:30',
    "$1 trillion this holiday season, 74% on a card. Pick your number first.",
    "Holiday sales are forecast at $1.013 trillion (NRF), and 74% of holiday spenders will use a credit card (NerdWallet). "
    "Pick your number before the store does. What's your gift budget this year? Just the number. "
    "#holidayspending #budgeting #personalfinance #moneytips #theinfinitedominoeffect",
    ['NRF holiday forecast, Oct 15 2026 (Nov-Dec sales $1.013T, +4.2%)', 'NerdWallet / Harris Poll, fielded Sept 8-10 2026 (74% of holiday spenders will use a credit card)'],
    ['NRF forecast unchanged (nrf.com press release Oct 15 2026)', 'NerdWallet 2026 Holiday Spending Report still shows 74% card use'],
    [
    S('k_gift', s1, "AMERICANS ARE EXPECTED TO SPEND OVER [$1 TRILLION|R] THIS HOLIDAY SEASON. [74%|R] OF HOLIDAY SPENDERS WILL USE A [CREDIT CARD.|R]", 0.25,
      big='$1.013T', big_size=178, sub=['FORECAST: HOLIDAY SALES, NOV + DEC', '74% WILL USE A CREDIT CARD'], lit=[1, 3, 4], stamp='ON THE CARD',
      stamp0=at(s1, 'Seventy-four'), source='NRF forecast, Oct 2026  ·  ' + NW),
    S('k_note', s2, "[JUST SKIP THE GIFTS?|W] MOST PEOPLE WON'T. SO PICK [YOUR NUMBER|G] BEFORE THE STORE PICKS IT FOR YOU.", 0.3,
      q=['Just skip', 'the gifts.'], a=['Pick your number', 'before the store does.'], ahead='THE REAL MOVE', a_col='G',
      strike=at(s2, 'skip', -0.02), reveal=at(s2, 'So pick')),
    S('k_env', s3, "FREE STEP: WRITE ONE [GIFT TOTAL|A] ON AN ENVELOPE. PUT THE CASH IN. WHEN IT'S EMPTY, [YOU'RE DONE.|G]", 0.35,
      title=['ONE NUMBER.'], label='GIFTS: $____', write=at(s3, 'write'), bills=[at(s3, 'Put'), at(s3, 'cash'), at(s3, 'in.')],
      note_f=at(s3, 'When'), note_head='THE RULE', note=["When it's empty,", "you're done."], others=['food']),
    end("What's your gift budget this year? Just the number.", d),
])

# 03 ------------------------------------------------------------ Dec 11 18:30 · 1 in 4 can't pay the holiday card bill in full
s1 = "One in four holiday card users expect a bill they can't pay in full and on time."
s2 = "Just one month? Marcus and Tia's gifts go on the card. January's bill comes. They pay the minimum. Interest rolls into February."
s3 = "Free step: before each gift, ask: can I pay this off by January's due date? If not, go smaller."
add('w2_03_pay_in_full', d, '18:30',
    "1 in 4 holiday card users expect a bill they can't pay in full. Try this test.",
    "1 in 4 credit card users expect holiday bills they can't pay in full and on time (NerdWallet/Harris Poll). "
    "The January test: can I pay this off by the due date? Paying December off in full? Yes or no. "
    "#creditcards #holidayspending #personalfinance #moneytips #theinfinitedominoeffect",
    ['NerdWallet / Harris Poll, fielded Sept 8-10 2026 (25% of credit card users expect they won\'t pay in full and on time)'],
    ['NerdWallet 2026 Holiday Spending Report still shows 1 in 4 (25%) of card users'],
    [
    S('k_bill', s1, "[1 IN 4|R] HOLIDAY CARD USERS EXPECT A BILL THEY [CAN'T PAY IN FULL|R] AND ON TIME.", 0.25,
      kind='statement', title=['1 IN 4 CARD USERS'], title_col=RED, doc='HOLIDAY STATEMENT', head='CARD USERS WHO EXPECT', big='1 IN 4', big_size=140,
      sub=["THEY CAN'T PAY IN FULL AND ON TIME"], rows=['NEW BALANCE', 'MINIMUM PAYMENT DUE', 'PAYMENT DUE DATE'], circle_f=at(s1, "can't"),
      source=NW),
    S('k_chain', s2, "[JUST ONE MONTH?|W] MARCUS AND TIA'S [GIFTS|A] GO ON THE CARD. JANUARY'S BILL COMES. THEY PAY THE [MINIMUM.|R] INTEREST ROLLS INTO [FEBRUARY.|R]", 0.35,
      t1='JUST ONE MONTH?', names='Marcus & Tia', strike=0.03, chain=at(s2, 'Marcus'), _illus=ILL,
      falls=[at(s2, 'go on'), at(s2, "January's"), at(s2, 'They pay'), at(s2, 'Interest')],
      labels=[['GIFTS', 'ON THE CARD'], ['JANUARY', 'BILL'], ['MINIMUM', 'PAYMENT'], ['INTEREST IN', 'FEBRUARY']]),
    S('k_list', s3, "FREE STEP: BEFORE EACH GIFT, ASK: CAN I PAY THIS OFF BY [JANUARY'S DUE DATE?|A] IF NOT, [GO SMALLER.|G]", 0.35,
      style='legal', title=['THE JANUARY', 'TEST.'], head='BEFORE EACH GIFT',
      items=[['Can I pay this off by', "January's due date?"], ['If not,', 'go smaller.']], at=[at(s3, 'can I'), at(s3, 'If not')]),
    end("Paying December off in full? Yes or no.", d),
])

# 04 ------------------------------------------------------------ Dec 12 8:00 · holiday BNPL 38% / 38%
d = D(2026, 12, 12)
s1 = "Thirty-eight percent of holiday spenders plan to use buy now, pay later. Thirty-eight percent of those users expect to fall short."
s2 = "Small payments? Three gifts in four payments is twelve due dates. And forty-seven percent of users have paid late."
s3 = "Free step: before checkout, list every plan you already have open, and what's due next month."
add('w2_04_bnpl_holiday', d, '8:00',
    "38% plan to use buy now, pay later for the holidays. Count your plans first.",
    "38% of holiday spenders plan to use BNPL, and 38% of BNPL users expect they won't pay in full and on time (NerdWallet). "
    "Count your open plans before checkout. How many pay-later plans do you have open? "
    "#buynowpaylater #holidayshopping #personalfinance #moneytips #theinfinitedominoeffect",
    ['NerdWallet / Harris Poll, fielded Sept 8-10 2026 (38% plan BNPL; 38% of BNPL users expect they won\'t pay in full and on time)',
     'LendingTree, 2026 (47% of BNPL users paid late)'],
    ['NerdWallet 2026 Holiday Spending Report figures unchanged'],
    [
    S('k_cards', s1, "[38%|R] OF HOLIDAY SPENDERS PLAN TO USE BUY NOW, PAY LATER. [38%|R] OF THOSE USERS EXPECT TO [FALL SHORT.|R]", 0.25,
      title='BUY NOW, PAY LATER  ·  HOLIDAYS', second=at(s1, 'Thirty-eight percent of those'), instant=True,
      top=('38%', 'PLAN TO USE IT FOR HOLIDAYS', (0.11, 0.14, 0.27)), bot=('38%', 'OF USERS EXPECT TO FALL SHORT', (0.30, 0.12, 0.11)),
      source=NW),
    S('k_print', s2, "[SMALL PAYMENTS?|W] THREE GIFTS IN FOUR PAYMENTS IS [TWELVE DUE DATES.|A] AND [47%|R] OF USERS HAVE [PAID LATE.|R]", 0.4,
      t1='SMALL PAYMENTS?', strike=0.06, print0=at(s2, 'Three'), print1=0.9, length=600, source='LendingTree, 2026 (47% paid late)',
      lines=[(64, 'PAY-IN-4 PLANS', 34, 'MonoB', 'I'), (104, 'EXAMPLE: 3 GIFTS', 26, 'Mono', 'I'), (140, '---', 0, '', ''),
             (196, 'GIFT 1 ..... 4 DUE', 30, 'MonoB', 'I'), (240, 'GIFT 2 ..... 4 DUE', 30, 'MonoB', 'I'), (284, 'GIFT 3 ..... 4 DUE', 30, 'MonoB', 'I'),
             (320, '---', 0, '', ''), (386, '12 DUE DATES', 48, 'MonoB', 'A'), (430, '---', 0, '', ''),
             (486, '47% OF BNPL USERS', 30, 'MonoB', 'R'), (528, 'HAVE PAID LATE', 30, 'MonoB', 'R')]),
    S('k_list', s3, "FREE STEP: BEFORE CHECKOUT, LIST [EVERY PLAN|A] YOU ALREADY HAVE OPEN, AND WHAT'S [DUE NEXT MONTH.|G]", 0.35,
      style='index', title=['COUNT FIRST.'], head='BEFORE CHECKOUT',
      items=[['List every plan', 'already open.'], ["Add up what's due", 'next month.']], at=[at(s3, 'list'), at(s3, "and what's")]),
    end("How many pay-later plans do you have open?", d),
])

# 05 ------------------------------------------------------------ Dec 12 12:30 · 53% feel pressure to overspend
s1 = "Fifty-three percent of Americans feel pressure to overspend on gifts."
s2 = "Bigger gift, bigger love? Seventy-seven percent are changing how they buy gifts this year. You're not the only one."
s3 = "Free step: text the family today. A name draw this year, one gift each, with a price cap."
add('w2_05_gift_pressure', d, '12:30',
    "53% feel pressure to overspend on gifts. One text can take the pressure off.",
    "53% feel family or social pressure to overspend on gifts, and 77% are changing how they buy gifts this year (The Penny Hoarder). "
    "Try a name draw with a cap. Has your family ever tried a gift limit? "
    "#giftideas #holidaybudget #personalfinance #familymoney #theinfinitedominoeffect",
    ['The Penny Hoarder, State of Holiday Spending 2026, published Nov 26 2026 (53% feel pressure to overspend; 77% changing gift-buying)'],
    ['Penny Hoarder 2026 State of Holiday Spending report still shows 53% and 77%'],
    [
    S('k_grid', s1, "[53%|R] OF AMERICANS FEEL [PRESSURE|R] TO OVERSPEND ON GIFTS.", 0.2,
      big='53%', sub=['FEEL PRESSURE TO', 'OVERSPEND ON GIFTS'], lit=53, seed=21, foot='EACH DOMINO = 1 IN 100 AMERICANS', source=PH),
    S('k_note', s2, "[BIGGER GIFT, BIGGER LOVE?|W] [77%|G] ARE CHANGING HOW THEY BUY GIFTS THIS YEAR. YOU'RE [NOT THE ONLY ONE.|G]", 0.3,
      q=['Bigger gift,', 'bigger love.'], a=['77% are changing how', 'they buy gifts', 'this year.'], ahead='WHAT THE DATA SAYS', a_col='G',
      strike=0.04, reveal=at(s2, 'Seventy-seven'), source=PH),
    S('k_text', s3, "FREE STEP: TEXT THE FAMILY TODAY. A [NAME DRAW|G] THIS YEAR, ONE GIFT EACH, WITH A [PRICE CAP.|A]", 0.6,
      title=['SAY IT FIRST.'], header='Family',
      msgs=[('me', 'Name draw this year? One gift each, with a price cap.', at(s3, 'A name')),
            ('them', 'Honestly? Yes. Thank you.', at(s3, 'with a'), 'Mom'), ('them', "I'm in.", 0.84, 'Cousin')]),
    end("Has your family ever tried a gift limit?", d),
])

# 06 ------------------------------------------------------------ Dec 12 18:30 · January rent after the holidays
s1 = "Forty-nine percent of Americans struggle to pay rent or mortgage. For Gen Z, sixty-seven percent."
s2 = "Catch up later? Ashley and Mike put gifts on the card. The card payment lands. January rent comes up short. Late fee."
s3 = "Free step: pay January first. Set rent money aside before you buy one more gift."
add('w2_06_january_rent', d, '18:30',
    "49% struggle with rent or mortgage. 67% of Gen Z. Pay January before December.",
    "49% of Americans struggle to pay rent or mortgage, 67% of Gen Z (Redfin). January rent lands right after the holidays. "
    "Set it aside first. Is January rent already covered? Yes or no. #rent #genz #holidaybudget #personalfinance #theinfinitedominoeffect",
    ['Redfin survey, Feb 2026 (49% overall; 67% of Gen Z)'],
    [],
    [
    S('k_cal', s1, "[49%|R] OF AMERICANS STRUGGLE TO PAY RENT OR MORTGAGE. FOR GEN Z, [67%.|R]", 0.3,
      big='49%', sub=['STRUGGLE WITH RENT OR MORTGAGE', '67% OF GEN Z'], today=12,
      marks=[(25, 'GIFTS', 'A', at(s1, 'struggle')), (31, 'RENT', 'R', at(s1, 'For Gen'))],
      notes=[(['Rent due', 'Jan 1.'], 250, 1170, at(s1, 'sixty-seven'))], source='Redfin survey, Feb 2026'),
    S('k_chain', s2, "[CATCH UP LATER?|W] ASHLEY AND MIKE PUT [GIFTS|A] ON THE CARD. THE CARD PAYMENT LANDS. [JANUARY RENT|R] COMES UP SHORT. [LATE FEE.|R]", 0.35,
      t1='CATCH UP LATER?', names='Ashley & Mike', strike=0.03, chain=at(s2, 'Ashley'), _illus=ILL,
      falls=[at(s2, 'put gifts'), at(s2, 'The card payment'), at(s2, 'January'), at(s2, 'Late fee')],
      labels=[['GIFTS', 'ON THE CARD'], ['CARD', 'PAYMENT'], ['JAN RENT', 'SHORT'], ['LATE', 'FEE']]),
    S('k_env', s3, "FREE STEP: [PAY JANUARY FIRST.|G] SET [RENT MONEY|A] ASIDE BEFORE YOU BUY ONE MORE GIFT.", 0.4,
      title=['PAY JANUARY', 'FIRST.'], label='JANUARY RENT', write=at(s3, 'pay January'),
      bills=[at(s3, 'Set'), at(s3, 'rent'), at(s3, 'aside')], note_f=at(s3, 'before'), note_head='THEN', note=['Gifts come from', "what's left."],
      others=['gifts']),
    end("Is January rent already covered? Yes or no.", d),
])

# 07 ------------------------------------------------------------ Dec 13 8:00 · still paying for last Christmas (38%)
d = D(2026, 12, 13)
s1 = "Thirty-eight percent of Americans are still paying for last holiday season."
s2 = "Just a few gifts? Twenty-eight percent still carry them on a card. Twenty-one percent still owe a pay-later plan."
s3 = "Ashley and Mike: December gifts, January statement, minimums. December again."
s4 = "Free step: write last year's leftover balance at the top of this year's gift list."
add('w2_07_last_christmas', d, '8:00',
    "38% are still paying for last Christmas. Start this year's list here.",
    "38% are still paying for something from last holiday season: 28% on a card, 21% on a BNPL plan (The College Investor, Nov 2026). "
    "Are you still paying for last Christmas? Yes or no. #holidaydebt #creditcards #personalfinance #moneytips #theinfinitedominoeffect",
    ['The College Investor survey of 600 U.S. adults via Pollfish, Nov 8 2026, published Nov 11 2026 (38% still paying; 28% card; 21% BNPL)'],
    ['College Investor holiday debt survey 2026 still shows 38% / 28% / 21%'],
    [
    S('k_gift', s1, "[38%|R] OF AMERICANS ARE [STILL PAYING|R] FOR LAST HOLIDAY SEASON.", 0.25,
      big='38%', sub=['STILL PAYING FOR LAST', 'HOLIDAY SEASON'], lit=[0, 2, 4], stamp='STILL PAYING', stamp_size=28, stamp0=at(s1, 'still'),
      seed=1, source=CI),
    S('k_note', s2, "[JUST A FEW GIFTS?|W] [28%|R] STILL CARRY THEM ON A CARD. [21%|R] STILL OWE A PAY-LATER PLAN.", 0.3,
      q=['Just a', 'few gifts.'], a=['28% still on a card.', '21% still owe', 'a BNPL plan.'], ahead='A YEAR LATER', a_col='R',
      strike=0.04, reveal=at(s2, 'Twenty-eight'), source=CI),
    S('k_ring', s3, "ASHLEY AND MIKE: [DECEMBER GIFTS,|A] JANUARY STATEMENT, [MINIMUMS.|R] [DECEMBER AGAIN.|R]", 0.55,
      names='ASHLEY & MIKE', start=0.08, end=0.8, _illus=ILL, center=['SAME', 'LOOP.'],
      labels=[['DECEMBER', 'GIFTS'], ['JANUARY', 'STATEMENT'], ['MINIMUM', 'PAYMENTS'], ['DECEMBER', 'AGAIN']]),
    S('k_list', s4, "FREE STEP: WRITE [LAST YEAR'S LEFTOVER BALANCE|A] AT THE TOP OF [THIS YEAR'S GIFT LIST.|G]", 0.35,
      title=['START WITH', 'LAST YEAR.'], head='GIFT LIST, 2026', items=[["Last year's leftover", 'balance goes first.']], at=[at(s4, 'write')]),
    end("Are you still paying for last Christmas? Yes or no.", d),
])

# 08 ------------------------------------------------------------ Dec 13 12:30 · HealthCare.gov Dec 15 deadline for Jan 1 coverage
s1 = "December fifteenth is the HealthCare dot gov deadline for coverage that starts January first."
s2 = "Too pricey, so skip it? About five million people already dropped coverage. Check before you do."
s3 = "Free step: before the fifteenth, log in to HealthCare dot gov, compare two plans, and check what savings you qualify for."
add('w2_08_aca_deadline', d, '12:30',
    "Dec 15 is the HealthCare.gov deadline for Jan 1 coverage. Check before you skip.",
    "Dec 15 is the HealthCare.gov deadline to pick a plan that starts Jan 1 (state marketplaces can differ). About 5 million dropped ACA coverage (NPR/KFF). "
    "Have you picked your 2027 health plan yet? #healthinsurance #ACA #openenrollment #personalfinance #theinfinitedominoeffect",
    ['healthinsurance.org, updated Oct 28 2026 (Dec 15 deadline for Jan 1 coverage, most states)', 'CMS plan year 2027 fact sheet, Oct 30 2026 (open enrollment Nov 1 - Jan 15)',
     'NPR and KFF (about 5M dropped; 24.2M peak to 19.2M)'],
    ['HealthCare.gov still lists Dec 15 as the deadline for Jan 1 coverage (state-run marketplaces differ; caption says so)'],
    [
    S('k_cal', s1, "[DECEMBER 15|A] IS THE [HEALTHCARE.GOV|B] DEADLINE FOR COVERAGE THAT STARTS [JANUARY 1.|A]", 0.3,
      big='DEC 15', big_col='A', sub=['HEALTHCARE.GOV DEADLINE', 'FOR JAN 1 COVERAGE'], today=13, book=False,
      marks=[(15, 'PLAN', 'A', at(s1, 'deadline'))], source='HealthCare.gov dates via healthinsurance.org  ·  most states'),
    S('k_note', s2, "[TOO PRICEY, SO SKIP IT?|W] ABOUT [5 MILLION|R] PEOPLE ALREADY DROPPED COVERAGE. [CHECK|G] BEFORE YOU DO.", 0.3,
      q=['Too pricey.', 'Skip it.'], a=['About 5 million', 'already dropped it.', 'Check first.'], ahead='WHAT THE DATA SAYS', a_col='R',
      strike=0.05, reveal=at(s2, 'About'), source='NPR and KFF'),
    S('k_list', s3, "FREE STEP: BEFORE THE 15TH, LOG IN TO [HEALTHCARE.GOV,|B] COMPARE [TWO PLANS,|A] AND CHECK WHAT [SAVINGS|G] YOU QUALIFY FOR.", 0.35,
      style='index', title=['BEFORE DEC 15.'], items=[['Log in to', 'HealthCare.gov.'], ['Compare two plans.', 'Check your savings.']],
      at=[at(s3, 'log in'), at(s3, 'compare')]),
    end("Have you picked your 2027 health plan yet?", d),
])

# 09 ------------------------------------------------------------ Dec 13 18:30 · Sunday money check (63%, 3.7%)
s1 = "Sixty-three percent of Americans live paycheck to paycheck. The savings rate: three point seven percent."
s2 = "Just budget? Marcus and Tia's paycheck lands. Gifts come out first. A bill hits before the next payday. Overdraft fee."
s3 = "Free step: every Sunday, ten minutes. Your balance, the bills due before payday, and what's left."
add('w2_09_sunday_check', d, '18:30',
    "63% live paycheck to paycheck. A 10-minute Sunday check catches the next domino.",
    "63% of Americans live paycheck to paycheck (CNBC/SurveyMonkey), and the savings rate is 3.7% (BEA, Q1 2026). "
    "Each Sunday: balance, bills before payday, what's left. What's left after bills this week? Just the number. "
    "#paychecktopaycheck #budgeting #personalfinance #moneytips #theinfinitedominoeffect",
    ['CNBC / SurveyMonkey, Jul 2026 (63% paycheck to paycheck)', 'BEA personal saving rate, Q1 2026 (3.7%)'],
    [],
    [
    S('k_cards', s1, "[63%|R] OF AMERICANS LIVE PAYCHECK TO PAYCHECK. THE SAVINGS RATE: [3.7%.|R]", 0.3,
      title='SUNDAY NIGHT MATH', second=at(s1, 'The savings'), instant=True,
      top=('63%', 'LIVE PAYCHECK TO PAYCHECK', (0.30, 0.12, 0.11)), bot=('3.7%', 'SAVINGS RATE, Q1 2026', (0.10, 0.24, 0.19)),
      source='CNBC / SurveyMonkey, Jul 2026  ·  BEA, Q1 2026'),
    S('k_chain', s2, "[JUST BUDGET?|W] MARCUS AND TIA'S PAYCHECK LANDS. [GIFTS|A] COME OUT FIRST. A BILL HITS BEFORE THE NEXT PAYDAY. [OVERDRAFT FEE.|R]", 0.35,
      t1='JUST BUDGET?', names='Marcus & Tia', strike=0.03, chain=at(s2, 'Marcus'), _illus=ILL,
      falls=[at(s2, 'paycheck lands'), at(s2, 'Gifts'), at(s2, 'A bill'), at(s2, 'Overdraft')],
      labels=[['PAYCHECK', 'LANDS'], ['GIFTS', 'COME FIRST'], ['BILL HITS', 'EARLY'], ['OVERDRAFT', 'FEE']]),
    S('k_print', s3, "FREE STEP: EVERY [SUNDAY,|A] TEN MINUTES. YOUR [BALANCE,|W] THE [BILLS DUE|R] BEFORE PAYDAY, AND [WHAT'S LEFT.|G]", 0.4,
      t1='', strike=99, print0=0.05, print1=0.85, length=560, source=GI,
      lines=[(64, 'SUNDAY CHECK', 36, 'MonoB', 'I'), (104, '10 MINUTES', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (206, '1. BALANCE', 36, 'MonoB', 'I'), (262, '2. BILLS DUE', 36, 'MonoB', 'R'), (300, '   BEFORE PAYDAY', 26, 'MonoB', 'R'),
             (362, "3. WHAT'S LEFT", 36, 'MonoB', 'G'), (420, '---', 0, '', ''), (486, '** EVERY SUNDAY **', 30, 'MonoB', 'A')]),
    end("What's left after bills this week? Just the number.", d),
])

# 10 ------------------------------------------------------------ Dec 14 8:00 · LAUNCH EVE: tomorrow, here's why
d = D(2026, 12, 14)
s1 = "Forty-four percent of us struggled to afford a basic need this year. Tomorrow my book comes out."
s2 = "Bad with money? No. One bill tips the next. Then the card. Then the minimum. Then the next bill is late."
s3 = "Free step: find your first domino, the one bill that tips the rest. Call about that one first."
add('w2_10_launch_eve', d, '8:00',
    "Tomorrow my book comes out. 44% struggled to afford a basic need. Here's why.",
    "Tomorrow, Dec 15, The Infinite Domino Effect comes out. 44% of Americans had trouble affording a basic necessity this year (Pew). "
    "It's a chain, not a character flaw. What's the first domino in your house? #booklaunch #newbook #personalfinance #youarenotalone #theinfinitedominoeffect",
    ['Pew Research Center, Oct 2026 (44% trouble affording a necessity)'],
    [],
    [
    S('k_tear', s1, "[44%|R] OF US STRUGGLED TO AFFORD A [BASIC NEED|R] THIS YEAR. [TOMORROW|B] MY BOOK [COMES OUT.|B]", 0.35,
      title=['44% STRUGGLED', 'TO AFFORD A NEED.'], title_col=[RED, INK], frm=13, to=14, tear=at(s1, 'Tomorrow', -0.04),
      extra='BOOK OUT TOMORROW', extra_col='B', source='Pew Research Center, Oct 2026'),
    S('k_chain', s2, "[BAD WITH MONEY?|W] NO. ONE BILL TIPS THE NEXT. THEN [THE CARD.|R] THEN THE MINIMUM. THEN THE NEXT BILL IS [LATE.|R]", 0.35,
      t1='BAD WITH MONEY?', names='Marcus & Tia', strike=0.03, chain=at(s2, 'No.'), _illus=ILL,
      falls=[at(s2, 'One bill'), at(s2, 'the card'), at(s2, 'the minimum'), at(s2, 'the next bill is')],
      labels=[['ONE', 'BILL'], ['THEN', 'THE CARD'], ['THEN THE', 'MINIMUM'], ['NEXT BILL', 'LATE']]),
    S('k_list', s3, "FREE STEP: FIND YOUR [FIRST DOMINO,|A] THE ONE BILL THAT TIPS THE REST. [CALL|G] ABOUT THAT ONE FIRST.", 0.35,
      title=['YOUR FIRST', 'DOMINO.'], items=[['Find the one bill', 'that tips the rest.'], ['Call about', 'that one first.']],
      at=[at(s3, 'find'), at(s3, 'Call')]),
    end("What's the first domino in your house?", d, long=True),
])

# 11 ------------------------------------------------------------ Dec 14 12:30 · gift budgets down 21% to $879
s1 = "The average gift budget fell from eleven hundred seven dollars to eight seventy-nine. Down twenty-one percent."
s2 = "Spending less means you're cheap? No. Most people are cutting back. Less on the card is the win."
s3 = "Free step: before you buy more, find the gift cards and store credit you already have, and use those first."
add('w2_11_gift_budget_879', d, '12:30',
    "Average gift budgets fell 21%, to $879. Spending less isn't cheap. It's smart.",
    "Gift buyers plan to spend $879 on average, down 21% from $1,107 last year (NerdWallet/Harris Poll). Less on the card is the win. "
    "Are you spending less on gifts this year? Yes or no. #giftbudget #holidayspending #personalfinance #moneytips #theinfinitedominoeffect",
    ['NerdWallet / Harris Poll, fielded Sept 8-10 2026 (gift budget $879, down 21% from $1,107 in 2025)'],
    ['NerdWallet 2026 Holiday Spending Report still shows $879 vs $1,107'],
    [
    S('k_flip', s1, "THE AVERAGE [GIFT BUDGET|A] FELL FROM [$1,107|W] TO [$879.|G] DOWN [21%.|G]", 0.6,
      mode='change', title=['GIFT BUDGETS', 'ARE DOWN.'], title_col=[INK, (0.15, 0.49, 0.29)], label='AVERAGE PLANNED GIFT SPENDING',
      frm='$1,107', to='$879', flip=at(s1, 'to eight'), to_col='G', d0='2025', d1='2026', source=NW),
    S('k_note', s2, "[SPENDING LESS MEANS YOU'RE CHEAP?|W] NO. MOST PEOPLE ARE [CUTTING BACK.|A] LESS ON THE CARD [IS THE WIN.|G]", 0.3,
      q=['Spending less', "means I'm cheap."], a=['Less on the card', 'is the win.'], ahead='THE REAL SCORE', a_col='G',
      strike=at(s2, 'No.'), reveal=at(s2, 'Less on')),
    S('k_list', s3, "FREE STEP: BEFORE YOU BUY MORE, FIND THE [GIFT CARDS|A] AND STORE CREDIT YOU ALREADY HAVE, AND [USE THOSE FIRST.|G]", 0.35,
      style='index', title=['CHECK THE', 'DRAWER.'], items=[['Find gift cards and', 'store credit you have.'], ['Use those first.']],
      at=[at(s3, 'find'), at(s3, 'and use')]),
    end("Are you spending less on gifts this year? Yes or no.", d),
])

# 12 ------------------------------------------------------------ Dec 14 18:30 · the book's question: what did it cost to keep every bill paid?
s1 = "Sixty-three percent paycheck to paycheck. Forty-four percent struggled with a need. Twenty-six point six percent have medical debt."
s2 = "A character flaw? No. My book asks one question: what did it cost us to keep every bill paid?"
s3 = "Free step: tonight, write down what keeping up cost you this year. Then pick one thing to win back."
add('w2_12_cost_every_bill', d, '18:30',
    "What did it cost us to keep every bill paid? The question behind my book.",
    "63% paycheck to paycheck. 44% struggled with a necessity. 26.6% have medical debt. My book asks one question. Out tomorrow, Dec 15. "
    "What did it cost you to keep every bill paid? #booklaunch #costofliving #personalfinance #youarenotalone #theinfinitedominoeffect",
    ['CNBC / SurveyMonkey, Jul 2026 (63%)', 'Pew Research Center, Oct 2026 (44%)', 'Urban Institute via Axios, Oct 2026 (26.6% medical debt)'],
    [],
    [
    S('k_flip', s1, "[63%|R] PAYCHECK TO PAYCHECK. [44%|R] STRUGGLED WITH A NEED. [26.6%|R] HAVE MEDICAL DEBT.", 0.35,
      mode='rows', title=['THE COST OF', 'KEEPING UP.'], rows=[('PAYCHECK TO PAYCHECK', '63%'), ('TROUBLE AFFORDING A NEED', '44%'), ('MEDICAL DEBT', '26.6%')],
      marks=[0.02, at(s1, 'Forty-four'), at(s1, 'Twenty-six')], source='CNBC/SurveyMonkey  ·  Pew  ·  Urban Institute via Axios'),
    S('k_note', s2, "[A CHARACTER FLAW?|W] NO. MY BOOK ASKS ONE QUESTION: [WHAT DID IT COST US|B] TO KEEP EVERY BILL PAID?", 0.35,
      qhead='WHAT PEOPLE ASSUME', q=['A character', 'flaw.'], a=['What did it cost us', 'to keep every', 'bill paid?'], ahead='THE QUESTION', a_col='B',
      strike=0.05, reveal=at(s2, 'My book')),
    S('k_list', s3, "FREE STEP: TONIGHT, WRITE DOWN WHAT [KEEPING UP|A] COST YOU THIS YEAR. THEN PICK [ONE THING|G] TO WIN BACK.", 0.35,
      title=['WRITE IT', 'DOWN.'], items=[['What did keeping up', 'cost you this year?'], ['Pick one thing', 'to win back.']],
      at=[at(s3, 'write'), at(s3, 'Then')]),
    end("What did it cost you to keep every bill paid?", d),
])

# 13 ------------------------------------------------------------ Dec 15 8:00 · LAUNCH DAY: it's out today
d = D(2026, 12, 15)
s1 = "It's out today. For the forty-three percent who can't cover a thousand-dollar emergency."
s2 = "Your fault? No. A surprise bill hits the card. The minimum eats groceries. The next bill is late."
s3 = "Free step: stop the first domino. Ten dollars a payday, set aside."
add('w2_13_out_today', d, '8:00',
    "It's out today: The Infinite Domino Effect. For the 43% who can't cover $1,000.",
    "The Infinite Domino Effect is out today. Link in bio. It's for the 43% who can't cover a $1,000 emergency (U.S. News), and anyone who wants to feel seen. "
    "What's your first domino? #booklaunch #newbook #personalfinance #emergencyfund #theinfinitedominoeffect",
    ['U.S. News survey, Jan 2026 (43% can\'t cover $1,000)'],
    ['Book is live and the link in bio works before 8:00 CT'],
    [
    S('k_launch', s1, "IT'S [OUT TODAY.|G] FOR THE [43%|R] WHO CAN'T COVER A [$1,000|R] EMERGENCY.", 0.35,
      head="IT'S OUT.", stamp='OUT TODAY', stamp_f=0.04, note_head='WRITTEN FOR THE', note=["43% who can't", 'cover $1,000.'],
      note_f=at(s1, 'For the'), source='U.S. News survey, Jan 2026'),
    S('k_chain', s2, "[YOUR FAULT?|W] NO. A [SURPRISE BILL|A] HITS THE CARD. THE MINIMUM EATS [GROCERIES.|R] THE NEXT BILL IS [LATE.|R]", 0.35,
      t1='YOUR FAULT?', names='Marcus & Tia', strike=0.03, chain=at(s2, 'No.'), _illus=ILL,
      falls=[at(s2, 'A surprise'), at(s2, 'hits'), at(s2, 'The minimum'), at(s2, 'The next')],
      labels=[['SURPRISE', 'BILL'], ['ON THE', 'CARD'], ['MINIMUM', 'EATS FOOD'], ['NEXT BILL', 'LATE']]),
    S('k_buffer', s3, "FREE STEP: [STOP THE FIRST DOMINO.|G] [$10 A PAYDAY,|G] SET ASIDE.", 0.35,
      title=['STOP THE', 'FIRST ONE.'], coins0=0.08, coins1=0.4, fall=0.45, hardship=0.62, buffer='$10 A PAYDAY',
      note_head='START', note=['Even $10', 'counts.'], labels=[['SURPRISE', 'BILL'], ['ON THE', 'CARD'], ['NEXT BILL', 'LATE']]),
    end("What's your first domino?", d, long=True),
])

# 14 ------------------------------------------------------------ Dec 15 12:30 · why I wrote it (cards, car, medical)
s1 = "One point two nine trillion on credit cards. Thirty-one percent put transportation on a card. Twenty-six point six percent have medical debt."
s2 = "Weakness? No. I watched cards, car payments, and medical bills crush people. I've been there too. It's a chain."
s3 = "Free step: list your three biggest bills, and circle the one that tips the others."
add('w2_14_why_i_wrote_it', d, '12:30',
    "Why I wrote The Infinite Domino Effect: cards, car payments, medical bills.",
    "$1.29T on credit cards (NY Fed). 31% put transportation on a card (CNBC/SurveyMonkey). 26.6% have medical debt (Urban Institute). "
    "I've been there too. Out today, link in bio. Cards, car, or medical: which one hit your family? #booklaunch #debt #personalfinance #newbook #theinfinitedominoeffect",
    ['New York Fed, Q3 2026 ($1.29T)', 'CNBC / SurveyMonkey, Apr 2026 (31% transportation)', 'Urban Institute via Axios, Oct 2026 (26.6%)'],
    ['Book is live and the link in bio works'],
    [
    S('k_flip', s1, "[$1.29 TRILLION|R] ON CREDIT CARDS. [31%|R] PUT TRANSPORTATION ON A CARD. [26.6%|R] HAVE MEDICAL DEBT.", 0.35,
      mode='rows', title=['WHY I', 'WROTE IT.'], title_col=[INK, RED], rows=[('CREDIT CARD BALANCES', '$1.29T'), ('TRANSPORT ON A CARD', '31%'), ('MEDICAL DEBT', '26.6%')],
      marks=[0.02, at(s1, 'Thirty-one'), at(s1, 'Twenty-six')], source='NY Fed  ·  CNBC/SurveyMonkey  ·  Urban Institute via Axios'),
    S('k_note', s2, "[WEAKNESS?|W] NO. I WATCHED CARDS, CAR PAYMENTS, AND MEDICAL BILLS [CRUSH PEOPLE.|R] I'VE BEEN THERE TOO. [IT'S A CHAIN.|B]", 0.35,
      qhead='WHAT PEOPLE ASSUME', q=['Weakness.'], a=["I've been there too.", "It's a chain."], ahead='WHAT I SAW', a_col='B',
      strike=0.04, reveal=at(s2, "I've been")),
    S('k_list', s3, "FREE STEP: LIST YOUR [THREE BIGGEST BILLS,|A] AND [CIRCLE THE ONE|G] THAT TIPS THE OTHERS.", 0.35,
      style='legal', title=['THREE BILLS.'], items=[['List your three', 'biggest bills.'], ['Circle the one that', 'tips the others.']],
      at=[at(s3, 'list'), at(s3, 'and circle')]),
    end("Cards, car, or medical: which one hit your family?", d),
])

# 15 ------------------------------------------------------------ Dec 15 18:30 · launch night: if this loop feels like your life
s1 = "Sixty-three percent of Americans live paycheck to paycheck. Today, the book for that loop is out."
s2 = "Spend less? Ashley and Mike already do. Payday, bills, the card, short again."
s3 = "Free step: write your next payday, and every bill due before it. Those get paid first."
add('w2_15_launch_night', d, '18:30',
    "63% live paycheck to paycheck. If that loop is your life, this book is for you.",
    "63% of Americans live paycheck to paycheck (CNBC/SurveyMonkey). The Infinite Domino Effect is out today. Link in bio. "
    "If this felt like your life, share it. Does this loop feel familiar? Yes or no. #booklaunch #paychecktopaycheck #personalfinance #newbook #theinfinitedominoeffect",
    ['CNBC / SurveyMonkey, Jul 2026 (63% paycheck to paycheck)'],
    ['Book is live and the link in bio works'],
    [
    S('k_tear', s1, "[63%|R] OF AMERICANS LIVE [PAYCHECK TO PAYCHECK.|R] TODAY, THE BOOK FOR THAT LOOP [IS OUT.|G]", 0.35,
      title=['63% LIVE PAYCHECK', 'TO PAYCHECK.'], title_col=[RED, INK], frm=14, to=15, tear=at(s1, 'Today', -0.04),
      extra0='BOOK OUT TOMORROW', extra='BOOK OUT TODAY', extra_col='G', source='CNBC / SurveyMonkey, Jul 2026'),
    S('k_ring', s2, "[SPEND LESS?|W] ASHLEY AND MIKE ALREADY DO. [PAYDAY,|G] BILLS, [THE CARD,|R] [SHORT AGAIN.|R]", 0.6,
      names='SPEND LESS? THEY DO.', start=at(s2, 'Payday'), end=0.95, _illus=ILL, center=['SAME', 'LOOP.'],
      labels=[['PAYDAY', 'COMES'], ['BILLS', 'GO OUT'], ['THE CARD', 'FILLS GAPS'], ['SHORT', 'AGAIN']]),
    S('k_list', s3, "FREE STEP: WRITE YOUR [NEXT PAYDAY,|A] AND EVERY BILL DUE BEFORE IT. THOSE [GET PAID FIRST.|G]", 0.35,
      style='index', title=['BEFORE', 'PAYDAY.'], items=[['Write your next payday.'], ['Every bill due before', 'it gets paid first.']],
      at=[at(s3, 'write'), at(s3, 'and every')]),
    end("Does this loop feel familiar? Yes or no.", d, long=True),
])

# 16 ------------------------------------------------------------ Dec 16 8:00 · 51% with medical debt skipped care
d = D(2026, 12, 16)
s1 = "Fifty-one percent of people with medical debt skipped care because of cost."
s2 = "Saving money? Ashley skips the follow-up. The problem grows. An ER visit. A bigger bill than the follow-up."
s3 = "Free step: before you skip care, call and ask for the cash price, and a no-interest payment plan."
add('w2_16_medical_skipped', d, '8:00',
    "51% of people with medical debt skipped care. The skipped visit can cost more.",
    "51% of people with medical debt skipped care because of cost (KFF). About 1 in 4 Americans has medical debt (Urban Institute, 26.6%). "
    "Ask the cash price first. Have you put off a doctor visit this year? Yes or no. #medicaldebt #healthcare #personalfinance #moneytips #theinfinitedominoeffect",
    ['KFF (51% of people with medical debt skipped care)', 'Urban Institute via Axios, Oct 2026 (26.6% medical debt)'],
    [],
    [
    S('k_grid', s1, "[51%|R] OF PEOPLE WITH [MEDICAL DEBT|R] SKIPPED CARE BECAUSE OF COST.", 0.2,
      big='51%', sub=['OF PEOPLE WITH MEDICAL DEBT', 'SKIPPED CARE'], lit=51, seed=17, foot='EACH DOMINO = 1 IN 100 WITH MEDICAL DEBT', source='KFF'),
    S('k_chain', s2, "[SAVING MONEY?|W] ASHLEY SKIPS THE [FOLLOW-UP.|A] THE PROBLEM GROWS. AN [ER VISIT.|R] A [BIGGER BILL|R] THAN THE FOLLOW-UP.", 0.35,
      t1='SAVING MONEY?', names='Ashley & Mike', strike=0.03, chain=at(s2, 'Ashley'), _illus=ILL,
      falls=[at(s2, 'skips'), at(s2, 'The problem'), at(s2, 'An ER'), at(s2, 'A bigger')],
      labels=[['FOLLOW-UP', 'SKIPPED'], ['PROBLEM', 'GROWS'], ['ER', 'VISIT'], ['BIGGER', 'BILL']]),
    S('k_list', s3, "FREE STEP: BEFORE YOU SKIP CARE, CALL AND ASK FOR THE [CASH PRICE,|A] AND A [NO-INTEREST PAYMENT PLAN.|G]", 0.35,
      style='legal', title=['ASK BEFORE', 'YOU SKIP.'], head='CALL AND ASK',
      items=[['"What\'s the', 'cash price?"'], ['"Is there a payment', 'plan, no interest?"']], at=[at(s3, 'call'), at(s3, 'and a')]),
    end("Have you put off a doctor visit this year? Yes or no.", d),
])

# 17 ------------------------------------------------------------ Dec 16 12:30 · heating: ask about budget billing
s1 = "One in six households is behind on utility bills. Average winter heating: about one thousand thirty dollars."
s2 = "Just bundle up? Marcus and Tia do. A cold month still brings a big bill. It's paid late. The fee lands on the next one."
s3 = "Free step: ask your utility if it offers budget billing. It evens out your payments, so winter doesn't hit all at once."
add('w2_17_heating_budget_billing', d, '12:30',
    "1 in 6 households is behind on utilities. Ask your utility this one question.",
    "1 in 6 households is behind on utility bills, and average winter heating is projected around $1,030 (NEADA). "
    "Ask your utility about budget billing. What was your highest heating bill this year? #heatingbill #utilities #winter #personalfinance #theinfinitedominoeffect",
    ['NEADA winter heating outlook (1 in 6 behind; average winter heating about $1,030, projected)'],
    [],
    [
    S('k_flip', s1, "[1 IN 6|R] HOUSEHOLDS IS BEHIND ON UTILITY BILLS. AVERAGE WINTER HEATING: ABOUT [$1,030.|R]", 0.3,
      mode='single', title=['BEHIND ON', 'UTILITIES.'], label='HOUSEHOLDS BEHIND ON UTILITIES', value='1 IN 6',
      sub=['AVG. WINTER HEATING: ABOUT $1,030'], source='NEADA, winter heating outlook (projected)'),
    S('k_ring', s2, "[JUST BUNDLE UP?|W] MARCUS AND TIA DO. A [COLD MONTH|A] STILL BRINGS A BIG BILL. IT'S PAID LATE. THE [FEE|R] LANDS ON THE NEXT ONE.", 0.55,
      names='BUNDLE UP? THEY DO.', start=at(s2, 'A cold'), end=0.92, _illus=ILL, center=['EVERY', 'WINTER.'],
      labels=[['COLD', 'MONTH'], ['BIG', 'BILL'], ['PAID', 'LATE'], ['FEE ON THE', 'NEXT BILL']]),
    S('k_list', s3, "FREE STEP: ASK YOUR UTILITY IF IT OFFERS [BUDGET BILLING.|G] IT EVENS OUT YOUR PAYMENTS, SO WINTER DOESN'T [HIT ALL AT ONCE.|A]", 0.35,
      style='index', title=['ONE QUESTION.'], head='CALL YOUR UTILITY', items=[['"Do you offer', 'budget billing?"'], ['Even payments,', 'all year.']],
      at=[at(s3, 'ask'), at(s3, 'It evens')]),
    end("What was your highest heating bill this year?", d),
])

# 18 ------------------------------------------------------------ Dec 16 18:30 · free credit report before 2027
s1 = "Americans owe one point two nine trillion on credit cards. Twenty-two percent of card debtors don't think they'll pay it off."
s2 = "Deal with it in January? Start with what's true. Know every balance, and check for mistakes."
s3 = "Free step: get your free credit report at Annual Credit Report dot com. It's free every week. Check every account is yours."
add('w2_18_credit_report', d, '18:30',
    "$1.29T on credit cards. Before 2027, pull your free credit report.",
    "$1.29T on U.S. credit cards (NY Fed, Q3 2026), and 22% of card debtors don't think they'll pay it off (Bankrate). "
    "Before 2027, check your free report at AnnualCreditReport.com. When did you last check your credit report? #creditreport #creditscore #personalfinance #moneytips #theinfinitedominoeffect",
    ['New York Fed, Q3 2026 ($1.29T)', 'Bankrate, 2026 (22% don\'t think they\'ll pay it off)', 'FTC, Free credit reports (weekly free reports, AnnualCreditReport.com)'],
    ['FTC page still says free weekly reports at AnnualCreditReport.com'],
    [
    S('k_cards', s1, "AMERICANS OWE [$1.29 TRILLION|R] ON CREDIT CARDS. [22%|R] OF CARD DEBTORS DON'T THINK THEY'LL [PAY IT OFF.|R]", 0.25,
      title='BEFORE 2027', second=at(s1, 'Twenty-two'), instant=True,
      top=('$1.29T', 'OWED ON U.S. CREDIT CARDS', (0.10, 0.24, 0.19)), bot=('22%', "DON'T EXPECT TO PAY IT OFF", (0.30, 0.12, 0.11)),
      source='New York Fed, Q3 2026  ·  Bankrate, 2026'),
    S('k_note', s2, "[DEAL WITH IT IN JANUARY?|W] START WITH WHAT'S TRUE. KNOW [EVERY BALANCE,|A] AND CHECK FOR [MISTAKES.|G]", 0.3,
      q=['Deal with it', 'in January.'], a=['Know every balance.', 'Check for mistakes.'], ahead='START WITH WHAT\'S TRUE', a_col='G',
      strike=0.05, reveal=at(s2, 'Know')),
    S('k_list', s3, "FREE STEP: GET YOUR FREE CREDIT REPORT AT [ANNUALCREDITREPORT.COM.|B] IT'S [FREE EVERY WEEK.|G] CHECK EVERY ACCOUNT IS YOURS.", 0.35,
      style='index', title=['FREE, WEEKLY.'], head='SOURCE: FTC', items=[['AnnualCreditReport.com'], ['Check every account', 'is really yours.']],
      at=[at(s3, 'get'), at(s3, 'Check')]),
    end("When did you last check your credit report?", d),
])

# 19 ------------------------------------------------------------ Dec 17 8:00 · save first: automatic transfer
d = D(2026, 12, 17)
s1 = "The savings rate fell from six point two percent to three point seven."
s2 = "Save what's left? Forty-three percent can't cover a thousand-dollar emergency. Save first, not last."
s3 = "Free step: set an automatic transfer for the day after payday. Even ten dollars counts."
add('w2_19_save_first', d, '8:00',
    "The savings rate fell from 6.2% to 3.7%. Save first, not last. Even $10.",
    "The personal saving rate fell from 6.2% to 3.7% (BEA, Q1 2024 to Q1 2026), and 43% can't cover a $1,000 emergency (U.S. News). "
    "Set a small automatic transfer for the day after payday. Do you have one set up? Yes or no. #savings #emergencyfund #personalfinance #moneytips #theinfinitedominoeffect",
    ['BEA personal saving rate, Q1 2024 vs Q1 2026 (6.2% to 3.7%)', 'U.S. News survey, Jan 2026 (43% can\'t cover $1,000)'],
    [],
    [
    S('k_flip', s1, "THE [SAVINGS RATE|A] FELL FROM [6.2%|W] TO [3.7%.|R]", 0.6,
      mode='change', title=['THE CUSHION', 'GOT THINNER.'], label='PERSONAL SAVING RATE', frm='6.2%', to='3.7%',
      flip=at(s1, 'to three'), to_col='R', d0='Q1 2024', d1='Q1 2026', source='BEA, personal saving rate, Q1 2024 vs. Q1 2026'),
    S('k_note', s2, "[SAVE WHAT'S LEFT?|W] [43%|R] CAN'T COVER A [$1,000|R] EMERGENCY. [SAVE FIRST,|G] NOT LAST.", 0.3,
      q=["Save what's", 'left.'], a=['Save first,', 'not last.'], ahead='WHY', a_col='G', strike=0.05, reveal=at(s2, 'Save first'),
      source='U.S. News survey, Jan 2026 (43% can\'t cover $1,000)'),
    S('k_cal', s3, "FREE STEP: SET AN [AUTOMATIC TRANSFER|G] FOR THE DAY AFTER PAYDAY. EVEN [$10|G] COUNTS.", 0.4,
      big='SAVE FIRST', big_size=104, big_col='G', sub=['THE DAY AFTER PAYDAY'], today=17, book=False,
      marks=[(18, 'PAYDAY', 'A', at(s3, 'set')), (19, 'SAVE', 'G', at(s3, 'the day'))],
      notes=[(['Even $10', 'counts.'], 790, 1160, at(s3, 'Even'))], source=GI + '  ·  example dates'),
    end("Do you have an automatic transfer set up? Yes or no.", d),
])

# 20 ------------------------------------------------------------ Dec 17 12:30 · missed Dec 15? open enrollment runs through Jan 15
s1 = "Missed December fifteenth? HealthCare dot gov open enrollment runs through January fifteenth."
s2 = "Too late, so go without? Not yet. And benchmark premiums are up thirteen percent for twenty twenty-seven. Compare first."
s3 = "Free step: log in, compare two plans, and ask when your coverage would start."
add('w2_20_aca_jan15', d, '12:30',
    "Missed Dec 15? HealthCare.gov open enrollment runs through Jan 15.",
    "HealthCare.gov open enrollment for 2027 runs through Jan 15 (CMS). Start dates depend on when you enroll; state sites differ. "
    "2027 benchmark premiums: +13% avg. before subsidies (KFF). Are you covered for 2027 yet? #healthinsurance #ACA #openenrollment #personalfinance #theinfinitedominoeffect",
    ['CMS plan year 2027 Marketplace fact sheet, Oct 30 2026 (open enrollment Nov 1 2026 - Jan 15 2027)', 'KFF (2027 benchmark premiums +13% average, before subsidies)'],
    ['HealthCare.gov open enrollment still ends Jan 15 2027; state-run marketplaces differ (caption says so)'],
    [
    S('k_cal', s1, "[MISSED DECEMBER 15?|W] [HEALTHCARE.GOV|B] OPEN ENROLLMENT RUNS THROUGH [JANUARY 15.|G]", 0.3,
      big='JAN 15', big_col='G', sub=['HEALTHCARE.GOV OPEN ENROLLMENT', 'RUNS THROUGH JAN 15, 2027'], today=17, book=False,
      marks=[(15, 'MISSED?', 'R', 0.05)], notes=[(['Still open', 'until Jan 15.'], 790, 1160, at(s1, 'runs'))],
      source='CMS, plan year 2027 fact sheet, Oct 30 2026'),
    S('k_note', s2, "[TOO LATE, SO GO WITHOUT?|W] NOT YET. AND BENCHMARK PREMIUMS ARE UP [13%|R] FOR 2027. [COMPARE FIRST.|G]", 0.3,
      q=['Too late.', 'Go without.'], a=['Not yet.', 'Premiums up 13%.', 'Compare first.'], ahead='WHAT TO KNOW', a_col='G',
      strike=0.05, reveal=at(s2, 'Not yet'), source='KFF, 2027 benchmark premiums, average, before subsidies'),
    S('k_list', s3, "FREE STEP: LOG IN, [COMPARE TWO PLANS,|A] AND ASK [WHEN YOUR COVERAGE|G] WOULD START.", 0.35,
      style='legal', title=['BEFORE JAN 15.'], items=[['Log in. Compare', 'two plans.'], ['Ask when coverage', 'would start.']],
      at=[at(s3, 'log in'), at(s3, 'and ask')]),
    end("Are you covered for 2027 yet? Yes or no.", d),
])

# 21 ------------------------------------------------------------ Dec 17 18:30 · week 2 recap
s1 = "A trillion-dollar holiday. Seventy-four percent paying with a card. Thirty-eight percent still paying for last year."
s2 = "Just you? Fifty-three percent feel pressure to overspend. Seventy-seven percent are changing how they buy."
s3 = "Free step: pick one move from this week. A gift total, January rent first, or your credit report. Do it Sunday."
add('w2_21_week_recap', d, '18:30',
    "This holiday in numbers: $1.013T, 74% on a card, 38% still paying. Not just you.",
    "$1.013T holiday forecast (NRF). 74% will use a card (NerdWallet). 38% still paying for last year (The College Investor). 53% feel pressure to overspend (Penny Hoarder). "
    "Which move are you making this week? #holidayspending #personalfinance #youarenotalone #moneytips #theinfinitedominoeffect",
    ['NRF forecast, Oct 15 2026 ($1.013T)', 'NerdWallet / Harris Poll, Sept 2026 (74%)', 'The College Investor, Nov 2026 (38%)',
     'The Penny Hoarder, Nov 2026 (53%; 77%)'],
    ['NRF, NerdWallet, College Investor and Penny Hoarder figures unchanged'],
    [
    S('k_flip', s1, "A [TRILLION-DOLLAR|R] HOLIDAY. [74%|R] PAYING WITH A CARD. [38%|R] STILL PAYING FOR LAST YEAR.", 0.35,
      mode='rows', title=['THIS HOLIDAY,', 'IN NUMBERS.'], title_col=[INK, RED],
      rows=[('HOLIDAY SALES FORECAST', '$1.013T'), ('WILL USE A CARD', '74%'), ('STILL PAYING LAST YEAR', '38%')],
      marks=[0.02, at(s1, 'Seventy-four'), at(s1, 'Thirty-eight')], source='NRF  ·  NerdWallet/Harris Poll  ·  The College Investor'),
    S('k_print', s2, "[JUST YOU?|W] [53%|R] FEEL PRESSURE TO OVERSPEND. [77%|G] ARE CHANGING HOW THEY BUY.", 0.4,
      t1='JUST YOU?', strike=0.05, print0=at(s2, 'Fifty-three'), print1=0.9, length=560, source=PH,
      lines=[(64, 'THIS HOLIDAY', 34, 'MonoB', 'I'), (104, 'IN NUMBERS', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (214, '53% FEEL', 40, 'MonoB', 'R'), (258, 'PRESSURE TO OVERSPEND', 26, 'MonoB', 'I'), (334, '77% CHANGING', 40, 'MonoB', 'G'),
             (378, 'HOW THEY BUY GIFTS', 26, 'MonoB', 'I'), (430, '---', 0, '', ''), (490, '** NOT JUST YOU **', 30, 'MonoB', 'R')]),
    S('k_list', s3, "FREE STEP: PICK [ONE MOVE|A] FROM THIS WEEK. A GIFT TOTAL, JANUARY RENT FIRST, OR YOUR CREDIT REPORT. [DO IT SUNDAY.|G]", 0.35,
      style='legal', title=['ONE MOVE.'], items=[['A gift total.'], ['January rent first.'], ['Your credit report.']],
      at=[at(s3, 'A gift'), at(s3, 'January'), at(s3, 'or your')]),
    end("Which move are you making this week?", d),
])
