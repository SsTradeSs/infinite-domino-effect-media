"""Kitchen Table, wave 3 (book account): 24 videos for Dec 18-25, 2026 (3 a day at 8:00, 12:30, 18:30 CT).
The book is out (Dec 15), so the badge reads OUT NOW and every end card is stamped OUT NOW with "link in bio".
Renderer: wow3.W3Video (= wow2.W2Video, 1.12x voice; copy trimmed instead of sped up).
Same rules as waves 1-2: every number is from the verified wave 1/2 lists or a 2026 source checked on Dec 3, 2026
(named on screen and in META['verify']); Marcus & Tia / Ashley & Mike are illustrative and labelled; the comment
prompt is spoken at the start of the end card; steps carry "General info, not financial advice".
"Answer a comment" posts (w3_03, w3_05, w3_09) re-ask a question from weeks 1-2. No commenters are shown or invented.
Dec 25 posts use a warm closing line (no "link in bio" spoken; the card still shows OUT NOW).
    python3 peek.py specs_w3 w3_03_ask_paycheck_days every:3
    python3 run.py specs_w3 render w3_01_last_weekend
    python3 manifest_w3.py      # writes out/w3_manifest.json"""
CHANNEL = "book"
import datetime
from wow3 import W3Video
from wow import RED, INK, GREEN
D = datetime.date
V = {}
META = {}
VIDEO = W3Video
ILL = 'Illustrative example household'
GI = 'General info, not financial advice'
LAUNCH = D(2026, 12, 15)


def at(say, phrase, off=0.0):
    """Fraction of the voice line where `phrase` starts (same word-length weighting as the captions)."""
    words = say.split(); target = phrase.split()
    wts = [len(w) + 3 for w in words]; tot = sum(wts)
    norm = lambda w: w.strip('.,?!:;"\'').lower()
    for i in range(len(words)):
        if [norm(w) for w in words[i:i + len(target)]] == [norm(w) for w in target]:
            return round(min(0.97, max(0.0, sum(wts[:i]) / tot + off)), 3)
    raise ValueError(f'{phrase!r} not in {say!r}')


def end(prompt, date, xmas=False):
    """End card (post-launch). The spoken comment prompt comes first, then a short closing line.
    xmas=True (Dec 25): warm closing line, nothing to buy spoken; the card itself still shows OUT NOW."""
    assert date > LAUNCH
    if xmas:
        say = f"{prompt} I'm a finance student at Aurora University. Merry Christmas, from my table to yours."
        cap = (f"[{prompt.upper()}|A] I'M A FINANCE STUDENT AT AURORA UNIVERSITY. [MERRY CHRISTMAS,|G] FROM MY TABLE TO YOURS.")
        foot = 'MERRY CHRISTMAS  ·  LINK IN BIO'
    else:
        say = f"{prompt} I'm a finance student at Aurora University. The Infinite Domino Effect is out now. Link in bio."
        cap = (f"[{prompt.upper()}|A] I'M A FINANCE STUDENT AT AURORA UNIVERSITY. [THE INFINITE|B] [DOMINO EFFECT|B] IS "
               "[OUT NOW.|G] [LINK IN BIO.|G]")
        foot = 'LINK IN BIO  ·  SHARE  ·  FOLLOW'
    return dict(type='k_end2', say=say, cap=cap, pad=0.8, P=dict(prompt=prompt, note_t=0.3, stamp='OUT NOW', foot=foot))


def S(type_, say, cap, pad=0.3, **P):
    return dict(type=type_, say=say, cap=cap, pad=pad, P=P)


def add(key, date, slot, title, caption, sources, verify, scenes, note=''):
    V[key] = (date, scenes)
    META[key] = dict(date=str(date), slot=slot, title=title, caption=caption, sources=sources, verify=verify, note=note)


NW = 'NerdWallet / Harris Poll, Sept 2026'
PH = 'The Penny Hoarder, State of Holiday Spending, Nov 2026'
CI = 'The College Investor survey, Nov 2026'
CNBC = 'CNBC / SurveyMonkey, Jul 2026'
NWS = 'NerdWallet / Harris Poll, fielded Sept 8-10 2026 (74% of holiday spenders will use a credit card)'
NWV = 'NerdWallet 2026 Holiday Spending Report still shows 74% card use'

# ============================================================== Dec 18 (Fri) · last weekend before Christmas
d = D(2026, 12, 18)
# 01 ------------------------------------------------------------ 8:00 · last weekend before Christmas
s1 = "This is the last weekend before Christmas. Seventy-four percent of holiday spenders will use a credit card."
s2 = "Grab what's left? Marcus and Tia rush the last gifts. Full price, on the card. January's statement lands. Minimum payment."
s3 = "Free step: before you shop this weekend, count what's left in your gift total. Shop with that number, not the card."
add('w3_01_last_weekend', d, '8:00',
    "Last weekend before Christmas. 74% will use a card. Shop with a number first.",
    "It's the last weekend before Christmas, and 74% of holiday spenders will use a credit card (NerdWallet/Harris Poll). "
    "Count what's left in your gift total, then shop with that number. How many gifts are still on your list? "
    "#holidayshopping #christmas #budgeting #personalfinance #theinfinitedominoeffect",
    [NWS], [NWV],
    [
    S('k_cal', s1, "THIS IS THE [LAST WEEKEND|A] BEFORE CHRISTMAS. [74%|R] OF HOLIDAY SPENDERS WILL USE A [CREDIT CARD.|R]", 0.3,
      big='74%', sub=['WILL USE A CREDIT CARD', 'LAST WEEKEND BEFORE CHRISTMAS'], today=18,
      marks=[(19, 'SAT', 'A', at(s1, 'last weekend')), (20, 'SUN', 'A', at(s1, 'weekend')), (25, 'XMAS', 'R', at(s1, 'Christmas'))],
      source=NW),
    S('k_chain', s2, "[GRAB WHAT'S LEFT?|W] MARCUS AND TIA RUSH THE LAST [GIFTS.|A] FULL PRICE, [ON THE CARD.|R] JANUARY'S STATEMENT LANDS. [MINIMUM PAYMENT.|R]", 0.35,
      t1="GRAB WHAT'S LEFT?", names='Marcus & Tia', strike=0.03, chain=at(s2, 'Marcus'), _illus=ILL,
      falls=[at(s2, 'rush'), at(s2, 'Full price'), at(s2, "January's"), at(s2, 'Minimum')],
      labels=[['LAST-MINUTE', 'GIFTS'], ['FULL PRICE', 'ON THE CARD'], ['JANUARY', 'STATEMENT'], ['MINIMUM', 'PAYMENT']]),
    S('k_env', s3, "FREE STEP: BEFORE YOU SHOP THIS WEEKEND, COUNT WHAT'S LEFT IN YOUR [GIFT TOTAL.|A] SHOP WITH [THAT NUMBER,|G] NOT THE CARD.", 0.35,
      title=['SHOP WITH', 'THE NUMBER.'], label="GIFTS LEFT: $____", write=at(s3, 'count'),
      bills=[at(s3, 'gift total'), at(s3, 'Shop with'), at(s3, 'that number')], note_f=at(s3, 'not the card'),
      note_head='THE RULE', note=['The number,', 'not the card.'], others=['rent']),
    end("How many gifts are still on your list?", d),
])

# 02 ------------------------------------------------------------ 12:30 · it's out: who it's for (63%)
s1 = "My book is out. It's for the sixty-three percent of Americans living paycheck to paycheck."
s2 = "Only for people in debt? No. I watched credit cards, car payments, and medical bills crush people. I've been there too."
s3 = "Free step, book or no book: name the one bill that would tip the rest. Write it down tonight."
add('w3_02_who_its_for', d, '12:30',
    "My book is out. It's for the 63% living paycheck to paycheck.",
    "The Infinite Domino Effect is out now. Link in bio. It's for the 63% living paycheck to paycheck (CNBC/SurveyMonkey). "
    "I watched cards, car payments and medical bills crush people, and I've been there too. Which bill would tip the rest in your house? "
    "#newbook #paychecktopaycheck #personalfinance #youarenotalone #theinfinitedominoeffect",
    ['CNBC / SurveyMonkey, Jul 2026 (63% paycheck to paycheck)'],
    ['Book is live and the link in bio works'],
    [
    S('k_launch', s1, "MY BOOK [IS OUT.|G] IT'S FOR THE [63%|R] OF AMERICANS LIVING [PAYCHECK TO PAYCHECK.|R]", 0.35,
      head="IT'S OUT.", stamp='OUT NOW', stamp_f=0.04, note_head='WRITTEN FOR THE', note=['63% living', 'paycheck to', 'paycheck.'],
      note_f=0.0, source=CNBC),
    S('k_note', s2, "[ONLY FOR PEOPLE IN DEBT?|W] NO. I WATCHED CREDIT CARDS, CAR PAYMENTS, AND MEDICAL BILLS [CRUSH PEOPLE.|R] [I'VE BEEN THERE TOO.|B]", 0.35,
      qhead='WHAT PEOPLE ASSUME', q=['Only for people', 'in debt.'], a=['I watched it', 'crush people.', "I've been there too."],
      ahead='WHY I WROTE IT', a_col='B', strike=at(s2, 'No.'), reveal=at(s2, 'I watched')),
    S('k_list', s3, "FREE STEP, BOOK OR NO BOOK: NAME [THE ONE BILL|A] THAT WOULD TIP THE REST. [WRITE IT DOWN|G] TONIGHT.", 0.35,
      title=['NAME IT.'], items=[['Name the one bill', 'that tips the rest.'], ['Write it down', 'tonight.']],
      at=[at(s3, 'name'), at(s3, 'Write')]),
    end("Which bill would tip the rest in your house?", d),
], note='Post-launch "who it\'s for" (1 of 3). Makes no claim about the book\'s contents beyond the domino idea and Samuel\'s stated reason.')

