"""16 trend videos, blueprint style. Four steps: stakes -> big question -> head fake -> re-hook (+ book)."""
import datetime
D = datetime.date

def END(date, pad=1.8):
    if date >= D(2026, 12, 15):
        return dict(type='book', say='The Infinite Domino Effect, by Samuel Spera. Out now.', cap='THE INFINITE DOMINO EFFECT. OUT [NOW.|B]', pad=pad)
    if date == D(2026, 12, 14):
        return dict(type='book', say='The Infinite Domino Effect, by Samuel Spera. Out tomorrow, December fifteenth.',
                    cap='THE INFINITE DOMINO EFFECT. OUT [TOMORROW.|B]', pad=pad)
    return dict(type='book', say='The Infinite Domino Effect, by Samuel Spera. Out December fifteenth.', cap='THE INFINITE DOMINO EFFECT. OUT [DEC 15.|B]', pad=pad)

V = {}

# 1 -------------------------------------------------------------- holiday guilt tax
d = D(2026, 12, 3)
V['bp_01_guilt_gifts'] = (d, [
    dict(type='crowd', say="Thirty-eight percent of Gen Z plan to buy holiday gifts for people they don't even like.",
         cap="[38%|B] OF GEN Z WILL BUY GIFTS FOR PEOPLE THEY DON'T EVEN LIKE.", pad=1.0,
         P=dict(lit=38, label='BUYING GIFTS OUT OF OBLIGATION', source='Beyond Finance / Talker Research, Oct 2026, Gen Z who celebrate a winter holiday')),
    dict(type='icon', say="Nearly half of them will spend two hundred dollars or more doing it.",
         cap="NEARLY HALF WILL SPEND [$200 OR MORE.|R]", pad=0.8,
         P=dict(icon='gift', callouts=[('COWORKER', 'W'), ('IN-LAWS', 'W'), ('GIFT SWAP', 'W'), ('$200+', 'R')], source='Same survey')),
    dict(type='ledger', say="Here's what that does to a December that only had a little room.",
         cap="HERE'S WHAT THAT DOES TO A DECEMBER WITH [LITTLE ROOM.|A]", pad=2.6,
         P=dict(title='DECEMBER', rows=[('LEFT AFTER BILLS', 300), ('FAMILY GIFTS', -180), ('COWORKER GIFT', -60), ('GIFT SWAP', -50), ('IN-LAWS', -70)], stamp='ON THE CARD')),
    dict(type='stamp', say="So why do it? Is it just bad with money?", cap="SO WHY DO IT? JUST [BAD WITH MONEY?|R]", pad=0.5,
         P=dict(q='BAD WITH MONEY?', s='IT\'S BELONGING', icon='gift', s_col='B')),
    dict(type='chain', say="No. Saying no costs something too. And every gift on a card sets up the next domino.",
         cap="SAYING NO COSTS SOMETHING TOO. EVERY GIFT ON A CARD SETS UP THE [NEXT DOMINO.|B]", pad=1.4,
         P=dict(labels=['GUILT GIFT', 'ON THE CARD', 'JANUARY BILL', 'SHORT ON RENT', 'MORE DEBT'])),
    dict(type='break', say="Chapter four calls it being human in a budget with no room.",
         cap="CHAPTER 4: BEING HUMAN IN A BUDGET WITH [NO ROOM.|B]", pad=1.0,
         P=dict(labels=['GUILT GIFT', 'ON THE CARD', 'JANUARY BILL', 'SHORT ON RENT', 'MORE DEBT'], idx=1, label='CHAPTER 4')),
    END(d)])

# 2 -------------------------------------------------------------- skipping rent for the holidays
d = D(2026, 12, 5)
V['bp_02_skip_rent'] = (d, [
    dict(type='crowd', say="Forty-six percent of Gen Z have delayed or skipped a rent or mortgage payment to afford the holidays.",
         cap="[46%|R] OF GEN Z HAVE DELAYED OR SKIPPED RENT TO AFFORD THE HOLIDAYS.", pad=1.0,
         P=dict(lit=46, litcol='R', label='DELAYED OR SKIPPED HOUSING', source='Accredited Debt Relief survey, Oct 2026')),
    dict(type='bars', say="Millennials, twenty-eight percent. Gen X, fourteen. Boomers, three.",
         cap="MILLENNIALS [28%.|R] GEN X [14%.|R] BOOMERS [3%.|R]", pad=1.2,
         P=dict(title='DELAYED OR SKIPPED RENT FOR THE HOLIDAYS', bars=[('GEN Z', 46, 'R'), ('MILLENNIALS', 28, 'R'), ('GEN X', 14, 'W'), ('BOOMERS', 3, 'W')], max=50, source='Accredited Debt Relief survey, Oct 2026')),
    dict(type='ledger', say="It looks like a choice about gifts. Watch the first week of the month.",
         cap="IT LOOKS LIKE A CHOICE ABOUT GIFTS. WATCH THE [FIRST WEEK.|A]", pad=2.6,
         P=dict(title='WEEK ONE, JANUARY', rows=[('PAYCHECK', 950), ('RENT DUE', -1200), ('GIFTS ON CARD (MIN.)', -40), ('GAS', -45)], bal_label='AFTER WEEK ONE', stamp='SHORT')),
    dict(type='stamp', say="Bad priorities? Not really. It's a timing problem.",
         cap="BAD PRIORITIES? NOT REALLY. IT'S A [TIMING PROBLEM.|B]", pad=0.5,
         P=dict(q='BAD PRIORITIES?', s='TIMING PROBLEM', icon='calendar', s_col='B')),
    dict(type='chain', say="Chapter six shows a budget can work for the month and still fail on the first Friday.",
         cap="CHAPTER 6: A BUDGET CAN WORK FOR THE MONTH AND FAIL ON THE [FIRST FRIDAY.|R]", pad=1.4,
         P=dict(labels=['GIFTS', 'RENT LATE', 'LATE FEE', 'CARD BALANCE', 'NEXT MONTH SHORT'])),
    dict(type='icon', say="And the research it walks through shows eviction orders cut people's earnings and access to credit within two years.",
         cap="EVICTION ORDERS CUT [EARNINGS|R] AND [CREDIT|R] WITHIN TWO YEARS.", pad=1.0,
         P=dict(icon='house', callouts=[('EARNINGS', 'R'), ('CREDIT', 'R')], source='Collinson et al., Cook County & New York City, as cited in the book')),
    END(d)])

