"""Post captions for the 16 blueprint videos (TikTok/Instagram text, YouTube title + description)."""
import datetime, json
from specs import V
LAUNCH = datetime.date(2026, 12, 15)
SITE = 'https://sstradess.github.io/infinite-domino-effect-media/'

C = {
 'bp_01_guilt_gifts': ("38% of Gen Z will buy gifts for people they don't even like this year.", "Have you ever bought a gift out of guilt?",
                       "Beyond Finance / Talker Research, Oct 2026.", "#holidayseason #genz #giftideas #booktok #moneytok", "38% of Gen Z will buy gifts for people they don't like"),
 'bp_02_skip_rent': ("46% of Gen Z have delayed or skipped rent to afford the holidays.", "Has December ever pushed your rent late?",
                     "Accredited Debt Relief survey, Oct 2026. Eviction research as cited in Chapter 9.", "#rent #genz #holidaydebt #booktok #moneytok", "Nearly half of Gen Z skipped rent for the holidays"),
 'bp_03_chip_in_dinner': ("Is it cringe to charge guests $20 for Christmas dinner?", "Would you pay the $20? Be honest.",
                          "Omnisend survey, Sept 2026. Dinner split is illustrative.", "#christmasdinner #hosting #costofliving #booktok #moneytok", "Is it cringe to charge $20 for Christmas dinner?"),
 'bp_04_toy_aisle': ("Toy prices are up 6.6% in a year. The $20 gift rings up closer to $30.", "Did your gift list shrink this year?",
                     "BLS CPI, Sept 2026, via Reuters. Tariff explainer from Chapter 14.", "#christmasshopping #tariffs #parents #booktok #moneytok", "Toy prices are up 6.6%. Who actually pays a tariff?"),
 'bp_05_heat_or_eat': ("Heating this winter: about $1,030 for the average household. 1 in 6 are already behind on utilities.", "Thermostat down or grocery cart smaller?",
                       "NEADA projection via ConsumerAffairs; Poverty Tracker as cited in the book.", "#heatingbill #winter #costofliving #booktok #moneytok", "Heat or eat: the $1,030 winter"),
 'bp_06_premiums': ("Marketplace health premiums: +26% this year, +13% next year.", "Did your premium go up this year?",
                    "KFF, Oct 2026; Washington Post example via WJLA.", "#healthinsurance #openenrollment #costofliving #booktok #moneytok", "Health premiums up twice in two years"),
 'bp_07_hidden_spending': ("Nearly 1 in 3 have hidden holiday spending or debt from family or friends.", "You don't have to answer out loud.",
                           "ConsumerAffairs survey, 2025 holiday season.", "#moneysecrets #relationships #holidaydebt #booktok #moneytok", "1 in 3 hid holiday spending from family"),
 'bp_08_since_2020': ("What cost $1,000 in early 2020 costs about $1,290 today.", "Did your paycheck keep up?",
                      "BLS CPI inflation calculator via Finder; Harvard JCHS as cited in the book.", "#inflation #costofliving #paycheck #booktok #moneytok", "$1,000 in 2020 is $1,290 today"),
 'bp_09_moneymaxxing': ("They moneymaxxed everything. Found $73. Their gap is $1,278 a month.", "Has a money hack ever closed a real gap for you?",
                        "Ashley and Mike are illustrative; gap from the ALICE budget in Chapter 2.", "#moneymaxxing #budgeting #moneytok #booktok #personalfinance", "Moneymaxxing vs a $1,278 gap"),
 'bp_10_making_do': ("Making do is the new status symbol. Or is it a life getting smaller?", "Lifestyle or necessity? Which is it for you?",
                     "YouGov, Feb–Mar 2026, via Statista.", "#underconsumptioncore #makingdo #costofliving #booktok #moneytok", "Making do: lifestyle or a shrinking life?"),
 'bp_11_ask_ai': ("64% of Gen Z have asked AI about a money problem. Here's what the advice misses.", "Have you asked AI about your budget?",
                  "Wakefield Research for National Debt Relief, Sept 2026. Ashley and Mike are illustrative.", "#ai #budgeting #genz #booktok #moneytok", "I asked AI to fix a $1,278 gap"),
 'bp_12_snap_hours': ("SNAP work rules now reach adults up to 64, parents of teens and veterans.", "Who sets your hours: you or your manager?",
                      "AP reporting via Spectrum News and ABC7; Poverty Tracker as cited in the book.", "#snap #foodassistance #work #booktok #moneytok", "SNAP's 80-hour rule, explained"),
 'bp_13_same_flat_tire': ("Same flat tire. Same $400 repair. Two very different outcomes.", "Could you cover $400 today?",
                          "Federal Reserve SHED 2025, as cited in Chapter 9.", "#emergencyfund #carrepair #costofliving #booktok #moneytok", "Same $400 repair, two households"),
 'bp_14_save_more': ("'Save more' is the #1 money resolution again. 3 in 4 missed last year's goals.", "What's your money resolution this year?",
                     "Vanguard survey via Yahoo Finance. Savings plan is illustrative.", "#newyearsresolution #savemoney #budgeting #booktok #moneytok", "Why 'save more' keeps failing"),
 'bp_15_vision_board': ("Vision board season. Here's what the math says about the next five years.", "What's on your board this year?",
                        "Illustrative scenarios from Chapter 18.", "#visionboard #newyear #goals #booktok #moneytok", "Vision board vs the next 5 years"),
 'bp_16_this_time_last_year': ("Everyone's posting 'this time last year.' Here's the one nobody posts.", "Was your year a straight line?",
                               "Poverty Tracker (Columbia / Robin Hood), as cited in Chapter 8.", "#thistimelastyear #yearinreview #costofliving #booktok #moneytok", "The 'this time last year' nobody posts"),
}

def countdown(d):
    days = (LAUNCH - d).days
    if days > 1: return f'Out December 15, {days} days to go. Kindle pre-order is live now.'
    if days == 1: return 'Out tomorrow, December 15. Kindle pre-order is live now.'
    return 'Out now in paperback, hardcover and Kindle.'

def posts(key):
    d = V[key][0]; hook, ask, src, tags, yt = C[key]
    social = f"{hook}\n\n{ask}\n\nFrom The Infinite Domino Effect by Samuel Spera. {countdown(d)} " + \
             ("Pre-order and free first 4 chapters: link in bio." if d < LAUNCH else "Free first 4 chapters: link in bio.") + f"\n\n{tags}"
    ytdesc = f"{ask}\n\n{src} From The Infinite Domino Effect by Samuel Spera. {countdown(d)}\n\nFree first 4 chapters: {SITE}\n\nNarration uses an AI voice.\n\n#shorts " + ' '.join(tags.split()[:3])
    return dict(date=str(d), social=social, first_comment=ask + ' 👇', yt_title=f'{yt} #shorts', yt_desc=ytdesc)

if __name__ == '__main__':
    json.dump({k: posts(k) for k in C}, open('captions.json', 'w'), indent=1, ensure_ascii=False)
    print(posts('bp_01_guilt_gifts')['social'])
