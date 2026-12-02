"""reality.is.your.choice — Reel cut (layer 3, reel.py). Week 1, London DJ voice.

Each video is a list of beats. A beat's `say` is the slice of the narration it sits under; the beats of a
video joined together must equal the full take (voices/takes/<key>.wav, timed by voices/align.py).
Four steps still hold: stakes -> big question -> head fake -> re-hook. Every on-screen number is real
and sourced on screen, or labelled as an illustration / example.
"""
import datetime
D = datetime.date
CHANNEL = 'reality'
HANDLE = '@reality.is.your.choice'
V = {}


def B(type, say, **P):
    return dict(type=type, say=say, P=P)


def door(say, sub='FOLLOW FOR THE WAY OUT'):
    return B('door', say, lines=['REALITY IS', 'YOUR CHOICE.'], handle=HANDLE, sub=sub)


GALLUP = 'GALLUP · U.S. EMPLOYEES · Q3 2026'
SHED = 'FEDERAL RESERVE SHED · SURVEY OCT 2025'

# 001 Reality Check: 29% are checked in
V['ryc_001_the_box'] = (D(2026, 12, 7), [
    B('crowd', "Right, you lot. Only twenty-nine percent of American workers",
      lit=29, litcol='G', label='ENGAGED AT WORK', source=GALLUP),
    B('gauge', "are actually into their jobs.", title='HOW INTO THEIR JOB', left='CHECKED OUT', right='ALL IN', frm=0.5, to=0.29, swing=0.6),
    B('stat', "Lowest in fifteen years.", label='LOWEST ENGAGEMENT IN', frm=0, to=15, suf=' YEARS', col='R', source=GALLUP, hero=False),
    B('cycle', "So why does everyone else stay?", label='SAME DAY', n=2, bubble='?'),
    B('flip', "'Cause the box pays every Friday.", frm='MON', to='FRI', sub='PAYDAY', prop='box', flip=0.35),
    B('box', "And the walls? That's just what people think.", title='WHAT PEOPLE THINK',
      walls=['STEADY CHECK', 'BILLS DUE FRIDAY', 'WHAT WILL THEY THINK', 'STAY IN YOUR LANE'], walls_f=0.05),
    B('xpill', "Everyone says just quit. Nah.", q='JUST QUIT', a='', strike=0.8, reveal=5),
    B('box', "Quitting with no plan is the same box, with less money.", title='SAME BOX, LESS MONEY',
      walls=['NO PLAN', 'NO INCOME'], walls_f=0.25, wall_col='R'),
    B('word', "Build the exit first.", lines=['BUILD THE', 'EXIT FIRST.'], col='G'),
    B('chainspot', "One skill. One side income. A bit of cushion. Then you choose.",
      labels=['ONE SKILL', 'SIDE INCOME', 'A CUSHION', 'YOUR TERMS'], last_col='G'),
    B('switch', "Nobody's coming to flip that switch for you. You flip it.", off='WAITING FOR PERMISSION', on='YOUR MOVE', flip=0.8),
    B('box', "Those walls were never locked.",
      walls=['STEADY CHECK', 'BILLS DUE FRIDAY', 'WHAT WILL THEY THINK', 'STAY IN YOUR LANE'], walls_t=0.0, walls_stagger=0.0, **{'break': 0.6}),
    door("Reality is your choice. Make yours."),
])

# 009 The Long Game: the flat part
V['ryc_009_the_flat_part'] = (D(2026, 12, 7), [
    B('desk', "Three hundred dollars a month,", screen=dict(kind='type', text='$300 / MONTH', label='AUTO-INVEST', **{'from': 0.0, 'to': 0.45}), zoom=0.0),
    B('flip', "at seven percent a year, for thirty years.", frm='2026', to='2056', sub='7% A YEAR · ILLUSTRATION', flip=0.45),
    B('curve', "About three hundred sixty-six thousand dollars.", frm=0, to=366000, shape='up', col='G', label='ABOUT', xl='YEAR 0', xr='YEAR 30',
      source='OUR MATH · $108K DEPOSITED · 7%/YR · NOT A PROMISE'),
    B('desks', "But here's why people quit.", pill='MOST QUIT EARLY', fade=0.3, keep=4, counter='STILL INVESTING'),
    B('years', "For years, it looks like absolutely nothing's happening.", years=[2026, 2027, 2028, 2029, 2030, 2031], bubble='?', walk=True, pill='NOTHING YET'),
    B('xpill', "Everyone says if it worked, you'd see it by now. Nope.", q="YOU'D SEE IT BY NOW", a='', strike=0.86, reveal=5),
    B('desk', "Most growth curves are flat before they bend.", screen=dict(kind='chart', up=True, label='GROWTH', **{'from': 0.0, 'to': 0.95}), zoom=0.0),
    B('cycle', "Show up. Stack it. Stay boring.", label='SHOWED UP', n=3),
    B('gears', "Let time do the heavy lifting.", pill='TIME DOES THE WORK', spokes=['calendar', 'dollar', 'clock', 'check']),
    B('gauge', "No results yet isn't a no.", title='NO RESULTS YET', left='NO', right='NOT YET', frm=0.1, to=0.82, swing=0.7),
    B('word', "It's a not yet.", lines=["IT'S A", 'NOT YET.'], col='G'),
    door("Reality is your choice. Keep stacking."),
])

