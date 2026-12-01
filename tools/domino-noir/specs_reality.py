"""reality.is.your.choice — Domino Noir specs.
Four steps: STAKES (a real number that stings) -> BIG QUESTION (why?) -> HEAD FAKE (cross out the obvious advice)
-> RE-HOOK (break the box, brand card, last line loops to the first).

Voice: every video is narrated by the house voice RYC-London-DJ (Higgsfield, ElevenLabs v4).
Write `say` in her style: fast, cheeky London radio host, contractions and slang, second person, never cringe.
Narration lives in voices/lines/<key>/ (voices/make_lines.py); Kokoro is only a placeholder for stills."""
import datetime
D = datetime.date
CHANNEL = 'reality'
HANDLE = '@reality.is.your.choice'
V = {}


def S(type, say, cap, pad=0.6, **P):
    return dict(type=type, say=say, cap=cap, pad=pad, P=P)


def door(say, cap, sub='FOLLOW FOR THE WAY OUT'):
    return S('door', say, cap, 1.6, lines=['REALITY IS', 'YOUR CHOICE.'], handle=HANDLE, sub=sub)


# ================================================================ WEEK 1 (idea bank IDs 1-20)

# 001 Reality Check: 29% are checked in
V['ryc_001_the_box'] = (D(2026, 12, 7), [
    S('crowd', "Right, you lot. Only twenty-nine percent of American workers are actually into their jobs. Lowest in fifteen years.",
      "RIGHT, YOU LOT. ONLY [29%|G] OF U.S. WORKERS ARE ACTUALLY INTO THEIR JOBS. LOWEST IN [15 YEARS.|R]", 0.7,
      lit=29, litcol='G', label='ENGAGED AT WORK', source='GALLUP · U.S. EMPLOYEES · Q3 2026'),
    S('box', "So why does everyone else stay? 'Cause the box pays every Friday. And the walls? That's just what people think.",
      "SO WHY DOES EVERYONE ELSE STAY? THE BOX PAYS [EVERY FRIDAY.|W] AND THE WALLS? [WHAT PEOPLE THINK.|R]",
      title='71% NOT ENGAGED', walls=['STEADY CHECK', 'BILLS DUE FRIDAY', 'WHAT WILL THEY THINK', 'STAY IN YOUR LANE'], walls_f=0.3),
    S('xpill', "Everyone says just quit. Nah. Quitting with no plan is the same box, with less money. Build the exit first.",
      "EVERYONE SAYS [JUST QUIT.|W] NAH. NO PLAN IS THE SAME BOX WITH [LESS MONEY.|R] [BUILD THE EXIT FIRST.|G]",
      q='JUST QUIT', a='BUILD THE EXIT', a_col='G', strike=0.2, reveal=0.8),
    S('chainspot', "One skill. One side income. A bit of cushion. Then you choose.",
      "ONE SKILL. ONE SIDE INCOME. A BIT OF CUSHION. THEN [YOU CHOOSE.|G]",
      labels=['ONE SKILL', 'SIDE INCOME', 'A CUSHION', 'YOUR TERMS'], last_col='G'),
    S('switch', "Nobody's coming to flip that switch for you. You flip it.",
      "NOBODY'S COMING TO FLIP THAT SWITCH FOR YOU. [YOU FLIP IT.|G]",
      off='WAITING FOR PERMISSION', on='YOUR MOVE', flip=0.78),
    S('box', "Those walls were never locked.", "THOSE WALLS WERE [NEVER LOCKED.|G]", 0.9,
      walls=['STEADY CHECK', 'BILLS DUE FRIDAY', 'WHAT WILL THEY THINK', 'STAY IN YOUR LANE'], walls_t=0.0, walls_stagger=0.0, **{'break': 0.55}),
    door("Reality is your choice. Make yours.", "REALITY IS [YOUR CHOICE.|W] MAKE YOURS."),
])

# 002 Worst Case: A Job
V['ryc_002_worst_case'] = (D(2026, 12, 8), [
    S('counter', "Here's a stat nobody tells you. About four in five new businesses are still open after year one.",
      "HERE'S A STAT NOBODY TELLS YOU. ABOUT [4 IN 5|G] NEW BUSINESSES ARE STILL OPEN [AFTER YEAR ONE.|W]",
      frm=0, to=80, suf='%', top='NEW BUSINESSES STILL OPEN', bottom='AFTER YEAR ONE', col='G',
      source='BLS · BUSINESS EMPLOYMENT DYNAMICS · 2013 COHORT'),
    S('box', "So what's the actual worst case if yours flops? You get a job. Like everyone who told you not to try.",
      "SO WHAT'S THE ACTUAL [WORST CASE?|R] YOU GET A JOB. LIKE EVERYONE WHO TOLD YOU [NOT TO TRY.|W]",
      title='THE WORST CASE', walls=["DON'T RISK IT", 'GET A REAL JOB', 'WHAT IF YOU FAIL', 'BE REALISTIC'], walls_f=0.3),
    S('xpill', "Everyone says don't risk it. Wrong question. Risk small. Nights and weekends, with money you can afford to lose.",
      "EVERYONE SAYS [DON'T RISK IT.|W] WRONG QUESTION. [RISK SMALL.|G] NIGHTS AND WEEKENDS, WITH MONEY YOU CAN AFFORD TO LOSE.",
      q="DON'T RISK IT", a='RISK SMALL', a_col='G', strike=0.25, reveal=0.45),
    S('scale', "Worst case, you learn to sell and you're back where you started. Best case, you never go back.",
      "WORST CASE, YOU LEARN TO SELL. BEST CASE, [YOU NEVER GO BACK.|G]",
      left=('WORST CASE\nBACK TO A JOB', 'A'), right=('BEST CASE\nYOUR OWN THING', 'G'), tilt=-12, title='THE REAL BET'),
    S('switch', "The default life isn't the safe option. It's just the one nobody questioned.",
      "THE DEFAULT LIFE ISN'T [THE SAFE OPTION.|R] IT'S JUST THE ONE [NOBODY QUESTIONED.|W]",
      off='THE DEFAULT', on='YOUR CALL', flip=0.7),
    door("Reality is your choice. Start small. Start now.", "REALITY IS [YOUR CHOICE.|W] START SMALL. START NOW."),
])