# 03 ------------------------------------------------------------ 18:30 · answer a comment: how many days does your paycheck last?
s1 = "A question we ask every video: how many days does your paycheck last? Sixty-three percent live paycheck to paycheck."
s2 = "Just stretch it? Ashley and Mike's pay lasts ten days. Day eleven, food goes on the card. Then the minimum. Next time, it runs out sooner."
s3 = "Free step: on a calendar, mark payday, and the day the money runs out. The gap until next payday is your number."
add('w3_03_ask_paycheck_days', d, '18:30',
    "We ask every video: how many days does your paycheck last? Here's why.",
    "A question we ask every video: how many days does your paycheck last? 63% of Americans live paycheck to paycheck (CNBC/SurveyMonkey). "
    "The gap before payday is where the card comes out. How many days does yours last? Just the number. "
    "#paychecktopaycheck #budgeting #personalfinance #moneytips #theinfinitedominoeffect",
    ['CNBC / SurveyMonkey, Jul 2026 (63% paycheck to paycheck)'],
    [],
    [
    S('k_ask', s1, "A QUESTION WE ASK EVERY VIDEO: [HOW MANY DAYS|A] DOES YOUR PAYCHECK LAST? [63%|R] LIVE [PAYCHECK TO PAYCHECK.|R]", 0.3,
      q='How many days does your paycheck last?', big='63%', sub=['LIVE PAYCHECK TO PAYCHECK'], mark=at(s1, 'Sixty-three'), source=CNBC),
    S('k_chain', s2, "[JUST STRETCH IT?|W] ASHLEY AND MIKE'S PAY LASTS [TEN DAYS.|A] DAY ELEVEN, FOOD GOES [ON THE CARD.|R] THEN THE MINIMUM. NEXT TIME, IT [RUNS OUT SOONER.|R]", 0.35,
      t1='JUST STRETCH IT?', names='Ashley & Mike', strike=0.03, chain=at(s2, 'Ashley'), _illus=ILL,
      falls=[at(s2, 'pay lasts'), at(s2, 'Day eleven'), at(s2, 'Then the'), at(s2, 'Next time')],
      labels=[['PAY LASTS', '10 DAYS'], ['DAY 11: FOOD', 'ON THE CARD'], ['THEN THE', 'MINIMUM'], ['NEXT PAY', 'RUNS OUT SOONER']]),
    S('k_cal', s3, "FREE STEP: ON A CALENDAR, MARK [PAYDAY,|G] AND THE DAY THE MONEY [RUNS OUT.|R] [THE GAP|A] UNTIL NEXT PAYDAY IS YOUR NUMBER.", 0.4,
      big='THE GAP', big_size=120, big_col='A', sub=['DAYS BETWEEN $0 AND PAYDAY'], book=False,
      marks=[(4, 'PAYDAY', 'G', at(s3, 'mark payday')), (14, '$0', 'R', at(s3, 'the day the money')), (18, 'PAYDAY', 'G', at(s3, 'next payday'))],
      notes=[(['4 days on', 'the card.'], 790, 1170, at(s3, 'The gap'))], source=GI + '  ·  example dates'),
    end("How many days does your paycheck last?", d),
], note='Answer-a-comment (1 of 3): re-asks the w1_02 question. No commenters shown or invented.')

# ============================================================== Dec 19 (Sat)
d = D(2026, 12, 19)
# 04 ------------------------------------------------------------ 8:00 · FSA use-it-or-lose-it, HSA deadline
s1 = "Depending on your plan, health FSA money left after December thirty-first can be lost. This year's limit: thirty-four hundred."
s2 = "Leave it for next year? Some plans allow a small carryover, or a grace period. Some allow neither."
s3 = "Free step: check your FSA balance and deadline today. HSA? Twenty twenty-six deposits are open until April fifteenth."
add('w3_04_fsa_dec31', d, '8:00',
    "Health FSA money can be lost after Dec 31, depending on your plan. Check today.",
    "Health FSA limit for 2026: $3,400 (IRS, via Kiplinger). Depending on the plan, money left after Dec 31 can be lost; some allow a carryover or grace period, not both. "
    "HSA: 2026 deposits until Apr 15, 2027. Any FSA money left? Yes or no. #FSA #HSA #healthcare #personalfinance #theinfinitedominoeffect",
    ['Kiplinger, Nov 17 2026 (2026 health FSA limit $3,400; 2027 $3,500)',
     'Money Talks News citing IRS and HealthCare.gov (calendar-year plan without grace period: Dec 31; carryover or grace period, not both)',
     'WTOP, updated Mar 5 2026 (unused FSA funds may be forfeited)', 'Empower, Jun 30 2026 (2026 HSA contributions until Apr 15, 2027)'],
    ['Kiplinger/IRS 2026 FSA limit still $3,400', 'HSA 2026 contribution deadline still Apr 15, 2027 (tax filing deadline; no extension announced)'],
    [
    S('k_flip', s1, "DEPENDING ON YOUR PLAN, [HEALTH FSA|B] MONEY LEFT AFTER [DECEMBER 31|R] CAN BE LOST. THIS YEAR'S LIMIT: [$3,400.|A]", 0.3,
      mode='single', title=['USE IT OR', 'LOSE IT?'], label='2026 HEALTH FSA LIMIT', value='$3,400',
      sub=['DEPENDING ON THE PLAN,', 'DEC 31 CAN BE THE DEADLINE'], source='IRS limit via Kiplinger, Nov 2026  ·  plans differ'),
    S('k_note', s2, "[LEAVE IT FOR NEXT YEAR?|W] SOME PLANS ALLOW A SMALL [CARRYOVER,|A] OR A [GRACE PERIOD.|A] SOME ALLOW [NEITHER.|R]", 0.3,
      q=['Leave it for', 'next year.'], a=['Some carry over', 'a little. Some', 'give a grace period.'], ahead='CHECK YOUR PLAN', a_col='A',
      strike=0.05, reveal=at(s2, 'Some plans'), source='HealthCare.gov rules, via Money Talks News: carryover or grace period, not both'),
    S('k_cal', s3, "FREE STEP: CHECK YOUR [FSA BALANCE|A] AND [DEADLINE|R] TODAY. [HSA?|B] 2026 DEPOSITS ARE OPEN UNTIL [APRIL 15.|G]", 0.4,
      big='DEC 31', big_col='R', sub=['CHECK YOUR FSA DEADLINE'], today=19,
      marks=[(31, 'FSA?', 'R', at(s3, 'deadline'))], notes=[(['HSA: 2026 deposits', 'until Apr 15.'], 290, 1185, at(s3, 'HSA?'))],
      source=GI + '  ·  HSA date: Empower, Jun 2026'),
    end("Do you have FSA money left? Yes or no.", d),
], note='Year-end money move (FSA/HSA). Gives no carryover dollar amount on purpose (sources word it differently).')

# 05 ------------------------------------------------------------ 12:30 · answer a comment: do you know your APR?
s1 = "A question we ask every video: do you know your APR? Americans owe one point two nine trillion dollars on credit cards."
s2 = "Doesn't matter if you pay on time? If you carry a balance, the APR decides how much of each payment goes to interest."
s3 = "Free step: open your card app, find the purchase APR, and write it on a sticky note. Then call and ask if they can lower it."
add('w3_05_ask_apr', d, '12:30',
    "We ask every video: do you know your APR? Here's where to find it.",
    "A question we ask every video: do you know your APR? Americans owe $1.29T on credit cards (NY Fed, Q3 2026). "
    "Carry a balance and the APR decides how much of each payment is interest. Find it, write it down, ask for lower. Do you know your APR? Type it. "
    "#creditcards #APR #debtfree #personalfinance #theinfinitedominoeffect",
    ['New York Fed, Household Debt and Credit, Q3 2026 ($1.29T)'],
    [],
    [
    S('k_ask', s1, "A QUESTION WE ASK EVERY VIDEO: [DO YOU KNOW YOUR APR?|A] AMERICANS OWE [$1.29 TRILLION|R] ON CREDIT CARDS.", 0.3,
      q='Do you know your APR?', qsize=70, big='$1.29T', sub=['OWED ON U.S. CREDIT CARDS'], mark=at(s1, 'one point'),
      source='New York Fed, Q3 2026'),
    S('k_print', s2, "[DOESN'T MATTER IF YOU PAY ON TIME?|W] IF YOU CARRY A BALANCE, [THE APR|A] DECIDES HOW MUCH OF EACH PAYMENT GOES TO [INTEREST.|R]", 0.4,
      t1="ON TIME = FINE?", strike=0.06, print0=at(s2, 'If you'), print1=0.9, length=520, source=GI,
      lines=[(64, 'ONE CARD PAYMENT', 32, 'MonoB', 'I'), (104, 'CARRYING A BALANCE', 24, 'Mono', 'I'), (140, '---', 0, '', ''),
             (204, 'PART 1: INTEREST', 34, 'MonoB', 'R'), (258, 'PART 2: BALANCE', 34, 'MonoB', 'G'), (300, '---', 0, '', ''),
             (366, 'THE APR', 44, 'MonoB', 'A'), (412, 'DECIDES THE SPLIT', 30, 'MonoB', 'A'), (456, '---', 0, '', '')]),
    S('k_phone', s3, "FREE STEP: OPEN YOUR CARD APP, FIND THE [PURCHASE APR,|A] AND WRITE IT ON A STICKY NOTE. THEN [CALL|G] AND ASK IF THEY CAN [LOWER IT.|G]", 0.4,
      circle=at(s3, 'find'), call=at(s3, 'Then call'), head1='MY APR', note1=['_____%'], head2='THEN ASK', note2=['"Can you lower', 'my APR?"']),
    end("Do you know your APR? Type it.", d),
], note='Answer-a-comment (2 of 3): re-asks the w1_13 question. No commenters shown or invented.')