# 3 -------------------------------------------------------------- chip-in christmas dinner
d = D(2026, 12, 9)
V['bp_03_chip_in_dinner'] = (d, [
    dict(type='icon', say="Is it cringe to ask your guests for twenty dollars at Christmas dinner?",
         cap="IS IT CRINGE TO CHARGE GUESTS [$20|A] FOR CHRISTMAS DINNER?", pad=1.0,
         P=dict(icon='table', callouts=[('$20 EACH?', 'A')])),
    dict(type='crowd', say="Half of Americans say grocery prices are making holiday hosting more stressful.",
         cap="[HALF|B] SAY GROCERY PRICES MAKE HOSTING MORE STRESSFUL.", pad=0.9,
         P=dict(lit=50, label='HOSTING FEELS MORE STRESSFUL', source='Omnisend survey of 1,000 U.S. consumers, Sept 2026')),
    dict(type='ledger', say="One couple priced their Christmas dinner at about four hundred dollars.",
         cap="ONE COUPLE PRICED THEIR DINNER AT ABOUT [$400.|R]", pad=2.4,
         P=dict(title='CHRISTMAS DINNER', tag='ILLUSTRATIVE SPLIT', rows=[('MAIN', -150), ('SIDES', -90), ('DRINKS', -80), ('DESSERT', -40), ('DECOR', -40)], bal_label='TOTAL', last_red=False)),
    dict(type='stamp', say="So who's supposed to carry the cost of being together? A cheap host?",
         cap="WHO CARRIES THE COST OF BEING TOGETHER? A [CHEAP HOST?|R]", pad=0.5,
         P=dict(q='CHEAP HOST?', s='STRETCHED HOST', icon='table', s_col='A')),
    dict(type='chain', say="When one household can't absorb the cost, the gathering shrinks. Then it skips a year.",
         cap="WHEN ONE HOUSEHOLD CAN'T ABSORB IT, THE GATHERING [SHRINKS.|R]", pad=1.4,
         P=dict(labels=['GROCERIES UP', 'HOSTING COST', 'SPLIT OR SKIP', 'SMALLER TABLE', 'NEXT YEAR?'])),
    dict(type='break', say="Chapter one: a life can get smaller while every bill is paid. Would you pay the twenty? Tell me below.",
         cap="A LIFE CAN GET [SMALLER|R] WHILE EVERY BILL IS PAID. WOULD YOU PAY THE $20?", pad=1.0,
         P=dict(labels=['GROCERIES UP', 'HOSTING COST', 'SPLIT OR SKIP', 'SMALLER TABLE', 'NEXT YEAR?'], idx=2, label='CHAPTER 1')),
    END(d)])