# 003 Dumb in Motion
V['ryc_003_dumb_in_motion'] = (D(2026, 12, 7), [
    S('counter', "Right, you lot! Across ninety-four tests, one tiny if-then plan made people way more likely to hit their goals.",
      "RIGHT, YOU LOT! ACROSS [94 TESTS,|B] ONE TINY [IF-THEN PLAN|G] MADE PEOPLE WAY MORE LIKELY TO HIT THEIR GOALS.",
      frm=0, to=94, suf=' TESTS', top='ONE IF-THEN PLAN', bottom='MEDIUM-TO-LARGE BOOST TO GOALS', col='G',
      source='GOLLWITZER & SHEERAN, META-ANALYSIS, 2006'),
    S('box', "So why are you still just planning? 'Cause planning feels safe. Nobody can judge a plan.",
      "SO WHY ARE YOU STILL [JUST PLANNING?|R] 'CAUSE PLANNING FEELS SAFE. NOBODY CAN [JUDGE A PLAN.|W]", 0.5,
      title='STUCK IN THE PLAN', walls=['ONE MORE VIDEO', 'PERFECT TIMING', 'WHAT IF IT FLOPS', 'NOT READY YET'], walls_f=0.3),
    S('xpill', "Everyone says plan it perfectly first. Nah. A dumb plan in motion beats a perfect plan in your head.",
      "EVERYONE SAYS [PLAN IT PERFECTLY.|W] NAH. A DUMB PLAN [IN MOTION|G] BEATS A PERFECT PLAN [IN YOUR HEAD.|R]", 0.5,
      q='PLAN IT PERFECTLY', a='START IT UGLY', a_col='G', strike=0.32, reveal=0.55),
    S('split', "A photo teacher split his class. One perfect photo, or as many as possible. The best shots? The quantity group.",
      "A PHOTO TEACHER SPLIT HIS CLASS. [ONE PERFECT PHOTO,|W] OR [AS MANY AS POSSIBLE.|G] THE BEST SHOTS? [THE QUANTITY GROUP.|G]",
      top=dict(tag='QUALITY GROUP', icon='phone', label='PHOTOS SUBMITTED', frm=0, to=1, pre='', col='W'),
      bot=dict(tag='QUANTITY GROUP', icon='phone', label='PHOTOS SUBMITTED', frm=0, to=100, pre='', suf='+', col='G'),
      mid='BEST WORK: QUANTITY', source="JERRY UELSMANN'S CLASS, VIA ART & FEAR / ATOMIC HABITS"),
    S('chainspot', "So write one line. If it's seven p.m., I open the laptop. Then do it again tomorrow.",
      "SO WRITE ONE LINE. [IF IT'S 7 P.M.,|B] I OPEN THE LAPTOP. THEN DO IT [AGAIN TOMORROW.|G]",
      labels=['7 P.M.', 'OPEN LAPTOP', 'ONE REP', 'AGAIN', 'MOMENTUM'], last_col='G'),
    S('switch', "Nobody's flipping that switch for you. You flip it.", "NOBODY'S FLIPPING THAT SWITCH FOR YOU. [YOU FLIP IT.|G]",
      off='STILL PLANNING', on='IN MOTION', flip=0.72),
    door("Reality is your choice. Get moving.", "REALITY IS [YOUR CHOICE.|W] GET MOVING.", 'FOLLOW FOR DAILY MOTION'),
])

# 004 The Attraction Lie: visualizing can backfire
V['ryc_004_attraction_lie'] = (D(2026, 12, 9), [
    S('counter', "Picturing your dream life can make you less likely to get it. Not me saying that. Twenty years of research.",
      "PICTURING YOUR DREAM LIFE CAN MAKE YOU [LESS LIKELY|R] TO GET IT. [20 YEARS|W] OF RESEARCH.",
      frm=0, to=20, suf=' YRS', top='OF RESEARCH ON POSITIVE FANTASIES', bottom='DREAMING ALONE = LESS EFFORT', col='R',
      source='OETTINGEN & MAYER 2002 · OETTINGEN & REININGER 2016'),
    S('spot', "Why? 'Cause your brain gets a little taste of the win, relaxes, and goes, job done.",
      "WHY? YOUR BRAIN GETS A TASTE OF THE WIN, [RELAXES,|R] AND GOES, [JOB DONE.|W]",
      pill='FEELS LIKE YOU ALREADY WON', n_coins=7),
    S('xpill', "So everyone says just manifest it. Nah. Picture it, then picture what's in the way, then make a plan.",
      "EVERYONE SAYS [JUST MANIFEST IT.|W] NAH. PICTURE IT, THEN [WHAT'S IN THE WAY,|A] THEN [MAKE A PLAN.|G]",
      q='JUST MANIFEST IT', a='WISH · OBSTACLE · PLAN', a_col='G', strike=0.3, reveal=0.5),
    S('chainspot', "Wish. Outcome. Obstacle. Plan. It's literally called WOOP.",
      "WISH. OUTCOME. OBSTACLE. PLAN. IT'S LITERALLY CALLED [WOOP.|G]",
      labels=['WISH', 'OUTCOME', 'OBSTACLE', 'PLAN'], last_col='G'),
    S('switch', "Dreaming's free. Moving is the bit that pays.", "DREAMING'S FREE. [MOVING|G] IS THE BIT THAT PAYS.",
      off='DREAMING', on='MOVING', flip=0.6),
    door("Reality is your choice. Picture it, then plan it.", "REALITY IS [YOUR CHOICE.|W] PICTURE IT, THEN PLAN IT."),
])

