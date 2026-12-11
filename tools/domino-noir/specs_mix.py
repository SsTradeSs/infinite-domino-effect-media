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