# 002 Worst Case: A Job
V['ryc_002_worst_case'] = (D(2026, 12, 8), [
    B('stat', "Here's a stat nobody tells you. About four in five new businesses are still open after year one.",
      pill='NOBODY TELLS YOU THIS', label='NEW BUSINESSES STILL OPEN AFTER YEAR ONE', frm=0, to=80, pre='ABOUT ', suf='%', col='G', size=120,
      prop='store', done=0.85, source='BLS · BUSINESS EMPLOYMENT DYNAMICS · 2013 COHORT'),
    B('notify', "So what's the actual worst case if yours flops?", pill='WHAT IF IT FLOPS?', n=3, icon='bubble'),
    B('desk', "You get a job. Like everyone who told you not to try.", screen=dict(kind='text', text='YOU GET\nA JOB', **{'from': 0.0}), zoom=None, pill='THE WORST CASE'),
    B('xpill', "Everyone says don't risk it. Wrong question.", q="DON'T RISK IT", a='', strike=0.7, reveal=5),
    B('word', "Risk small.", lines=['RISK', 'SMALL.'], col='G'),
    B('cycle', "Nights and weekends, with money you can afford to lose.", label='NIGHTS & WEEKENDS', n=4, times=True),
    B('versus', "Worst case, you learn to sell and you're back where you started. Best case, you never go back.",
      left=dict(tag='WORST CASE', value='A JOB', sub='+ YOU CAN SELL NOW', prop='laptop', lit=False),
      right=dict(tag='BEST CASE', value='YOURS', sub='NEVER GO BACK', prop='store', at=0.55, col='G')),
    B('switch', "The default life isn't the safe option. It's just the one nobody questioned.", off='THE DEFAULT', on='YOUR CALL', flip=0.75),
    door("Reality is your choice. Start small. Start now."),
])

# 003 Dumb in Motion
V['ryc_003_dumb_in_motion'] = (D(2026, 12, 7), [
    B('stat', "Right, you lot! Across ninety-four tests,", label='ACROSS', frm=0, to=94, suf=' TESTS', hero=False, done=0.9,
      source='GOLLWITZER & SHEERAN · META-ANALYSIS · 2006'),
    B('tracer', "one tiny if-then plan made people way more likely to hit their goals.", left='target', right='check', right_label='GOAL HIT', checks=2, link=0.55),
    B('years', "So why are you still just planning?", years=['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT'], bubble='...', pill='STILL PLANNING'),
    B('box', "'Cause planning feels safe. Nobody can judge a plan.", title='STUCK IN THE PLAN',
      walls=['ONE MORE VIDEO', 'PERFECT TIMING', 'WHAT IF IT FLOPS', 'NOT READY YET'], walls_f=0.1),
    B('xpill', "Everyone says plan it perfectly first. Nah.", q='PLAN IT PERFECTLY', a='', strike=0.85, reveal=5),
    B('versus', "A dumb plan in motion beats a perfect plan in your head.",
      left=dict(tag='PERFECT PLAN', value='IN YOUR HEAD', prop='brain', lit=False),
      right=dict(tag='DUMB PLAN', value='IN MOTION', prop='rocket', at=0.1, col='G')),
    B('desks', "A photo teacher split his class.", pill='ONE CLASS, SPLIT IN TWO', fade=5, keep=4),
    B('versus', "One perfect photo, or as many as possible.",
      left=dict(tag='QUALITY GROUP', frm=0, to=1, suf=' PHOTO', prop='camera', lit=False, sub='ONE PERFECT SHOT'),
      right=dict(tag='QUANTITY GROUP', frm=0, to=100, suf='+', prop='camera', at=0.45, sub='AS MANY AS POSSIBLE')),
    B('word', "The best shots? The quantity group.", lines=['BEST SHOTS:', 'QUANTITY.'], col='G', pill="UELSMANN'S CLASS · VIA ART & FEAR"),
    B('desk', "So write one line. If it's seven p.m., I open the laptop.",
      screen=dict(kind='type', text="IF 7PM: OPEN LAPTOP", label='MY ONE LINE', **{'from': 0.05, 'to': 0.9}), zoom=0.0),
    B('cycle', "Then do it again tomorrow.", label='DAYS IN A ROW', n=2),
    B('switch', "Nobody's flipping that switch for you. You flip it.", off='STILL PLANNING', on='IN MOTION', flip=0.75),
    door("Reality is your choice. Get moving.", 'FOLLOW FOR DAILY MOTION'),
])