# 4 -------------------------------------------------------------- toy tariffs
d = D(2026, 12, 7)
V['bp_04_toy_aisle'] = (d, [
    dict(type='counter', say="Toy prices are up six point six percent in a year.",
         cap="TOY PRICES ARE UP [6.6%|R] IN A YEAR.", pad=1.0,
         P=dict(frm=0, to=6.6, dec=1, pre='+', suf='%', col='R', icon='tag', top='TOYS, 12 MONTHS', bottom='FASTER THAN MOST OF THE CPI', source='BLS CPI, September 2026, via Reuters')),
    dict(type='icon', say="That twenty-dollar gift on the list? It rings up closer to thirty.",
         cap="THE [$20|W] GIFT RINGS UP CLOSER TO [$30.|R]", pad=0.8,
         P=dict(icon='gift', callouts=[('LIST: $20', 'W'), ('REGISTER: ~$30', 'R')], source='ConsumerAffairs, holiday 2026 toy-aisle report')),
    dict(type='flow', say="So who actually pays a tariff? The importer pays it at the border. Then it can be passed along.",
         cap="WHO PAYS A TARIFF? THE IMPORTER AT THE BORDER. THEN IT CAN BE [PASSED ALONG.|A]", pad=1.0,
         P=dict(title='WHERE A TARIFF GOES', nodes=[('crate', 'BORDER', 'IMPORTER PAYS THE TAX', 'W'), ('store', 'SHELF PRICE', 'SOME COST CAN BE PASSED ON', 'A'), ('cart', 'YOUR CART', 'WHO ENDS UP BEARING IT VARIES', 'R')],
                  source='Chapter 14 explainer')),
    dict(type='stamp', say="Is a few dollars per gift really a big deal?", cap="IS A FEW DOLLARS PER GIFT REALLY A [BIG DEAL?|R]", pad=0.5,
         P=dict(q='JUST A FEW DOLLARS?', s='NOT AT ZERO', icon='tag')),
    dict(type='chain', say="Not if you're already at zero. Then it's the next domino.",
         cap="NOT IF YOU'RE ALREADY AT ZERO. THEN IT'S THE [NEXT DOMINO.|B]", pad=1.4,
         P=dict(labels=['TOY +6.6%', 'FEWER GIFTS', 'OR THE CARD', 'JANUARY BILL', 'FEBRUARY SHORT'])),
    dict(type='break', say="Chapter fourteen: when the cost of living rises faster than the room to live.",
         cap="CHAPTER 14: COSTS RISING FASTER THAN THE [ROOM TO LIVE.|B]", pad=1.0,
         P=dict(labels=['TOY +6.6%', 'FEWER GIFTS', 'OR THE CARD', 'JANUARY BILL', 'FEBRUARY SHORT'], idx=2, label='CHAPTER 14')),
    END(d)])

# 5 -------------------------------------------------------------- heat or eat
d = D(2026, 12, 4)
V['bp_05_heat_or_eat'] = (d, [
    dict(type='counter', say="Heating this winter is projected to cost the average household about one thousand and thirty dollars.",
         cap="HEATING THIS WINTER: ABOUT [$1,030|R] FOR THE AVERAGE HOUSEHOLD.", pad=0.9,
         P=dict(frm=948, to=1030, pre='$', col='R', icon='thermo', top='WINTER 2026–27 HEATING', bottom='$82 MORE THAN LAST WINTER', source='NEADA projection, via ConsumerAffairs')),
    dict(type='crowd', say="And about one in six households is already behind on utility bills.",
         cap="ABOUT [1 IN 6|R] HOUSEHOLDS ARE ALREADY BEHIND ON UTILITIES.", pad=0.9,
         P=dict(lit=17, litcol='R', counter=False, top='ABOUT 1 IN 6 HOUSEHOLDS', label='BEHIND ON UTILITY BILLS', source='NEADA, via ConsumerAffairs')),
    dict(type='house', say="So when it gets colder, what gets cut first? The heat, or the groceries?",
         cap="WHEN IT GETS COLDER, WHAT GETS CUT? THE [HEAT|R] OR THE [GROCERIES?|R]", pad=1.2,
         P=dict(heat=True, callouts=[('THERMOSTAT DOWN', 'B', (790, 990)), ('SMALLER CART', 'W', (400, 1100))])),
    dict(type='stamp', say="One bad winter?", cap="ONE [BAD WINTER?|R]", pad=0.4, P=dict(q='ONE BAD WINTER?', s='IT COMES BACK', icon='thermo')),
    dict(type='crowd', say="In a New York study the book cites, a quarter of adults had trouble paying energy bills in more than one year.",
         cap="A [QUARTER|R] HAD TROUBLE WITH ENERGY BILLS IN MORE THAN ONE YEAR.", pad=1.0,
         P=dict(lit=25, litcol='R', label='ENERGY-BILL TROUBLE, MORE THAN ONCE', source='Poverty Tracker (Columbia / Robin Hood), NYC adults 2016–2020, as cited in the book', seed=9)),
    dict(type='chain', say="Cold snap. Higher bill. Late fee. Card. That's the chain the book traces.",
         cap="COLD SNAP. HIGHER BILL. LATE FEE. CARD. THAT'S [THE CHAIN.|B]", pad=1.4,
         P=dict(labels=['COLD SNAP', 'HIGHER BILL', 'LATE FEE', 'ON THE CARD', 'SPRING SHORT'])),
    END(d)])