# 005 The Laws, Honestly: series trailer
V['ryc_005_laws_trailer'] = (D(2026, 12, 7), [
    S('counter', "There's a book with forty-eight laws of power, and most people use it to mess with each other. Boring.",
      "THERE'S A BOOK WITH [48 LAWS|A] OF POWER, AND MOST PEOPLE USE IT TO [MESS WITH EACH OTHER.|R] BORING.",
      frm=0, to=48, suf=' LAWS', top='THE 48 LAWS OF POWER', bottom='MOSTLY USED ON PEOPLE', col='A',
      source='ROBERT GREENE, 1998'),
    S('box', "Playing mind games on your mates keeps you small. Same circle, same money, same drama.",
      "MIND GAMES ON YOUR MATES [KEEP YOU SMALL.|R] SAME CIRCLE, SAME MONEY, SAME DRAMA.",
      title='POWER, MISUSED', walls=['MIND GAMES', 'SAME CIRCLE', 'SAME MONEY', 'DRAMA'], walls_f=0.35, wall_col='R'),
    S('xpill', "So forget dark psychology. Use the laws on the market. Your prices, your pitch, your career.",
      "FORGET [DARK PSYCHOLOGY.|W] USE THE LAWS [ON THE MARKET.|G] YOUR PRICES, YOUR PITCH, YOUR CAREER.",
      q='DARK PSYCHOLOGY', a='USE IT ON THE MARKET', a_col='G', strike=0.15, reveal=0.4),
    S('chainspot', "Say less when you negotiate. Act boldly. Plan to the end. Know when to stop.",
      "SAY LESS WHEN YOU NEGOTIATE. ACT BOLDLY. PLAN TO THE END. [KNOW WHEN TO STOP.|G]",
      labels=['SAY LESS', 'ACT BOLDLY', 'PLAN TO THE END', 'KNOW WHEN TO STOP'], last_col='G'),
    S('title', "New series. One law a week. Used on money, not on people.",
      "NEW SERIES. ONE LAW A WEEK. USED ON [MONEY,|G] NOT ON PEOPLE.", 0.7,
      lines=['THE LAWS,', 'HONESTLY.']),
    door("Reality is your choice. Play it smarter.", "REALITY IS [YOUR CHOICE.|W] PLAY IT SMARTER.", 'FOLLOW FOR THE LAWS, HONESTLY'),
])

# 006 Stop Larping: the Lambo is rented
V['ryc_006_stop_larping'] = (D(2026, 12, 11), [
    S('phone', "That income screenshot? Could be fake. People literally fake their dashboards to sell you courses.",
      "THAT INCOME SCREENSHOT? COULD BE [FAKE.|R] PEOPLE FAKE THEIR DASHBOARDS TO [SELL YOU COURSES.|R]", 0.7,
      app='PAYMENTS', label="TODAY'S REVENUE", frm=0, to=48210, sub='EXAMPLE · NOT REAL DATA',
      pill='FAKE?', source='MONEYWISE: FAKE DASHBOARDS USED TO SELL COURSES'),
    S('box', "Why fake it? 'Cause looking rich gets attention. Being rich is quiet. Nobody posts their savings account.",
      "WHY FAKE IT? [LOOKING RICH|R] GETS ATTENTION. [BEING RICH|G] IS QUIET. NOBODY POSTS THEIR SAVINGS ACCOUNT.",
      title='THE LARP', walls=['RENTED CARS', 'FAKE DASHBOARDS', 'AIRPORT SELFIES', '$2K COURSES'], walls_f=0.3, wall_col='R'),
    S('xpill', "Everyone says fake it till you make it. Nah. Stop larping the lifestyle. Rehearse the habits.",
      "EVERYONE SAYS [FAKE IT TILL YOU MAKE IT.|W] NAH. STOP LARPING THE LIFESTYLE. [REHEARSE THE HABITS.|G]",
      q='FAKE IT TILL YOU MAKE IT', a='REHEARSE THE HABITS', a_col='G', strike=0.3, reveal=0.75),
    S('chainspot', "Wake up on time. Make the call. Do the reps. Boring rich beats fake rich.",
      "WAKE UP ON TIME. MAKE THE CALL. DO THE REPS. [BORING RICH|G] BEATS FAKE RICH.",
      labels=['WAKE UP', 'MAKE THE CALL', 'DO THE REPS', 'BORING RICH'], last_col='G'),
    S('switch', "Real rich doesn't need an audience.", "REAL RICH DOESN'T NEED [AN AUDIENCE.|G]",
      off='LOOKING RICH', on='BEING RICH', flip=0.6),
    door("Reality is your choice. Keep it real.", "REALITY IS [YOUR CHOICE.|W] KEEP IT REAL."),
])

# 007 Autopilot: the 95% myth
V['ryc_007_the_95_myth'] = (D(2026, 12, 8), [
    S('crowd', "Okay, this one's wild. Forty-three percent of what you did today, you didn't even decide.",
      "OKAY, THIS ONE'S WILD. [43%|R] OF WHAT YOU DID TODAY, YOU [DIDN'T EVEN DECIDE.|W]", 0.7,
      lit=43, litcol='R', label='ACTIONS DONE ON HABIT', source='WOOD, QUINN & KASHY, 2002 · DIARY STUDY'),
    S('box', "And you've heard the ninety-five percent thing, yeah? That you were programmed before age seven?",
      "AND YOU'VE HEARD THE [95%|A] THING, YEAH? THAT YOU WERE [PROGRAMMED|R] BEFORE AGE SEVEN?",
      title='THE STORY YOU WERE SOLD', walls=['95% SUBCONSCIOUS', 'PROGRAMMED AT 7', "IT'S WHO I AM", "CAN'T CHANGE"], walls_f=0.3, wall_col='A'),
    S('xpill', "There's no study behind that number. And affirmations won't shift a habit. Habits follow cues.",
      "THERE'S [NO STUDY|R] BEHIND THAT NUMBER. AFFIRMATIONS WON'T SHIFT A HABIT. HABITS FOLLOW [CUES.|G]",
      q='REPEAT AFFIRMATIONS', a='CHANGE THE CUE', a_col='G', strike=0.4, reveal=0.82),
    S('chainspot', "Move the phone. Change the room. Repeat it. The habit follows.",
      "MOVE THE PHONE. CHANGE THE ROOM. REPEAT IT. [THE HABIT FOLLOWS.|G]", 0.7,
      labels=['MOVE THE CUE', 'CHANGE THE ROOM', 'REPEAT', 'NEW DEFAULT'], last_col='G'),
    S('switch', "You don't need a new brain. You need a new default.", "YOU DON'T NEED A NEW BRAIN. YOU NEED [A NEW DEFAULT.|G]", 0.7,
      off='AUTOPILOT', on='YOUR DESIGN', flip=0.7),
    door("Reality is your choice. Decide what you repeat.", "REALITY IS [YOUR CHOICE.|W] DECIDE WHAT YOU REPEAT."),
])