# 004 The Attraction Lie
V['ryc_004_attraction_lie'] = (D(2026, 12, 9), [
    B('couch', "Picturing your dream life can make you less likely to get it.", pill='JUST PICTURING IT'),
    B('stat', "Not me saying that. Twenty years of research.", label='OF RESEARCH ON POSITIVE FANTASIES', frm=0, to=20, suf=' YEARS', hero=False,
      source='OETTINGEN & MAYER 2002 · OETTINGEN & REININGER 2016', done=0.8),
    B('tracer', "Why? 'Cause your brain gets a little taste of the win,", left='brain', right='star', right_label='FEELS LIKE A WIN', link=0.6),
    B('tracer', "relaxes, and goes, job done.", left='brain', right='check', right_label='JOB DONE?', battery=(0.9, 0.15, 'DRIVE'), link=0.2),
    B('xpill', "So everyone says just manifest it. Nah.", q='JUST MANIFEST IT', a='', strike=0.8, reveal=5),
    B('goal', "Picture it, then picture what's in the way, then make a plan.", prize='THE WISH', progress=0.5, pole="WHAT'S IN THE WAY"),
    B('chainspot', "Wish. Outcome. Obstacle. Plan.", labels=['WISH', 'OUTCOME', 'OBSTACLE', 'PLAN'], last_col='G'),
    B('word', "It's literally called WOOP.", lines=["IT'S CALLED", 'WOOP.'], col='G', pill='OETTINGEN · WOOP'),
    B('switch', "Dreaming's free. Moving is the bit that pays.", off='DREAMING', on='MOVING', flip=0.5),
    door("Reality is your choice. Picture it, then plan it."),
])

# 005 The Laws, Honestly: series trailer
V['ryc_005_laws_trailer'] = (D(2026, 12, 7), [
    B('stat', "There's a book with forty-eight laws of power,", label='THE 48 LAWS OF POWER', frm=0, to=48, suf=' LAWS', col='A', prop='book',
      source='ROBERT GREENE · 1998', done=0.8),
    B('pick', "and most people use it to mess with each other. Boring.", pill='USED ON PEOPLE', fly=0.3),
    B('box', "Playing mind games on your mates keeps you small. Same circle, same money, same drama.", title='POWER, MISUSED',
      walls=['MIND GAMES', 'SAME CIRCLE', 'SAME MONEY', 'DRAMA'], walls_f=0.35, wall_col='R'),
    B('xpill', "So forget dark psychology.", q='DARK PSYCHOLOGY', a='', strike=0.5, reveal=5),
    B('tracer', "Use the laws on the market. Your prices, your pitch, your career.", left='book', right='dollar', right_label='THE MARKET', checks=3, link=0.3),
    B('chainspot', "Say less when you negotiate. Act boldly. Plan to the end. Know when to stop.",
      labels=['SAY LESS', 'ACT BOLDLY', 'PLAN TO THE END', 'KNOW WHEN TO STOP'], last_col='G'),
    B('flip', "New series. One law a week.", frm='00', to='01', sub='ONE LAW A WEEK', prop='book', flip=0.3),
    B('word', "Used on money, not on people.", lines=['ON MONEY.', 'NOT PEOPLE.'], col='G', pill='THE LAWS, HONESTLY'),
    door("Reality is your choice. Play it smarter.", 'FOLLOW FOR THE LAWS, HONESTLY'),
])