# 6 -------------------------------------------------------------- health insurance
d = D(2026, 12, 2)
V['bp_06_premiums'] = (d, [
    dict(type='bars', say="Marketplace health premiums jumped twenty-six percent this year. Next year, another thirteen.",
         cap="MARKETPLACE PREMIUMS: [+26%|R] THIS YEAR. [+13%|R] NEXT YEAR.", pad=1.0,
         P=dict(title='BENCHMARK SILVER PREMIUMS', bars=[('2026', 26, 'R'), ('2027', 13, 'R')], sign=True, max=30, source='KFF analysis, Oct 2026 (before subsidies)')),
    dict(type='counter', say="One example: a forty-year-old in Arizona earning sixty-five thousand goes from three hundred a month to five fifty-five.",
         cap="ONE EXAMPLE: [$300|W] A MONTH BECOMES [$555.|R]", pad=1.0,
         P=dict(frm=300, to=555, pre='$', suf='/mo', col='R', icon='health', top='2025 → 2027', bottom='40-YEAR-OLD, ARIZONA, $65,000', source='Washington Post analysis, via WJLA')),
    dict(type='ledger', say="So where does an extra two hundred fifty-five a month come from?",
         cap="WHERE DOES AN EXTRA [$255 A MONTH|R] COME FROM?", pad=2.2,
         P=dict(title='MONTHLY CASH FLOW', rows=[('LEFT AFTER BILLS', 200), ('PREMIUM INCREASE', -255)], stamp='SHORT')),
    dict(type='stamp', say="Just drop the coverage?", cap="JUST [DROP THE COVERAGE?|R]", pad=0.4, P=dict(q='JUST DROP COVERAGE?', s='NOT FREE', icon='health')),
    dict(type='chain', say="The book's point: insurance isn't money you can spend on gas. But losing it can leave you facing big bills later.",
         cap="INSURANCE ISN'T CASH. BUT LOSING IT CAN MEAN [BIG BILLS LATER.|R]", pad=1.4,
         P=dict(labels=['PREMIUM UP', 'DROP COVERAGE', 'ER VISIT', 'MEDICAL BILL', 'ON THE CARD'])),
    dict(type='break', say="Chapter sixteen asks what would actually give a household room to recover.",
         cap="CHAPTER 16: WHAT GIVES A HOUSEHOLD [ROOM TO RECOVER?|G]", pad=1.0,
         P=dict(labels=['PREMIUM UP', 'DROP COVERAGE', 'ER VISIT', 'MEDICAL BILL', 'ON THE CARD'], idx=1, label='CHAPTER 16')),
    END(d)])

# 7 -------------------------------------------------------------- hiding holiday spending
d = D(2026, 12, 11)
V['bp_07_hidden_spending'] = (d, [
    dict(type='crowd', say="Nearly a third of shoppers admit they've hidden holiday spending or debt from family or friends.",
         cap="NEARLY [1 IN 3|B] HAVE HIDDEN HOLIDAY SPENDING OR DEBT.", pad=1.0,
         P=dict(lit=31, counter=False, top='ABOUT 1 IN 3 SHOPPERS', label='HID HOLIDAY SPENDING OR DEBT', source='ConsumerAffairs survey of 1,000 Americans, 2025 holiday season')),
    dict(type='icon', say="The unopened statement. The second card. The I'll tell them after the holidays.",
         cap="THE UNOPENED STATEMENT. THE SECOND CARD. [\"AFTER THE HOLIDAYS.\"|A]", pad=0.8,
         P=dict(icon='envelope', callouts=[('UNOPENED', 'W'), ('SECOND CARD', 'A'), ('AFTER THE HOLIDAYS', 'R')])),
    dict(type='stamp', say="So why hide it from the people closest to you? Dishonest?",
         cap="WHY HIDE IT FROM THE PEOPLE CLOSEST TO YOU? [DISHONEST?|R]", pad=0.5,
         P=dict(q='DISHONEST?', s='UNDER PRESSURE', s_col='A')),
    dict(type='timeline', say="Usually it's not about lying. It's about not wanting to be the one who can't keep up, month after month.",
         cap="IT'S NOT ABOUT LYING. IT'S NOT WANTING TO BE THE ONE WHO [CAN'T KEEP UP.|B]", pad=1.0,
         P=dict(title='THE BALANCE NOBODY SEES', vals=[0.8, 0.6, 0.5, 0.4, 0.5, 0.3, 0.2, 0.1, 0.05, -0.2, -0.5, -0.8], line_label='WHAT YOU SAY OUT LOUD', label='HIDDEN BALANCE, ILLUSTRATIVE')),
    dict(type='chain', say="The book calls it the budget following you home. Into dinner. Into the relationship.",
         cap="THE BOOK CALLS IT THE BUDGET [FOLLOWING YOU HOME.|B]", pad=1.4,
         P=dict(labels=['HIDDEN BALANCE', 'INTEREST', 'STRESS', 'ARGUMENT', 'DISTANCE'])),
    dict(type='break', say="Chapter five. Have you ever hidden a balance? You don't have to answer out loud.",
         cap="CHAPTER 5. EVER HIDDEN A BALANCE? YOU DON'T HAVE TO [ANSWER OUT LOUD.|G]", pad=1.0,
         P=dict(labels=['HIDDEN BALANCE', 'INTEREST', 'STRESS', 'ARGUMENT', 'DISTANCE'], idx=2, label='CHAPTER 5')),
    END(d)])

