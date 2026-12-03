"""Write out/w1_manifest.json for wave 1 (Dec 4-10, 2026) and check caption/title limits.
t1/t2 are the approved tests, copied as w1_01 / w1_04 so the folder sorts in posting order.
    python3 manifest_w1.py"""
import json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import warnings; warnings.filterwarnings('ignore')
from specs_w1 import META

TESTS = {
    'w1_01_emergency_1000': dict(src='t1_emergency_1000', date='2026-12-04', slot='8:00',
        title="43% of Americans can't cover a $1,000 emergency. Stop the first domino.",
        caption="43% of Americans can't cover a $1,000 emergency from savings (U.S. News, Jan 2026). It's not your fault. It's a chain. "
                "What was your last surprise bill? Just the number. #emergencyfund #savings #personalfinance #moneytips #theinfinitedominoeffect",
        sources=['U.S. News survey, Jan 2026 (43% can\'t cover $1,000)', 'BEA personal saving rate, Q1 2024 vs Q1 2026 (6.2% to 3.7%)'],
        verify=[], note='Approved test (specs_test.py), reused as-is: 1.18x voice, comment prompt shown but not spoken, long closing line.'),
    'w1_04_groceries_card': dict(src='t2_groceries_card', date='2026-12-05', slot='8:00',
        title="4 in 10 Americans put groceries on a credit card. You're not bad with money.",
        caption="39% used a card for groceries or essentials, 31% for transportation (CNBC/SurveyMonkey, Apr 2026). A third of card debtors blame everyday costs (Bankrate). "
                "Card, cash, or skipped it? #groceries #creditcards #personalfinance #moneytips #theinfinitedominoeffect",
        sources=['CNBC / SurveyMonkey, Apr 2026 (39% groceries/essentials, 31% transportation)', 'Bankrate, 2026 (33% day-to-day expenses)'],
        verify=[], note='Approved test (specs_test.py), reused as-is: 1.18x voice, comment prompt shown but not spoken, long closing line.'),
}

def probe(path):
    if not os.path.exists(path): return None
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,codec_name,width,height,r_frame_rate',
                          '-of', 'json', path], capture_output=True, text=True).stdout
    j = json.loads(out or '{}'); st = j.get('streams', [])
    if 'format' not in j: return None   # still being written
    v = next((s for s in st if s['codec_type'] == 'video'), {}); a = next((s for s in st if s['codec_type'] == 'audio'), {})
    return dict(duration=round(float(j['format']['duration']), 2), size=f"{v.get('width')}x{v.get('height')}", fps=v.get('r_frame_rate'),
                video=v.get('codec_name'), audio=a.get('codec_name'))

items = []
for key, m in TESTS.items():
    if os.path.exists(f"out/{m['src']}.mp4") and not os.path.exists(f'out/{key}.mp4'): shutil.copy(f"out/{m['src']}.mp4", f'out/{key}.mp4')
    items.append(dict(order=int(key[3:5]), key=key, file=f'out/{key}.mp4', same_as=f"out/{m['src']}.mp4", date=m['date'], slot_ct=m['slot'],
                      title=m['title'], caption=m['caption'], sources=m['sources'], verify_day_of=m['verify'], note=m['note']))
for key, m in META.items():
    items.append(dict(order=int(key[3:5]), key=key, file=f'out/{key}.mp4', date=m['date'], slot_ct=m['slot'], title=m['title'],
                      caption=m['caption'], sources=m['sources'], verify_day_of=m['verify']))
items.sort(key=lambda x: x['order'])
problems = []
for it in items:
    it['render'] = probe(it['file']); it['status'] = 'rendered' if it['render'] else 'not rendered'
    tags = re.findall(r'#\w+', it['caption'])
    if len(it['title']) > 80: problems.append(f"{it['key']}: title {len(it['title'])} chars")
    if len(it['caption']) > 300: problems.append(f"{it['key']}: caption {len(it['caption'])} chars")
    if len(tags) > 5: problems.append(f"{it['key']}: {len(tags)} hashtags")
    if '?' not in it['caption']: problems.append(f"{it['key']}: no question in caption")
manifest = dict(wave='w1', account='The Infinite Domino Effect (book)', timezone='America/Chicago', slots=['8:00', '12:30', '18:30'],
                held_for_wave_2=dict(file='out/t3_gas_or_food.mp4', date='2026-12-11'),
                notes=['Nothing here is scheduled. Buffer was not touched.',
                       'Households (Marcus & Tia, Ashley & Mike) are illustrative and labelled on screen.',
                       'Comment prompt goes in the caption as a question; sources can also go in the first comment.'],
                videos=items)
json.dump(manifest, open('out/w1_manifest.json', 'w'), indent=2, ensure_ascii=False)
print(len(items), 'entries;', sum(it['status'] == 'rendered' for it in items), 'rendered')
print('\n'.join(problems) or 'limits OK')