# 006 Stop Larping
V['ryc_006_stop_larping'] = (D(2026, 12, 11), [
    B('dash', "That income screenshot? Could be fake.", header="TODAY'S REVENUE", frm=0, to=48210, rows=[('NEW ORDER', '+$997'), ('NEW ORDER', '+$997')],
      tag='EXAMPLE · NOT REAL DATA', done=0.5),
    B('desk', "People literally fake their dashboards to sell you courses.", screen=dict(kind='rows', rows=[('COURSE SALE', '+$1,997'), ('COURSE SALE', '+$1,997')], label='EDIT MODE', **{'from': 0.1, 'to': 0.6}),
      zoom=0.45, pill='FAKE DASHBOARDS · MONEYWISE'),
    B('versus', "Why fake it? 'Cause looking rich gets attention. Being rich is quiet.",
      left=dict(tag='LOOKING RICH', value='LOUD', prop='watch', lit=True, col='R'),
      right=dict(tag='BEING RICH', value='QUIET', prop='lock', at=0.7, col='G')),
    B('desk', "Nobody posts their savings account.", screen=dict(kind='text', text='SAVINGS\nNOT POSTED', **{'from': 0.0}), zoom=0.1),
    B('xpill', "Everyone says fake it till you make it. Nah.", q='FAKE IT TILL YOU MAKE IT', a='', strike=0.85, reveal=5),
    B('word', "Stop larping the lifestyle. Rehearse the habits.", lines=['REHEARSE', 'THE HABITS.'], col='G', pill='STOP LARPING'),
    B('chainspot', "Wake up on time. Make the call. Do the reps. Boring rich beats fake rich.",
      labels=['WAKE UP', 'MAKE THE CALL', 'DO THE REPS', 'BORING RICH'], last_col='G'),
    B('switch', "Real rich doesn't need an audience.", off='LOOKING RICH', on='BEING RICH', flip=0.6),
    door("Reality is your choice. Keep it real."),
])

# 007 Autopilot: the 95% myth
V['ryc_007_the_95_myth'] = (D(2026, 12, 8), [
    B('crowd', "Okay, this one's wild. Forty-three percent of what you did today,", lit=43, litcol='R', label='ACTIONS DONE ON HABIT',
      source='WOOD, QUINN & KASHY · 2002 · DIARY STUDY'),
    B('cycle', "you didn't even decide.", label='ON AUTOPILOT', n=2, bubble=''),
    B('stat', "And you've heard the ninety-five percent thing, yeah?", pill='YOU HEARD THIS ONE', label='"SUBCONSCIOUS"', frm=0, to=95, suf='%', col='A', hero=False, done=0.7),
    B('flip', "That you were programmed before age seven?", frm='00', to='07', sub='"PROGRAMMED BY AGE 7"', flip=0.4),
    B('gauge', "There's no study behind that number.", title='EVIDENCE FOR "95%"', left='NONE', right='SOLID', frm=0.5, to=0.0, marks=3, marks_label='NO STUDY FOUND'),
    B('xpill', "And affirmations won't shift a habit.", q='REPEAT AFFIRMATIONS', a='', strike=0.6, reveal=5),
    B('word', "Habits follow cues.", lines=['HABITS', 'FOLLOW CUES.'], col='G'),
    B('chainspot', "Move the phone. Change the room. Repeat it. The habit follows.",
      labels=['MOVE THE CUE', 'CHANGE THE ROOM', 'REPEAT', 'NEW DEFAULT'], last_col='G'),
    B('switch', "You don't need a new brain. You need a new default.", off='AUTOPILOT', on='YOUR DESIGN', flip=0.6),
    door("Reality is your choice. Decide what you repeat."),
])

# 008 Reality Check: the $400 test
V['ryc_008_the_400_test'] = (D(2026, 12, 7), [
    B('dash', "Quick one. If a four-hundred-dollar bill hit you today, could you pay it in cash?", header='SURPRISE BILL', frm=0, to=-400,
      rows=[('CAR REPAIR', '−$400')], tag='THE $400 TEST', done=0.5),
    B('pick', "Thirty-seven percent of adults couldn't.", label="COULDN'T COVER IT IN CASH", frm=0, to=37, suf='%', pill=SHED, fly=0.1),
    B('tracer', "So why's everyone so stretched?", left='dollar', right='card', right_label='BILLS', battery=(0.9, 0.08, 'LEFT OVER'), link=0.5),
    B('desk', "'Cause every raise turns into a new bill before it ever hits savings.", screen=dict(kind='rows', rows=[('NEW PHONE', '−'), ('CAR NOTE', '−'), ('SUBSCRIPTIONS', '−')], label='WHERE THE RAISE WENT', **{'from': 0.15, 'to': 0.8}), zoom=0.05),
    B('xpill', "Everyone says start investing right now. Hold on.", q='INVEST RIGHT NOW', a='', strike=0.75, reveal=5),
    B('stat', "First, build a buffer. One month of bills. Then invest.", pill='BUFFER FIRST', pill_col='G', label='MONTHS OF BILLS COVERED',
      frm=0, to=1, suf=' MONTH', col='G', prop='lock', done=0.6),
    B('chainspot', "Small auto-transfer every payday. Separate account. Don't touch it. One month covered.",
      labels=['AUTO-TRANSFER', 'SEPARATE ACCOUNT', "DON'T TOUCH IT", 'ONE MONTH COVERED'], last_col='G'),
    B('switch', "A buffer is freedom you can actually feel.", off='ONE BILL FROM PANIC', on='BREATHING ROOM', flip=0.4),
    door("Reality is your choice. Build the cushion."),
])