# 008 Reality Check: the $400 test
V['ryc_008_the_400_test'] = (D(2026, 12, 7), [
    S('phone', "Quick one. If a four-hundred-dollar bill hit you today, could you pay it in cash? Thirty-seven percent of adults couldn't.",
      "IF A [$400|R] BILL HIT YOU TODAY, COULD YOU PAY IT IN CASH? [37%|R] OF ADULTS COULDN'T.", 0.7,
      app='MY BANK', label='SURPRISE BILL', frm=0, to=-400, sub="37% COULDN'T PAY IT IN CASH",
      source='FEDERAL RESERVE SHED · SURVEY OCT 2025'),
    S('box', "So why's everyone so stretched? 'Cause every raise turns into a new bill before it ever hits savings.",
      "WHY'S EVERYONE SO STRETCHED? EVERY RAISE TURNS INTO [A NEW BILL|R] BEFORE IT HITS SAVINGS.",
      title='NO CUSHION', walls=['NEW PHONE', 'CAR NOTE', 'SUBSCRIPTIONS', 'NIGHTS OUT'], walls_f=0.35),
    S('xpill', "Everyone says start investing right now. Hold on. First, build a buffer. One month of bills. Then invest.",
      "EVERYONE SAYS [INVEST RIGHT NOW.|W] HOLD ON. FIRST, [A BUFFER.|G] ONE MONTH OF BILLS. THEN INVEST.",
      q='INVEST FIRST', a='BUFFER FIRST', a_col='G', strike=0.3, reveal=0.5),
    S('chainspot', "Small auto-transfer every payday. Separate account. Don't touch it. One month covered.",
      "SMALL AUTO-TRANSFER EVERY PAYDAY. SEPARATE ACCOUNT. DON'T TOUCH IT. [ONE MONTH COVERED.|G]",
      labels=['AUTO-TRANSFER', 'SEPARATE ACCOUNT', "DON'T TOUCH IT", 'ONE MONTH COVERED'], last_col='G'),
    S('switch', "A buffer is freedom you can actually feel.", "A BUFFER IS [FREEDOM|G] YOU CAN ACTUALLY FEEL.",
      off='ONE BILL FROM PANIC', on='BREATHING ROOM', flip=0.55),
    door("Reality is your choice. Build the cushion.", "REALITY IS [YOUR CHOICE.|W] BUILD THE CUSHION."),
])

# 009 The Long Game: the flat part
V['ryc_009_the_flat_part'] = (D(2026, 12, 7), [
    S('curve', "Three hundred dollars a month, at seven percent a year, for thirty years. About three hundred sixty-six thousand dollars.",
      "[$300|W] A MONTH, AT 7% A YEAR, FOR 30 YEARS. ABOUT [$366,000.|G]", 0.8,
      frm=0, to=366000, shape='up', col='G', label='AT 7% A YEAR · ILLUSTRATION', xl='YEAR 0', xr='YEAR 30',
      source='OUR MATH · $108K DEPOSITED · NOT A PROMISE'),
    S('box', "But here's why people quit. For years, it looks like absolutely nothing's happening.",
      "HERE'S WHY PEOPLE QUIT. FOR YEARS, IT LOOKS LIKE [NOTHING'S HAPPENING.|R]",
      title='THE FLAT PART', walls=['NOTHING YET', 'IS THIS WORKING', 'EVERYONE ELSE', 'WHY BOTHER'], walls_f=0.35),
    S('xpill', "Everyone says if it worked, you'd see it by now. Nope. Most growth curves are flat before they bend.",
      "EVERYONE SAYS [YOU'D SEE IT BY NOW.|W] NOPE. MOST GROWTH CURVES ARE [FLAT BEFORE THEY BEND.|G]",
      q="YOU'D SEE IT BY NOW", a='FLAT, THEN IT BENDS', a_col='G', strike=0.35, reveal=0.6),
    S('chainspot', "Show up. Stack it. Stay boring. Let time do the heavy lifting.",
      "SHOW UP. STACK IT. STAY BORING. LET [TIME|G] DO THE HEAVY LIFTING.",
      labels=['SHOW UP', 'STACK IT', 'STAY BORING', 'TIME DOES THE WORK'], last_col='G'),
    S('switch', "No results yet isn't a no. It's a not yet.", "NO RESULTS YET ISN'T A NO. IT'S A [NOT YET.|G]",
      off="NOTHING'S HAPPENING", on='NOT YET', flip=0.7),
    door("Reality is your choice. Keep stacking.", "REALITY IS [YOUR CHOICE.|W] KEEP STACKING."),
])