# 06 ------------------------------------------------------------ 18:30 · Ashley & Mike: car won't start on a cold morning
s1 = "Thirty-one percent of Americans have put transportation costs on a credit card. Forty-three percent can't cover a thousand-dollar emergency."
s2 = "Just a bad week? Ashley and Mike's car won't start on a cold morning. The repair goes on the card. Then gas does too."
s3 = "Free step: divide your last car repair bill by twelve. Set that aside every month. That's your car fund."
add('w3_06_car_cold', d, '18:30',
    "31% put transportation on a card. One cold morning can start the chain.",
    "31% of Americans have put transportation costs on a credit card (CNBC/SurveyMonkey, Apr 2026), and 43% can't cover a $1,000 emergency (U.S. News). "
    "Last repair bill / 12 = your monthly car fund. When did your car last surprise you? #carrepair #winter #creditcards #personalfinance #theinfinitedominoeffect",
    ['CNBC / SurveyMonkey, Apr 2026 (31% transportation on a card)', 'U.S. News survey, Jan 2026 (43% can\'t cover $1,000)'],
    [],
    [
    S('k_cards', s1, "[31%|R] OF AMERICANS HAVE PUT [TRANSPORTATION|A] COSTS ON A CREDIT CARD. [43%|R] CAN'T COVER A [$1,000|R] EMERGENCY.", 0.25,
      title='COLD MORNINGS', second=at(s1, 'Forty-three'), instant=True,
      top=('31%', 'TRANSPORTATION ON A CARD', (0.30, 0.12, 0.11)), bot=('43%', "CAN'T COVER $1,000", (0.11, 0.14, 0.27)),
      source='CNBC / SurveyMonkey, Apr 2026  ·  U.S. News, Jan 2026'),
    S('k_chain', s2, "[JUST A BAD WEEK?|W] ASHLEY AND MIKE'S CAR WON'T START ON A [COLD MORNING.|A] THE REPAIR GOES [ON THE CARD.|R] THEN GAS [DOES TOO.|R]", 0.35,
      t1='A BAD WEEK?', names='Ashley & Mike', strike=0.03, chain=at(s2, 'Ashley'), terminal=True, term_label=['CARD HITS', 'ITS LIMIT'], _illus=ILL,
      falls=[at(s2, "won't"), at(s2, 'The repair'), at(s2, 'Then gas')],
      labels=[["CAR WON'T", 'START'], ['REPAIR', 'ON THE CARD'], ['GAS', 'ON THE CARD']]),
    S('k_print', s3, "FREE STEP: DIVIDE YOUR [LAST CAR REPAIR BILL|A] BY TWELVE. SET THAT ASIDE EVERY MONTH. THAT'S YOUR [CAR FUND.|G]", 0.4,
      t1='', strike=99, print0=0.05, print1=0.85, length=540, source=GI,
      lines=[(64, 'CAR FUND', 38, 'MonoB', 'I'), (104, 'ONE MATH PROBLEM', 26, 'Mono', 'I'), (140, '---', 0, '', ''),
             (206, 'LAST REPAIR: $____', 34, 'MonoB', 'A'), (262, '         / 12', 34, 'MonoB', 'I'), (300, '---', 0, '', ''),
             (366, '= EVERY MONTH', 40, 'MonoB', 'G'), (420, '---', 0, '', ''), (486, '** YOUR CAR FUND **', 30, 'MonoB', 'G')]),
    end("When did your car last surprise you?", d),
])

# ============================================================== Dec 20 (Sun)
d = D(2026, 12, 20)
# 07 ------------------------------------------------------------ 8:00 · the January stack
s1 = "Seventy-four percent of holiday spenders will use a credit card. Those statements land in January, right with rent."
s2 = "Deal with it later? By then the dates pile up. Rent, the card, heat, and every pay-later plan, all in one month."
s3 = "Free step: tonight, list every bill due January first to fifteenth, with its date. Then line them up against your paydays."
add('w3_07_january_stack', d, '8:00',
    "74% will put the holidays on a card. The January stack starts here.",
    "74% of holiday spenders will use a credit card (NerdWallet/Harris Poll). Those statements land in January with rent, heat and pay-later plans. "
    "List every bill due Jan 1-15 and line them up with paydays. Which January bill worries you most? "
    "#januarybills #creditcards #budgeting #personalfinance #theinfinitedominoeffect",
    [NWS], [NWV],
    [
    S('k_deal', s1, "[74%|R] OF HOLIDAY SPENDERS WILL USE A [CREDIT CARD.|R] THOSE STATEMENTS LAND IN [JANUARY,|A] RIGHT WITH RENT.", 0.25,
      big='74%', sub=['OF HOLIDAY SPENDERS WILL', 'USE A CREDIT CARD'], head='GIFTS', lit=[0, 1, 3, 4, 6, 7, 8], stamp='CARD', stamp0=0.05,
      source=NW),
    S('k_print', s2, "[DEAL WITH IT LATER?|W] BY THEN THE DATES PILE UP. RENT, THE CARD, HEAT, AND EVERY [PAY-LATER PLAN,|R] [ALL IN ONE MONTH.|R]", 0.4,
      t1='DEAL LATER?', strike=0.06, print0=at(s2, 'By then'), print1=0.92, length=560, source=GI,
      lines=[(64, 'THE JANUARY STACK', 32, 'MonoB', 'I'), (104, 'EXAMPLE', 24, 'Mono', 'I'), (140, '---', 0, '', ''),
             (198, 'RENT', 34, 'MonoB', 'I'), (246, 'CARD STATEMENT', 34, 'MonoB', 'R'), (294, 'HEATING BILL', 34, 'MonoB', 'I'),
             (342, 'PAY-LATER PLANS', 34, 'MonoB', 'R'), (380, '---', 0, '', ''), (446, 'ALL IN ONE MONTH', 38, 'MonoB', 'A')]),
    S('k_list', s3, "FREE STEP: TONIGHT, LIST [EVERY BILL|A] DUE JANUARY 1 TO 15, WITH ITS DATE. THEN LINE THEM UP AGAINST [YOUR PAYDAYS.|G]", 0.35,
      style='legal', title=['THE JANUARY', 'LIST.'], head='TONIGHT',
      items=[['Every bill due', 'Jan 1 to 15, with dates.'], ['Line them up', 'with your paydays.']], at=[at(s3, 'list'), at(s3, 'Then')]),
    end("Which January bill worries you most?", d),
])

# 08 ------------------------------------------------------------ 12:30 · it's out: who it's for (39% groceries on a card)
s1 = "Thirty-nine percent of Americans have used a credit card for groceries or essentials. I wrote my book for them."
s2 = "Bad with money? No. When food goes on the card, the card is covering a gap. That's a chain, not a character flaw."
s3 = "Free step: on last month's card statement, circle every grocery charge and add them up. That's the gap to close."
add('w3_08_for_the_39', d, '12:30',
    "39% have put groceries or essentials on a card. I wrote my book for them.",
    "39% of Americans have used a credit card for groceries or essentials (CNBC/SurveyMonkey, Apr 2026). That's a gap, not a character flaw. "
    "The Infinite Domino Effect is out now, link in bio. Card, cash or debit for groceries this week? "
    "#groceries #creditcards #newbook #personalfinance #theinfinitedominoeffect",
    ['CNBC / SurveyMonkey, Apr 2026 (39% groceries/essentials on a card)'],
    ['Book is live and the link in bio works'],
    [
    S('k_deal', s1, "[39%|R] OF AMERICANS HAVE USED A CREDIT CARD FOR [GROCERIES|R] OR ESSENTIALS. [I WROTE MY BOOK|B] FOR THEM.", 0.25,
      big='39%', sub=['HAVE USED A CARD FOR', 'GROCERIES OR ESSENTIALS'], head='GROCERY', lit=[1, 4, 5, 8], stamp='CARD', stamp0=0.05,
      source='CNBC / SurveyMonkey, Apr 2026'),
    S('k_note', s2, "[BAD WITH MONEY?|W] NO. WHEN FOOD GOES ON THE CARD, THE CARD IS [COVERING A GAP.|A] THAT'S [A CHAIN,|B] NOT A CHARACTER FLAW.", 0.3,
      q=['Bad with', 'money.'], a=['The card is', 'covering a gap.'], ahead='WHAT IT REALLY IS', a_col='B',
      strike=at(s2, 'No.'), reveal=at(s2, 'When food')),
    S('k_list', s3, "FREE STEP: ON LAST MONTH'S CARD STATEMENT, CIRCLE EVERY [GROCERY CHARGE|A] AND ADD THEM UP. THAT'S [THE GAP|G] TO CLOSE.", 0.35,
      style='index', title=['FIND THE GAP.'], head='LAST MONTH',
      items=[['Circle every', 'grocery charge.'], ['Add them up.', "That's the gap."]], at=[at(s3, 'circle'), at(s3, 'and add')]),
    end("Card, cash, or debit for groceries this week?", d),
], note='Post-launch "who it\'s for" (2 of 3).')