# 010 The Middle
V['ryc_010_the_middle'] = (D(2026, 12, 8), [
    B('ring', "Halfway to a goal is where motivation dips.", title='HALFWAY', label='PROGRESS', frm=0, to=50, target='WHERE MOTIVATION DIPS', col='A'),
    B('flip', "Psychologists literally measured it.", frm='0000', to='2011', sub='BONEZZI ET AL. · PSYCH SCIENCE', flip=0.2),
    B('goal', "Why? 'Cause the start feels miles behind you, and the finish still feels miles away.", prize='THE GOAL', progress=0.5,
      note_l=('START', 'MILES BACK'), note_r=('FINISH', 'MILES AWAY')),
    B('xpill', "Everyone says just push through. Nah.", q='JUST PUSH THROUGH', a='', strike=0.8, reveal=5),
    B('word', "Shrink the next target, so every step feels big again.", lines=['SHRINK THE', 'NEXT TARGET.'], col='G'),
    B('chainspot', "Next ten pages. Next five clients. Next one week. Win small, win often.",
      labels=['NEXT 10 PAGES', 'NEXT 5 CLIENTS', 'NEXT ONE WEEK', 'WIN OFTEN'], last_col='G'),
    B('gauge', "The middle isn't failing. It's just the middle.", title='WHERE YOU ARE', left='FAILING', right='DONE', frm=0.1, to=0.5, colour=False, swing=0.6),
    door("Reality is your choice. Keep going."),
])

# 011 Day One: record year
V['ryc_011_record_year'] = (D(2026, 12, 10), [
    B('stat', "Americans filed a record three point two three million business applications in just six months.",
      pill='A RECORD', label='U.S. BUSINESS APPLICATIONS · JAN–JUN 2026', frm=0, to=3.23, dec=2, suf='M', col='G', prop='store', done=0.75,
      source='U.S. CENSUS BUREAU VIA BUSINESS REPORT'),
    B('years', "So why haven't you started?", years=['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN'], bubble='?', pill='NOT STARTED YET'),
    B('box', "Waiting for the perfect idea, the perfect logo, the perfect time?", title='STILL WAITING',
      walls=['PERFECT IDEA', 'PERFECT LOGO', 'PERFECT TIME', 'PERMISSION'], walls_f=0.0),
    B('xpill', "Forget the logo. A business isn't a name or a fancy LLC.", q='PERFECT LOGO FIRST', a='', strike=0.2, reveal=5),
    B('pick', "It's one person paying you.", pill='ONE PAYING CUSTOMER', fly=0.05, target=(3, 4)),
    B('chainspot', "Pick a problem. Offer a fix. Get one yes. Then do it again.",
      labels=['PICK A PROBLEM', 'OFFER A FIX', 'GET ONE YES', 'DO IT AGAIN'], last_col='G'),
    B('windows', "Millions started this year. You can be one of them.", years=(2025, 2026), move=0.15,
      left=dict(kind='lock', label='WAITING'), right=dict(kind='tiles', tiles=['DAY 1', 'DAY 2', 'DAY 3'], tile_icon='check', value='STARTED', value_label='YOU')),
    door("Reality is your choice. Start today."),
])

