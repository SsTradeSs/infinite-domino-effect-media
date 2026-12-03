"""Write out/w2_manifest.json for wave 2 (Dec 11-17, 2026) and check caption/title limits.
t3_gas_or_food is the approved test held for Dec 11 8:00; it is copied as w2_01 so the folder sorts in posting order.
    python3 manifest_w2.py"""
import json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import warnings; warnings.filterwarnings('ignore')
from specs_w2 import META
import subprocess

def probe(path):
    if not os.path.exists(path): return None
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,codec_name,width,height,r_frame_rate',
                          '-of', 'json', path], capture_output=True, text=True).stdout
    j = json.loads(out or '{}'); st = j.get('streams', [])
    if 'format' not in j: return None   # still being written
    v = next((s for s in st if s['codec_type'] == 'video'), {}); a = next((s for s in st if s['codec_type'] == 'audio'), {})
    return dict(duration=round(float(j['format']['duration']), 2), size=f"{v.get('width')}x{v.get('height')}", fps=v.get('r_frame_rate'),
                video=v.get('codec_name'), audio=a.get('codec_name'))

TESTS = {
    'w2_01_gas_or_food': dict(src='t3_gas_or_food', date='2026-12-11', slot='8:00',
        title="The priciest November for gas on record. Gas or groceries this week?",
        caption="AAA: November 2026 was the priciest November on record for gas, the first November the national average topped $4. "
                "Batch errands into one trip, and local food help exists for this. Gas or groceries this week? "
                "#gasprices #groceries #personalfinance #moneytips #theinfinitedominoeffect",
        sources=['AAA, November 2026 (priciest November on record; first November above $4)',
                 'AAA national average, regular ($3.61 on Nov 24 2026; $2.89 on Dec 18 2025)'],
        verify=[], note='Approved test (specs_test.py), reused as-is; badge reads OUT DEC 15 · 4 DAYS, correct for Dec 11. '
                        'Older pacing: 1.18x voice, comment prompt shown but not spoken, long closing line.'),
}

items = []
for key, m in TESTS.items():
    if os.path.exists(f"out/{m['src']}.mp4") and not os.path.exists(f'out/{key}.mp4'): shutil.copy(f"out/{m['src']}.mp4", f'out/{key}.mp4')
    items.append(dict(order=int(key[3:5]), key=key, file=f'out/{key}.mp4', same_as=f"out/{m['src']}.mp4", date=m['date'], slot_ct=m['slot'],
                      title=m['title'], caption=m['caption'], sources=m['sources'], verify_day_of=m['verify'], note=m['note']))
NOTES = {
    'w2_10_launch_eve': 'Launch eve. Badge OUT TOMORROW; end card stamp OUT TOMORROW; fuller closing line.',
    'w2_12_cost_every_bill': "Launch eve (evening). Uses the book's question as the head fake.",
    'w2_13_out_today': 'Launch day. Cover on screen from frame 0 with OUT TODAY stamp; fuller closing line; link in bio.',
    'w2_14_why_i_wrote_it': 'Launch day. The three things in the closing line (cards, car payments, medical bills) as a split-flap board.',
    'w2_15_launch_night': 'Launch day (evening). Tear-off calendar flips Dec 14 -> 15; fuller closing line.',
}
for key, m in META.items():
    items.append(dict(order=int(key[3:5]), key=key, file=f'out/{key}.mp4', date=m['date'], slot_ct=m['slot'], title=m['title'],
                      caption=m['caption'], sources=m['sources'], verify_day_of=m['verify'], note=NOTES.get(key, '')))
items.sort(key=lambda x: x['order'])
problems = []
for it in items:
    it['render'] = probe(it['file']); it['status'] = 'rendered' if it['render'] else 'not rendered'
    tags = re.findall(r'#\w+', it['caption'])
    if len(it['title']) > 80: problems.append(f"{it['key']}: title {len(it['title'])} chars")
    if len(it['caption']) > 300: problems.append(f"{it['key']}: caption {len(it['caption'])} chars")
    if len(tags) > 5: problems.append(f"{it['key']}: {len(tags)} hashtags")
    if '?' not in it['caption']: problems.append(f"{it['key']}: no question in caption")
    r = it['render']
    if r and not (25 <= r['duration'] <= 32.5): problems.append(f"{it['key']}: duration {r['duration']}")
manifest = dict(wave='w2', account='The Infinite Domino Effect (book)', timezone='America/Chicago', slots=['8:00', '12:30', '18:30'],
                badge={'2026-12-11': 'OUT DEC 15 · 4 DAYS', '2026-12-12': 'OUT DEC 15 · 3 DAYS', '2026-12-13': 'OUT DEC 15 · 2 DAYS',
                       '2026-12-14': 'OUT TOMORROW · DEC 15', '2026-12-15': 'OUT TODAY · DEC 15', '2026-12-16': 'OUT NOW', '2026-12-17': 'OUT NOW'},
                notes=['Nothing here is scheduled. Buffer was not touched.',
                       'Households (Marcus & Tia, Ashley & Mike) are illustrative and labelled on screen.',
                       'No purchase link is invented: from Dec 15 the end card and captions say "link in bio".',
                       'No Dec 9 Fed or Dec 10 CPI results are stated anywhere in this wave.',
                       'New facts found Dec 3, 2026 (NRF, NerdWallet/Harris, The College Investor, The Penny Hoarder, CMS, healthinsurance.org, FTC) '
                       'carry a verify_day_of note.'],
                videos=items)
json.dump(manifest, open('out/w2_manifest.json', 'w'), indent=2, ensure_ascii=False)
print(len(items), 'entries;', sum(it['status'] == 'rendered' for it in items), 'rendered')
print('\n'.join(problems) or 'limits OK')