# 09 ------------------------------------------------------------ 18:30 · answer a comment: what's the first domino in your house?
s1 = "A question we ask every video: what's the first domino in your house? Forty-four percent struggled to afford a basic need this year."
s2 = "The biggest bill? Not always. Ashley and Mike's heating bill tipped first. It went on the card. Then groceries did. Then the minimum."
s3 = "Free step: look at your last three card statements. Find the first bill that went on the card. That's your first domino."
add('w3_09_ask_first_domino', d, '18:30',
    "We ask every video: what's the first domino in your house? How to find yours.",
    "A question we ask every video: what's the first domino in your house? 44% had trouble affording a basic necessity this year (Pew). "
    "Look at your last 3 card statements: the first bill that went on the card is your first domino. What's yours? "
    "#debt #creditcards #personalfinance #youarenotalone #theinfinitedominoeffect",
    ['Pew Research Center, Oct 2026 (44% trouble affording a necessity)'],
    [],
    [
    S('k_ask', s1, "A QUESTION WE ASK EVERY VIDEO: [WHAT'S THE FIRST DOMINO|A] IN YOUR HOUSE? [44%|R] STRUGGLED TO AFFORD A [BASIC NEED|R] THIS YEAR.", 0.3,
      q="What's the first domino in your house?", big='44%', sub=['TROUBLE AFFORDING A', 'BASIC NECESSITY'], mark=at(s1, 'Forty-four'),
      source='Pew Research Center, Oct 2026'),
    S('k_chain', s2, "[THE BIGGEST BILL?|W] NOT ALWAYS. ASHLEY AND MIKE'S [HEATING BILL|A] TIPPED FIRST. IT WENT [ON THE CARD.|R] THEN GROCERIES DID. THEN [THE MINIMUM.|R]", 0.35,
      t1='THE BIGGEST BILL?', names='Ashley & Mike', strike=0.03, chain=at(s2, 'Ashley'), _illus=ILL,
      falls=[at(s2, 'heating'), at(s2, 'It went'), at(s2, 'Then groceries'), at(s2, 'Then the')],
      labels=[['HEATING', 'BILL'], ['ON THE', 'CARD'], ['GROCERIES', 'ON THE CARD'], ['THEN THE', 'MINIMUM']]),
    S('k_list', s3, "FREE STEP: LOOK AT YOUR [LAST THREE|A] CARD STATEMENTS. FIND THE FIRST BILL THAT WENT ON THE CARD. THAT'S YOUR [FIRST DOMINO.|G]", 0.35,
      style='index', title=['FIND YOUR', 'FIRST DOMINO.'], head='LOOK BACK',
      items=[['Your last three', 'card statements.'], ['The first bill on', "the card? That's it."]], at=[at(s3, 'look'), at(s3, 'Find')]),
    end("What's the first domino in your house?", d),
], note='Answer-a-comment (3 of 3): re-asks the w2_10 question. No commenters shown or invented.')

# ============================================================== Dec 21 (Mon) · winter solstice (2:50 p.m. CT)
d = D(2026, 12, 21)
# 10 ------------------------------------------------------------ 8:00 · shortest day, electric heat +4%
s1 = "Today is the shortest day of the year. For homes with electric heat, bills are expected up four percent this winter."
s2 = "Darkest day, so it gets easier now? The days get longer. The heating bills keep coming."
s3 = "Free step: log in to your utility account and find last January's bill. That's the number to set aside now."
add('w3_10_shortest_day', d, '8:00',
    "Today's the shortest day. Electric heat bills are expected up 4% this winter.",
    "Today, Dec 21, is the winter solstice. EIA expects electricity bills up 4% this winter for homes heating with electricity (over 40% of homes). "
    "Find last January's bill: that's your number. Electric heat or gas heat at your place? "
    "#wintersolstice #heatingbill #utilities #personalfinance #theinfinitedominoeffect",
    ['EIA, Today in Energy, Oct 7 2026 (winter 2026-27: electricity bills +4% in electric-heated homes, >40% of homes; natural gas -9%)',
     "Old Farmer's Almanac (solstice Mon Dec 21 2026, 3:50 p.m. EST / 2:50 p.m. CST)"],
    ['EIA winter forecast (+4% electric-heat bills) not revised in the Dec STEO', 'Solstice date Dec 21 2026 (not Dec 20)'],
    [
    S('k_cal', s1, "TODAY IS THE [SHORTEST DAY|B] OF THE YEAR. FOR HOMES WITH [ELECTRIC HEAT,|A] BILLS ARE EXPECTED UP [4%|R] THIS WINTER.", 0.3,
      big='+4%', sub=['ELECTRIC HEAT BILLS THIS WINTER', 'TODAY: THE SHORTEST DAY'], today=21,
      marks=[(21, 'SOLSTICE', 'B', at(s1, 'shortest'))], source='EIA forecast, Oct 2026  ·  solstice Dec 21, 2:50 p.m. CT'),
    S('k_note', s2, "[DARKEST DAY, SO IT GETS EASIER NOW?|W] THE DAYS GET [LONGER.|G] THE HEATING BILLS [KEEP COMING.|R]", 0.3,
      q=['Darkest day.', 'Easier now.'], a=['The days get longer.', 'The bills keep', 'coming.'], ahead='NOT YET', a_col='R',
      strike=0.05, reveal=at(s2, 'The days')),
    S('k_list', s3, "FREE STEP: LOG IN TO YOUR [UTILITY ACCOUNT|A] AND FIND [LAST JANUARY'S BILL.|A] THAT'S THE NUMBER TO [SET ASIDE NOW.|G]", 0.35,
      style='index', title=['LAST JANUARY.'], head='YOUR UTILITY ACCOUNT',
      items=[["Find last January's", 'bill.'], ["That's the number", 'to set aside now.']], at=[at(s3, 'log in'), at(s3, "That's")]),
    end("Electric heat or gas heat at your place?", d),
], note='Winter solstice is Monday Dec 21, 2026 (2:50 p.m. CT), not Dec 20, so it posts Dec 21.')

# 11 ------------------------------------------------------------ 12:30 · 401(k) basics: 2027 limit, the match
s1 = "The four-oh-one-k limit rises to twenty-five thousand five hundred dollars in twenty twenty-seven. Up from twenty-four five hundred."
s2 = "Max it out or don't bother? Neither. If your job offers a match, getting the full match comes first."
s3 = "Free step: log in to your plan. Check your contribution percent and the match rule. Even one percent more counts."
add('w3_11_401k_basics', d, '12:30',
    "The 401(k) limit rises to $25,500 in 2027. Start with the match, not the max.",
    "The 401(k) employee limit rises to $25,500 for 2027, up from $24,500 (IRS, Nov 2026). You don't need the max to start. "
    "Check your contribution % and your match rule. Does your job offer a 401(k) match? Yes or no. #401k #retirement #personalfinance #moneytips #theinfinitedominoeffect",
    ['IRS news release IR-2026-136, Nov 12 2026 (401(k) limit $25,500 for 2027, up from $24,500)'],
    ['IRS 2027 401(k) limit still $25,500 (irs.gov IR-2026-136)'],
    [
    S('k_flip', s1, "THE [401(K) LIMIT|A] RISES TO [$25,500|G] IN 2027. UP FROM [$24,500.|W]", 0.6,
      mode='change', title=['THE 401(K)', 'LIMIT RISES.'], title_col=[INK, GREEN], label='401(K) EMPLOYEE LIMIT',
      frm='$24,500', to='$25,500', flip=at(s1, 'rises'), to_col='G', d0='2026', d1='2027', source='IRS, Nov 12 2026'),
    S('k_note', s2, "[MAX IT OUT OR DON'T BOTHER?|W] NEITHER. IF YOUR JOB OFFERS A [MATCH,|A] GETTING [THE FULL MATCH|G] COMES FIRST.", 0.3,
      q=['Max it out or', "don't bother."], a=['The full match', 'comes first.'], ahead='START HERE', a_col='G',
      strike=at(s2, 'Neither'), reveal=at(s2, 'If your')),
    S('k_list', s3, "FREE STEP: LOG IN TO YOUR PLAN. CHECK YOUR [CONTRIBUTION PERCENT|A] AND THE [MATCH RULE.|A] EVEN [1% MORE|G] COUNTS.", 0.35,
      style='legal', title=['CHECK TWO', 'NUMBERS.'], head='YOUR 401(K) PLAN',
      items=[['Your contribution', 'percent.'], ['The match rule.']], at=[at(s3, 'Check'), at(s3, 'and the')]),
    end("Does your job offer a 401(k) match? Yes or no.", d),
], note='Year-end money move (401(k) basics). Board flips one real digit (2026 -> 2027); no in-between numbers.')

# 12 ------------------------------------------------------------ 18:30 · Marcus & Tia: medical bill in January
s1 = "About one in four Americans has medical debt. Fifty-one percent of them skipped care because of cost."
s2 = "Just pay it fast? Marcus and Tia's urgent care bill arrives. It goes on the card. The interest grows. The minimum squeezes rent."
s3 = "Free step: before you pay, ask for an itemized bill, and ask if they offer financial assistance or a payment plan."
add('w3_12_medical_january', d, '18:30',
    "About 1 in 4 have medical debt. Before a medical bill goes on the card, ask this.",
    "26.6% of Americans have medical debt (Urban Institute), and 51% of them skipped care because of cost (KFF). Before a medical bill goes on a card, "
    "ask for an itemized bill and about financial assistance. Has a medical bill gone on your card? #medicaldebt #healthcare #personalfinance #theinfinitedominoeffect",
    ['Urban Institute via Axios, Oct 2026 (26.6% medical debt)', 'KFF (51% of people with medical debt skipped care)'],
    [],
    [
    S('k_cards', s1, "ABOUT [1 IN 4|R] AMERICANS HAS [MEDICAL DEBT.|R] [51%|R] OF THEM SKIPPED CARE BECAUSE OF COST.", 0.25,
      title='MEDICAL BILLS', second=at(s1, 'Fifty-one'), instant=True,
      top=('26.6%', 'HAVE MEDICAL DEBT', (0.11, 0.14, 0.27)), bot=('51%', 'OF THEM SKIPPED CARE', (0.30, 0.12, 0.11)),
      source='Urban Institute via Axios, Oct 2026  ·  KFF'),
    S('k_chain', s2, "[JUST PAY IT FAST?|W] MARCUS AND TIA'S [URGENT CARE BILL|A] ARRIVES. IT GOES [ON THE CARD.|R] THE INTEREST GROWS. THE MINIMUM [SQUEEZES RENT.|R]", 0.35,
      t1='PAY IT FAST?', names='Marcus & Tia', strike=0.03, chain=at(s2, 'Marcus'), _illus=ILL,
      falls=[at(s2, 'arrives'), at(s2, 'It goes'), at(s2, 'The interest'), at(s2, 'The minimum')],
      labels=[['URGENT CARE', 'BILL'], ['ON THE', 'CARD'], ['INTEREST', 'GROWS'], ['MINIMUM', 'SQUEEZES RENT']]),
    S('k_list', s3, "FREE STEP: BEFORE YOU PAY, ASK FOR AN [ITEMIZED BILL,|A] AND ASK IF THEY OFFER [FINANCIAL ASSISTANCE|G] OR A PAYMENT PLAN.", 0.35,
      style='legal', title=['ASK BEFORE', 'YOU PAY.'], head='CALL AND ASK',
      items=[['"Can I get an', 'itemized bill?"'], ['"Do you offer financial', 'assistance or a plan?"']], at=[at(s3, 'ask for'), at(s3, 'and ask')]),
    end("Has a medical bill ever gone on your card? Yes or no.", d),
])