# 8 -------------------------------------------------------------- 29% since 2020
d = D(2026, 12, 6)
V['bp_08_since_2020'] = (d, [
    dict(type='counter', say="What cost one thousand dollars in early twenty twenty costs about twelve hundred ninety today.",
         cap="WHAT COST [$1,000|W] IN EARLY 2020 COSTS ABOUT [$1,290|R] TODAY.", pad=1.0,
         P=dict(frm=1000, to=1290, pre='$', col='R', top='FEB 2020 → 2026', bottom='PRICES UP ABOUT 29%', source='BLS CPI inflation calculator, via Finder')),
    dict(type='bars', say="So did your paycheck grow twenty-nine percent?", cap="DID YOUR PAYCHECK GROW [29%?|R]", pad=0.9,
         P=dict(title='SINCE FEBRUARY 2020', bars=[('PRICES', 29, 'R'), ('YOUR PAY', None, 'B')], sign=True, max=35)),
    dict(type='stamp', say="Wages went up on average. So everyone's fine?", cap="WAGES ROSE ON AVERAGE. SO [EVERYONE'S FINE?|R]", pad=0.5,
         P=dict(q="EVERYONE'S FINE?", s='NOT ON AVERAGE', icon='calendar')),
    dict(type='bars', say="For lower-income renters, the money left after housing fell from four hundred ten dollars to two hundred ten.",
         cap="LOWER-INCOME RENTERS: LEFT AFTER HOUSING FELL FROM [$410|W] TO [$210.|R]", pad=1.0,
         P=dict(title='LEFT EACH MONTH AFTER HOUSING', unit='$', bars=[('2019', 410, 'W'), ('2024', 210, 'R')], max=450,
                source='Harvard JCHS, renters under $30,000, inflation-adjusted, as cited in the book')),
    dict(type='chain', say="The average isn't your kitchen table. Every dollar of that gap is the next domino.",
         cap="THE AVERAGE ISN'T YOUR [KITCHEN TABLE.|B]", pad=1.4,
         P=dict(labels=['PRICES +29%', 'PAY LAGS', 'LESS ROOM', 'CARD FILLS GAP', 'INTEREST'])),
    dict(type='break', say="Chapter fourteen: when the cost of living rises faster than room to live.",
         cap="CHAPTER 14: COSTS RISE FASTER THAN [ROOM TO LIVE.|B]", pad=1.0,
         P=dict(labels=['PRICES +29%', 'PAY LAGS', 'LESS ROOM', 'CARD FILLS GAP', 'INTEREST'], idx=2, label='CHAPTER 14')),
    END(d)])

# 9 -------------------------------------------------------------- moneymaxxing
d = D(2026, 12, 8)
V['bp_09_moneymaxxing'] = (d, [
    dict(type='chat', say="Moneymaxxing. High-yield savings. Reward points. Every subscription canceled. Every bill negotiated.",
         cap="[MONEYMAXXING:|B] HIGH-YIELD SAVINGS. POINTS. SUBS CANCELED. BILLS NEGOTIATED.", pad=0.8,
         P=dict(header='MONEYMAXXING CHECKLIST', msgs=[('me', 'Moved savings to high-yield. Done.'), ('me', 'Canceled 3 subscriptions. Done.'), ('me', 'Negotiated the phone bill. Done.'), ('me', 'Cash-back on everything. Done.')])),
    dict(type='ledger', say="Ashley and Mike did all of it. Here's what it found.",
         cap="ASHLEY AND MIKE DID ALL OF IT. HERE'S WHAT IT [FOUND.|G]", pad=2.4,
         P=dict(title='MONEYMAXXED (PER MONTH)', rows=[('SUBSCRIPTIONS CANCELED', 35), ('PHONE PLAN', 20), ('CASH-BACK', 15), ('SAVINGS INTEREST', 3)], bal_label='FOUND', last_red=False)),
    dict(type='ledger', say="Their gap is one thousand two hundred seventy-eight dollars a month.",
         cap="THEIR GAP IS [$1,278 A MONTH.|R]", pad=2.0,
         P=dict(title='AFTER MONEYMAXXING', rows=[('MONTHLY GAP', -1278), ('MONEYMAXXED', 73)], stamp='STILL SHORT', tag='CHAPTER 2')),
    dict(type='stamp', say="Not trying hard enough?", cap="NOT [TRYING HARD ENOUGH?|R]", pad=0.4, P=dict(q='NOT TRYING HARD ENOUGH?', s='GAP > SLACK', icon='phone')),
    dict(type='chain', say="Optimizing works when there's slack. When the gap is bigger than the slack, no hack closes it.",
         cap="OPTIMIZING WORKS WITH SLACK. WHEN THE GAP IS BIGGER, [NO HACK CLOSES IT.|R]", pad=1.4,
         P=dict(labels=['$1,278 GAP', 'HACKS: $73', 'STILL SHORT', 'ON THE CARD', 'INTEREST'])),
    dict(type='break', say="Chapter sixteen asks what would actually give a household room to recover.",
         cap="CHAPTER 16: WHAT WOULD ACTUALLY GIVE [ROOM TO RECOVER?|G]", pad=1.0,
         P=dict(labels=['$1,278 GAP', 'HACKS: $73', 'STILL SHORT', 'ON THE CARD', 'INTEREST'], idx=2, label='CHAPTER 16')),
    END(d)])