# 010 The Middle: halfway is the hardest
V['ryc_010_the_middle'] = (D(2026, 12, 8), [
    S('counter', "Halfway to a goal is where motivation dips. Psychologists literally measured it.",
      "[HALFWAY|A] TO A GOAL IS WHERE MOTIVATION DIPS. PSYCHOLOGISTS [MEASURED IT.|W]", 0.7,
      frm=0, to=50, suf='%', top='HALFWAY TO YOUR GOAL', bottom='WHERE MOTIVATION DIPS', col='A',
      source='BONEZZI, BRENDL & DE ANGELIS · PSYCHOLOGICAL SCIENCE 2011'),
    S('box', "Why? 'Cause the start feels miles behind you, and the finish still feels miles away.",
      "WHY? THE START FEELS [MILES BEHIND,|W] AND THE FINISH STILL FEELS [MILES AWAY.|R]",
      title='STUCK IN THE MIDDLE', walls=['START FEELS FAR', 'FINISH FEELS FAR', 'NO PROGRESS', 'BORED'], walls_f=0.3),
    S('xpill', "Everyone says just push through. Nah. Shrink the next target, so every step feels big again.",
      "EVERYONE SAYS [JUST PUSH THROUGH.|W] NAH. [SHRINK THE NEXT TARGET,|G] SO EVERY STEP FEELS BIG AGAIN.",
      q='JUST PUSH THROUGH', a='SHRINK THE TARGET', a_col='G', strike=0.3, reveal=0.5),
    S('chainspot', "Next ten pages. Next five clients. Next one week. Win small, win often.",
      "NEXT 10 PAGES. NEXT 5 CLIENTS. NEXT ONE WEEK. [WIN SMALL, WIN OFTEN.|G]",
      labels=['NEXT 10 PAGES', 'NEXT 5 CLIENTS', 'NEXT ONE WEEK', 'MOMENTUM'], last_col='G'),
    S('switch', "The middle isn't failing. It's just the middle.", "THE MIDDLE ISN'T FAILING. [IT'S JUST THE MIDDLE.|G]",
      off="I'M FAILING", on="I'M IN THE MIDDLE", flip=0.6),
    door("Reality is your choice. Keep going.", "REALITY IS [YOUR CHOICE.|W] KEEP GOING."),
])

# 011 Day One: record year for starting
V['ryc_011_record_year'] = (D(2026, 12, 10), [
    S('counter', "Americans filed a record three point two three million business applications in just six months.",
      "AMERICANS FILED A RECORD [3.23 MILLION|G] BUSINESS APPLICATIONS IN [SIX MONTHS.|W]", 0.7,
      frm=0, to=3.23, dec=2, suf='M', top='BUSINESS APPLICATIONS', bottom='JAN–JUN 2026 · A RECORD', col='G',
      source='U.S. CENSUS BUREAU VIA BUSINESS REPORT'),
    S('box', "So why haven't you started? Waiting for the perfect idea, the perfect logo, the perfect time?",
      "SO WHY HAVEN'T YOU STARTED? WAITING FOR THE [PERFECT IDEA,|R] THE PERFECT LOGO, THE PERFECT TIME?",
      title='STILL WAITING', walls=['PERFECT IDEA', 'PERFECT LOGO', 'PERFECT TIME', 'PERMISSION'], walls_f=0.3),
    S('xpill', "Forget the logo. A business isn't a name or a fancy LLC. It's one person paying you.",
      "FORGET [THE LOGO.|W] A BUSINESS ISN'T A NAME OR AN LLC. IT'S [ONE PERSON PAYING YOU.|G]",
      q='PERFECT LOGO FIRST', a='ONE PAYING CUSTOMER', a_col='G', strike=0.12, reveal=0.75),
    S('chainspot', "Pick a problem. Offer a fix. Get one yes. Then do it again.",
      "PICK A PROBLEM. OFFER A FIX. [GET ONE YES.|G] THEN DO IT AGAIN.",
      labels=['PICK A PROBLEM', 'OFFER A FIX', 'GET ONE YES', 'DO IT AGAIN'], last_col='G'),
    S('switch', "Millions started this year. You can be one of them.", "MILLIONS STARTED THIS YEAR. [YOU CAN BE ONE OF THEM.|G]",
      off='WAITING', on='STARTED', flip=0.65),
    door("Reality is your choice. Start today.", "REALITY IS [YOUR CHOICE.|W] START TODAY."),
])

# 012 The Crowd: the safe path, priced
V['ryc_012_safe_path'] = (D(2026, 12, 8), [
    S('counter', "Recent grads: forty-two and a half percent are working jobs that don't even need their degree.",
      "RECENT GRADS: [42.5%|R] ARE WORKING JOBS THAT [DON'T EVEN NEED THEIR DEGREE.|W]", 0.7,
      frm=0, to=42.5, dec=1, suf='%', top='RECENT COLLEGE GRADS', bottom="IN JOBS THAT DON'T NEED THE DEGREE", col='R',
      source='NEW YORK FED · Q3 2026'),
    S('box', "And they did everything right. School, loans, the safe path. So what happened?",
      "THEY DID [EVERYTHING RIGHT.|W] SCHOOL, LOANS, THE SAFE PATH. SO [WHAT HAPPENED?|R]",
      title='THE SAFE PATH', walls=['GOOD GRADES', 'STUDENT LOANS', 'SAFE MAJOR', 'WAIT YOUR TURN'], walls_f=0.3),
    S('xpill', "Everyone says just follow the safe path. But the market doesn't pay for paper. It pays for skills.",
      "EVERYONE SAYS [FOLLOW THE SAFE PATH.|W] THE MARKET DOESN'T PAY FOR PAPER. IT PAYS FOR [SKILLS.|G]",
      q='FOLLOW THE SAFE PATH', a='BUILD A PAID SKILL', a_col='G', strike=0.3, reveal=0.8),
    S('chainspot', "Pick a skill people pay for. Practice it in public. Land one client. Level up.",
      "PICK A SKILL PEOPLE PAY FOR. PRACTICE IN PUBLIC. LAND ONE CLIENT. [LEVEL UP.|G]",
      labels=['A PAID SKILL', 'PRACTICE IN PUBLIC', 'ONE CLIENT', 'LEVEL UP'], last_col='G'),
    S('switch', "A degree can open the door. Skills keep you in the room.", "A DEGREE CAN OPEN THE DOOR. [SKILLS KEEP YOU IN THE ROOM.|G]",
      off='PAPER', on='SKILLS', flip=0.6),
    door("Reality is your choice. Build what pays.", "REALITY IS [YOUR CHOICE.|W] BUILD WHAT PAYS."),
])

