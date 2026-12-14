"""Kitchen Table + household mix (book account). Renderer: wowmix.MixVideo (W2Video + k_house).
Each video: the V4 domino infinity intro with a chapter title (joined by make_mix.sh), then ~30 s narrated.
All numbers come from the book (Marcus and Tia are the book's illustrative household).
    python3 run.py specs_mix stills m01_follow_money
    python3 run.py specs_mix render m01_follow_money"""
CHANNEL = "book"
import datetime
from wowmix import MixVideo
from specs_w2 import at, S, end, ILL
D = datetime.date
V = {}
META = {}
VIDEO = MixVideo

def add(key, date, chapter, title, caption, scenes):
    V[key] = (date, scenes); META[key] = dict(date=str(date), chapter=chapter, title=title, caption=caption)

# 1 ------------------------------------------------------------- Chapter 3: follow the money
s1 = "They pay every bill. So why are they eighty dollars short? Marcus and Tia start with five hundred a month. Their wedding fund."
s2 = "Then rent goes up a hundred. Groceries, forty-five. Utilities, twenty. Gas, ninety."
s3 = "Fewer hours: a hundred seventy-five less. Then a car repair loan. Eighty short."
s4 = "Small changes? Prices rose eight and a half percent. Pay fell five. Same five hundred: eighty-six percent gone."
P1 = [('RENT', '+$100'), ('GROCERIES', '+$45'), ('UTILITIES', '+$20'), ('GAS', '+$90')]
def end3(prompt, date, long=False):
    e = end(prompt, date, long=long); e['type'] = 'k_end3'; return e