# 10 ------------------------------------------------------------- making do
d = D(2026, 12, 10)
V['bp_10_making_do'] = (d, [
    dict(type='icon', say="Making do is the new status symbol. Same phone for five years. Thrifted coat. Dinner at home.",
         cap="[MAKING DO|B] IS THE NEW STATUS SYMBOL. SAME PHONE. THRIFTED COAT. DINNER AT HOME.", pad=0.9,
         P=dict(icon='house', callouts=[('SAME PHONE, 5 YRS', 'B'), ('THRIFTED COAT', 'W'), ('DINNER AT HOME', 'W'), ('NO NEW CAR', 'W')])),
    dict(type='stamp', say="But is it a lifestyle, or a life getting smaller?", cap="A LIFESTYLE, OR A LIFE [GETTING SMALLER?|R]", pad=0.5,
         P=dict(q='MINIMALISM?', s='SHRINKING?', s_col='A')),
    dict(type='bars', say="In early twenty twenty-six, forty-three percent had cut non-essentials. Twenty-four percent had cut essentials.",
         cap="[43%|W] CUT NON-ESSENTIALS. [24%|R] CUT ESSENTIALS.", pad=1.0,
         P=dict(title='CUT BACK ON...', bars=[('NON-ESSENTIALS', 43, 'W'), ('ESSENTIALS', 24, 'R')], max=50, source='YouGov survey, Feb–Mar 2026, via Statista')),
    dict(type='stamp', say="Choosing less is a lifestyle. Being forced into less is something else.",
         cap="CHOOSING LESS IS A LIFESTYLE. BEING [FORCED|R] INTO LESS IS SOMETHING ELSE.", pad=0.5,
         P=dict(q='JUST A TREND?', s='NOT A CHOICE', icon='cart')),
    dict(type='chain', say="Cut the extras. Then the essentials. Then the doctor's visit.",
         cap="CUT THE EXTRAS. THEN THE ESSENTIALS. THEN THE [DOCTOR'S VISIT.|R]", pad=1.4,
         P=dict(labels=['CUT EXTRAS', 'CUT ESSENTIALS', 'SKIP CARE', 'SKIP PLANS', 'SMALLER LIFE'])),
    dict(type='break', say="Chapter one: a life can get smaller while every bill is paid.",
         cap="CHAPTER 1: A LIFE CAN GET SMALLER WHILE [EVERY BILL IS PAID.|B]", pad=1.0,
         P=dict(labels=['CUT EXTRAS', 'CUT ESSENTIALS', 'SKIP CARE', 'SKIP PLANS', 'SMALLER LIFE'], idx=1, label='CHAPTER 1')),
    END(d)])

# 11 ------------------------------------------------------------- AI budget advice
d = D(2026, 12, 12)
V['bp_11_ask_ai'] = (d, [
    dict(type='crowd', say="Sixty-four percent of Gen Z have asked AI for advice about a money problem.",
         cap="[64%|B] OF GEN Z HAVE ASKED AI ABOUT A MONEY PROBLEM.", pad=0.9,
         P=dict(lit=64, label='ASKED AI ABOUT A MONEY STRUGGLE', source='Wakefield Research for National Debt Relief, Sept 2026')),
    dict(type='chat', say="So Ashley asked. We're both full time and twelve seventy-eight short a month. The answer? Skip the coffee.",
         cap="\"WE'RE [$1,278|R] SHORT A MONTH.\" THE ANSWER? [SKIP THE COFFEE.|A]", pad=1.0,
         P=dict(msgs=[('me', "We both work full time and we're $1,278 short every month. How do I fix my budget?"),
                      ('ai', 'Try cutting coffee runs, streaming and eating out!')])),
    dict(type='ledger', say="Except they already cut eating out. Here's what's left to cut.",
         cap="THEY ALREADY CUT EATING OUT. HERE'S WHAT'S [LEFT TO CUT.|A]", pad=2.2,
         P=dict(title='AFTER THE ADVICE', rows=[('MONTHLY GAP', -1278), ('COFFEE', 40), ('STREAMING', 25), ('EATING OUT', 0)], stamp='STILL SHORT', tag='CHAPTER 2')),
    dict(type='stamp', say="A spending problem?", cap="A [SPENDING PROBLEM?|R]", pad=0.4, P=dict(q='SPENDING PROBLEM?', s='INCOME GAP', icon='phone', s_col='B')),
    dict(type='chain', say="The advice treats a fifteen-thousand-dollar gap like a latte. The book does the math instead.",
         cap="IT TREATS A [$15,342|R] GAP LIKE A LATTE. THE BOOK [DOES THE MATH.|B]", pad=1.4,
         P=dict(labels=['TWO JOBS', '$15,342 GAP', 'LATTE CUT: $40', 'STILL SHORT', 'CARD'])),
    dict(type='break', say="Chapter two: a family is not an average.", cap="CHAPTER 2: A FAMILY IS [NOT AN AVERAGE.|B]", pad=1.0,
         P=dict(labels=['TWO JOBS', '$15,342 GAP', 'LATTE CUT: $40', 'STILL SHORT', 'CARD'], idx=1, label='CHAPTER 2')),
    END(d)])