# 012 The Crowd: the safe path, priced
V['ryc_012_safe_path'] = (D(2026, 12, 8), [
    B('stat', "Recent grads: forty-two and a half percent are working jobs that don't even need their degree.",
      label="RECENT GRADS IN JOBS THAT DON'T NEED THE DEGREE", frm=0, to=42.5, dec=1, suf='%', col='R', prop='cap', done=0.7,
      source='NEW YORK FED · Q3 2026'),
    B('chainspot', "And they did everything right. School, loans, the safe path.", labels=['GOOD GRADES', 'SCHOOL', 'LOANS', 'SAFE PATH'], last_col='W'),
    B('desks', "So what happened?", pill='DID EVERYTHING RIGHT', fade=0.2, keep=1),
    B('xpill', "Everyone says just follow the safe path.", q='FOLLOW THE SAFE PATH', a='', strike=0.7, reveal=5),
    B('versus', "But the market doesn't pay for paper. It pays for skills.",
      left=dict(tag='PAPER', value='A DEGREE', prop='cap', lit=False),
      right=dict(tag='SKILLS', value='PAID', prop='laptop', at=0.55, col='G')),
    B('chainspot', "Pick a skill people pay for. Practice it in public. Land one client. Level up.",
      labels=['A PAID SKILL', 'PRACTICE IN PUBLIC', 'ONE CLIENT', 'LEVEL UP'], last_col='G'),
    B('switch', "A degree can open the door. Skills keep you in the room.", off='PAPER', on='SKILLS', flip=0.6),
    door("Reality is your choice. Build what pays."),
])

# 013 Invest in You
V['ryc_013_invest_in_you'] = (D(2026, 12, 11), [
    B('pick', "Real talk. Thirty-seven percent of adults couldn't cover a surprise four-hundred-dollar bill in cash.",
      label="COULDN'T COVER $400 IN CASH", frm=0, to=37, suf='%', pill=SHED, fly=0.2),
    B('word', "But the watch looks nice.", lines=['BUT THE WATCH', 'LOOKS NICE.'], col='A'),
    B('versus', "Stuff loses value the second you buy it. Skills do the opposite.",
      left=dict(tag='STUFF', value='LOSES VALUE', prop='watch', lit=False, col='R'),
      right=dict(tag='SKILLS', value='KEEP PAYING', prop='book', at=0.65, col='G')),
    B('xpill', "Everyone says treat yourself. Fine.", q='TREAT YOURSELF', a='', strike=0.8, reveal=5),
    B('word', "But treat yourself to tools and reps, not stuff.", lines=['TOOLS & REPS.', 'NOT STUFF.'], col='G'),
    B('gears', "A course you actually finish. A tool you use. A mentor.", pill='YOUR KIT', spokes=['book', 'laptop', 'crown', 'check']),
    B('magnet', "Nobody can repossess that.", label='YOU', sub='NOBODY CAN TAKE IT', pull=0.1),
    B('switch', "Invest in the one asset that follows you everywhere.", off='SPEND ON STUFF', on='INVEST IN YOU', flip=0.5),
    door("Reality is your choice. Invest in you."),
])

# 014 The Laws, Honestly: Law 28
V['ryc_014_law_28_boldness'] = (D(2026, 12, 10), [
    B('flip', "Law twenty-eight of the forty-eight laws of power.", frm='00', to='28', sub='THE 48 LAWS OF POWER · GREENE', prop='book', flip=0.15),
    B('word', "Enter action with boldness.", lines=['ENTER ACTION', 'WITH BOLDNESS.'], col='A', pill='LAW 28'),
    B('desk', "Here's what it means for your money.", screen=dict(kind='text', text='LAW 28\nYOUR MONEY', **{'from': 0.0}), zoom=0.15),
    B('couch', "Hesitating feels safe.", pill='WAIT AND SEE'),
    B('tracer', "But every week you wait, you pay for it twice. Once in time, once in nerve.", left='clock', right='brain', right_label='NERVE', battery=(0.9, 0.2, 'NERVE'), link=0.5),
    B('xpill', "Everyone says wait till you're ready. Nah.", q="WAIT TILL YOU'RE READY", a='', strike=0.8, reveal=5),
    B('flip', "Pick the date first. Then get ready.", frm='??', to='15', sub='PICK THE DATE', flip=0.2),
    B('chainspot', "Name the date. Tell one person. Show up. Go all in.", labels=['NAME THE DATE', 'TELL SOMEONE', 'SHOW UP', 'ALL IN'], last_col='G'),
    B('gauge', "Half-hearted moves get half-hearted results.", title='HALF-HEARTED', left='0%', right='ALL IN', frm=0.1, to=0.5, swing=0.5),
    door("Reality is your choice. Go in bold.", 'FOLLOW FOR THE LAWS, HONESTLY'),
])