# 013 Invest in You: the asset nobody can repossess
V['ryc_013_invest_in_you'] = (D(2026, 12, 11), [
    S('counter', "Real talk. Thirty-seven percent of adults couldn't cover a surprise four-hundred-dollar bill in cash. But the watch looks nice.",
      "REAL TALK. [37%|R] OF ADULTS COULDN'T COVER A SURPRISE [$400|R] BILL IN CASH. BUT THE WATCH LOOKS NICE.", 0.7,
      frm=0, to=37, suf='%', top='OF U.S. ADULTS', bottom="COULDN'T COVER $400 IN CASH", col='R',
      source='FEDERAL RESERVE SHED · SURVEY OCT 2025'),
    S('scale', "Stuff loses value the second you buy it. Skills do the opposite.",
      "STUFF [LOSES VALUE|R] THE SECOND YOU BUY IT. SKILLS DO [THE OPPOSITE.|G]",
      left=('THE WATCH\nLOSES VALUE', 'R'), right=('A SKILL\nKEEPS PAYING', 'G'), tilt=-14, title='WHERE YOUR MONEY GOES'),
    S('xpill', "Everyone says treat yourself. Fine. But treat yourself to tools and reps, not stuff.",
      "EVERYONE SAYS [TREAT YOURSELF.|W] FINE. TREAT YOURSELF TO [TOOLS AND REPS,|G] NOT STUFF.",
      q='BUY THE WATCH', a='BUY THE REPS', a_col='G', strike=0.25, reveal=0.6),
    S('chainspot', "A course you actually finish. A tool you use. A mentor. Nobody can repossess that.",
      "A COURSE YOU FINISH. A TOOL YOU USE. A MENTOR. [NOBODY CAN REPOSSESS THAT.|G]",
      labels=['A COURSE YOU FINISH', 'A TOOL YOU USE', 'A MENTOR', 'YOURS FOREVER'], last_col='G'),
    S('switch', "Invest in the one asset that follows you everywhere.", "INVEST IN THE ONE ASSET THAT [FOLLOWS YOU EVERYWHERE.|G]",
      off='SPEND ON STUFF', on='INVEST IN YOU', flip=0.55),
    door("Reality is your choice. Invest in you.", "REALITY IS [YOUR CHOICE.|W] INVEST IN YOU."),
])

# 014 The Laws, Honestly: Law 28
V['ryc_014_law_28_boldness'] = (D(2026, 12, 10), [
    S('counter', "Law twenty-eight of the forty-eight laws of power. Enter action with boldness. Here's what it means for your money.",
      "LAW [28|A] OF THE 48 LAWS OF POWER. [ENTER ACTION WITH BOLDNESS.|W] HERE'S WHAT IT MEANS FOR YOUR MONEY.", 0.7,
      frm=0, to=28, pre='LAW ', top='THE LAWS, HONESTLY', bottom='ENTER ACTION WITH BOLDNESS', col='A',
      source='THE 48 LAWS OF POWER · ROBERT GREENE'),
    S('box', "Hesitating feels safe. But every week you wait, you pay for it twice. Once in time, once in nerve.",
      "HESITATING FEELS SAFE. EVERY WEEK YOU WAIT, YOU [PAY TWICE.|R] ONCE IN TIME, ONCE IN NERVE.",
      title='THE HESITATION TAX', walls=['WAIT AND SEE', 'NOT READY', 'MAYBE NEXT MONTH', 'WHAT IF'], walls_f=0.3),
    S('xpill', "Everyone says wait till you're ready. Nah. Pick the date first. Then get ready.",
      "EVERYONE SAYS [WAIT TILL YOU'RE READY.|W] NAH. [PICK THE DATE FIRST.|G] THEN GET READY.",
      q="WAIT TILL YOU'RE READY", a='PICK THE DATE', a_col='G', strike=0.35, reveal=0.55),
    S('chainspot', "Name the date. Tell one person. Show up. Go all in.",
      "NAME THE DATE. TELL ONE PERSON. SHOW UP. [GO ALL IN.|G]",
      labels=['NAME THE DATE', 'TELL SOMEONE', 'SHOW UP', 'ALL IN'], last_col='G'),
    S('switch', "Half-hearted moves get half-hearted results.", "HALF-HEARTED MOVES GET [HALF-HEARTED RESULTS.|R]",
      off='HESITATING', on='COMMITTED', flip=0.6),
    door("Reality is your choice. Go in bold.", "REALITY IS [YOUR CHOICE.|W] GO IN BOLD.", 'FOLLOW FOR THE LAWS, HONESTLY'),
])

# 015 Day One: hours vs. outcomes
V['ryc_015_hours_vs_outcomes'] = (D(2026, 12, 11), [
    S('counter', "Over five hundred thousand business applications were filed in October alone. Here's what those people figured out.",
      "OVER [500,000|G] BUSINESS APPLICATIONS WERE FILED [IN OCTOBER ALONE.|W] HERE'S WHAT THEY FIGURED OUT.", 0.7,
      frm=0, to=501609, top='BUSINESS APPLICATIONS', bottom='OCTOBER 2026 ALONE', col='G', source='U.S. CENSUS BUREAU'),
    S('scale', "An employee gets paid for time. An owner gets paid for outcomes.",
      "AN EMPLOYEE GETS PAID FOR [TIME.|A] AN OWNER GETS PAID FOR [OUTCOMES.|G]",
      left=('EMPLOYEE\nPAID FOR TIME', 'A'), right=('OWNER\nPAID FOR OUTCOMES', 'G'), tilt=-10, title='TWO WAYS TO GET PAID'),
    S('xpill', "Everyone says work more hours. But hours run out. Own a piece instead.",
      "EVERYONE SAYS [WORK MORE HOURS.|W] BUT HOURS [RUN OUT.|R] [OWN A PIECE INSTEAD.|G]",
      q='WORK MORE HOURS', a='OWN A PIECE', a_col='G', strike=0.3, reveal=0.7),
    S('chainspot', "Equity. Something you made. An audience. Things that can keep paying after you log off.",
      "EQUITY. SOMETHING YOU MADE. AN AUDIENCE. THINGS THAT CAN [KEEP PAYING|G] AFTER YOU LOG OFF.",
      labels=['EQUITY', 'SOMETHING YOU MADE', 'AN AUDIENCE', 'KEEPS PAYING'], last_col='G'),
    S('switch', "Rent your time if you need to. But start owning something.", "RENT YOUR TIME IF YOU NEED TO. BUT [START OWNING SOMETHING.|G]",
      off='RENTING TIME', on='OWNING', flip=0.65),
    door("Reality is your choice. Own something.", "REALITY IS [YOUR CHOICE.|W] OWN SOMETHING."),
])