# 12 ------------------------------------------------------------- SNAP work rules (factual, neutral)
d = D(2026, 12, 13)
V['bp_12_snap_hours'] = (d, [
    dict(type='flow', say="Food assistance rules have changed. Adults up to sixty-four, parents of teens, and veterans now have to report work hours.",
         cap="SNAP WORK RULES NOW REACH ADULTS UP TO 64, [PARENTS OF TEENS|B] AND [VETERANS.|B]", pad=1.0,
         P=dict(title='WHO NOW HAS TO REPORT HOURS', nodes=[('calendar', 'AGES 55–64', 'NEWLY INCLUDED', 'B'), ('house', 'PARENTS OF TEENS', 'CHILDREN 14–17', 'B'), ('health', 'VETERANS', 'EXEMPTION REMOVED', 'B')],
                  source='AP reporting on the 2025 law, via Spectrum News, Jan 2026')),
    dict(type='counter', say="The rule: eighty hours a month of work, volunteering or training. Miss it, and benefits can be limited to three months in three years.",
         cap="[80 HOURS|B] A MONTH, OR BENEFITS CAN BE LIMITED TO [3 MONTHS IN 3 YEARS.|R]", pad=1.0,
         P=dict(frm=0, to=80, suf=' HRS', col='B', icon='calendar', top='EACH MONTH', bottom='WORK, VOLUNTEER OR TRAINING', source='AP via ABC7; AP via Spectrum News')),
    dict(type='stamp', say="Just work more hours?", cap="JUST [WORK MORE HOURS?|R]", pad=0.4, P=dict(q='JUST WORK MORE?', s="HOURS AREN'T YOURS", icon='calendar', s_col='A')),
    dict(type='chain', say="Hours are often set by a manager, not the worker. Chapter eleven shows more work can be a response and still not be a solution.",
         cap="HOURS ARE SET BY A MANAGER. MORE WORK [ISN'T ALWAYS AVAILABLE.|A]", pad=1.4,
         P=dict(labels=['HOURS CUT', 'UNDER 80', 'BENEFITS PAUSE', 'FOOD GAP', 'CARD'])),
    dict(type='crowd', say="In the New York study the book cites, thirty-eight percent had trouble affording food in more than one year.",
         cap="[38%|R] HAD TROUBLE AFFORDING FOOD IN MORE THAN ONE YEAR.", pad=1.0,
         P=dict(lit=38, litcol='R', label='FOOD HARDSHIP, MORE THAN ONCE', source='Poverty Tracker (Columbia / Robin Hood), NYC adults 2016–2020, as cited in the book', seed=5)),
    END(d)])

# 13 ------------------------------------------------------------- same flat tire
d = D(2026, 12, 14)
V['bp_13_same_flat_tire'] = (d, [
    dict(type='compare', say="Same flat tire. Same four-hundred-dollar repair. Two households.",
         cap="SAME FLAT TIRE. SAME [$400|A] REPAIR. TWO HOUSEHOLDS.", pad=1.6,
         P=dict(event='$400 REPAIR', icon='car', left=dict(name='HOUSEHOLD A', cushion='$3,000 SAVED', cushion_frac=0.9, hit=0.12, outcome='PAID. MOVES ON.', col='W'),
                right=dict(name='HOUSEHOLD B', cushion='$210 LEFT AFTER RENT', cushion_frac=0.15, hit=0.15, outcome='ON THE CARD.', col='R'))),
    dict(type='bars', say="After a major unexpected expense, forty-one percent faced a hardship like unpaid bills or skipped care. For everyone else, twenty-eight.",
         cap="AFTER A BIG SURPRISE BILL, [41%|R] FACED HARDSHIP. OTHERWISE, [28%.|W]", pad=1.0,
         P=dict(title='FACED AT LEAST ONE HARDSHIP', bars=[('HAD A MAJOR EXPENSE', 41, 'R'), ('DID NOT', 28, 'W')], max=50, source='Federal Reserve SHED 2025, as cited in the book')),
    dict(type='stamp', say="Bad luck?", cap="[BAD LUCK?|R]", pad=0.3, P=dict(q='BAD LUCK?', s='NO CUSHION', icon='car')),
    dict(type='chain', say="It's what each household had left to absorb it. That's chapter nine: the unequal ability to absorb a shock.",
         cap="CHAPTER 9: THE [UNEQUAL ABILITY|B] TO ABSORB A SHOCK.", pad=1.4,
         P=dict(labels=['FLAT TIRE', 'ON THE CARD', 'INTEREST', 'NEXT SURPRISE', 'BEHIND'])),
    END(d)])

# 14 ------------------------------------------------------------- resolution: save more
d = D(2026, 12, 29)
V['bp_14_save_more'] = (d, [
    dict(type='crowd', say="The number one money resolution, again: save more. Three in four Americans missed last year's saving and spending goals.",
         cap="RESOLUTION #1: [SAVE MORE.|G] [3 IN 4|R] MISSED LAST YEAR'S GOALS.", pad=1.0,
         P=dict(lit=75, litcol='R', label="MISSED SAVING & SPENDING GOALS", source='Vanguard survey, via Yahoo Finance')),
    dict(type='ledger', say="Here's how a two-hundred-dollar-a-month plan usually goes.",
         cap="HOW A [$200 A MONTH|G] PLAN USUALLY GOES.", pad=2.4,
         P=dict(title='SAVINGS, JAN–MAR', bal_label='SAVED BY APRIL', rows=[('JANUARY', 200), ('FEBRUARY', 200), ('CAR REPAIR', -400), ('MARCH: HOURS CUT', 0)], stamp='BACK TO $0')),
    dict(type='stamp', say="No discipline?", cap="[NO DISCIPLINE?|R]", pad=0.3, P=dict(q='NO DISCIPLINE?', s='NO ROOM', icon='calendar')),
    dict(type='chain', say="Resolutions fail when the first surprise eats the whole plan. That's a cascade, not a character flaw.",
         cap="THE FIRST SURPRISE EATS THE PLAN. A CASCADE, [NOT A CHARACTER FLAW.|B]", pad=1.4,
         P=dict(labels=['RESOLUTION', 'SURPRISE BILL', 'SAVINGS GONE', 'CARD', 'NEXT JANUARY'])),
    dict(type='break', say="Chapter sixteen asks the better question: what would actually give you room to recover?",
         cap="CHAPTER 16: WHAT GIVES YOU [ROOM TO RECOVER?|G]", pad=1.0,
         P=dict(labels=['RESOLUTION', 'SURPRISE BILL', 'SAVINGS GONE', 'CARD', 'NEXT JANUARY'], idx=1, label='CHAPTER 16')),
    END(d)])