# 015 Day One: hours vs outcomes
V['ryc_015_hours_vs_outcomes'] = (D(2026, 12, 11), [
    B('stat', "Over five hundred thousand business applications were filed in October alone.", label='U.S. BUSINESS APPLICATIONS · OCT 2026',
      frm=0, to=501609, col='G', prop='store', source='U.S. CENSUS BUREAU', done=0.8),
    B('notify', "Here's what those people figured out.", pill='WHAT THEY FIGURED OUT', n=3, icon='bubble'),
    B('versus', "An employee gets paid for time. An owner gets paid for outcomes.",
      left=dict(tag='EMPLOYEE', value='PER HOUR', prop='clock', lit=False),
      right=dict(tag='OWNER', value='PER OUTCOME', prop='target', at=0.5, col='G')),
    B('xpill', "Everyone says work more hours.", q='WORK MORE HOURS', a='', strike=0.6, reveal=5),
    B('loop', "But hours run out. Own a piece instead.", left_tag='MORE HOURS', right_tag='OWN A PIECE', left_sub='RUNS OUT', right_sub='COMPOUNDS', climb=0.95),
    B('gears', "Equity. Something you made. An audience. Things that can keep paying after you log off.", pill='KEEPS PAYING', spokes=['dollar', 'book', 'eye', 'clock']),
    B('switch', "Rent your time if you need to. But start owning something.", off='RENTING TIME', on='OWNING', flip=0.55),
    door("Reality is your choice. Own something."),
])

# 016 Overthinking isn't work
V['ryc_016_overthinking'] = (D(2026, 12, 9), [
    B('pick', "Nearly sixteen thousand people, twenty-one studies.", label='PEOPLE ACROSS 21 STUDIES', frm=0, to=15907, pill='WANG, WANG & GAI · META-ANALYSIS 2021', fly=0.9),
    B('tracer', "Planning around one obstacle with an if-then plan helped them hit more goals.", left='brain', right='target', right_label='MORE GOALS HIT', checks=3, link=0.5),
    B('years', "So why does overthinking feel so productive?", years=['9AM', '11AM', '1PM', '3PM', '5PM', '7PM'], bubble='?', pill='OVERTHINKING'),
    B('gauge', "'Cause it feels like work, with zero risk.", title='RISK OF THINKING', left='ZERO', right='REAL', frm=0.5, to=0.02, swing=0.5),
    B('xpill', "Everyone says think it through one more time. Nah.", q='THINK IT THROUGH AGAIN', a='', strike=0.85, reveal=5),
    B('desk', "Name one obstacle. Write one if-then. Done.", screen=dict(kind='type', text='IF TIRED: 10 MIN ANYWAY', label='MY IF-THEN', **{'from': 0.3, 'to': 0.85}), zoom=0.25),
    B('chainspot', "If I'm tired, I do ten minutes anyway. If I'm scared, I send it anyway.",
      labels=["IF I'M TIRED", '10 MINUTES ANYWAY', "IF I'M SCARED", 'SEND IT ANYWAY'], last_col='G'),
    B('switch', "Thinking feels like work. It isn't. Doing is.", off='OVERTHINKING', on='DOING', flip=0.78),
    door("Reality is your choice. Write your if-then.", 'FOLLOW FOR DAILY MOTION'),
])

# 017 Your price is a decision
V['ryc_017_your_price'] = (D(2026, 12, 11), [
    B('stat', "Forty-two percent of adults are worried about finding or keeping a job.", label='ADULTS WORRIED ABOUT FINDING OR KEEPING A JOB',
      frm=0, to=42, suf='%', col='A', source=SHED, done=0.6),
    B('tracer', "And that fear? It's why people undercharge.", left='brain', right='dollar', right_label='UNDERCHARGING', battery=(0.8, 0.3, 'CONFIDENCE'), link=0.6),
    B('dash', "You drop your price 'cause you're scared they'll say no.", header='YOUR QUOTE', frm=1000, to=600, sub='DROPPED · EXAMPLE', rows=[], done=0.6),
    B('xpill', "Everyone says wait till you feel worth it. Nah.", q='WAIT TILL YOU FEEL WORTH IT', a='', strike=0.85, reveal=5),
    B('word', "Your price is a decision, not a feeling.", lines=['A DECISION.', 'NOT A FEELING.'], col='G', pill='YOUR PRICE'),
    B('chainspot', "New client, new rate. Say the number. Then stop talking.", labels=['NEW CLIENT', 'NEW RATE', 'SAY THE NUMBER', 'STOP TALKING'], last_col='G'),
    B('notify', "The people who value you won't even blink.", pill="THEY WON'T BLINK", n=2, icon='check'),
    door("Reality is your choice. Name your price."),
])