# ============================================================== Dec 22 (Tue)
d = D(2026, 12, 22)
# 13 ------------------------------------------------------------ 8:00 · New Year's budget reset (YouGov 53% / 38%)
s1 = "Fifty-three percent of Americans have a budget for twenty twenty-six. Thirty-eight percent don't."
s2 = "Budgets are for people with extra money? No. Sixty-six percent of budgeters do it to cover essentials. Food, rent, bills."
s3 = "Free step: a three-line budget. What comes in. What has to go out. What's left. One card, before January first."
add('w3_13_budget_reset', d, '8:00',
    "53% have a 2026 budget. 38% don't. A 3-line budget before Jan 1.",
    "53% of U.S. adults have a budget for 2026; 38% don't (YouGov, Feb 2026). 66% of budgeters do it to cover essentials. "
    "Try 3 lines: what comes in, what has to go out, what's left. Do you have a budget for 2027? Yes or no. "
    "#budgeting #newyear #personalfinance #moneytips #theinfinitedominoeffect",
    ['YouGov, published Mar 2 2026, fielded Feb 12-18 2026 (53% have a 2026 budget; 38% don\'t; 66% of budgeters cite essentials)'],
    ['YouGov 2026 budgeting article still shows 53% / 38% / 66%'],
    [
    S('k_flip', s1, "[53%|G] OF AMERICANS HAVE A [BUDGET|A] FOR 2026. [38%|R] DON'T.", 0.35,
      mode='rows', title=['NEW YEAR,', 'NEW BUDGET?'], title_col=[INK, RED], rows=[('HAVE A 2026 BUDGET', '53%'), ("DON'T HAVE ONE", '38%')],
      marks=[0.02, at(s1, 'Thirty-eight')], source='YouGov survey, Feb 2026'),
    S('k_note', s2, "[BUDGETS ARE FOR PEOPLE WITH EXTRA MONEY?|W] NO. [66%|G] OF BUDGETERS DO IT TO COVER [ESSENTIALS.|A] FOOD, RENT, BILLS.", 0.3,
      q=['Budgets are for', 'extra money.'], a=['66% budget to', 'cover essentials.'], ahead='WHAT THE DATA SAYS', a_col='G',
      strike=at(s2, 'No.'), reveal=at(s2, 'Sixty-six'), source='YouGov survey, Feb 2026'),
    S('k_print', s3, "FREE STEP: A [THREE-LINE BUDGET.|A] WHAT COMES IN. WHAT [HAS TO GO OUT.|R] [WHAT'S LEFT.|G] ONE CARD, BEFORE JANUARY 1.", 0.4,
      t1='', strike=99, print0=0.05, print1=0.85, length=540, source=GI,
      lines=[(64, 'THREE-LINE BUDGET', 34, 'MonoB', 'I'), (104, 'ONE CARD', 26, 'Mono', 'I'), (140, '---', 0, '', ''),
             (206, '1. COMING IN', 36, 'MonoB', 'I'), (262, '2. HAS TO GO OUT', 36, 'MonoB', 'R'), (318, "3. WHAT'S LEFT", 36, 'MonoB', 'G'),
             (370, '---', 0, '', ''), (436, '** BEFORE JAN 1 **', 30, 'MonoB', 'A')]),
    end("Do you have a budget for 2027? Yes or no.", d),
])

# 14 ------------------------------------------------------------ 12:30 · Jan 1 minimum wage, 16 states: check the first paystub
s1 = "January first, sixteen states raise the minimum wage. California, seventeen forty. Connecticut, seventeen forty-eight. Washington, seventeen seventy-three."
s2 = "A raise fixes it? Only if it shows up on your check, and the new dollars get a job."
s3 = "Free step: on your first January paystub, check the new rate is there. If not, ask payroll that week."
add('w3_14_jan1_paystub', d, '12:30',
    "16 states raise the minimum wage Jan 1. Check your first January paystub.",
    "Jan 1, 2027: 16 states raise their minimum wage (EPI). California $17.40, Connecticut $17.48, Washington $17.73. "
    "Check the new rate is on your first January paystub. Is your state raising its minimum wage? #minimumwage #raise #paycheck #personalfinance #theinfinitedominoeffect",
    ['EPI, 2026 (16 states raise minimum wages Jan 1, 2027; about 6.6M workers)', 'California: Governor\'s office, Jul 31 2026 ($17.40)',
     'Connecticut: CBIA, Aug 6 2026 ($17.48, +3.2%)', 'Washington L&I, Oct 1 2026 ($17.73)'],
    ['Jan 1, 2027 rates for CA ($17.40), CT ($17.48) and WA ($17.73) unchanged on each state labor department page',
     'EPI still counts 16 states raising on Jan 1 (no late changes)'],
    [
    S('k_flip', s1, "JANUARY 1, [16 STATES|A] RAISE THE MINIMUM WAGE. CALIFORNIA, [$17.40.|G] CONNECTICUT, [$17.48.|G] WASHINGTON, [$17.73.|G]", 0.3,
      mode='rows', title=['16 STATES.', 'JAN 1, 2027.'], title_col=[INK, GREEN],
      rows=[('CALIFORNIA', '$17.40'), ('CONNECTICUT', '$17.48'), ('WASHINGTON', '$17.73')],
      marks=[at(s1, 'California'), at(s1, 'Connecticut'), at(s1, 'Washington')],
      source='EPI, 2026  ·  CA Governor  ·  CBIA (CT)  ·  WA L&I'),
    S('k_note', s2, "[A RAISE FIXES IT?|W] ONLY IF IT [SHOWS UP|A] ON YOUR CHECK, AND THE NEW DOLLARS [GET A JOB.|G]", 0.3,
      q=['A raise', 'fixes it.'], a=['Only if it shows up,', 'and the new dollars', 'get a job.'], ahead='THE CATCH', a_col='G',
      strike=0.05, reveal=at(s2, 'Only')),
    S('k_list', s3, "FREE STEP: ON YOUR [FIRST JANUARY PAYSTUB,|A] CHECK THE NEW RATE IS THERE. IF NOT, [ASK PAYROLL|G] THAT WEEK.", 0.35,
      style='index', title=['CHECK THE', 'PAYSTUB.'], head='FIRST JANUARY PAYSTUB',
      items=[['Is the new', 'rate there?'], ["If not, ask payroll", 'that week.']], at=[at(s3, 'check'), at(s3, 'If')]),
    end("Is your state raising its minimum wage? Yes or no.", d),
], note='January bills / pay. Fresh angle on the w1_20 rates: check the first paystub.')

# 15 ------------------------------------------------------------ 18:30 · Ashley & Mike: January rent, ask before the 1st
s1 = "Sixty-seven percent of Gen Z struggle to pay rent or a mortgage. Forty-nine percent of all Americans do."
s2 = "Stay quiet and hope? Ashley and Mike know January rent will be short. They say nothing. It's late. The late fee lands."
s3 = "Free step: if January rent will be short, message your landlord before the first. Ask to split it into two payments."
add('w3_15_rent_ask_first', d, '18:30',
    "67% of Gen Z struggle with rent. If January's will be short, ask before the 1st.",
    "67% of Gen Z and 49% of all Americans struggle to pay rent or a mortgage (Redfin). If January rent will be short, message your landlord before the 1st "
    "and ask to split it. Have you ever asked a landlord for more time? #rent #genz #januarybills #personalfinance #theinfinitedominoeffect",
    ['Redfin survey, Feb 2026 (49% overall; 67% of Gen Z)'],
    [],
    [
    S('k_grid', s1, "[67%|R] OF GEN Z STRUGGLE TO PAY [RENT|R] OR A MORTGAGE. [49%|R] OF ALL AMERICANS DO.", 0.2,
      big='67%', sub=['OF GEN Z STRUGGLE TO PAY', 'RENT OR A MORTGAGE'], lit=67, seed=11, foot='EACH DOMINO = 1 IN 100 GEN Z ADULTS',
      source='Redfin survey, Feb 2026  ·  49% of all Americans'),
    S('k_chain', s2, "[STAY QUIET AND HOPE?|W] ASHLEY AND MIKE KNOW [JANUARY RENT|A] WILL BE SHORT. THEY SAY NOTHING. IT'S [LATE.|R] THE [LATE FEE|R] LANDS.", 0.35,
      t1='QUIET AND HOPE?', names='Ashley & Mike', strike=0.03, chain=at(s2, 'Ashley'), _illus=ILL,
      falls=[at(s2, 'will be short'), at(s2, 'They say'), at(s2, "It's late"), at(s2, 'The late')],
      labels=[['RENT WILL', 'BE SHORT'], ['THEY SAY', 'NOTHING'], ['RENT', 'IS LATE'], ['LATE', 'FEE']]),
    S('k_text', s3, "FREE STEP: IF JANUARY RENT WILL BE SHORT, [MESSAGE YOUR LANDLORD|G] BEFORE THE FIRST. ASK TO [SPLIT IT|A] INTO TWO PAYMENTS.", 0.6,
      title=['ASK BEFORE', 'THE FIRST.'], header='Landlord',
      msgs=[('me', "Hi, January rent will be short this month. Could I pay half on the 1st and the rest on the 15th?", at(s3, 'message'))],),
    end("Have you ever asked a landlord for more time? Yes or no.", d),
])