# 016 Dumb in Motion: overthinking isn't work
V['ryc_016_overthinking'] = (D(2026, 12, 9), [
    S('counter', "Nearly sixteen thousand people, twenty-one studies. Planning around one obstacle with an if-then plan helped them hit more goals.",
      "NEARLY [16,000|G] PEOPLE, 21 STUDIES. PLANNING AROUND [ONE OBSTACLE|A] HELPED THEM HIT MORE GOALS.", 0.7,
      frm=0, to=15907, top='PEOPLE ACROSS 21 STUDIES', bottom='OBSTACLE + IF-THEN = MORE GOALS HIT', col='G',
      source='WANG, WANG & GAI · META-ANALYSIS 2021'),
    S('box', "So why does overthinking feel so productive? 'Cause it feels like work, with zero risk.",
      "WHY DOES OVERTHINKING FEEL SO PRODUCTIVE? IT FEELS LIKE WORK, WITH [ZERO RISK.|R]",
      title='THE THINKING LOOP', walls=['WHAT IF', 'BUT WHAT IF', 'ONE MORE IDEA', 'NOT YET'], walls_f=0.3),
    S('xpill', "Everyone says think it through one more time. Nah. Name one obstacle. Write one if-then. Done.",
      "EVERYONE SAYS [THINK IT THROUGH AGAIN.|W] NAH. NAME ONE OBSTACLE. [WRITE ONE IF-THEN.|G] DONE.",
      q='THINK IT THROUGH AGAIN', a='ONE IF-THEN', a_col='G', strike=0.35, reveal=0.7),
    S('chainspot', "If I'm tired, I do ten minutes anyway. If I'm scared, I send it anyway.",
      "IF I'M TIRED, [10 MINUTES ANYWAY.|G] IF I'M SCARED, [I SEND IT ANYWAY.|G]",
      labels=["IF I'M TIRED", '10 MINUTES ANYWAY', "IF I'M SCARED", 'SEND IT ANYWAY'], last_col='G'),
    S('switch', "Thinking feels like work. It isn't. Doing is.", "THINKING FEELS LIKE WORK. IT ISN'T. [DOING IS.|G]",
      off='OVERTHINKING', on='DOING', flip=0.75),
    door("Reality is your choice. Write your if-then.", "REALITY IS [YOUR CHOICE.|W] WRITE YOUR IF-THEN.", 'FOLLOW FOR DAILY MOTION'),
])

# 017 Invest in You: your price is a decision
V['ryc_017_your_price'] = (D(2026, 12, 11), [
    S('counter', "Forty-two percent of adults are worried about finding or keeping a job. And that fear? It's why people undercharge.",
      "[42%|A] OF ADULTS ARE WORRIED ABOUT FINDING OR KEEPING A JOB. THAT FEAR IS WHY PEOPLE [UNDERCHARGE.|R]", 0.7,
      frm=0, to=42, suf='%', top='OF U.S. ADULTS WORRIED ABOUT', bottom='FINDING OR KEEPING A JOB', col='A',
      source='FEDERAL RESERVE SHED · SURVEY OCT 2025'),
    S('box', "You drop your price 'cause you're scared they'll say no.", "YOU DROP YOUR PRICE 'CAUSE YOU'RE [SCARED THEY'LL SAY NO.|R]",
      title='THE DISCOUNT VOICE', walls=['WHAT IF THEY SAY NO', "I'M NOT WORTH IT", 'JUST BE GRATEFUL', 'CHARGE LESS'], walls_f=0.25),
    S('xpill', "Everyone says wait till you feel worth it. Nah. Your price is a decision, not a feeling.",
      "EVERYONE SAYS [WAIT TILL YOU FEEL WORTH IT.|W] NAH. YOUR PRICE IS [A DECISION,|G] NOT A FEELING.",
      q='WAIT TILL YOU FEEL WORTH IT', a='DECIDE YOUR PRICE', a_col='G', strike=0.35, reveal=0.6),
    S('chainspot', "New client, new rate. Say the number. Then stop talking.",
      "NEW CLIENT, NEW RATE. SAY THE NUMBER. THEN [STOP TALKING.|G]",
      labels=['NEW CLIENT', 'NEW RATE', 'SAY THE NUMBER', 'STOP TALKING'], last_col='G'),
    S('switch', "The people who value you won't even blink.", "THE PEOPLE WHO VALUE YOU [WON'T EVEN BLINK.|G]",
      off='DISCOUNTING', on='CHARGING RIGHT', flip=0.6),
    door("Reality is your choice. Name your price.", "REALITY IS [YOUR CHOICE.|W] NAME YOUR PRICE."),
])