# 018 Everyone's propped up
V['ryc_018_propped_up'] = (D(2026, 12, 10), [
    B('pick', "Almost half of adults aged eighteen to twenty-nine got money help from someone outside their home last year.",
      label='AGES 18–29 WHO GOT OUTSIDE MONEY HELP', frm=0, to=47, suf='%', pill=SHED, fly=0.5),
    B('versus', "So that mate who seems way ahead? Might be getting a hand too.",
      left=dict(tag='YOU', value='BEHIND?', prop='laptop', lit=False),
      right=dict(tag='YOUR MATE', value='HELPED?', prop='dollar', at=0.5, col='A')),
    B('word', "Comparison's a liar.", lines=["COMPARISON'S", 'A LIAR.'], col='R'),
    B('xpill', "Everyone says you're behind. You're not.", q="YOU'RE BEHIND", a='', strike=0.7, reveal=5),
    B('goal', "Quietly build your own floor.", prize='YOUR FLOOR', progress=0.6),
    B('chainspot', "A little saved. A skill that pays. One more income. That's your floor.",
      labels=['A LITTLE SAVED', 'A PAID SKILL', 'ONE MORE INCOME', 'YOUR FLOOR'], last_col='G'),
    B('switch', "Stop measuring your life against someone else's highlight reel.", off='COMPARING', on='BUILDING', flip=0.7),
    door("Reality is your choice. Build yours."),
])

# 019 The degree gap
V['ryc_019_degree_gap'] = (D(2026, 12, 9), [
    B('versus', "In March, new college grads had higher unemployment than the average worker. Five point six percent, versus four point three.",
      title='UNEMPLOYMENT · MARCH 2026 · NY FED VIA CNBC',
      left=dict(tag='NEW GRADS', frm=0, to=5.6, dec=1, suf='%', prop='cap', lit=True, col='R'),
      right=dict(tag='ALL WORKERS', frm=0, to=4.3, dec=1, suf='%', prop='store', at=0.7, lit=False)),
    B('flip', "That used to be the other way round.", frm='NOW', to='OLD', sub='USED TO BE FLIPPED', flip=0.3),
    B('gauge', "The degree was meant to be the safe bet.", title='THE SAFE BET?', left='RISKY', right='SAFE', frm=0.9, to=0.45, colour=True),
    B('xpill', "So everyone says just apply to more jobs. Sure.", q='APPLY TO MORE JOBS', a='', strike=0.85, reveal=5),
    B('desk', "But build proof too. Projects. Clients. Stuff people can see.", screen=dict(kind='rows', rows=[('PROJECT', 'LIVE'), ('CLIENT', 'PAID'), ('PORTFOLIO', 'UP')], label='PROOF', **{'from': 0.2, 'to': 0.9}), zoom=0.1),
    B('chainspot', "One project. Post it. One real client. A portfolio that talks for you.", labels=['ONE PROJECT', 'POST IT', 'ONE CLIENT', 'PROOF'], last_col='G'),
    B('switch', "Paper gets you noticed. Proof gets you paid.", off='PAPER', on='PROOF', flip=0.55),
    door("Reality is your choice. Show your work."),
])

# 020 Rewrite the Script
V['ryc_020_default_script'] = (D(2026, 12, 10), [
    B('stat', "Seventy-three percent of adults say they're doing okay.", label='ADULTS WHO SAY THEY\'RE "DOING OKAY"', frm=0, to=73, suf='%', source=SHED, done=0.7),
    B('couch', "But is okay actually what you want?", pill='OKAY?'),
    B('chainspot', "School. Job. Mortgage. Retire at sixty-five.", labels=['SCHOOL', 'JOB', 'MORTGAGE', 'RETIRE AT 65'], last_col='R'),
    B('desk', "Who even wrote that script?", screen=dict(kind='text', text='WHO WROTE\nTHIS?', **{'from': 0.0}), zoom=0.2),
    B('xpill', "Everyone says that's just life. Nah. That's just the default.", q="THAT'S JUST LIFE", a="THAT'S JUST THE DEFAULT", a_col='G', strike=0.35, reveal=0.65),
    B('box', "And defaults can be changed. Pick one step and rewrite it this year.",
      walls=['SCHOOL', 'JOB', 'MORTGAGE', 'RETIRE AT 65'], walls_t=0.0, walls_stagger=0.0, **{'break': 0.3}),
    B('switch', "Okay is fine. But you didn't come here for okay.", off='OKAY', on='YOURS', flip=0.7),
    door("Reality is your choice. Rewrite yours."),
])


# London DJ wording (profanity + personality), same beats and facts.
from profane_lines import OVR as _OVR
for _k, _lines in _OVR.items():
    _d, _beats = V[_k]
    assert len(_beats) == len(_lines), (_k, len(_beats), len(_lines))
    for _b, _s in zip(_beats, _lines):
        _b['say'] = _s