# ============================================================== Dec 23 (Wed)
d = D(2026, 12, 23)
# 16 ------------------------------------------------------------ 8:00 · gift returns: refund to the card
s1 = "After last Christmas, thirty-five percent of people who got gifts returned or exchanged one, or planned to. For Gen Z, fifty-three percent."
s2 = "A return is money back? Only if it goes back where it came from. Store credit gets spent. The card balance stays."
s3 = "Free step: when you return a gift you bought, ask for the refund to the card you paid with. Then let it pay down that card."
add('w3_16_gift_returns', d, '8:00',
    "35% returned or exchanged a gift last year. Make the refund pay down the card.",
    "After last Christmas, 35% of gift receivers returned or exchanged a gift or planned to; 53% of Gen Z (CivicScience, Jan 2026). "
    "A return only helps if the refund goes back to the card. Return or keep: which are you? #giftreturns #creditcards #holidays #personalfinance #theinfinitedominoeffect",
    ['CivicScience, Jan 7 2026 (35% of holiday gift receivers made or planned a return/exchange after the 2025 holidays; Gen Z 53%)'],
    ['CivicScience Jan 2026 article still shows 35% and 53% (this is about last season; it is labelled "after last Christmas")'],
    [
    S('k_gift', s1, "AFTER LAST CHRISTMAS, [35%|R] OF PEOPLE WHO GOT GIFTS [RETURNED OR EXCHANGED|A] ONE, OR PLANNED TO. FOR GEN Z, [53%.|R]", 0.25,
      big='35%', sub=['RETURNED OR EXCHANGED A GIFT', 'AFTER LAST CHRISTMAS'], lit=[1, 3], stamp='RETURN', stamp0=at(s1, 'returned'),
      seed=2, source='CivicScience, Jan 2026  ·  Gen Z: 53%'),
    S('k_note', s2, "[A RETURN IS MONEY BACK?|W] ONLY IF IT GOES BACK WHERE IT CAME FROM. [STORE CREDIT|A] GETS SPENT. THE [CARD BALANCE|R] STAYS.", 0.3,
      q=['A return is', 'money back.'], a=['Store credit gets spent.', 'The card balance', 'stays.'], ahead='THE CATCH', a_col='R',
      strike=0.05, reveal=at(s2, 'Store credit')),
    S('k_list', s3, "FREE STEP: WHEN YOU RETURN A GIFT YOU BOUGHT, ASK FOR THE REFUND [TO THE CARD|A] YOU PAID WITH. THEN LET IT [PAY DOWN THAT CARD.|G]", 0.35,
      style='legal', title=['BACK TO', 'THE CARD.'], head='AT THE RETURN DESK',
      items=[['"Refund to the card', 'I paid with."'], ['Let it pay down', 'that card.']], at=[at(s3, 'ask'), at(s3, 'Then')]),
    end("Return or keep: which are you?", d),
], note='Gift returns. CivicScience figure is about the 2025 season (published Jan 2026) and is labelled "after last Christmas".')

# 17 ------------------------------------------------------------ 12:30 · know your December card total before the statement
s1 = "One in four holiday card users expect a bill they can't pay in full and on time."
s2 = "Wait for the statement? By then it's a surprise. Know the number before the bill does."
s3 = "Free step: open your card app tonight and add up every December charge. Write the total down. That's January's number."
add('w3_17_december_total', d, '12:30',
    "1 in 4 holiday card users expect a bill they can't pay in full. Know yours first.",
    "1 in 4 credit card users expect holiday bills they can't pay in full and on time (NerdWallet/Harris Poll). "
    "Add up December's charges tonight, before the statement does it for you. Do you know your December card total? Yes or no. "
    "#creditcards #holidaydebt #budgeting #personalfinance #theinfinitedominoeffect",
    ["NerdWallet / Harris Poll, fielded Sept 8-10 2026 (25% of credit card users expect they won't pay in full and on time)"],
    ['NerdWallet 2026 Holiday Spending Report still shows 1 in 4 (25%) of card users'],
    [
    S('k_grid', s1, "[1 IN 4|R] HOLIDAY CARD USERS EXPECT A BILL THEY [CAN'T PAY IN FULL|R] AND ON TIME.", 0.25,
      big='1 IN 4', sub=["EXPECT A HOLIDAY BILL THEY", "CAN'T PAY IN FULL AND ON TIME"], lit=25, seed=8,
      foot='EACH DOMINO = 1 IN 100 CARD USERS', source=NW),
    S('k_note', s2, "[WAIT FOR THE STATEMENT?|W] BY THEN IT'S A [SURPRISE.|R] KNOW THE NUMBER [BEFORE THE BILL DOES.|G]", 0.3,
      q=['Wait for the', 'statement.'], a=['Know the number', 'before the bill does.'], ahead='THE REAL MOVE', a_col='G',
      strike=0.05, reveal=at(s2, 'Know')),
    S('k_list', s3, "FREE STEP: OPEN YOUR CARD APP TONIGHT AND ADD UP [EVERY DECEMBER CHARGE.|A] WRITE THE TOTAL DOWN. THAT'S [JANUARY'S NUMBER.|G]", 0.35,
      style='index', title=["JANUARY'S", 'NUMBER.'], head='TONIGHT',
      items=[['Add up every', 'December charge.'], ['Write the', 'total down.']], at=[at(s3, 'add'), at(s3, 'Write')]),
    end("Do you know your December card total? Yes or no.", d),
])

# 18 ------------------------------------------------------------ 18:30 · Marcus & Tia: New Year's Eve on the card
s1 = "Thirty-eight percent of Americans are still paying for last holiday season. And New Year's Eve is next week."
s2 = "One night out? Marcus and Tia put New Year's Eve on the card. January statement. Minimums. Next December, still paying."
s3 = "Free step: pick your New Year's Eve number now. Take it out in cash. When it's gone, the night is paid for."
add('w3_18_new_years_eve', d, '18:30',
    "38% are still paying for last holiday season. Pick a New Year's Eve number now.",
    "38% of Americans are still paying for last holiday season (The College Investor, Nov 2026). New Year's Eve is next week. "
    "Pick a number, take it in cash, and when it's gone the night is paid for. In or out this New Year's Eve? "
    "#newyearseve #holidaydebt #budgeting #personalfinance #theinfinitedominoeffect",
    ['The College Investor survey of 600 U.S. adults via Pollfish, Nov 8 2026, published Nov 11 2026 (38% still paying)'],
    ['College Investor holiday debt survey 2026 still shows 38%'],
    [
    S('k_tear', s1, "[38%|R] OF AMERICANS ARE STILL PAYING FOR [LAST HOLIDAY SEASON.|R] AND [NEW YEAR'S EVE|A] IS NEXT WEEK.", 0.35,
      title=['38% STILL PAYING', 'FOR LAST YEAR.'], title_col=[RED, INK], frm=30, to=31, tear=at(s1, 'And', -0.04),
      extra="NEW YEAR'S EVE", extra_col='A', source=CI),
    S('k_chain', s2, "[ONE NIGHT OUT?|W] MARCUS AND TIA PUT [NEW YEAR'S EVE|A] ON THE CARD. JANUARY STATEMENT. [MINIMUMS.|R] NEXT DECEMBER, [STILL PAYING.|R]", 0.35,
      t1='ONE NIGHT OUT?', names='Marcus & Tia', strike=0.03, chain=at(s2, 'Marcus'), _illus=ILL,
      falls=[at(s2, 'put'), at(s2, 'January'), at(s2, 'Minimums'), at(s2, 'Next December')],
      labels=[["NEW YEAR'S", 'EVE'], ['JANUARY', 'STATEMENT'], ['MINIMUM', 'PAYMENTS'], ['STILL PAYING', 'IN DECEMBER']]),
    S('k_env', s3, "FREE STEP: PICK YOUR [NEW YEAR'S EVE NUMBER|A] NOW. TAKE IT OUT IN CASH. WHEN IT'S GONE, [THE NIGHT IS PAID FOR.|G]", 0.35,
      title=['ONE NIGHT,', 'ONE NUMBER.'], label="NEW YEAR'S EVE: $___", write=at(s3, 'pick'),
      bills=[at(s3, 'Take'), at(s3, 'out'), at(s3, 'cash')], note_f=at(s3, 'When'), note_head='THE RULE', note=["When it's gone,", 'the night is paid.'],
      others=['rent']),
    end("In or out this New Year's Eve?", d),
], note='Tear-off calendar shows Dec 30 -> Dec 31 (NEW YEAR\'S EVE) as the "next week" marker.')

# ============================================================== Dec 24 (Thu) · Christmas Eve
d = D(2026, 12, 24)
# 19 ------------------------------------------------------------ 8:00 · Christmas Eve: a promise, not a purchase
s1 = "It's Christmas Eve. Seventy-seven percent of Americans changed how they buy gifts this year. You're not behind."
s2 = "Last minute means spend more? No. A gift doesn't have to come from a store."
s3 = "Free step: write a card with one promise. A dinner you'll cook, a drive, a day you'll show up. It costs nothing."
add('w3_19_eve_promise', d, '8:00',
    "Christmas Eve, and 77% changed how they buy gifts. A promise counts as a gift.",
    "It's Christmas Eve. 77% are changing how they buy gifts this year (The Penny Hoarder). You're not behind. "
    "Write a card with one promise: a dinner, a drive, a day you'll show up. What's the best gift you got that cost nothing? "
    "#christmaseve #giftideas #holidaybudget #personalfinance #theinfinitedominoeffect",
    ['The Penny Hoarder, State of Holiday Spending 2026, published Nov 26 2026 (77% changing gift-buying)'],
    ['Penny Hoarder 2026 State of Holiday Spending report still shows 77%'],
    [
    S('k_tear', s1, "IT'S [CHRISTMAS EVE.|G] [77%|G] OF AMERICANS CHANGED HOW THEY BUY GIFTS THIS YEAR. [YOU'RE NOT BEHIND.|G]", 0.35,
      title=['77% CHANGED HOW', 'THEY BUY GIFTS.'], title_col=[GREEN, INK], frm=23, to=24, tear=0.02,
      extra='CHRISTMAS EVE', extra_col='G', source=PH),
    S('k_note', s2, "[LAST MINUTE MEANS SPEND MORE?|W] NO. A GIFT DOESN'T HAVE TO COME [FROM A STORE.|G]", 0.3,
      q=['Last minute.', 'Spend more.'], a=["A gift doesn't have", 'to come from', 'a store.'], ahead='TRY THIS', a_col='G',
      strike=at(s2, 'No.'), reveal=at(s2, 'A gift')),
    S('k_list', s3, "FREE STEP: WRITE A CARD WITH [ONE PROMISE.|A] A DINNER YOU'LL COOK, A DRIVE, A DAY YOU'LL SHOW UP. [IT COSTS NOTHING.|G]", 0.35,
      style='legal', title=['ONE PROMISE.'], head='INSIDE THE CARD',
      items=[["A dinner you'll cook."], ['A drive.'], ["A day you'll show up."]], at=[at(s3, 'A dinner'), at(s3, 'a drive'), at(s3, "a day")]),
    end("What's the best gift you ever got that cost nothing?", d),
])

