"""reality.is.your.choice — Rox test reel (Dec 2026). New voice rules: a specific moment as the hook,
one swear spike mid-video, shouted call to action on the door, then the DJ sign-off "Rox out."
On-screen captions are on (sound-off viewers); swears are masked on screen, spoken in full."""
import datetime
D = datetime.date
CHANNEL = 'reality'
HANDLE = '@reality.is.your.choice'
V = {}


def B(type, say, **P):
    return dict(type=type, say=say, P=P)


V['rox_test_money'] = (D(2026, 12, 3), [
    B('couch', "It's one in the morning.", pill='1:00 AM'),
    B('dash', "You're watching some bloke build a business with money you don't think you've got.",
      header="SOMEONE ELSE'S SALES", frm=0, to=12400, sub='EXAMPLE', rows=[('NEW ORDER', '+$49')], done=0.6),
    B('xpill', "And you're telling yourself, when I've got the money, I'll start.",
      q="WHEN I'VE GOT THE MONEY", a='', strike=0.85, reveal=5),
    B('word', "Funny thing. Nobody ever has the money.", lines=['NOBODY HAS', 'THE MONEY.'], col='R'),
    B('word', "They start with what they've got.", lines=['START WITH', "WHAT YOU'VE GOT."], col='G'),
    B('chainspot', "A hundred quid. A laptop. One idea.", labels=['£100', 'A LAPTOP', 'ONE IDEA'], last_col='G'),
    B('desk', "That's enough to find out if it works.",
      screen=dict(kind='chart', up=True, label='TEST IT', **{'from': 0.0, 'to': 0.6})),
    B('xpill', "What you're actually waiting for isn't money. It's permission.",
      q='MONEY', a='PERMISSION', a_col='R', strike=0.45, reveal=0.75),
    B('word', "And that's fucking pathetic.", lines=["THAT'S", 'F*CKING PATHETIC.'], col='R', punch=True, hero=False),
    B('cycle', "Nobody's coming to hand it to you.", label='STILL WAITING', n=2, bubble='?'),
    B('chainspot', "Start small. Start ugly. Start tonight.", labels=['SMALL', 'UGLY', 'TONIGHT'], last_col='G'),
    B('door', "Reality is your choice. Put the phone down and open the laptop, you fucking wanker!",
      lines=['REALITY IS', 'YOUR CHOICE.'], handle=HANDLE, sub=''),
    B('word', "Rox out.", lines=['ROX OUT.'], col='W', hero=False, pill='REALITY IS YOUR CHOICE'),
])