# 15 ------------------------------------------------------------- vision board vs the math
d = D(2027, 1, 2)
V['bp_15_vision_board'] = (d, [
    dict(type='icon', say="Vision board season. Manifest the house, the wedding, the savings account.",
         cap="[VISION BOARD|B] SEASON. THE HOUSE. THE WEDDING. THE SAVINGS.", pad=0.9,
         P=dict(icon='board', callouts=[('THE HOUSE', 'W'), ('THE WEDDING', 'W'), ('$$$', 'G')])),
    dict(type='stamp', say="But what does the math say about the next five years?", cap="WHAT DOES [THE MATH|B] SAY ABOUT THE NEXT FIVE YEARS?", pad=0.5,
         P=dict(q='MANIFEST IT?', s='PROJECT IT', icon='board', s_col='B')),
    dict(type='bars', say="The book runs three five-year cases. Steady raises, low inflation: real pay up eight point six percent. A squeeze: down seven point three. A rough five years: down twenty-two.",
         cap="FIVE YEARS: [+8.6%,|G] [−7.3%,|A] OR [−22.1%.|R] SAME PERSON, DIFFERENT ASSUMPTIONS.", pad=1.2,
         P=dict(title='REAL PAY AFTER 5 YEARS', bars=[('STEADY', 8.6, 'G'), ('SQUEEZE', -7.3, 'A'), ('ROUGH', -22.1, 'R')], dec=1, sign=True, max=25,
                source='Illustrative scenarios, Chapter 18: raises / inflation / hours of 4/2.3/0, 3/3.5/−5, 2/5/−10')),
    dict(type='chain', say="Don't just picture the goal. Project the household: pay, hours, costs and payments.",
         cap="DON'T JUST PICTURE THE GOAL. [PROJECT THE HOUSEHOLD.|B]", pad=1.4,
         P=dict(labels=['PAY', 'HOURS', 'COSTS', 'PAYMENTS', 'THE GOAL'])),
    dict(type='break', say="Chapter eighteen: the next five years.", cap="CHAPTER 18: [THE NEXT FIVE YEARS.|B]", pad=1.0,
         P=dict(labels=['PAY', 'HOURS', 'COSTS', 'PAYMENTS', 'THE GOAL'], idx=1, label='CHAPTER 18')),
    END(d)])

# 16 ------------------------------------------------------------- this time last year
d = D(2026, 12, 31)
V['bp_16_this_time_last_year'] = (d, [
    dict(type='timeline', say="Everyone's posting their this-time-last-year recap. Here's one most people don't post.",
         cap="EVERYONE'S POSTING [THIS TIME LAST YEAR.|B] HERE'S ONE NOBODY POSTS.", pad=1.2,
         P=dict(title='2026, MONTH BY MONTH', vals=[0.5, 0.3, -0.3, -0.5, 0.1, 0.4, 0.2, -0.4, -0.2, 0.3, 0.1, -0.3], label='ILLUSTRATIVE HOUSEHOLD')),
    dict(type='crowd', say="In a New York study that followed the same people for five years, forty-eight percent had trouble covering basic needs in more than one year.",
         cap="[48%|R] HAD TROUBLE WITH BASIC NEEDS IN MORE THAN ONE YEAR.", pad=1.0,
         P=dict(lit=48, litcol='R', label='TROUBLE MORE THAN ONCE', source='Poverty Tracker (Columbia / Robin Hood), NYC adults 2016–2020, as cited in the book', seed=11)),
    dict(type='stamp', say="So is hardship a phase?", cap="SO IS HARDSHIP [A PHASE?|R]", pad=0.4, P=dict(q='JUST A PHASE?', s='A PATTERN', icon='calendar', s_col='A')),
    dict(type='timeline', say="A one-time survey catches people on one bad day. Following the same people shows it coming back.",
         cap="ONE SURVEY CATCHES ONE BAD DAY. FOLLOWING PEOPLE SHOWS IT [COMING BACK.|R]", pad=1.0,
         P=dict(title='THE SAME HOUSEHOLD, FOLLOWED', vals=[0.4, -0.3, 0.2, -0.4, 0.3, -0.2, 0.1, -0.5, 0.2, -0.3, 0.3, -0.4], label='IN AND OUT, NOT ONE BAD DAY')),
    dict(type='chain', say="Chapter eight asks how long the strain lasts, and what recovery actually looks like.",
         cap="CHAPTER 8: HOW LONG DOES [THE STRAIN|B] LAST?", pad=1.4,
         P=dict(labels=['BAD MONTH', 'CATCH UP', 'BAD MONTH', 'CATCH UP', 'NEXT YEAR?'])),
    END(d)])
