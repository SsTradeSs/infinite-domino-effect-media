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
def end3(prompt, date):
    e = end(prompt, date); e['type'] = 'k_end3'; return e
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