# 20 ------------------------------------------------------------ 12:30 · it's out: who it's for (a heavy year), gentle
s1 = "If this year was heavy, you weren't alone. Forty-three percent of Americans can't cover a thousand-dollar emergency."
s2 = "Don't bring it up at Christmas? Carrying it alone is how the next domino falls. I wrote my book because I've been there too."
s3 = "Free step: this week, tell one person one money thing you're carrying. Just one."
add('w3_20_eve_not_alone', d, '12:30',
    "If this year was heavy, you weren't alone. 43% can't cover $1,000.",
    "If this year was heavy, you weren't alone: 43% can't cover a $1,000 emergency (U.S. News). I wrote The Infinite Domino Effect because I've been there too. "
    "Out now, link in bio. Who's one person you can talk money with? No names. #youarenotalone #christmaseve #newbook #personalfinance #theinfinitedominoeffect",
    ['U.S. News survey, Jan 2026 (43% can\'t cover $1,000)'],
    ['Book is live and the link in bio works'],
    [
    S('k_flip', s1, "IF THIS YEAR WAS HEAVY, [YOU WEREN'T ALONE.|B] [43%|R] OF AMERICANS CAN'T COVER A [$1,000|R] EMERGENCY.", 0.3,
      mode='single', title=["YOU WEREN'T", 'ALONE.'], title_col=[INK, (0.15, 0.36, 0.64)], label="CAN'T COVER A $1,000 EMERGENCY", value='43%',
      sub=['OF AMERICANS'], source='U.S. News survey, Jan 2026'),
    S('k_note', s2, "[DON'T BRING IT UP AT CHRISTMAS?|W] CARRYING IT ALONE IS HOW THE [NEXT DOMINO|R] FALLS. I WROTE MY BOOK BECAUSE [I'VE BEEN THERE TOO.|B]", 0.35,
      qhead='WHAT WE TELL OURSELVES', q=["Don't bring it up", 'at Christmas.'], a=["I've been there", 'too.'], ahead='WHY I WROTE THE BOOK', a_col='B',
      strike=0.05, reveal=at(s2, 'I wrote')),
    S('k_text', s3, "FREE STEP: THIS WEEK, TELL [ONE PERSON|G] ONE MONEY THING YOU'RE CARRYING. [JUST ONE.|A]", 0.7,
      title=['TELL ONE', 'PERSON.'], header='Someone you trust',
      msgs=[('me', "After Christmas, can we talk about money stuff? Nothing big. I just don't want to carry it alone.", at(s3, 'tell'))],),
    end("Who's one person you can talk money with? No names.", d),
], note='Post-launch "who it\'s for" (3 of 3), kept gentle for Christmas Eve.')

# 21 ------------------------------------------------------------ 18:30 · Christmas Eve night: one envelope for receipts
s1 = "Tonight the shopping stops. The average planned gift budget this year: eight hundred seventy-nine dollars."
s2 = "Look at it in January? Look on the twenty-sixth instead, while the receipts are still in your hands."
s3 = "Free step: tonight, put every receipt in one envelope marked December. On the twenty-sixth, add them up once."
add('w3_21_eve_receipts', d, '18:30',
    "The average gift budget this year: $879. Tonight, one envelope for every receipt.",
    "The average planned gift budget this year was $879 (NerdWallet/Harris Poll). Tonight, every receipt in one envelope marked December. "
    "On the 26th, add them up once. Did you stay under your gift budget? Yes or no. #christmaseve #giftbudget #budgeting #personalfinance #theinfinitedominoeffect",
    ['NerdWallet / Harris Poll, fielded Sept 8-10 2026 (gift budget $879)'],
    ['NerdWallet 2026 Holiday Spending Report still shows $879'],
    [
    S('k_flip', s1, "TONIGHT THE SHOPPING STOPS. THE AVERAGE PLANNED [GIFT BUDGET|A] THIS YEAR: [$879.|A]", 0.3,
      mode='single', title=['THE SHOPPING', 'STOPS.'], title_col=[INK, (0.15, 0.49, 0.29)], label='AVERAGE PLANNED GIFT BUDGET, 2026',
      value='$879', sub=['THE NUMBER TO CHECK ON DEC 26'], source=NW),
    S('k_note', s2, "[LOOK AT IT IN JANUARY?|W] LOOK ON [THE 26TH|G] INSTEAD, WHILE THE RECEIPTS ARE STILL [IN YOUR HANDS.|A]", 0.3,
      q=['Look at it', 'in January.'], a=['Look on the 26th.', 'Receipts in hand.'], ahead='THE REAL MOVE', a_col='G',
      strike=0.05, reveal=at(s2, 'Look on')),
    S('k_list', s3, "FREE STEP: TONIGHT, PUT [EVERY RECEIPT|A] IN ONE ENVELOPE MARKED DECEMBER. ON THE 26TH, [ADD THEM UP ONCE.|G]", 0.35,
      style='notepad', title=['ONE', 'ENVELOPE.'], head='TONIGHT',
      items=[['Every receipt in', 'one envelope.'], ['Dec 26:', 'add them up once.']], at=[at(s3, 'put'), at(s3, 'On the')]),
    end("Did you stay under your gift budget? Yes or no.", d),
])

# ============================================================== Dec 25 (Fri) · Christmas Day: warm, brief, no spending pressure
d = D(2026, 12, 25)
# 22 ------------------------------------------------------------ 8:00 · Merry Christmas
s1 = "Merry Christmas. Fifty-three percent felt pressure to overspend on gifts this year. If you felt it too, today it can stop."
s2 = "Bigger gifts, more love? No. The people around the table are what counts."
s3 = "Free step: leave the shopping apps closed today. Rest. The plan can wait until tomorrow."
add('w3_22_merry_christmas', d, '8:00',
    "Merry Christmas. If you felt the pressure to overspend, today it can stop.",
    "Merry Christmas. 53% felt pressure to overspend on gifts this year (The Penny Hoarder). If you felt it too, today it can stop. "
    "Leave the shopping apps closed and rest. What was the best free part of your Christmas? #merrychristmas #christmas #holidays #youarenotalone #theinfinitedominoeffect",
    ['The Penny Hoarder, State of Holiday Spending 2026, published Nov 26 2026 (53% feel pressure to overspend)'],
    ['Penny Hoarder 2026 State of Holiday Spending report still shows 53%'],
    [
    S('k_tear', s1, "[MERRY CHRISTMAS.|G] [53%|R] FELT PRESSURE TO OVERSPEND ON GIFTS THIS YEAR. IF YOU FELT IT TOO, [TODAY IT CAN STOP.|G]", 0.35,
      title=['53% FELT THE', 'PRESSURE.'], title_col=[RED, INK], frm=24, to=25, tear=0.02,
      extra0='CHRISTMAS EVE', extra='MERRY CHRISTMAS', extra_col='G', source=PH),
    S('k_note', s2, "[BIGGER GIFTS, MORE LOVE?|W] NO. [THE PEOPLE AROUND THE TABLE|G] ARE WHAT COUNTS.", 0.5,
      qhead='WHAT THE ADS SAY', q=['Bigger gifts,', 'more love.'], a=['The people', 'around the table.'], ahead='WHAT COUNTS', a_col='G',
      strike=at(s2, 'No.'), reveal=at(s2, 'The people')),
    S('k_list', s3, "FREE STEP: LEAVE THE [SHOPPING APPS|A] CLOSED TODAY. [REST.|G] THE PLAN CAN WAIT UNTIL TOMORROW.", 0.5,
      style='notepad', title=['TODAY:', 'REST.'], head='CHRISTMAS DAY',
      items=[['Shopping apps', 'stay closed.'], ['The plan can wait', 'until tomorrow.']], at=[at(s3, 'leave'), at(s3, 'The plan')]),
    end("What was the best free part of your Christmas?", d, xmas=True),
], note='Christmas Day: warm and brief. Closing line is "Merry Christmas, from my table to yours." (no "link in bio" spoken; the card still reads OUT NOW).')