# 018 Reality Check: everyone's propped up
V['ryc_018_propped_up'] = (D(2026, 12, 10), [
    S('counter', "Almost half of adults aged eighteen to twenty-nine got money help from someone outside their home last year.",
      "ALMOST [HALF|B] OF ADULTS AGED 18 TO 29 GOT [MONEY HELP|W] FROM OUTSIDE THEIR HOME LAST YEAR.", 0.7,
      frm=0, to=47, suf='%', top='ADULTS AGED 18–29', bottom='GOT MONEY HELP FROM OUTSIDE THEIR HOME', col='B',
      source='FEDERAL RESERVE SHED · SURVEY OCT 2025'),
    S('box', "So that mate who seems way ahead? Might be getting a hand too. Comparison's a liar.",
      "THAT MATE WHO SEEMS [WAY AHEAD?|W] MIGHT BE GETTING A HAND TOO. [COMPARISON'S A LIAR.|R]",
      title='THE COMPARISON BOX', walls=["EVERYONE'S AHEAD", "I'M BEHIND", 'LOOK AT THEM', 'WHY NOT ME'], walls_f=0.3),
    S('xpill', "Everyone says you're behind. You're not. Quietly build your own floor.",
      "EVERYONE SAYS [YOU'RE BEHIND.|W] YOU'RE NOT. QUIETLY [BUILD YOUR OWN FLOOR.|G]",
      q="YOU'RE BEHIND", a='BUILD YOUR FLOOR', a_col='G', strike=0.3, reveal=0.65),
    S('chainspot', "A little saved. A skill that pays. One more income. That's your floor.",
      "A LITTLE SAVED. A SKILL THAT PAYS. ONE MORE INCOME. [THAT'S YOUR FLOOR.|G]",
      labels=['A LITTLE SAVED', 'A PAID SKILL', 'ONE MORE INCOME', 'YOUR FLOOR'], last_col='G'),
    S('switch', "Stop measuring your life against someone else's highlight reel.",
      "STOP MEASURING YOUR LIFE AGAINST [SOMEONE ELSE'S HIGHLIGHT REEL.|R]", off='COMPARING', on='BUILDING', flip=0.7),
    door("Reality is your choice. Build yours.", "REALITY IS [YOUR CHOICE.|W] BUILD YOURS."),
])

# 019 The Crowd: the degree gap
V['ryc_019_degree_gap'] = (D(2026, 12, 9), [
    S('split', "In March, new college grads had higher unemployment than the average worker. Five point six percent, versus four point three.",
      "IN MARCH, NEW GRADS HAD [HIGHER UNEMPLOYMENT|R] THAN THE AVERAGE WORKER. [5.6%|R] VS [4.3%.|W]", 0.7,
      top=dict(tag='NEW COLLEGE GRADS', icon='board', label='UNEMPLOYMENT', frm=0, to=5.6, pre='', suf='%', dec=1, col='R'),
      bot=dict(tag='ALL WORKERS', icon='store', label='UNEMPLOYMENT', frm=0, to=4.3, pre='', suf='%', dec=1, col='W'),
      mid='MARCH 2026', source='NEW YORK FED VIA CNBC · MARCH 2026'),
    S('box', "That used to be the other way round. The degree was meant to be the safe bet.",
      "THAT USED TO BE [THE OTHER WAY ROUND.|W] THE DEGREE WAS MEANT TO BE [THE SAFE BET.|R]",
      title='THE OLD DEAL', walls=['DEGREE = SAFE', 'GOOD JOB AFTER', 'JUST APPLY', 'WAIT YOUR TURN'], walls_f=0.3),
    S('xpill', "So everyone says just apply to more jobs. Sure. But build proof too. Projects. Clients. Stuff people can see.",
      "EVERYONE SAYS [APPLY TO MORE JOBS.|W] SURE. BUT [BUILD PROOF TOO.|G] PROJECTS. CLIENTS. STUFF PEOPLE CAN SEE.",
      q='JUST APPLY MORE', a='BUILD PROOF', a_col='G', strike=0.3, reveal=0.5),
    S('chainspot', "One project. Post it. One real client. A portfolio that talks for you.",
      "ONE PROJECT. POST IT. ONE REAL CLIENT. [A PORTFOLIO THAT TALKS FOR YOU.|G]",
      labels=['ONE PROJECT', 'POST IT', 'ONE CLIENT', 'PROOF'], last_col='G'),
    S('switch', "Paper gets you noticed. Proof gets you paid.", "PAPER GETS YOU NOTICED. [PROOF GETS YOU PAID.|G]",
      off='PAPER', on='PROOF', flip=0.6),
    door("Reality is your choice. Show your work.", "REALITY IS [YOUR CHOICE.|W] SHOW YOUR WORK."),
])

# 020 Rewrite the Script: the default script
V['ryc_020_default_script'] = (D(2026, 12, 10), [
    S('counter', "Seventy-three percent of adults say they're doing okay. But is okay actually what you want?",
      "[73%|W] OF ADULTS SAY THEY'RE [DOING OKAY.|W] BUT IS OKAY WHAT YOU [ACTUALLY WANT?|A]", 0.7,
      frm=0, to=73, suf='%', top='OF U.S. ADULTS SAY THEY ARE', bottom='"DOING OKAY" FINANCIALLY', col='W',
      source='FEDERAL RESERVE SHED · SURVEY OCT 2025'),
    S('chainspot', "School. Job. Mortgage. Retire at sixty-five. Who even wrote that script?",
      "SCHOOL. JOB. MORTGAGE. RETIRE AT 65. [WHO EVEN WROTE THAT SCRIPT?|R]",
      labels=['SCHOOL', 'JOB', 'MORTGAGE', 'RETIRE AT 65'], last_col='R'),
    S('xpill', "Everyone says that's just life. Nah. That's just the default.",
      "EVERYONE SAYS [THAT'S JUST LIFE.|W] NAH. THAT'S JUST [THE DEFAULT.|G]",
      q="THAT'S JUST LIFE", a="THAT'S JUST THE DEFAULT", a_col='G', strike=0.35, reveal=0.65),
    S('box', "And defaults can be changed. Pick one step and rewrite it this year.",
      "DEFAULTS [CAN BE CHANGED.|G] PICK ONE STEP AND REWRITE IT THIS YEAR.", 0.8,
      walls=['SCHOOL', 'JOB', 'MORTGAGE', 'RETIRE AT 65'], walls_t=0.0, walls_stagger=0.0, **{'break': 0.45}),
    S('switch', "Okay is fine. But you didn't come here for okay.", "OKAY IS FINE. BUT YOU DIDN'T COME HERE [FOR OKAY.|G]",
      off='OKAY', on='YOURS', flip=0.7),
    door("Reality is your choice. Rewrite yours.", "REALITY IS [YOUR CHOICE.|W] REWRITE YOURS."),
])