add('m01_follow_money', D(2026, 12, 12), ('CHAPTER 3', 'Follow the Money Through One Household'),
    'They pay every bill. So why are they $80 short?',
    'Five small changes, one $500 cushion. Chapter 3 of The Infinite Domino Effect, out Dec 15.', [
    S('k_house', s1, "THEY PAY [EVERY BILL.|G] SO WHY ARE THEY [$80 SHORT?|R] MARCUS AND TIA START WITH [$500|G] A MONTH. THEIR [WEDDING FUND.|A]", 0.2,
      start=500, intro=True, mood0=0, mood1=0, _illus=ILL),
    dict(S('k_house', s2, "THEN RENT GOES UP [$100.|R] GROCERIES, [$45.|R] UTILITIES, [$20.|R] GAS, [$90.|R]", 0.3,
      start=500, mood0=0, mood1=0.55, _illus=ILL, _t0=5,
      events=[(at(s2, 'rent'), 'RENT', '+$100', 100), (at(s2, 'Groceries'), 'GROCERIES', '+$45', 45),
              (at(s2, 'Utilities'), 'UTILITIES', '+$20', 20), (at(s2, 'Gas'), 'GAS', '+$90', 90)]), tr='cut'),
    dict(S('k_house', s3, "FEWER HOURS: [−$175.|R] THEN A CAR REPAIR LOAN. [$80 SHORT.|R]", 0.5,
      start=245, mood0=0.55, mood1=1.0, done=P1, _illus=ILL, _t0=9, short=at(s3, 'Eighty'),
      events=[(at(s3, 'Fewer'), 'FEWER HOURS', '−$175', 175), (at(s3, 'car'), 'REPAIR LOAN', '+$150', 150)]), tr='cut'),
    S('k_print', s4, "[SMALL CHANGES?|W] PRICES ROSE [8.5%.|R] PAY FELL [5%.|R] SAME [$500:|A] [86% GONE.|R]", 0.3,
      t1='SMALL CHANGES?', strike=0.0, print0=0.04, print1=at(s4, 'eighty-six'), length=640,
      lines=[(64, 'THE $500 CUSHION', 34, 'MonoB', 'I'), (104, 'MARCUS & TIA', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'PRICES   +$255', 34, 'MonoB', 'I'), (240, 'PAY      -$175', 34, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '86%', 170, 'MonoB', 'R'), (506, 'OF THE CUSHION, GONE', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** SAME $500 **', 30, 'MonoB', 'R')]),
    end3('Which bill ate your cushion first?', D(2026, 12, 12)),
])

# 2 ------------------------------------------------------------- Chapter 6: the $80 on a card (holiday debt angle)
s1 = "Still paying off last Christmas? Marcus and Tia are eighty short, so they swipe. Two percent a month."
s2 = "Month one: eighty. Then one sixty-two. Two forty-five. Three thirty. Four sixteen. Month six: five oh five."
s3 = "Then the hours come back. A hundred twenty a month. Paid off in month eleven."
s4 = "They borrowed four eighty. Paid back five thirty-three. And that's the good ending. If the hours never came back: over a thousand in a year."
M6 = [('MONTH 1', '+$80'), ('MONTH 2', '+$82'), ('MONTH 3', '+$83'), ('MONTH 4', '+$85'), ('MONTH 5', '+$87'), ('MONTH 6', '+$88')]
add('m02_card_80', D(2026, 12, 12), ('CHAPTER 6', 'A Household Lives Week to Week'),
    'They borrowed $480. Why did they pay back $533?',
    "Still paying off last Christmas? Here's what $80 a month on a card costs, one month at a time. Chapter 6 of The Infinite Domino Effect, out Dec 15.", [
    S('k_house', s1, "[STILL PAYING OFF LAST CHRISTMAS?|R] MARCUS AND TIA ARE [$80 SHORT,|R] SO THEY SWIPE. [2% A MONTH.|A]", 0.2,
      mode='card', start=0, intro=True, mood0=0.3, mood1=0.45, _illus=ILL),
    dict(S('k_house', s2, "MONTH ONE: [$80.|R] THEN [$162.|R] [$245.|R] [$330.|R] [$416.|R] MONTH SIX: [$505.|R]", 0.3,
      mode='card', start=0, mood0=0.45, mood1=0.9, _illus=ILL, _t0=5,
      events=[(at(s2, 'eighty'), 'MONTH 1', '+$80', 80), (at(s2, 'one sixty-two'), 'MONTH 2', '+$82', 81.6),
              (at(s2, 'Two forty-five'), 'MONTH 3', '+$83', 83.23), (at(s2, 'Three thirty'), 'MONTH 4', '+$85', 84.9),
              (at(s2, 'Four sixteen'), 'MONTH 5', '+$87', 86.59), (at(s2, 'five oh five'), 'MONTH 6', '+$88', 88.33)]), tr='cut'),
    dict(S('k_house', s3, "THEN THE HOURS COME BACK. [$120|G] A MONTH. [PAID OFF|G] IN MONTH ELEVEN.", 0.5,
      mode='card', start=504.65, mood0=0.9, mood1=0.2, done=M6, _illus=ILL, _t0=9,
      roll=(at(s3, 'A hundred'), at(s3, 'Paid'), 0), short=at(s3, 'Paid'), stamp_text='PAID OFF: MONTH 11', stamp_green=True), tr='cut'),
    S('k_print', s4, "THEY BORROWED [$480.|A] PAID BACK [$533.|R] AND THAT'S [THE GOOD ENDING.|W] IF THE HOURS NEVER CAME BACK: [OVER $1,000|R] IN A YEAR.", 0.3,
      t1='THE GOOD ENDING?', strike=0.0, print0=0.04, print1=at(s4, 'If'), length=640,
      lines=[(64, 'THE $80 GAP', 34, 'MonoB', 'I'), (104, 'ON A CARD AT 2%/MO', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'BORROWED   $480.00', 34, 'MonoB', 'I'), (240, 'PAID BACK  $532.69', 34, 'MonoB', 'I'), (290, 'INTEREST    $52.69', 34, 'MonoB', 'R'), (326, '---', 0, '', ''),
             (450, '$1,073', 150, 'MonoB', 'R'), (506, 'IF THE GAP KEEPS GOING', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** AFTER 12 MONTHS **', 30, 'MonoB', 'R')]),
    end3("What's still on your card from last December?", D(2026, 12, 12)),
])

# 3 ------------------------------------------------------------- Chapter 14: a raise that still leaves less (+ Nov 2026 grocery CPI)
s1 = "They got a raise. So why do they have less? Marcus and Tia have five hundred left each month."
s2 = "Then a three percent raise: plus one oh five. But bills rise four percent: a hundred twenty."
s3 = "A bigger paycheck. And fifteen dollars less."
s4 = "Sound familiar? Groceries cost three point one percent more than a year ago. Fruits and vegetables: six point seven. A raise only helps if it beats your bills."
add('m03_raise_less', D(2026, 12, 12), ('CHAPTER 14', 'When the Cost of Living Rises Faster'),
    'They got a raise. So why do they have less?',
    'A 3% raise, a 4% rise in bills, and $15 less a month. Groceries are up 3.1% in a year (BLS, Nov 2026). Chapter 14 of The Infinite Domino Effect, out Dec 15.', [
    S('k_house', s1, "THEY GOT [A RAISE.|G] SO WHY DO THEY HAVE [LESS?|R] MARCUS AND TIA HAVE [$500|G] LEFT EACH MONTH.", 0.2,
      start=500, intro=True, mood0=0, mood1=0, _illus=ILL),
    dict(S('k_house', s2, "THEN A [3% RAISE:|G] [+$105.|G] BUT BILLS RISE [4%:|R] [$120.|R]", 0.3,
      start=500, mood0=0, mood1=0.5, _illus=ILL, _t0=5,
      events=[(at(s2, 'plus'), 'RAISE 3%', '+$105', -105), (at(s2, 'a hundred twenty'), 'BILLS 4%', '−$120', 120)]), tr='cut'),
    dict(S('k_house', s3, "A [BIGGER PAYCHECK.|G] AND [$15 LESS.|R]", 0.6,
      start=485, mood0=0.5, mood1=1.0, done=[('RAISE 3%', '+$105'), ('BILLS 4%', '−$120')], _illus=ILL, _t0=9,
      short=at(s3, 'fifteen'), stamp_text='$15 LESS'), tr='cut'),
    S('k_print', s4, "[SOUND FAMILIAR?|W] GROCERIES COST [3.1% MORE|R] THAN A YEAR AGO. FRUITS AND VEGETABLES: [6.7%.|R] A RAISE ONLY HELPS IF IT [BEATS YOUR BILLS.|A]", 0.3,
      t1='SOUND FAMILIAR?', strike=0.0, print0=0.04, print1=at(s4, 'A raise'), length=640, source='BLS CPI, NOVEMBER 2026 (12-MONTH CHANGE)',
      lines=[(64, 'GROCERY PRICES', 34, 'MonoB', 'I'), (104, 'NOV 2025 -> NOV 2026', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'FOOD AT HOME   +3.1%', 34, 'MonoB', 'I'), (240, 'ALL ITEMS      +3.7%', 34, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '+6.7%', 160, 'MonoB', 'R'), (506, 'FRUITS & VEGETABLES', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** BEAT YOUR BILLS **', 30, 'MonoB', 'R')]),
    end3('Did your last raise beat your bills?', D(2026, 12, 12)),
])

# ======================================================================= Dec 13 (Sunday)
# 4 ------------------------------------------------------------- Chapter 11: Mike's Saturday shift
s1 = "He picked up a Saturday shift. So why does he only keep sixty dollars? Mike's shift pays a hundred twenty."
s2 = "But Ashley works Saturdays too. Childcare: forty-five. Gas and parking: fifteen."
s3 = "Sixty dollars left. Half the shift, gone."
s4 = "Extra hours? Their gap is twelve seventy-eight a month. At sixty a shift, that's twenty-one Saturdays. A month has four."
add('m04_saturday_shift', D(2026, 12, 13), ('CHAPTER 11', 'More Work Can Be a Response'),
    'He picked up an extra shift. So why does he only keep $60?',
    "A $120 Saturday shift, minus childcare and gas, keeps $60. Chapter 11 of The Infinite Domino Effect, out Dec 15.", [
    S('k_house', s1, "HE PICKED UP A [SATURDAY SHIFT.|G] SO WHY DOES HE ONLY KEEP [$60?|R] MIKE'S SHIFT PAYS [$120.|G]", 0.2,
      couple='am', label='WHAT THE SHIFT PAYS', start=120, intro=True, mood0=0.1, mood1=0.1, _illus=ILL),
    dict(S('k_house', s2, "BUT ASHLEY WORKS SATURDAYS TOO. CHILDCARE: [$45.|R] GAS AND PARKING: [$15.|R]", 0.3,
      couple='am', label='WHAT THE SHIFT PAYS', start=120, mood0=0.1, mood1=0.6, _illus=ILL, _t0=5,
      events=[(at(s2, 'Childcare'), 'CHILDCARE', '−$45', 45), (at(s2, 'Gas'), 'GAS + PARKING', '−$15', 15)]), tr='cut'),
    dict(S('k_house', s3, "[$60|A] LEFT. [HALF THE SHIFT, GONE.|R]", 0.6,
      couple='am', label='WHAT THE SHIFT PAYS', start=60, mood0=0.6, mood1=1.0, done=[('CHILDCARE', '−$45'), ('GAS + PARKING', '−$15')],
      _illus=ILL, _t0=9, short=at(s3, 'Half'), stamp_text='HALF GONE'), tr='cut'),
    S('k_print', s4, "[EXTRA HOURS?|W] THEIR GAP IS [$1,278|R] A MONTH. AT [$60|A] A SHIFT, THAT'S [21 SATURDAYS.|R] A MONTH HAS [FOUR.|R]", 0.3,
      t1='EXTRA HOURS?', strike=0.0, print0=0.04, print1=at(s4, 'A month'), length=640,
      lines=[(64, 'ASHLEY & MIKE', 34, 'MonoB', 'I'), (104, 'CLOSING THE GAP', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'MONTHLY GAP  $1,278.50', 32, 'MonoB', 'I'), (240, 'PER SHIFT       $60', 32, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '21', 170, 'MonoB', 'R'), (506, 'SATURDAYS A MONTH', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** A MONTH HAS 4 **', 30, 'MonoB', 'R')]),
    end3('What does your extra shift really pay?', D(2026, 12, 13)),
])

# 5 ------------------------------------------------------------- Chapter 10: the goal that moves away
s1 = "They never missed a bill. So why does their family plan keep moving? Marcus and Tia want thirty thousand saved. At five hundred a month: five years."
s2 = "Then rent goes up. Groceries. Utilities. Gas. And fewer hours. Seventy a month left: almost thirty-six years."
s3 = "Then a car repair loan. Eighty short. The goal moves away."
s4 = "Every bill paid. They never missed rent. What changed is the year they can start a family."
add('m05_goal_moves', D(2026, 12, 13), ('CHAPTER 10', 'The Life That Keeps Getting Postponed'),
    'They never missed a bill. So why does their family plan keep moving?',
    "A $30,000 goal: 5 years at $500 a month, almost 36 at $70, never at -$80. Chapter 10 of The Infinite Domino Effect, out Dec 15.", [
    S('k_house', s1, "THEY NEVER MISSED [A BILL.|G] SO WHY DOES THEIR [FAMILY PLAN|A] KEEP MOVING? MARCUS AND TIA WANT [$30,000|G] SAVED. AT [$500|G] A MONTH: [FIVE YEARS.|G]", 0.2,
      start=500, intro=True, mood0=0, mood1=0, _illus=ILL, short=at(s1, 'five years'), stamp_text='GOAL: 5 YEARS', stamp_green=True),
    dict(S('k_house', s2, "THEN RENT GOES UP. GROCERIES. UTILITIES. GAS. AND [FEWER HOURS.|R] [$70|A] A MONTH LEFT: [ALMOST 36 YEARS.|R]", 0.3,
      start=500, mood0=0.1, mood1=0.7, _illus=ILL, _t0=5, short=at(s2, 'almost'), stamp_text='36 YEARS',
      events=[(at(s2, 'rent'), 'RENT', '+$100', 100), (at(s2, 'Groceries'), 'GROCERIES', '+$45', 45),
              (at(s2, 'Utilities'), 'UTILITIES', '+$20', 20), (at(s2, 'Gas'), 'GAS', '+$90', 90),
              (at(s2, 'fewer'), 'FEWER HOURS', '−$175', 175)]), tr='cut'),
    dict(S('k_house', s3, "THEN A CAR REPAIR LOAN. [$80 SHORT.|R] [THE GOAL MOVES AWAY.|R]", 0.5,
      start=70, mood0=0.7, mood1=1.0, _illus=ILL, _t0=9, short=at(s3, 'The goal'), stamp_text='GOAL: NEVER',
      done=[('RENT', '+$100'), ('GROCERIES', '+$45'), ('UTILITIES', '+$20'), ('GAS', '+$90'), ('FEWER HOURS', '−$175')],
      events=[(at(s3, 'car'), 'REPAIR LOAN', '+$150', 150)]), tr='cut'),
    S('k_print', s4, "[EVERY BILL PAID.|G] THEY NEVER MISSED RENT. WHAT CHANGED IS [THE YEAR|R] THEY CAN [START A FAMILY.|A]", 0.3,
      t1='EVERY BILL PAID.', strike=0.0, print0=0.04, print1=at(s4, 'What'), length=640,
      lines=[(64, 'THE $30,000 GOAL', 34, 'MonoB', 'I'), (104, 'MARCUS & TIA', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, '$500/MO     5 YEARS', 32, 'MonoB', 'I'), (240, ' $70/MO   ~36 YEARS', 32, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, 'NEVER', 150, 'MonoB', 'R'), (506, 'AT -$80 A MONTH', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** EVERY BILL PAID **', 30, 'MonoB', 'R')]),
    end3('What goal did your bills push back?', D(2026, 12, 13)),
])

# 6 ------------------------------------------------------------- Chapters 6 and 9: the $1,000 emergency
s1 = "Could you cover a thousand-dollar emergency? Marcus and Tia could. Their cushion: one thousand dollars."
s2 = "Then the car breaks down. One thousand dollars. Gone in a day."
s3 = "With seventy a month left, rebuilding it takes over fourteen months. If nothing else breaks."
s4 = "And they had savings. Families under twenty-five thousand a year: twenty-one percent have three months saved. Over a hundred thousand: seventy-five."
add('m06_emergency_1000', D(2026, 12, 13), ('CHAPTER 9', 'The Unequal Ability to Absorb a Shock'),
    'Could you cover a $1,000 emergency?',
    "One car repair takes a $1,000 cushion in a day. Rebuilding it at $70 a month takes over 14 months. Chapters 6 and 9 of The Infinite Domino Effect, out Dec 15.", [
    S('k_house', s1, "COULD YOU COVER A [$1,000 EMERGENCY?|R] MARCUS AND TIA COULD. THEIR CUSHION: [$1,000.|G]", 0.2,
      label='SAVINGS CUSHION', start=1000, intro=True, mood0=0, mood1=0, _illus=ILL),
    dict(S('k_house', s2, "THEN THE [CAR BREAKS DOWN.|R] [$1,000.|R] GONE IN A DAY.", 0.3,
      label='SAVINGS CUSHION', start=1000, mood0=0, mood1=0.8, _illus=ILL, _t0=5,
      events=[(at(s2, 'One thousand'), 'CAR REPAIR', '−$1,000', 1000)]), tr='cut'),
    dict(S('k_house', s3, "WITH [$70|A] A MONTH LEFT, REBUILDING IT TAKES OVER [14 MONTHS.|R] IF NOTHING ELSE BREAKS.", 0.5,
      label='SAVINGS CUSHION', start=0, mood0=0.8, mood1=0.6, _illus=ILL, _t0=9, done=[('CAR REPAIR', '−$1,000')],
      roll=(at(s3, 'rebuilding'), at(s3, 'If'), 1000), short=at(s3, 'fourteen'), stamp_text='14+ MONTHS'), tr='cut'),
    S('k_print', s4, "AND THEY [HAD SAVINGS.|G] FAMILIES UNDER [$25,000|A] A YEAR: [21%|R] HAVE THREE MONTHS SAVED. OVER [$100,000:|A] [75%.|G]", 0.3,
      t1='THEY HAD SAVINGS.', strike=0.0, print0=0.04, print1=at(s4, 'Over'), length=640, source='FEDERAL RESERVE SHED 2025 SURVEY, PUBLISHED 2026',
      lines=[(64, '3 MONTHS SAVED?', 34, 'MonoB', 'I'), (104, 'BY FAMILY INCOME', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'UNDER $25K     21%', 34, 'MonoB', 'R'), (240, '$100K+         75%', 34, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '79%', 170, 'MonoB', 'R'), (506, 'UNDER $25K: NOT 3 MONTHS', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** SAME EMERGENCY **', 30, 'MonoB', 'R')]),
    end3('Could your savings cover $1,000 today?', D(2026, 12, 13)),
])


# ======================================================================= Dec 14 (Monday)
# 7 ------------------------------------------------------------- Chapter 4: the same $120 evening
s1 = "Same dinner. Same date. So why is one couple seventy dollars behind? Marcus and Tia have two hundred left this month."
s2 = "Tia's best friend has a birthday dinner. Marcus wants one real date. A hundred twenty. Eighty left."
s3 = "Then the car needs a repair. A hundred fifty. Seventy behind."
s4 = "A couple with two thousand left? Same night, same repair: seventeen thirty left. Their night used six percent. Marcus and Tia's used sixty."
add('m07_same_120', D(2026, 12, 14), ('CHAPTER 4', 'Being Human in a Budget with No Room'),
    'Same dinner. Same date. Why is one couple $70 behind?',
    "The same $120 night out uses 60% of one couple's room and 6% of another's. Chapter 4 of The Infinite Domino Effect, out Dec 15.", [
    S('k_house', s1, "SAME DINNER. SAME DATE. SO WHY IS ONE COUPLE [$70 BEHIND?|R] MARCUS AND TIA HAVE [$200|G] LEFT THIS MONTH.", 0.2,
      start=200, unit=40, intro=True, mood0=0, mood1=0, _illus=ILL),
    dict(S('k_house', s2, "TIA'S BEST FRIEND HAS A [BIRTHDAY DINNER.|A] MARCUS WANTS [ONE REAL DATE.|A] [$120.|R] [$80|A] LEFT.", 0.3,
      start=200, unit=40, mood0=0, mood1=0.3, _illus=ILL, _t0=5,
      events=[(at(s2, 'A hundred'), 'DINNER + DATE', '−$120', 120)]), tr='cut'),
    dict(S('k_house', s3, "THEN THE CAR NEEDS [A REPAIR.|R] [$150.|R] [$70 BEHIND.|R]", 0.5,
      start=80, unit=40, mood0=0.3, mood1=1.0, done=[('DINNER + DATE', '−$120')], _illus=ILL, _t0=9,
      short=at(s3, 'Seventy'), stamp_text='$70 BEHIND',
      events=[(at(s3, 'A hundred'), 'CAR REPAIR', '−$150', 150)]), tr='cut'),
    S('k_print', s4, "A COUPLE WITH [$2,000|G] LEFT? SAME NIGHT, SAME REPAIR: [$1,730|G] LEFT. THEIR NIGHT USED [6%.|G] MARCUS AND TIA'S USED [60%.|R]", 0.3,
      t1='SAME $120.', strike=0.0, print0=0.04, print1=at(s4, 'Their'), length=640,
      lines=[(64, 'THE SAME $120 NIGHT', 34, 'MonoB', 'I'), (104, 'TWO COUPLES', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'MARCUS & TIA    60%', 34, 'MonoB', 'R'), (240, 'MORE ROOM        6%', 34, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '-$70', 170, 'MonoB', 'R'), (506, 'VS. $1,730 LEFT', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** SAME DINNER **', 30, 'MonoB', 'R')]),
    end3('Should they have stayed home?', D(2026, 12, 14)),
])

# 8 ------------------------------------------------------------- Chapter 2: two full-time jobs, $42 a day short
s1 = "Two full-time jobs. So why are they short every single day? Ashley's a cook. Mike's a bank teller. Their pay: about fifty-two hundred a month."
s2 = "The basic budget for a family with an infant and a preschooler: sixty-five twenty-four."
s3 = "Twelve seventy-eight short. About forty-two dollars a day."
s4 = "Overspending? That's before a birthday present, a night out, or a single dollar saved."
add('m08_42_a_day', D(2026, 12, 14), ('CHAPTER 2', 'A Family Is Not an Average'),
    'Two full-time jobs. Why are they short every single day?',
    "A cook and a bank teller, both full time, with an infant and a preschooler: $1,278.50 a month short of a basic budget, about $42 a day. Source: United For ALICE, Calhoun County MI, 2024. Chapter 2 of The Infinite Domino Effect, out Dec 15.", [
    S('k_house', s1, "TWO [FULL-TIME JOBS.|G] SO WHY ARE THEY SHORT [EVERY SINGLE DAY?|R] ASHLEY'S A COOK. MIKE'S A BANK TELLER. THEIR PAY: ABOUT [$5,245|G] A MONTH.", 0.2,
      couple='am', label='PAY THIS MONTH', start=5245.4, unit=1049.1, intro=True, mood0=0.1, mood1=0.1, _illus=ILL),
    dict(S('k_house', s2, "THE [BASIC BUDGET|A] FOR A FAMILY WITH AN INFANT AND A PRESCHOOLER: [$6,524.|R]", 0.3,
      couple='am', label='PAY THIS MONTH', start=5245.4, unit=1049.1, mood0=0.1, mood1=0.7, _illus=ILL, _t0=5,
      events=[(at(s2, 'sixty-five'), 'BASIC BUDGET', '−$6,524', 6523.9)]), tr='cut'),
    dict(S('k_house', s3, "[$1,278 SHORT.|R] ABOUT [$42 A DAY.|R]", 0.6,
      couple='am', label='PAY THIS MONTH', start=-1278.5, unit=1049.1, mood0=0.7, mood1=1.0, done=[('BASIC BUDGET', '−$6,524')],
      _illus=ILL, _t0=9, short=at(s3, 'forty-two'), stamp_text='$42 A DAY'), tr='cut'),
    S('k_print', s4, "[OVERSPENDING?|W] THAT'S BEFORE [A BIRTHDAY PRESENT,|A] [A NIGHT OUT,|A] OR [A SINGLE DOLLAR SAVED.|R]", 0.3,
      t1='OVERSPENDING?', strike=0.0, print0=0.04, print1=at(s4, 'before'), length=640, source='UNITED FOR ALICE, CALHOUN COUNTY MI, 2024',
      lines=[(64, 'ASHLEY & MIKE', 34, 'MonoB', 'I'), (104, 'COOK + BANK TELLER', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'BASICS   $78,288/YR', 32, 'MonoB', 'I'), (240, 'PAY      $62,946/YR', 32, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '$42', 170, 'MonoB', 'R'), (506, 'SHORT, EVERY DAY', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** NOTHING EXTRA **', 30, 'MonoB', 'R')]),
    end3("What's your family's gap per day?", D(2026, 12, 14)),
])

# 9 ------------------------------------------------------------- Chapter 5: the kitchen-table argument
s1 = "One dinner. One argument. Who's right? Marcus and Tia start the month with two hundred dollars."
s2 = "A birthday dinner and a date: a hundred twenty. Tia's doctor visit: ninety. Marcus's shifts get cut: a hundred."
s3 = "A hundred ten behind. Without the dinner, they'd be ten dollars ahead."
s4 = "Tia says it was the only time they saw their friends all month. Marcus says it's the difference. They're both right."
add('m09_kitchen_argument', D(2026, 12, 14), ('CHAPTER 5', 'When the Budget Follows You Home'),
    "One dinner. One argument. Who's right?",
    "$200 to start, a $120 dinner and date, a $90 doctor visit, $100 of lost pay: $110 behind. Without the dinner, $10 ahead. Chapter 5 of The Infinite Domino Effect, out Dec 15.", [
    S('k_house', s1, "ONE DINNER. ONE ARGUMENT. [WHO'S RIGHT?|A] MARCUS AND TIA START THE MONTH WITH [$200.|G]", 0.2,
      start=200, unit=40, intro=True, mood0=0, mood1=0, _illus=ILL),
    dict(S('k_house', s2, "A BIRTHDAY DINNER AND A DATE: [$120.|R] TIA'S DOCTOR VISIT: [$90.|R] MARCUS'S SHIFTS GET CUT: [$100.|R]", 0.3,
      start=200, unit=40, mood0=0, mood1=0.8, _illus=ILL, _t0=5,
      events=[(at(s2, 'a hundred twenty'), 'DINNER + DATE', '−$120', 120), (at(s2, 'ninety'), 'DOCTOR VISIT', '−$90', 90),
              (at(s2, 'get cut', 0.04), 'LOST SHIFTS', '−$100', 100)]), tr='cut'),
    dict(S('k_house', s3, "[$110 BEHIND.|R] WITHOUT THE DINNER, THEY'D BE [$10 AHEAD.|G]", 0.6,
      start=-110, unit=40, mood0=0.8, mood1=1.0, done=[('DINNER + DATE', '−$120'), ('DOCTOR VISIT', '−$90'), ('LOST SHIFTS', '−$100')],
      _illus=ILL, _t0=9, short=at(s3, 'behind'), stamp_text='$110 BEHIND'), tr='cut'),
    S('k_print', s4, "TIA SAYS IT WAS [THE ONLY TIME|A] THEY SAW THEIR FRIENDS ALL MONTH. MARCUS SAYS IT'S [THE DIFFERENCE.|R] [THEY'RE BOTH RIGHT.|W]", 0.3,
      t1="WHO'S RIGHT?", strike=0.0, print0=0.04, print1=at(s4, 'They'), length=640,
      lines=[(64, 'THE KITCHEN TABLE', 34, 'MonoB', 'I'), (104, 'MARCUS & TIA', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'WITH DINNER    -$110', 34, 'MonoB', 'R'), (240, 'WITHOUT         +$10', 34, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '$120', 170, 'MonoB', 'R'), (506, 'THE WHOLE ARGUMENT', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** BOTH ARE RIGHT **', 30, 'MonoB', 'R')]),
    end3("Who's right: Tia or Marcus?", D(2026, 12, 14)),
])

# ======================================================================= Dec 15 (launch day)
# 10 ------------------------------------------------------------ Chapter 1: launch, the book's question
s1 = "They've never missed a bill. So what did it cost them? Marcus and Tia have five hundred left each month. Their wedding fund."
s2 = "Prices go up. Hours go down. A car repair goes on a loan. Eighty short."
s3 = "So the card covers it. The wedding waits. Then the baby."
s4 = "What did it cost us to keep every bill paid? That's the question my book asks. The Infinite Domino Effect is out today."
add('m10_launch_every_bill', D(2026, 12, 15), ('CHAPTER 1', 'A Life Can Get Smaller'),
    'They never missed a bill. So what did it cost them?',
    "What did it cost us to keep every bill paid? The Infinite Domino Effect is out today in paperback, hardcover and Kindle. Link in bio.", [
    S('k_house', s1, "THEY'VE [NEVER MISSED A BILL.|G] SO WHAT DID IT [COST THEM?|R] MARCUS AND TIA HAVE [$500|G] LEFT EACH MONTH. THEIR [WEDDING FUND.|A]", 0.2,
      start=500, intro=True, mood0=0, mood1=0, _illus=ILL),
    dict(S('k_house', s2, "[PRICES GO UP.|R] [HOURS GO DOWN.|R] A CAR REPAIR GOES ON A LOAN. [$80 SHORT.|R]", 0.3,
      start=500, mood0=0, mood1=0.8, _illus=ILL, _t0=5,
      events=[(at(s2, 'Prices'), 'PRICES', '+$255', 255), (at(s2, 'Hours'), 'FEWER HOURS', '−$175', 175),
              (at(s2, 'car'), 'REPAIR LOAN', '+$150', 150)]), tr='cut'),
    dict(S('k_house', s3, "SO [THE CARD|R] COVERS IT. [THE WEDDING WAITS.|A] [THEN THE BABY.|R]", 0.6,
      start=-80, mood0=0.8, mood1=1.0, done=[('PRICES', '+$255'), ('FEWER HOURS', '−$175'), ('REPAIR LOAN', '+$150')],
      _illus=ILL, _t0=9, short=at(s3, 'wedding'), stamp_text='EVERY BILL PAID'), tr='cut'),
    S('k_print', s4, "[WHAT DID IT COST US|W] TO KEEP [EVERY BILL PAID?|R] THAT'S THE QUESTION MY BOOK ASKS. [THE INFINITE DOMINO EFFECT|B] IS [OUT TODAY.|G]", 0.3,
      t1='EVERY BILL PAID.', strike=0.0, print0=0.04, print1=at(s4, 'The Infinite'), length=640,
      lines=[(64, 'THE INFINITE', 34, 'MonoB', 'I'), (104, 'DOMINO EFFECT', 34, 'MonoB', 'I'), (140, '---', 0, '', ''),
             (190, 'PAPERBACK  HARDCOVER', 32, 'MonoB', 'I'), (240, 'KINDLE', 32, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, 'OUT', 170, 'MonoB', 'R'), (506, 'TODAY, DEC 15, 2026', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** BY SAMUEL SPERA **', 30, 'MonoB', 'R')]),
    end3('What did it cost you to keep every bill paid?', D(2026, 12, 15), long=True),
])

# 11 ------------------------------------------------------------ Chapter 12: Tia's first loan payment
s1 = "She borrowed thirty thousand. So why will she pay back almost forty? Tia's first year out of school, working part time: twenty-five thousand."
s2 = "Her loan payment: three thirty-three a month. A year of payments: almost four thousand."
s3 = "Sixteen percent of her pay. Before she found steady work."
s4 = "On a sixty-thousand salary, the same payment is six point seven percent. Ten years: thirty-nine nine sixty-seven. The loan was the same. The job was not."
add('m11_tia_first_payment', D(2026, 12, 15), ('CHAPTER 12', 'The First Job Pays for More'),
    'She borrowed $30,000. Why will she pay back almost $40,000?',
    "A $30,000 student loan at 6% over 10 years: $333.06 a month, 16% of a $25,000 first-year income, $39,967.20 in all. Chapter 12 of The Infinite Domino Effect, out today. Link in bio.", [
    S('k_house', s1, "SHE BORROWED [$30,000.|A] SO WHY WILL SHE PAY BACK [ALMOST $40,000?|R] TIA'S FIRST YEAR OUT OF SCHOOL, WORKING PART TIME: [$25,000.|G]", 0.2,
      label="TIA'S FIRST-YEAR PAY", start=25000, unit=5000, intro=True, mood0=0, mood1=0.1, _illus=ILL),
    dict(S('k_house', s2, "HER LOAN PAYMENT: [$333|R] A MONTH. A YEAR OF PAYMENTS: [ALMOST $4,000.|R]", 0.3,
      label="TIA'S FIRST-YEAR PAY", start=25000, unit=5000, mood0=0.1, mood1=0.6, _illus=ILL, _t0=5,
      events=[(at(s2, 'almost'), '12 PAYMENTS', '−$3,997', 3996.72)]), tr='cut'),
    dict(S('k_house', s3, "[16% OF HER PAY.|R] BEFORE SHE FOUND [STEADY WORK.|A]", 0.6,
      label="TIA'S FIRST-YEAR PAY", start=21003.28, unit=5000, vcol='I', mood0=0.6, mood1=1.0, done=[('12 PAYMENTS', '−$3,997')],
      _illus=ILL, _t0=9, short=at(s3, 'Sixteen'), stamp_text='16% OF HER PAY'), tr='cut'),
    S('k_print', s4, "ON A [$60,000|G] SALARY, THE SAME PAYMENT IS [6.7%.|G] TEN YEARS: [$39,967.|R] THE LOAN WAS [THE SAME.|A] THE JOB [WAS NOT.|R]", 0.3,
      t1='SAME LOAN.', strike=0.0, print0=0.04, print1=at(s4, 'The loan'), length=640,
      lines=[(64, "TIA'S STUDENT LOAN", 34, 'MonoB', 'I'), (104, '$30,000 / 6% / 10 YRS', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, '$25K PAY       16%', 34, 'MonoB', 'R'), (240, '$60K PAY      6.7%', 34, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '$39,967', 120, 'MonoB', 'R'), (506, 'TO REPAY $30,000', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** SAME LOAN **', 30, 'MonoB', 'R')]),
    end3('When did your first loan payment come due?', D(2026, 12, 15)),
])

# 12 ------------------------------------------------------------ Chapter 16: the same $100 of help
s1 = "Same hundred dollars of help. So why does it close half of one family's gap, and barely dent another's? Marcus and Tia need two hundred more a month."
s2 = "A tax deduction saves them a hundred. Half the gap, closed."
s3 = "Ashley and Mike's gap: twelve seventy-eight. The same hundred: about eight percent."
s4 = "A big help or a small dent? The same policy can be both. That's why an average can't describe your kitchen table."
add('m12_same_100_help', D(2026, 12, 15), ('CHAPTER 16', 'What It Takes to Interrupt the Cascade'),
    'The same $100 of help. Why does it barely dent one family?',
    "A $10,000 deduction at 12% saves $100 a month: half of Marcus and Tia's $200 gap, about 8% of Ashley and Mike's $1,278.50. Chapter 16 of The Infinite Domino Effect, out today. Link in bio.", [
    S('k_house', s1, "SAME [$100|G] OF HELP. SO WHY DOES IT CLOSE [HALF|G] OF ONE FAMILY'S GAP, AND [BARELY DENT|R] ANOTHER'S? MARCUS AND TIA NEED [$200|R] MORE A MONTH.", 0.2,
      label='GAP TO CLOSE', start=200, unit=40, vcol='R', intro=True, mood0=0.4, mood1=0.4, _illus=ILL),
    dict(S('k_house', s2, "A TAX DEDUCTION SAVES THEM [$100.|G] [HALF THE GAP, CLOSED.|G]", 0.4,
      label='GAP TO CLOSE', start=200, unit=40, vcol='R', mood0=0.4, mood1=0.1, _illus=ILL, _t0=5,
      events=[(at(s2, 'a hundred'), 'TAX SAVINGS', '−$100', 100)], short=at(s2, 'Half'), stamp_text='HALF CLOSED', stamp_green=True), tr='cut'),
    dict(S('k_house', s3, "ASHLEY AND MIKE'S GAP: [$1,278.|R] THE SAME [$100:|G] [ABOUT 8%.|R]", 0.6,
      couple='am', label='GAP TO CLOSE', start=1278.5, unit=255.7, vcol='R', mood0=0.6, mood1=1.0, _illus=ILL, _t0=9,
      events=[(at(s3, 'The same'), 'TAX SAVINGS', '−$100', 100)], short=at(s3, 'about'), stamp_text='8% CLOSED'), tr='cut'),
    S('k_print', s4, "[A BIG HELP|G] OR [A SMALL DENT?|R] THE SAME POLICY CAN BE [BOTH.|W] THAT'S WHY AN AVERAGE CAN'T DESCRIBE [YOUR KITCHEN TABLE.|A]", 0.3,
      t1='SAME HELP.', strike=0.0, print0=0.04, print1=at(s4, 'The same'), length=640,
      lines=[(64, 'THE SAME $100/MONTH', 34, 'MonoB', 'I'), (104, '$10,000 DEDUCTION AT 12%', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'MARCUS & TIA    50%', 34, 'MonoB', 'I'), (240, 'ASHLEY & MIKE   ~8%', 34, 'MonoB', 'R'), (276, '---', 0, '', ''),
             (450, '$100', 170, 'MonoB', 'R'), (506, 'TWO DIFFERENT GAPS', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** SAME HELP **', 30, 'MonoB', 'R')]),
    end3('What would $100 a month change for you?', D(2026, 12, 15)),
])

# ======================================================================= Dec 16
# 13 ------------------------------------------------------------ Chapter 14: same house, different rate
s1 = "Same house. Same couple. So why is the payment a thousand dollars more? A four-hundred-thousand-dollar loan at three percent: sixteen eighty-six a month."
s2 = "At seven point four percent: twenty-seven seventy."
s3 = "A thousand eighty-four more. More than twice Marcus and Tia's whole cushion."
s4 = "At six percent: twenty-three ninety-eight. At eight point four: over three thousand. The house didn't change. The rate did."
add('m13_same_house_rate', D(2026, 12, 16), ('CHAPTER 14', 'When the Cost of Living Rises Faster'),
    'Same house. Why is the payment $1,084 more?',
    "A $400,000, 30-year fixed loan: about $1,686 a month at 3%, $2,770 at 7.4%, before taxes and insurance. Illustrative rates, not a quote. Chapter 14 of The Infinite Domino Effect, out now. Link in bio.", [
    S('k_house', s1, "SAME HOUSE. SAME COUPLE. SO WHY IS THE PAYMENT [$1,000 MORE?|R] A [$400,000|A] LOAN AT [3%:|G] [$1,686|G] A MONTH.", 0.2,
      label='HOME PAYMENT A MONTH', start=1686, unit=337.2, vcol='I', intro=True, mood0=0, mood1=0, _illus=ILL),
    dict(S('k_house', s2, "AT [7.4%:|R] [$2,770.|R]", 0.5,
      label='HOME PAYMENT A MONTH', start=1686, unit=337.2, vcol='R', mood0=0, mood1=0.6, _illus=ILL, _t0=5,
      events=[(at(s2, 'twenty-seven'), 'RATE 7.4%', '+$1,084', -1084)]), tr='cut'),
    dict(S('k_house', s3, "[$1,084 MORE.|R] MORE THAN [TWICE|R] MARCUS AND TIA'S [WHOLE CUSHION.|A]", 0.6,
      label='HOME PAYMENT A MONTH', start=2770, unit=337.2, vcol='R', mood0=0.6, mood1=1.0, done=[('RATE 7.4%', '+$1,084')],
      _illus=ILL, _t0=9, short=at(s3, 'twice'), stamp_text='2X THEIR CUSHION'), tr='cut'),
    S('k_print', s4, "AT [6%:|A] [$2,398.|A] AT [8.4%:|R] [OVER $3,000.|R] THE HOUSE [DIDN'T CHANGE.|W] [THE RATE DID.|R]", 0.3,
      t1='SAME HOUSE.', strike=0.0, print0=0.04, print1=at(s4, 'The house'), length=640, source='ILLUSTRATIVE FIXED RATES, NOT A QUOTE',
      lines=[(64, '$400,000 / 30 YEARS', 34, 'MonoB', 'I'), (104, 'PRINCIPAL + INTEREST', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (184, '3.0%      $1,686', 30, 'MonoB', 'I'), (222, '6.0%      $2,398', 30, 'MonoB', 'I'),
             (260, '7.4%      $2,770', 30, 'MonoB', 'R'), (298, '8.4%      $3,047', 30, 'MonoB', 'R'), (330, '---', 0, '', ''),
             (450, '+$1,084', 120, 'MonoB', 'R'), (506, 'A MONTH, 3% VS 7.4%', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** SAME HOUSE **', 30, 'MonoB', 'R')]),
    end3('What rate is on your loan?', D(2026, 12, 16)),
])

# 14 ------------------------------------------------------------ Chapter 18: three futures, five years out
s1 = "Where will they be in five years? Marcus and Tia have five hundred left today."
s2 = "If raises beat prices: eight oh one a month. Their thirty-thousand goal in thirty-seven months."
s3 = "If raises lag and hours fall: minus two seventy-three. Borrowing again."
s4 = "Same couple. Same bills. Three futures. A headline can't tell you which one. Their paycheck can."
add('m14_five_years', D(2026, 12, 16), ('CHAPTER 18', 'The Next Five Years'),
    'Where will they be in five years?',
    "Same couple, same bills, three futures in today's dollars: $801, $244.50 or -$273.50 a month. Scenarios, not predictions. Chapter 18 of The Infinite Domino Effect, out now. Link in bio.", [
    S('k_house', s1, "WHERE WILL THEY BE [IN FIVE YEARS?|A] MARCUS AND TIA HAVE [$500|G] LEFT TODAY.", 0.2,
      start=500, intro=True, mood0=0.2, mood1=0.2, _illus=ILL),
    dict(S('k_house', s2, "IF RAISES [BEAT PRICES:|G] [$801|G] A MONTH. THEIR [$30,000|A] GOAL IN [37 MONTHS.|G]", 0.4,
      start=500, unit=160.2, vcol='G', mood0=0.2, mood1=0.0, _illus=ILL, _t0=5,
      roll=(at(s2, 'eight'), at(s2, 'Their'), 801), short=at(s2, 'thirty-seven'), stamp_text='GOAL: 37 MONTHS', stamp_green=True), tr='cut'),
    dict(S('k_house', s3, "IF RAISES [LAG|R] AND [HOURS FALL:|R] [−$273.|R] [BORROWING AGAIN.|R]", 0.6,
      start=500, mood0=0.3, mood1=1.0, _illus=ILL, _t0=9,
      roll=(at(s3, 'If'), at(s3, 'minus'), -273.4), short=at(s3, 'Borrowing'), stamp_text='BORROWING AGAIN'), tr='cut'),
    S('k_print', s4, "SAME COUPLE. SAME BILLS. [THREE FUTURES.|W] A HEADLINE [CAN'T|R] TELL YOU WHICH ONE. [THEIR PAYCHECK CAN.|A]", 0.3,
      t1='THREE FUTURES.', strike=0.0, print0=0.04, print1=at(s4, 'A headline'), length=640, source="SCENARIOS IN TODAY'S DOLLARS, NOT PREDICTIONS",
      lines=[(64, 'MARCUS & TIA, 2031', 34, 'MonoB', 'I'), (104, "IN TODAY'S DOLLARS", 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (184, 'BETTER     $801.00', 32, 'MonoB', 'I'), (226, 'SQUEEZE    $244.50', 32, 'MonoB', 'I'), (268, 'WORSE     -$273.50', 32, 'MonoB', 'R'),
             (304, '---', 0, '', ''),
             (450, '3', 170, 'MonoB', 'R'), (506, 'FUTURES, SAME BILLS', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** NOT PREDICTIONS **', 30, 'MonoB', 'R')]),
    end3('Which future looks like yours?', D(2026, 12, 16)),
])

# 15 ------------------------------------------------------------ Chapter 8: how long one rough patch lasts
s1 = "How long does one rough patch last? Marcus and Tia are eighty short every month."
s2 = "It goes on a card. The hours come back in month seven. The card's paid off in month eleven."
s3 = "Then they rebuild a thousand-dollar cushion at seventy a month. Fourteen more months. Over two years in all."
s4 = "A survey that asks once might catch them doing fine, in trouble, or recovering. All three are the same two people."
add('m15_how_long', D(2026, 12, 16), ('CHAPTER 8', 'How Long Does the Strain Last?'),
    'How long does one rough patch really last?',
    "An $80 gap on a card is paid off in month 11. Rebuilding a $1,000 cushion at $70 a month takes about 14 more. Over two years from one rough patch. Chapter 8 of The Infinite Domino Effect, out now. Link in bio.", [
    S('k_house', s1, "HOW LONG DOES [ONE ROUGH PATCH|R] LAST? MARCUS AND TIA ARE [$80 SHORT|R] EVERY MONTH.", 0.2,
      start=-80, intro=True, mood0=0.5, mood1=0.5, _illus=ILL),
    dict(S('k_house', s2, "IT GOES [ON A CARD.|R] THE HOURS COME BACK IN [MONTH SEVEN.|G] THE CARD'S [PAID OFF|G] IN [MONTH ELEVEN.|G]", 0.3,
      mode='card', start=0, mood0=0.5, mood1=0.2, _illus=ILL, _t0=5,
      events=[(at(s2, 'card'), 'MONTHS 1-6', '+$505', 504.65)], roll=(at(s2, 'hours'), at(s2, 'paid'), -504.65),
      short=at(s2, 'paid'), stamp_text='PAID OFF: MONTH 11', stamp_green=True), tr='cut'),
    dict(S('k_house', s3, "THEN THEY REBUILD A [$1,000|G] CUSHION AT [$70|A] A MONTH. [14 MORE MONTHS.|R] [OVER TWO YEARS|R] IN ALL.", 0.5,
      label='SAVINGS CUSHION', start=0, unit=200, mood0=0.3, mood1=0.8, _illus=ILL, _t0=9, done=[('MONTHS 1-6', '+$505')],
      roll=(at(s3, 'rebuild'), at(s3, 'Fourteen'), 1000), short=at(s3, 'Over'), stamp_text='2+ YEARS'), tr='cut'),
    S('k_print', s4, "A SURVEY THAT ASKS ONCE MIGHT CATCH THEM [DOING FINE,|G] [IN TROUBLE,|R] OR [RECOVERING.|A] ALL THREE ARE [THE SAME TWO PEOPLE.|W]", 0.3,
      t1='HOW LONG?', strike=0.0, print0=0.04, print1=at(s4, 'All three'), length=640,
      lines=[(64, 'ONE ROUGH PATCH', 34, 'MonoB', 'I'), (104, 'MARCUS & TIA', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'CARD PAID   MONTH 11', 32, 'MonoB', 'I'), (240, 'CUSHION   +14 MONTHS', 32, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '2+', 170, 'MonoB', 'R'), (506, 'YEARS, START TO FINISH', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** SAME TWO PEOPLE **', 30, 'MonoB', 'R')]),
    end3('How long did your last rough patch last?', D(2026, 12, 16)),
])

# ======================================================================= hook-first loop format (example, Dec 13)
# No intro in front: the hook card is on screen from frame 0, narration starts at once, no end card.
# make_loop.sh adds a short domino outro with the closing line and loops it back into frame 0.
s1 = "Same dinner. Same date. Why is one couple seventy dollars behind?"
s2 = "Marcus and Tia have two hundred left. A birthday dinner and a date: a hundred twenty."
s3 = "Then the car needs a repair. A hundred fifty. Seventy behind."
s4 = "A couple with two thousand left? Same night, same repair: seventeen thirty left. Should they have stayed home?"
add('h07_same_120', D(2026, 12, 14), ('CHAPTER 4', 'Being Human in a Budget with No Room'),
    'Same dinner. Same date. Why is one couple $70 behind?', '', [
    dict(S('k_house', s1, "SAME DINNER. SAME DATE. WHY IS ONE COUPLE [$70 BEHIND?|R]", 0.15,
      start=200, unit=40, mood0=0.1, mood1=0.2, _illus=ILL), pad=0.15),
    dict(S('k_house', s2, "MARCUS AND TIA HAVE [$200|G] LEFT. A BIRTHDAY DINNER AND A DATE: [$120.|R]", 0.2,
      start=200, unit=40, mood0=0.2, mood1=0.4, _illus=ILL, _t0=3,
      events=[(at(s2, 'a hundred'), 'DINNER + DATE', '−$120', 120)]), tr='cut'),
    dict(S('k_house', s3, "THEN THE CAR NEEDS [A REPAIR.|R] [$150.|R] [$70 BEHIND.|R]", 0.4,
      start=80, unit=40, mood0=0.4, mood1=1.0, done=[('DINNER + DATE', '−$120')], _illus=ILL, _t0=7,
      short=at(s3, 'Seventy'), stamp_text='$70 BEHIND',
      events=[(at(s3, 'A hundred'), 'CAR REPAIR', '−$150', 150)]), tr='cut'),
    S('k_print', s4, "A COUPLE WITH [$2,000|G] LEFT? SAME NIGHT, SAME REPAIR: [$1,730|G] LEFT. [SHOULD THEY HAVE STAYED HOME?|A]", 0.3,
      t1='SAME $120.', strike=0.0, print0=0.04, print1=at(s4, 'Should'), length=640,
      lines=[(64, 'THE SAME $120 NIGHT', 34, 'MonoB', 'I'), (104, 'TWO COUPLES', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'MARCUS & TIA    60%', 34, 'MonoB', 'R'), (240, 'MORE ROOM        6%', 34, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '-$70', 170, 'MonoB', 'R'), (506, 'VS. $1,730 LEFT', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** SAME DINNER **', 30, 'MonoB', 'R')]),
])

# ======================================================================= week of Dec 17-20 (cold open, Sam's voice)
# Same scene kit; the end card is added by coldopen.sh. Numbers come from the book chapters named.
SRC = {}
def addw(key, date, chapter, title, caption, sources, scenes):
    add(key, date, chapter, title, caption, scenes); SRC[key] = sources

# n01 ---------------------------------------------------------- Chapter 7: the $500 emergency (SHED 2025)
s1 = "Could you cover a five hundred dollar emergency with savings alone? Among people already struggling with bills, sixty-eight percent couldn't."
s2 = "Ashley and Mike start every month twelve seventy-eight behind. Then a five hundred dollar surprise."
s3 = "So something else has to wait. A bill. The groceries. A doctor visit."
s4 = "After a big surprise expense, forty-one percent of adults had an unpaid bill, not enough food, or skipped care. Without one: twenty-eight."
addw('n01_emergency_500', D(2026, 12, 17), ('CHAPTER 7', 'Are These Really the Same People?'),
    'Could you cover a $500 emergency with savings alone?',
    "68% of people struggling with bills couldn't cover a $500 emergency with savings alone. Then the surprise lands on everything else. Chapter 7 of The Infinite Domino Effect.",
    'Federal Reserve, Economic Well-Being of U.S. Households (SHED) 2025: 68% of adults struggling with bills could not cover a $500 emergency with savings alone; 41% vs 28% with at least one hardship (unpaid bills, insufficient food, skipped care) with vs without a major unexpected expense. Ashley and Mike: illustrative household, ALICE basic budget gap $1,278.50/month.', [
    S('k_house', s1, "COULD YOU COVER A [$500 EMERGENCY|R] WITH SAVINGS ALONE? AMONG PEOPLE ALREADY STRUGGLING WITH BILLS, [68% COULDN'T.|R]", 0.2,
      couple='am', label='THE EMERGENCY', start=500, vcol='R', intro=True, mood0=0.2, mood1=0.4, _illus=ILL),
    dict(S('k_house', s2, "ASHLEY AND MIKE START EVERY MONTH [$1,278 BEHIND.|R] THEN A [$500 SURPRISE.|R]", 0.3,
      couple='am', start=-1278, unit=300, mood0=0.4, mood1=0.7, _illus=ILL, _t0=5,
      events=[(at(s2, 'five hundred'), 'SURPRISE', '−$500', 500)]), tr='cut'),
    dict(S('k_house', s3, "SO SOMETHING ELSE [HAS TO WAIT.|R] A BILL. THE GROCERIES. A DOCTOR VISIT.", 0.5,
      couple='am', start=-1778, unit=300, mood0=0.7, mood1=1.0, done=[('SURPRISE', '−$500')], _illus=ILL, _t0=9,
      short=at(s3, 'A bill'), stamp_text='SOMETHING WAITS'), tr='cut'),
    S('k_print', s4, "AFTER A BIG [SURPRISE EXPENSE,|R] [41%|R] OF ADULTS HAD AN UNPAID BILL, NOT ENOUGH FOOD, OR SKIPPED CARE. WITHOUT ONE: [28%.|A]", 0.3,
      t1='ONE SURPRISE.', strike=0.0, print0=0.04, print1=at(s4, 'Without'), length=640, source='FEDERAL RESERVE SHED 2025',
      lines=[(64, 'ONE SURPRISE BILL', 34, 'MonoB', 'I'), (104, 'ADULTS, SHED 2025', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'WITH A SURPRISE  41%', 32, 'MonoB', 'R'), (240, 'WITHOUT ONE      28%', 32, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '41%', 170, 'MonoB', 'R'), (506, 'HAD A HARDSHIP', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** ONE BILL SPREADS **', 28, 'MonoB', 'R')]),
])

# n02 ---------------------------------------------------------- Chapter 13: the first rung (Stanford / ADP)
s1 = "He did everything right. So why is his first job harder to find? Marcus is applying for entry-level office jobs."
s2 = "Picture a hundred young workers in jobs like that in 2022. By mid 2026: about eighty-nine."
s3 = "In the jobs A.I. touches least, a hundred became a hundred ten."
s4 = "Marcus isn't less qualified. The first rung just has fewer places to stand. And his bills don't wait."
addw('n02_first_rung', D(2026, 12, 17), ('CHAPTER 13', 'When the First Rung Gets Narrower'),
    'He did everything right. Why is his first job harder to find?',
    "Young workers in the jobs most exposed to AI: 100 became 89. In the least exposed: 100 became 110. Chapter 13 of The Infinite Domino Effect.",
    'Stanford Digital Economy Lab / ADP payroll data, August 2026 update: workers ages 22-25, Nov 2022 to Jun 2026, employment about -11% in the most AI-exposed jobs and +10% in the least exposed (0.89 / 1.10 = about 19% relative gap). Descriptive, not proof AI caused it. Marcus: illustrative.', [
    S('k_house', s1, "HE DID [EVERYTHING RIGHT.|G] SO WHY IS HIS [FIRST JOB|A] [HARDER TO FIND?|R] MARCUS IS APPLYING FOR ENTRY-LEVEL OFFICE JOBS.", 0.2,
      label='ENTRY-LEVEL OFFICE JOBS', start=100, pre='', unit=20, vcol='I', intro=True, mood0=0.1, mood1=0.3, _illus=ILL),
    dict(S('k_house', s2, "PICTURE [100 YOUNG WORKERS|A] IN JOBS LIKE THAT IN 2022. BY MID 2026: ABOUT [89.|R]", 0.3,
      label='YOUNG WORKERS, MOST EXPOSED TO AI', start=100, pre='', unit=20, vcol='R', mood0=0.3, mood1=0.7, _illus=ILL, _t0=5,
      events=[(at(s2, 'eighty-nine'), 'BY 2026', '−11', 11)]), tr='cut'),
    dict(S('k_house', s3, "IN THE JOBS AI TOUCHES LEAST, [100|A] BECAME [110.|G]", 0.5,
      label='YOUNG WORKERS, LEAST EXPOSED', start=100, pre='', unit=22, vcol='G', mood0=0.7, mood1=0.8, done=[('MOST EXPOSED', '−11')], _illus=ILL, _t0=9,
      events=[(at(s3, 'a hundred ten'), 'LEAST EXPOSED', '+10', -10)]), tr='cut'),
    S('k_print', s4, "MARCUS ISN'T [LESS QUALIFIED.|G] THE FIRST RUNG JUST HAS [FEWER PLACES TO STAND.|R] AND HIS BILLS [DON'T WAIT.|A]", 0.3,
      t1='LESS QUALIFIED?', strike=at(s4, "isn't"), print0=0.04, print1=at(s4, 'And'), length=640, source='STANFORD / ADP, AGES 22-25, NOV 2022 - JUN 2026',
      lines=[(64, 'THE FIRST RUNG', 34, 'MonoB', 'I'), (104, 'WORKERS AGES 22-25', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'MOST EXPOSED   -11%', 32, 'MonoB', 'R'), (240, 'LEAST EXPOSED  +10%', 32, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '19%', 170, 'MonoB', 'R'), (506, 'FEWER PLACES TO STAND', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** SAME DEGREE **', 30, 'MonoB', 'R')]),
])

# n03 ---------------------------------------------------------- Chapter 7: groceries on a card (Urban Institute)
s1 = "Are you still paying for last month's groceries? Marcus and Tia are eighty dollars short, so the groceries go on a card."
s2 = "This week is covered. But next month, that eighty comes back as a bill."
s3 = "And grocery prices haven't come down. So they swipe again."
s4 = "They're not alone. Nearly nine percent of adults put groceries on a card and miss the minimum. When prices jumped a lot: over twelve percent."
addw('n03_groceries_card', D(2026, 12, 17), ('CHAPTER 7', 'Are These Really the Same People?'),
    "Are you still paying for last month's groceries?",
    "This week's groceries go on the card. Next month they come back as a bill. Chapter 7 of The Infinite Domino Effect.",
    'Urban Institute survey, December 2025, adults 18-64: 8.7% used a credit card for groceries and did not always make the minimum (7.1% in 2023); 12.4% among those who said grocery prices rose a lot, 5.2% a little, 4.8% no increase. 34.9% used a card and paid in full. Card at 2% a month as in Chapter 6. Marcus and Tia: illustrative.', [
    S('k_house', s1, "ARE YOU STILL PAYING FOR [LAST MONTH'S GROCERIES?|R] MARCUS AND TIA ARE [$80 SHORT,|R] SO THE GROCERIES GO [ON A CARD.|A]", 0.2,
      mode='card', start=0, intro=True, mood0=0.3, mood1=0.45, _illus=ILL,
      events=[(at(s1, 'card'), 'GROCERIES', '+$80', 80)]),
    dict(S('k_house', s2, "THIS WEEK IS [COVERED.|G] BUT NEXT MONTH, THAT [$80|R] COMES BACK [AS A BILL.|R]", 0.3,
      mode='card', start=80, mood0=0.45, mood1=0.6, done=[('GROCERIES', '+$80')], _illus=ILL, _t0=5), tr='cut'),
    dict(S('k_house', s3, "AND GROCERY PRICES [HAVEN'T COME DOWN.|R] SO THEY [SWIPE AGAIN.|R]", 0.5,
      mode='card', start=80, mood0=0.6, mood1=1.0, done=[('GROCERIES', '+$80')], _illus=ILL, _t0=9,
      events=[(at(s3, 'swipe'), 'GROCERIES', '+$82', 81.6)], short=at(s3, 'again'), stamp_text='SWIPE AGAIN'), tr='cut'),
    S('k_print', s4, "[THEY'RE NOT ALONE.|W] NEARLY [9%|R] OF ADULTS PUT GROCERIES ON A CARD AND [MISS THE MINIMUM.|R] WHEN PRICES JUMPED A LOT: [OVER 12%.|R]", 0.3,
      t1='JUST THEM?', strike=0.0, print0=0.04, print1=at(s4, 'When'), length=640, source='URBAN INSTITUTE, DEC 2025, ADULTS 18-64',
      lines=[(64, 'GROCERIES ON A CARD', 34, 'MonoB', 'I'), (104, 'MISSED THE MINIMUM', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'ALL ADULTS   8.7%', 34, 'MonoB', 'R'), (240, 'IN 2023      7.1%', 34, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '12.4%', 150, 'MonoB', 'R'), (506, 'WHEN PRICES ROSE A LOT', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** NOT JUST YOU **', 30, 'MonoB', 'R')]),
])

# n04 ---------------------------------------------------------- Chapter 17: a million families, $80 each
s1 = "Eighty dollars is nothing to a bank. So why does it matter? Marcus and Tia put eighty on a card every month."
s2 = "Now picture a million families doing the same. Eighty million a month. Nine hundred sixty million a year."
s3 = "All household debt? Eighteen point eight trillion. The bank barely notices."
s4 = "That's why one family's struggle can be severe while the averages look fine. Both are true. They measure different things."
addw('n04_million_families', D(2026, 12, 18), ('CHAPTER 17', 'Household Distress Can Spread Outward'),
    '$80 is nothing to a bank. So why does it matter?',
    "One family's $80 is a rounding error to a lender. A million families: $960 million a year. Still small next to $18.8 trillion. Chapter 17 of The Infinite Domino Effect.",
    'New York Fed Household Debt and Credit Report, Q2 2026: total household debt about $18.771 trillion. $80 x 1,000,000 = $80 million a month; x 12 = $960 million a year. Marcus and Tia: illustrative.', [
    S('k_house', s1, "[$80|A] IS NOTHING TO A BANK. SO [WHY DOES IT MATTER?|R] MARCUS AND TIA PUT [$80|R] ON A CARD EVERY MONTH.", 0.2,
      mode='card', start=0, intro=True, mood0=0.3, mood1=0.5, _illus=ILL,
      events=[(at(s1, 'every'), 'THIS MONTH', '+$80', 80)]),
    dict(S('k_house', s2, "NOW PICTURE [A MILLION FAMILIES|A] DOING THE SAME. [$80 MILLION|R] A MONTH. [$960 MILLION|R] A YEAR.", 0.3,
      mode='card', label='A MILLION FAMILIES', start=80, suf='M', mood0=0.5, mood1=0.6, _illus=ILL, _t0=5,
      roll=(at(s2, 'Nine'), at(s2, 'year'), 960)), tr='cut'),
    dict(S('k_house', s3, "ALL HOUSEHOLD DEBT? [$18.8 TRILLION.|A] THE BANK [BARELY NOTICES.|G]", 0.5,
      label='ALL U.S. HOUSEHOLD DEBT', start=18.8, suf='T', dec=True, vcol='I', mood0=0.6, mood1=0.9, _illus=ILL, _t0=9,
      short=at(s3, 'barely'), stamp_text='BARELY NOTICED', stamp_green=True), tr='cut'),
    S('k_print', s4, "THAT'S WHY ONE FAMILY'S STRUGGLE CAN BE [SEVERE|R] WHILE THE AVERAGES [LOOK FINE.|G] [BOTH ARE TRUE.|W] THEY MEASURE DIFFERENT THINGS.", 0.3,
      t1='AVERAGES FINE?', strike=0.0, print0=0.04, print1=at(s4, 'Both'), length=640, source='NEW YORK FED, HOUSEHOLD DEBT, Q2 2026',
      lines=[(64, 'THE SAME $80', 34, 'MonoB', 'I'), (104, 'TWO WAYS TO LOOK', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'ONE FAMILY    $80/MO', 32, 'MonoB', 'R'), (240, '1M FAMILIES $960M/YR', 32, 'MonoB', 'I'), (290, 'ALL DEBT    $18.8T', 32, 'MonoB', 'I'), (326, '---', 0, '', ''),
             (450, '0.005%', 130, 'MonoB', 'R'), (506, 'OF ALL HOUSEHOLD DEBT', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** BOTH ARE TRUE **', 30, 'MonoB', 'R')]),
])

# n05 ---------------------------------------------------------- Chapter 11: a raise and a pay cut
s1 = "She got a raise. So why is she taking home less? Tia makes twenty dollars an hour, thirty hours a week. Six hundred dollars."
s2 = "Her manager gives her a raise: twenty-one an hour. The same month, her hours drop to twenty-five."
s3 = "Five twenty-five. Seventy-five dollars less every week."
s4 = "Over a month: three hundred less. More than half the five hundred they had left. A raise and a pay cut. Only one made the announcement."
addw('n05_raise_paycut', D(2026, 12, 18), ('CHAPTER 11', 'More Work Can Be a Response'),
    'She got a raise. So why is she taking home less?',
    "$20 an hour for 30 hours: $600. $21 an hour for 25 hours: $525. A raise and a pay cut at the same time. Chapter 11 of The Infinite Domino Effect.",
    'Chapter 11 math: $20 x 30 = $600 a week; $21 x 25 = $525; $75 less a week, about $300 a month. BLS, September 2026: about 4.5 million people part time for economic reasons. Tia: illustrative.', [
    S('k_house', s1, "SHE GOT [A RAISE.|G] SO WHY IS SHE [TAKING HOME LESS?|R] TIA MAKES [$20|A] AN HOUR, [30 HOURS|A] A WEEK. [$600.|G]", 0.2,
      label="TIA'S PAY THIS WEEK", start=600, unit=130, vcol='I', intro=True, mood0=0.0, mood1=0.1, _illus=ILL),
    dict(S('k_house', s2, "HER MANAGER GIVES HER A RAISE: [$21|G] AN HOUR. THE SAME MONTH, HER HOURS DROP TO [25.|R]", 0.3,
      label="TIA'S PAY THIS WEEK", start=600, unit=130, vcol='I', mood0=0.1, mood1=0.5, _illus=ILL, _t0=5,
      events=[(at(s2, 'twenty-one'), 'RAISE', '+$30', -30), (at(s2, 'twenty-five'), 'FEWER HOURS', '−$105', 105)]), tr='cut'),
    dict(S('k_house', s3, "[$525.|A] [$75 LESS|R] EVERY WEEK.", 0.6,
      label="TIA'S PAY THIS WEEK", start=525, unit=130, vcol='R', mood0=0.5, mood1=1.0, done=[('RAISE', '+$30'), ('FEWER HOURS', '−$105')], _illus=ILL, _t0=9,
      short=at(s3, 'Seventy-five'), stamp_text='$75 LESS A WEEK'), tr='cut'),
    S('k_print', s4, "OVER A MONTH: [$300 LESS.|R] MORE THAN HALF THE [$500|A] THEY HAD LEFT. [A RAISE|G] AND [A PAY CUT.|R] ONLY ONE MADE [THE ANNOUNCEMENT.|W]", 0.3,
      t1='A RAISE?', strike=at(s4, 'raise'), print0=0.04, print1=at(s4, 'Only'), length=640,
      lines=[(64, "TIA'S RAISE", 34, 'MonoB', 'I'), (104, 'PER WEEK', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'BEFORE $20 x 30  $600', 30, 'MonoB', 'I'), (240, 'AFTER  $21 x 25  $525', 30, 'MonoB', 'R'), (276, '---', 0, '', ''),
             (450, '-$300', 160, 'MonoB', 'R'), (506, 'A MONTH', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** RAISE + PAY CUT **', 30, 'MonoB', 'R')]),
])

# n06 ---------------------------------------------------------- Chapter 10: same goal, 12 more years
s1 = "Same savings goal. So why does one family wait twelve more years? Thirty thousand dollars. Saving six hundred a month."
s2 = "That's fifty months. Just over four years."
s3 = "Now rising costs take four fifty of it. A hundred fifty a month: sixteen years and eight months."
s4 = "Both families pay every bill. Both save something. The difference is whether the goal stays in reach. At zero a month, you never get there."
addw('n06_home_goal', D(2026, 12, 18), ('CHAPTER 10', 'The Life That Keeps Getting Postponed'),
    'Same goal. Why does one family wait 12 more years?',
    "$30,000 at $600 a month: 4 years 2 months. At $150 a month: 16 years 8 months. Chapter 10 of The Infinite Domino Effect.",
    'Chapter 10 illustration: fixed $30,000 goal (for example a home down payment plus costs), zero start, no interest or withdrawals. $30,000 / $600 = 50 months; $30,000 / $150 = 200 months. Illustration, not a forecast.', [
    S('k_house', s1, "SAME [SAVINGS GOAL.|G] SO WHY DOES ONE FAMILY WAIT [12 MORE YEARS?|R] [$30,000.|A] SAVING [$600|G] A MONTH.", 0.2,
      label='SAVED EACH MONTH', start=600, unit=120, vcol='G', intro=True, mood0=0.0, mood1=0.0, _illus=ILL),
    dict(S('k_house', s2, "THAT'S [50 MONTHS.|G] JUST OVER [FOUR YEARS.|G]", 0.4,
      label='SAVED EACH MONTH', start=600, unit=120, vcol='G', mood0=0.0, mood1=0.0, _illus=ILL, _t0=5,
      short=at(s2, 'four'), stamp_text='4 YEARS, 2 MONTHS', stamp_green=True), tr='cut'),
    dict(S('k_house', s3, "NOW RISING COSTS TAKE [$450|R] OF IT. [$150|A] A MONTH: [16 YEARS AND 8 MONTHS.|R]", 0.5,
      label='SAVED EACH MONTH', start=600, unit=120, mood0=0.1, mood1=1.0, _illus=ILL, _t0=9,
      events=[(at(s3, 'four fifty'), 'RISING COSTS', '−$450', 450)], short=at(s3, 'sixteen'), stamp_text='16 YEARS, 8 MONTHS'), tr='cut'),
    S('k_print', s4, "BOTH FAMILIES [PAY EVERY BILL.|G] BOTH SAVE SOMETHING. THE DIFFERENCE IS WHETHER THE GOAL [STAYS IN REACH.|A] AT [$0|R] A MONTH, YOU [NEVER GET THERE.|R]", 0.3,
      t1='SAME GOAL.', strike=0.0, print0=0.04, print1=at(s4, 'At'), length=640,
      lines=[(64, 'THE $30,000 GOAL', 34, 'MonoB', 'I'), (104, 'TIME TO GET THERE', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, '$600/MO   4Y 2M', 34, 'MonoB', 'I'), (240, '$150/MO  16Y 8M', 34, 'MonoB', 'R'), (276, '---', 0, '', ''),
             (450, '+12.5', 160, 'MonoB', 'R'), (506, 'YEARS TO THE SAME GOAL', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** $0/MO: NEVER **', 30, 'MonoB', 'R')]),
])

# n07 ---------------------------------------------------------- Chapter 7: $90 of gas, 3 million households (Brookings)
s1 = "Could ninety dollars a month push a family under? Marcus and Tia's gas just went up ninety."
s2 = "Brookings ran the numbers. Add a thousand dollars a year to the basics. That's about eighty-three a month."
s3 = "About three million more households fall below the line."
s4 = "Already below it: forty-five point five percent of households. Not missing every bill. Just earning less than the basics cost where they live."
addw('n07_three_million', D(2026, 12, 19), ('CHAPTER 7', 'Are These Really the Same People?'),
    'Could $90 a month push a family under?',
    "Brookings: add $1,000 a year to basic costs and about 3 million more households fall below the line. 45.5% are already there. Chapter 7 of The Infinite Domino Effect.",
    'Brookings, 2024 households: 45.5% had after-tax income below local basic-needs costs (housing, food, childcare, health care, transportation, other necessities; model, not a count of missed bills). Adding $1,000 a year (about $83.33 a month) would push about 3 million more households below the line. Marcus and Tia gas +$90: illustrative, Chapter 3.', [
    S('k_house', s1, "COULD [$90 A MONTH|R] PUSH A FAMILY [UNDER?|R] MARCUS AND TIA'S GAS JUST WENT UP [$90.|R]", 0.2,
      start=500, intro=True, mood0=0.1, mood1=0.4, _illus=ILL,
      events=[(at(s1, 'ninety.'), 'GAS', '−$90', 90)]),
    dict(S('k_house', s2, "BROOKINGS RAN THE NUMBERS. ADD [$1,000 A YEAR|R] TO THE BASICS. THAT'S ABOUT [$83 A MONTH.|R]", 0.3,
      label='NEW COSTS, PER YEAR', start=1000, unit=200, vcol='R', mood0=0.4, mood1=0.5, _illus=ILL, _t0=5,
      roll=(at(s2, 'about'), at(s2, 'month'), 83)), tr='cut'),
    dict(S('k_house', s3, "ABOUT [3 MILLION MORE|R] HOUSEHOLDS [FALL BELOW THE LINE.|R]", 0.5,
      label='MORE HOUSEHOLDS BELOW THE LINE', start=0, pre='', suf='M', unit=1, vcol='R', mood0=0.5, mood1=1.0, _illus=ILL, _t0=9,
      roll=(at(s3, 'three'), at(s3, 'households'), 3), short=at(s3, 'below'), stamp_text='+3 MILLION'), tr='cut'),
    S('k_print', s4, "ALREADY BELOW IT: [45.5%|R] OF HOUSEHOLDS. [NOT MISSING EVERY BILL.|W] JUST EARNING LESS THAN [THE BASICS COST|A] WHERE THEY LIVE.", 0.3,
      t1='ALREADY UNDER?', strike=0.0, print0=0.04, print1=at(s4, 'Just'), length=640, source='BROOKINGS, 2024 HOUSEHOLDS (MODEL ESTIMATE)',
      lines=[(64, 'THE BASICS LINE', 34, 'MonoB', 'I'), (104, 'U.S. HOUSEHOLDS, 2024', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, '+$1,000/YR   +3M', 34, 'MonoB', 'R'), (240, '= ABOUT $83/MO', 34, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '45.5%', 150, 'MonoB', 'R'), (506, 'ALREADY BELOW THE LINE', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** ALMOST HALF **', 30, 'MonoB', 'R')]),
])

# n08 ---------------------------------------------------------- Chapter 15: whose tax cut?
s1 = "An investor got a tax cut. Did any of it reach this kitchen table? Say a thousand dollar dividend, taxed at thirty percent. Seven hundred kept."
s2 = "Cut the rate to fifteen. Eight fifty kept. A hundred fifty more."
s3 = "Ashley and Mike's gap: still twelve seventy-eight a month. Unless Ashley's pay goes up."
s4 = "Big tax cuts for the rich in eighteen countries: inequality grew. No clear effect on growth or jobs. The real test: did it reach the people paying the bills?"
addw('n08_tax_cut', D(2026, 12, 19), ('CHAPTER 15', 'Do Gains at the Top Reach the Table?'),
    'An investor got a tax cut. Did any of it reach this kitchen table?',
    "A $1,000 dividend at 30%: $700 kept. At 15%: $850. The investor gains $150. Ashley and Mike's gap is still $1,278.50 a month, unless something reaches them. Chapter 15 of The Infinite Domino Effect.",
    'Chapter 15: illustrative tax rates (not current brackets). Hope and Limberg, major tax cuts for the rich, 18 wealthy countries, 1965-2015: income inequality rose, no significant average effect on growth or unemployment. Yagan: 2003 U.S. dividend tax cut, no rise in investment or worker pay. Ashley and Mike: illustrative.', [
    S('k_house', s1, "AN INVESTOR GOT [A TAX CUT.|G] DID ANY OF IT REACH [THIS KITCHEN TABLE?|R] SAY A [$1,000|A] DIVIDEND, TAXED AT [30%.|R] [$700|G] KEPT.", 0.2,
      couple='am', label='THE INVESTOR KEEPS', start=1000, unit=200, vcol='I', intro=True, mood0=0.3, mood1=0.4, _illus=ILL,
      events=[(at(s1, 'thirty'), 'TAX 30%', '−$300', 300)]),
    dict(S('k_house', s2, "CUT THE RATE TO [15%.|G] [$850|G] KEPT. [$150 MORE.|G]", 0.3,
      couple='am', label='THE INVESTOR KEEPS', start=700, unit=200, vcol='G', mood0=0.4, mood1=0.5, done=[('TAX 30%', '−$300')], _illus=ILL, _t0=5,
      events=[(at(s2, 'Eight'), 'TAX CUT', '+$150', -150)]), tr='cut'),
    dict(S('k_house', s3, "ASHLEY AND MIKE'S GAP: STILL [$1,278|R] A MONTH. UNLESS ASHLEY'S [PAY GOES UP.|A]", 0.5,
      couple='am', start=-1278, unit=300, mood0=0.5, mood1=1.0, _illus=ILL, _t0=9,
      short=at(s3, 'Unless'), stamp_text='STILL $1,278 SHORT'), tr='cut'),
    S('k_print', s4, "BIG TAX CUTS FOR THE RICH IN [18 COUNTRIES:|A] [INEQUALITY GREW.|R] NO CLEAR EFFECT ON GROWTH OR JOBS. THE REAL TEST: DID IT [REACH THE PEOPLE|W] PAYING THE BILLS?", 0.3,
      t1='TRICKLE DOWN?', strike=0.0, print0=0.04, print1=at(s4, 'The real'), length=640, source='HOPE & LIMBERG, 18 COUNTRIES, 1965-2015',
      lines=[(64, 'WHERE THE $150 WENT', 34, 'MonoB', 'I'), (104, 'ONE $1,000 DIVIDEND', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'INVESTOR     +$150', 34, 'MonoB', 'G'), (240, 'ASHLEY & MIKE  $0', 34, 'MonoB', 'R'), (276, '---', 0, '', ''),
             (450, '$0', 170, 'MonoB', 'R'), (506, 'UNLESS PAY GOES UP', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** DID IT REACH THEM? **', 26, 'MonoB', 'R')]),
])

# n09 ---------------------------------------------------------- Chapter 18: $169 million of medical debt erased
s1 = "Someone erased a hundred sixty-nine million dollars of medical debt. Did it help? Eighty-three thousand people. Wiped clean."
s2 = "Two experiments. Then researchers checked their health, their care, and their finances."
s3 = "On average: no improvement."
s4 = "Why? Those debts were already in collections. The damage was done. Whether help that comes sooner works better is a different question."
addw('n09_medical_debt', D(2026, 12, 19), ('CHAPTER 18', 'The Next Five Years'),
    '$169 million of medical debt erased. Did it help?',
    "Two randomized experiments wiped out $169 million of medical debt for 83,401 people. The average result surprised researchers. Chapter 18 of The Infinite Domino Effect.",
    'Kluender et al., The Effects of Medical Debt Relief: Evidence from Two Randomized Experiments (QJE 2025): $169 million relieved for 83,401 people; in the surveyed group, no average improvement in health, use of care or financial well-being; credit effects depended on reporting. Debts were already in or near collections, so this does not test every kind of relief.', [
    S('k_house', s1, "SOMEONE ERASED [$169 MILLION|A] OF MEDICAL DEBT. [DID IT HELP?|R] [83,000 PEOPLE.|A] [WIPED CLEAN.|G]", 0.2,
      mode='card', label='MEDICAL DEBT OWED', start=169, suf='M', intro=True, mood0=0.5, mood1=0.1, _illus=ILL,
      roll=(at(s1, 'Wiped'), at(s1, 'clean'), 0), short=at(s1, 'clean'), stamp_text='WIPED CLEAN', stamp_green=True),
    dict(S('k_house', s2, "TWO EXPERIMENTS. THEN RESEARCHERS CHECKED THEIR [HEALTH,|A] THEIR [CARE,|A] AND THEIR [FINANCES.|A]", 0.3,
      mode='card', label='MEDICAL DEBT OWED', start=0, suf='M', vcol='G', mood0=0.1, mood1=0.2, _illus=ILL, _t0=5), tr='cut'),
    dict(S('k_house', s3, "ON AVERAGE: [NO IMPROVEMENT.|R]", 0.6,
      mode='card', label='MEDICAL DEBT OWED', start=0, suf='M', vcol='G', mood0=0.2, mood1=0.8, _illus=ILL, _t0=9,
      short=at(s3, 'no'), stamp_text='NO AVERAGE CHANGE'), tr='cut'),
    S('k_print', s4, "[WHY?|W] THOSE DEBTS WERE ALREADY [IN COLLECTIONS.|R] THE DAMAGE [WAS DONE.|R] WHETHER HELP THAT COMES [SOONER|G] WORKS BETTER IS A DIFFERENT QUESTION.", 0.3,
      t1='IT DID NOTHING?', strike=0.0, print0=0.04, print1=at(s4, 'Whether'), length=640, source='RANDOMIZED MEDICAL DEBT RELIEF EXPERIMENTS',
      lines=[(64, 'MEDICAL DEBT RELIEF', 34, 'MonoB', 'I'), (104, '83,401 PEOPLE', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'ERASED     $169M', 34, 'MonoB', 'G'), (240, 'ALREADY IN COLLECTIONS', 28, 'MonoB', 'R'), (276, '---', 0, '', ''),
             (450, 'TIMING', 130, 'MonoB', 'R'), (506, 'HELP CAME LATE', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** SOONER? **', 30, 'MonoB', 'R')]),
])

# n10 ---------------------------------------------------------- Chapter 7: a three-month fund (Pew)
s1 = "What would three months of savings cost this family? Ashley and Mike's basic budget: sixty-five twenty-four a month."
s2 = "Three months of that comes to nineteen thousand, five hundred and seventy-two dollars."
s3 = "But they start every month twelve seventy-eight behind. There's nothing left to save."
s4 = "Almost half of lower-income adults can't fully pay their bills. Seventy-seven percent have no three-month fund. For them, that's not a goal. It's a different life."
addw('n10_three_month_fund', D(2026, 12, 20), ('CHAPTER 7', 'Are These Really the Same People?'),
    'What would three months of savings cost this family?',
    "A three-month cushion for Ashley and Mike's basic budget: $19,572. They start every month $1,278.50 behind. Chapter 7 of The Infinite Domino Effect.",
    'Pew Research Center, summer 2026: 49% of lower-income adults could not fully pay bills in a typical month; 77% had no emergency fund covering three months (self-reported). Ashley and Mike: ALICE basic budget $6,524 a month, gap $1,278.50; 3 x $6,524 = $19,572. Illustrative household.', [
    S('k_house', s1, "WHAT WOULD [THREE MONTHS|A] OF SAVINGS COST [THIS FAMILY?|R] ASHLEY AND MIKE'S BASIC BUDGET: [$6,524|A] A MONTH.", 0.2,
      couple='am', label='BASIC BUDGET, ONE MONTH', start=6524, unit=1310, vcol='I', intro=True, mood0=0.2, mood1=0.3, _illus=ILL),
    dict(S('k_house', s2, "THREE MONTHS OF THAT COMES TO [$19,572.|R]", 0.4,
      couple='am', label='A THREE-MONTH CUSHION', start=6524, unit=4000, vcol='I', mood0=0.3, mood1=0.5, _illus=ILL, _t0=5,
      roll=(at(s2, 'nineteen'), at(s2, 'dollars.'), 19572)), tr='cut'),
    dict(S('k_house', s3, "BUT THEY START EVERY MONTH [$1,278 BEHIND.|R] THERE'S [NOTHING LEFT TO SAVE.|R]", 0.5,
      couple='am', start=-1278, unit=300, mood0=0.5, mood1=1.0, _illus=ILL, _t0=9,
      short=at(s3, 'nothing'), stamp_text='NOTHING TO SAVE'), tr='cut'),
    S('k_print', s4, "ALMOST HALF OF LOWER-INCOME ADULTS [CAN'T FULLY PAY|R] THEIR BILLS. [77%|R] HAVE NO THREE-MONTH FUND. FOR THEM, THAT'S NOT A GOAL. [IT'S A DIFFERENT LIFE.|W]", 0.3,
      t1='JUST SAVE MORE?', strike=0.0, print0=0.04, print1=at(s4, 'For'), length=640, source='PEW RESEARCH CENTER, SUMMER 2026',
      lines=[(64, 'LOWER-INCOME ADULTS', 34, 'MonoB', 'I'), (104, 'PEW, SUMMER 2026', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, "CAN'T PAY BILLS  49%", 32, 'MonoB', 'R'), (240, 'NO 3-MO FUND     77%', 32, 'MonoB', 'R'), (276, '---', 0, '', ''),
             (450, '$19,572', 120, 'MonoB', 'R'), (506, "ASHLEY & MIKE'S CUSHION", 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** A DIFFERENT LIFE **', 30, 'MonoB', 'R')]),
])

# n11 ---------------------------------------------------------- Chapters 7 and 12: twice as likely to fall behind (ALICE)
s1 = "Same kind of loan. So why is one borrower twice as likely to fall behind? Tia's student loan payment: three thirty-three a month."
s2 = "On twenty-five thousand a year, that's sixteen percent of her pay."
s3 = "On sixty thousand, the same payment is about seven percent."
s4 = "Borrowers below the basic-needs line: twenty-six percent behind or in collections. Above it: thirteen. The loan isn't the whole story. The income is."
addw('n11_loan_behind', D(2026, 12, 20), ('CHAPTER 12', 'The First Job Pays for More'),
    'Same kind of loan. Why is one borrower twice as likely to fall behind?',
    "Student loan borrowers below the basic-needs line: 26% behind or in collections. Above it: 13%. Chapters 7 and 12 of The Infinite Domino Effect.",
    'United For ALICE: among student-loan borrowers, 26% below the ALICE threshold reported being behind or in collections vs 13% above it (does not show which came first). Tia: $333 a month; on $25,000 a year that is 16% of pay; on $60,000, 6.7%. Illustrative.', [
    S('k_house', s1, "SAME KIND OF LOAN. SO WHY IS ONE BORROWER [TWICE AS LIKELY|R] TO FALL BEHIND? TIA'S STUDENT LOAN PAYMENT: [$333|R] A MONTH.", 0.2,
      label='LOAN PAYMENT, EACH MONTH', start=333, unit=70, vcol='R', intro=True, mood0=0.2, mood1=0.3, _illus=ILL),
    dict(S('k_house', s2, "ON [$25,000|A] A YEAR, THAT'S [16%|R] OF HER PAY.", 0.3,
      label='SHARE OF HER PAY', start=16, pre='', suf='%', unit=3.2, vcol='R', mood0=0.3, mood1=0.8, _illus=ILL, _t0=5), tr='cut'),
    dict(S('k_house', s3, "ON [$60,000,|G] THE SAME PAYMENT IS ABOUT [7%.|G]", 0.5,
      label='SHARE OF HER PAY', start=16, pre='', suf='%', unit=3.2, vcol='G', mood0=0.8, mood1=0.2, _illus=ILL, _t0=9,
      roll=(at(s3, 'about'), at(s3, 'percent'), 6.7)), tr='cut'),
    S('k_print', s4, "BORROWERS BELOW THE BASIC-NEEDS LINE: [26%|R] BEHIND OR IN COLLECTIONS. ABOVE IT: [13%.|A] THE LOAN [ISN'T THE WHOLE STORY.|W] [THE INCOME IS.|R]", 0.3,
      t1='SAME LOAN?', strike=0.0, print0=0.04, print1=at(s4, 'The loan'), length=640, source='UNITED FOR ALICE, STUDENT-LOAN BORROWERS',
      lines=[(64, 'STUDENT LOANS', 34, 'MonoB', 'I'), (104, 'BEHIND OR IN COLLECTIONS', 26, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'BELOW THE LINE  26%', 34, 'MonoB', 'R'), (240, 'ABOVE THE LINE  13%', 34, 'MonoB', 'I'), (276, '---', 0, '', ''),
             (450, '2x', 170, 'MonoB', 'R'), (506, 'AS LIKELY TO FALL BEHIND', 26, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** THE INCOME IS **', 30, 'MonoB', 'R')]),
])

# n12 ---------------------------------------------------------- Chapter 19: what isn't on the statement
s1 = "They paid every bill. So what isn't on any statement? Marcus and Tia were eighty dollars short a month."
s2 = "They borrowed four eighty to stay current. Every bill, paid."
s3 = "The wedding date moved. The talks about a baby got shorter. A five-year plan became a thirty-six year one."
s4 = "A bank balance can record what an evening cost. It can't record what it costs to have no evenings left to share."
addw('n12_not_on_statement', D(2026, 12, 20), ('CHAPTER 19', 'While a Life Keeps Shrinking'),
    "They paid every bill. So what isn't on any statement?",
    "Marcus and Tia never missed a bill. What it cost them wasn't on any statement. Chapter 19 of The Infinite Domino Effect.",
    'Chapter 19 recap of the book\'s illustrative household: $80 a month short, $480 borrowed on a card to stay current; $30,000 goal at $500 a month (5 years) vs $70 a month (about 36 years), Chapter 10.', [
    S('k_house', s1, "THEY PAID [EVERY BILL.|G] SO WHAT [ISN'T ON ANY STATEMENT?|R] MARCUS AND TIA WERE [$80 SHORT|R] A MONTH.", 0.2,
      mode='card', start=0, intro=True, mood0=0.3, mood1=0.5, _illus=ILL,
      events=[(at(s1, 'short'), 'MONTH 1', '+$80', 80)]),
    dict(S('k_house', s2, "THEY BORROWED [$480|R] TO STAY CURRENT. [EVERY BILL, PAID.|G]", 0.3,
      mode='card', start=80, mood0=0.5, mood1=0.6, done=[('MONTH 1', '+$80')], _illus=ILL, _t0=5,
      roll=(at(s2, 'four'), at(s2, 'current.'), 480), short=at(s2, 'paid'), stamp_text='EVERY BILL PAID', stamp_green=True), tr='cut'),
    dict(S('k_house', s3, "THE [WEDDING DATE|A] MOVED. THE TALKS ABOUT [A BABY|A] GOT SHORTER. A [5-YEAR PLAN|G] BECAME A [36-YEAR ONE.|R]", 0.5,
      label='YEARS TO THEIR GOAL', start=5, pre='', suf=' YRS', unit=8, vcol='R', mood0=0.6, mood1=1.0, _illus=ILL, _t0=9,
      roll=(at(s3, 'thirty-six'), at(s3, 'one.'), 36)), tr='cut'),
    S('k_print', s4, "A BANK BALANCE CAN RECORD [WHAT AN EVENING COST.|A] IT CAN'T RECORD WHAT IT COSTS TO HAVE [NO EVENINGS LEFT|R] TO SHARE.", 0.3,
      t1='EVERY BILL PAID.', strike=0.0, print0=0.04, print1=at(s4, "It"), length=640,
      lines=[(64, 'WHAT IT COST', 34, 'MonoB', 'I'), (104, 'MARCUS & TIA', 28, 'Mono', 'I'), (140, '---', 0, '', ''),
             (190, 'BORROWED      $480', 34, 'MonoB', 'R'), (240, 'WEDDING      MOVED', 34, 'MonoB', 'I'), (290, 'BABY         LATER', 34, 'MonoB', 'I'), (326, '---', 0, '', ''),
             (450, '36 YRS', 130, 'MonoB', 'R'), (506, 'TO THE SAME GOAL', 28, 'MonoB', 'I'), (540, '---', 0, '', ''),
             (592, '** NOT ON A STATEMENT **', 26, 'MonoB', 'R')]),
])