# 23 ------------------------------------------------------------ 12:30 · gift cards: write the amount on the back
s1 = "Merry Christmas. Seventy-four percent of holiday spenders planned to use a credit card this season. Gift cards can lighten that bill."
s2 = "Spend them on extras? Use them on things you'd buy anyway, and send the cash you save to the card."
s3 = "Free step: write the amount on the back of each gift card, and keep them all in one place."
add('w3_23_gift_cards', d, '12:30',
    "Got gift cards today? Use them on what you'd buy anyway. Pay the card with the rest.",
    "Merry Christmas. 74% of holiday spenders planned to use a credit card (NerdWallet/Harris Poll). Gift cards can lighten that bill: "
    "use them on things you'd buy anyway, and send the cash you save to the card. Did you get any gift cards this year? #giftcards #christmas #creditcards #personalfinance #theinfinitedominoeffect",
    [NWS], [NWV],
    [
    S('k_gift', s1, "[MERRY CHRISTMAS.|G] [74%|R] OF HOLIDAY SPENDERS PLANNED TO USE A [CREDIT CARD|R] THIS SEASON. [GIFT CARDS|G] CAN LIGHTEN THAT BILL.", 0.25,
      big='74%', sub=['PLANNED TO USE A CREDIT CARD', 'THIS HOLIDAY SEASON'], lit=[0, 2, 3], stamp='ON THE CARD', stamp0=at(s1, 'Seventy-four'),
      seed=3, source=NW),
    S('k_note', s2, "[SPEND THEM ON EXTRAS?|W] USE THEM ON THINGS [YOU'D BUY ANYWAY,|A] AND SEND THE CASH YOU SAVE [TO THE CARD.|G]", 0.3,
      q=['Spend them', 'on extras.'], a=["Things you'd buy", 'anyway. The cash', 'goes to the card.'], ahead='THE QUIET MOVE', a_col='G',
      strike=0.05, reveal=at(s2, 'Use them')),
    S('k_list', s3, "FREE STEP: WRITE [THE AMOUNT|A] ON THE BACK OF EACH GIFT CARD, AND KEEP THEM ALL [IN ONE PLACE.|G]", 0.5,
      style='index', title=['WRITE IT ON', 'THE BACK.'], head='GIFT CARDS',
      items=[['Amount on the back', 'of each one.'], ['All in one place.']], at=[at(s3, 'write'), at(s3, 'and keep')]),
    end("Did you get any gift cards this year? Yes or no.", d, xmas=True),
], note='Christmas Day: no spending pressure; the step is about cards already received.')

# 24 ------------------------------------------------------------ 18:30 · one week left in the year: one move
s1 = "One week left in twenty twenty-six. Thirty-five percent returned a gift last year. Fifty-three percent have a budget. Electric heat bills: up four percent."
s2 = "Fix everything by January? No. One domino at a time."
s3 = "Free step: pick one move for this week. The receipt envelope, the FSA check, or your January bill list."
add('w3_24_one_week_left', d, '18:30',
    "One week left in 2026. Don't fix everything. Pick one domino.",
    "35% returned or exchanged a gift last year (CivicScience). 53% have a 2026 budget (YouGov). Electric heat bills expected +4% (EIA). "
    "No need to fix everything by January. One domino at a time. Which one move will you make before 2027? "
    "#newyear #budgeting #personalfinance #youarenotalone #theinfinitedominoeffect",
    ['CivicScience, Jan 7 2026 (35%)', 'YouGov, Mar 2 2026 (53% have a 2026 budget)', 'EIA, Oct 7 2026 (+4% electricity bills, electric-heated homes)'],
    ['CivicScience, YouGov and EIA figures unchanged'],
    [
    S('k_flip', s1, "ONE WEEK LEFT IN 2026. [35%|A] RETURNED A GIFT LAST YEAR. [53%|G] HAVE A BUDGET. ELECTRIC HEAT BILLS: [UP 4%.|R]", 0.35,
      mode='rows', title=['ONE WEEK', 'LEFT.'], title_col=[INK, GREEN],
      rows=[('RETURNED A GIFT LAST YEAR', '35%'), ('HAVE A 2026 BUDGET', '53%'), ('ELECTRIC HEAT BILLS', '+4%')],
      marks=[at(s1, 'Thirty-five'), at(s1, 'Fifty-three'), at(s1, 'Electric')], source='CivicScience, Jan 2026  ·  YouGov, 2026  ·  EIA, Oct 2026'),
    S('k_note', s2, "[FIX EVERYTHING BY JANUARY?|W] NO. [ONE DOMINO AT A TIME.|G]", 0.5,
      q=['Fix everything', 'by January.'], a=['One domino', 'at a time.'], ahead='THE REAL MOVE', a_col='G',
      strike=at(s2, 'No.'), reveal=at(s2, 'One domino')),
    S('k_list', s3, "FREE STEP: PICK [ONE MOVE|A] FOR THIS WEEK. THE RECEIPT ENVELOPE, THE FSA CHECK, OR YOUR [JANUARY BILL LIST.|G]", 0.4,
      style='legal', title=['ONE MOVE.'], head='THIS WEEK, PICK ONE',
      items=[['The receipt envelope.'], ['The FSA check.'], ['The January bill list.']],
      at=[at(s3, 'The receipt'), at(s3, 'the FSA'), at(s3, 'or your')]),
    end("Which one move will you make before 2027?", d, xmas=True),
], note='Christmas evening: gentle week recap, ends with the warm closing line.')


# ---------------------------------------------------------------- final titles/captions (<= 80 / <= 300 chars, <= 5 hashtags)
_FINAL = {
    'w3_01_last_weekend': (None,
        "Last weekend before Christmas, and 74% of holiday spenders will use a credit card (NerdWallet/Harris Poll). "
        "Count what's left in your gift total, then shop with that number. How many gifts are still on your list? "
        "#holidayshopping #christmas #budgeting #personalfinance #theinfinitedominoeffect"),
    'w3_02_who_its_for': (None,
        "The Infinite Domino Effect is out now, link in bio. It's for the 63% living paycheck to paycheck (CNBC/SurveyMonkey). "
        "I've been there too. Which bill would tip the rest in your house? #newbook #paychecktopaycheck #personalfinance #youarenotalone #theinfinitedominoeffect"),
    'w3_03_ask_paycheck_days': (None,
        "A question we ask every video: how many days does your paycheck last? 63% live paycheck to paycheck (CNBC/SurveyMonkey). "
        "The gap before payday is where the card comes out. Yours? Just the number. #paychecktopaycheck #budgeting #personalfinance #moneytips #theinfinitedominoeffect"),
    'w3_05_ask_apr': (None,
        "A question we ask every video: do you know your APR? Americans owe $1.29T on cards (NY Fed, Q3 2026). "
        "Find it, write it down, ask for lower. Do you know your APR? Type it. #creditcards #APR #debtfree #personalfinance #theinfinitedominoeffect"),
    'w3_06_car_cold': (None,
        "31% have put transportation on a credit card (CNBC/SurveyMonkey), and 43% can't cover a $1,000 emergency (U.S. News). "
        "Last repair bill / 12 = your monthly car fund. When did your car last surprise you? #carrepair #winter #creditcards #personalfinance #theinfinitedominoeffect"),
    'w3_07_january_stack': (None,
        "74% of holiday spenders will use a credit card (NerdWallet/Harris Poll). Those statements land in January with rent and heat. "
        "List every bill due Jan 1-15. Which January bill worries you most? #januarybills #creditcards #budgeting #personalfinance #theinfinitedominoeffect"),
    'w3_08_for_the_39': (None,
        "39% of Americans have used a credit card for groceries or essentials (CNBC/SurveyMonkey). That's a gap, not a character flaw. "
        "Out now, link in bio. Card, cash, or debit for groceries this week? #groceries #creditcards #newbook #personalfinance #theinfinitedominoeffect"),
    'w3_09_ask_first_domino': (None,
        "A question we ask every video: what's the first domino in your house? 44% had trouble affording a basic necessity (Pew). "
        "Check your last 3 card statements: the first bill on the card is it. What's yours? #debt #creditcards #personalfinance #youarenotalone #theinfinitedominoeffect"),
    'w3_10_shortest_day': (None,
        "Dec 21 is the winter solstice. EIA expects bills up 4% this winter for homes with electric heat (over 40% of homes). "
        "Find last January's bill: that's your number. Electric heat or gas at your place? #wintersolstice #heatingbill #utilities #personalfinance #theinfinitedominoeffect"),
    'w3_12_medical_january': ("About 1 in 4 have medical debt. Before a medical bill goes on a card, ask this.",
        "26.6% of Americans have medical debt (Urban Institute); 51% of them skipped care over cost (KFF). Before it goes on a card, "
        "ask for an itemized bill and about financial assistance. Has a medical bill gone on your card? #medicaldebt #healthcare #personalfinance #theinfinitedominoeffect"),
    'w3_17_december_total': ("1 in 4 holiday card users expect a bill they can't pay in full. Know yours.",
        "1 in 4 card users expect holiday bills they can't pay in full and on time (NerdWallet/Harris Poll). Add up December's charges tonight. "
        "Do you know your December card total? Yes or no. #creditcards #holidaydebt #budgeting #personalfinance #theinfinitedominoeffect"),
    'w3_18_new_years_eve': (None,
        "38% are still paying for last holiday season (The College Investor, Nov 2026). New Year's Eve is next week: pick a number, take it in cash. "
        "In or out this New Year's Eve? #newyearseve #holidaydebt #budgeting #personalfinance #theinfinitedominoeffect"),
    'w3_19_eve_promise': (None,
        "Christmas Eve. 77% are changing how they buy gifts this year (The Penny Hoarder). You're not behind. Write one promise in a card. "
        "What's the best gift you got that cost nothing? #christmaseve #giftideas #holidaybudget #personalfinance #theinfinitedominoeffect"),
    'w3_20_eve_not_alone': (None,
        "If this year was heavy, you weren't alone: 43% can't cover a $1,000 emergency (U.S. News). I wrote The Infinite Domino Effect because I've been there too. "
        "Who's one person you can talk money with? No names. #youarenotalone #christmaseve #newbook #theinfinitedominoeffect"),
    'w3_21_eve_receipts': ("The average gift budget this year: $879. Tonight, one envelope for receipts.", None),
    'w3_23_gift_cards': ("Got gift cards today? Use them on what you'd buy anyway. Cash goes to the card.",
        "Merry Christmas. 74% of holiday spenders planned to use a credit card (NerdWallet/Harris Poll). Use gift cards on things you'd buy anyway, "
        "and send the cash you save to the card. Get any gift cards? #giftcards #christmas #creditcards #personalfinance #theinfinitedominoeffect"),
    'w3_24_one_week_left': (None,
        "35% returned or exchanged a gift last year (CivicScience). 53% have a 2026 budget (YouGov). Electric heat bills +4% (EIA). "
        "One domino at a time. Which one move will you make before 2027? #newyear #budgeting #personalfinance #youarenotalone #theinfinitedominoeffect"),
}
for _k, (_t, _c) in _FINAL.items():
    if _t: META[_k]['title'] = _t
    if _c: META[_k]['caption'] = _c
