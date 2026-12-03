"""Write out/w3_manifest.json for wave 3 (Dec 18-25, 2026) and check caption/title limits.
    python3 manifest_w3.py"""
import json, os, re, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import warnings; warnings.filterwarnings('ignore')
from specs_w3 import META


def probe(path):
    if not os.path.exists(path): return None
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,codec_name,width,height,r_frame_rate',
                          '-of', 'json', path], capture_output=True, text=True).stdout
    j = json.loads(out or '{}'); st = j.get('streams', [])
    if 'format' not in j: return None
    v = next((s for s in st if s['codec_type'] == 'video'), {}); a = next((s for s in st if s['codec_type'] == 'audio'), {})
    return dict(duration=round(float(j['format']['duration']), 2), size=f"{v.get('width')}x{v.get('height')}", fps=v.get('r_frame_rate'),
                video=v.get('codec_name'), audio=a.get('codec_name'))


items = []
for key, m in META.items():
    items.append(dict(order=int(key[3:5]), key=key, file=f'out/{key}.mp4', date=m['date'], slot_ct=m['slot'], title=m['title'],
                      caption=m['caption'], sources=m['sources'], verify_day_of=m['verify'], note=m.get('note', '')))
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
    if r and (r['size'] != '1080x1920' or r['fps'] != '30/1' or r['audio'] != 'aac'): problems.append(f"{it['key']}: format {r}")
manifest = dict(wave='w3', account='The Infinite Domino Effect (book)', timezone='America/Chicago', slots=['8:00', '12:30', '18:30'],
                badge={f'2026-12-{d}': 'OUT NOW' for d in range(18, 26)},
                notes=['Nothing here is scheduled. Buffer was not touched.',
                       'The book is out (Dec 15): every badge and end card reads OUT NOW and points to "link in bio". No purchase link is invented.',
                       'Dec 25 posts (w3_22-24) close with "Merry Christmas, from my table to yours." and do not speak "link in bio"; the card still shows OUT NOW.',
                       'Households (Marcus & Tia, Ashley & Mike) are illustrative and labelled on screen.',
                       'Answer-a-comment posts (w3_03, w3_05, w3_09) re-ask questions from weeks 1-2; no commenters are shown or invented.',
                       'Winter solstice 2026 is Monday Dec 21 (2:50 p.m. CT), not Dec 20; it posts Dec 21.',
                       'No result of the Dec 9 FOMC meeting, Dec 10 CPI or any later event is stated.',
                       'New facts found Dec 3, 2026 (IRS, Kiplinger, Empower, EIA, YouGov, CivicScience, EPI, state labor departments) carry a verify_day_of note.'],
                videos=items)
json.dump(manifest, open('out/w3_manifest.json', 'w'), indent=2, ensure_ascii=False)
print(len(items), 'entries;', sum(it['status'] == 'rendered' for it in items), 'rendered')
print('\n'.join(problems) or 'limits OK')
