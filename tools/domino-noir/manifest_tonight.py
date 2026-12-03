"""Write out/w0_manifest.json for tonight (Thu Dec 3, 2026, 20:00 and 21:30 CT) and check limits.
    python3 manifest_tonight.py"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import warnings; warnings.filterwarnings('ignore')
from specs_tonight import META


def probe(path):
    if not os.path.exists(path): return None
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,codec_name,width,height,r_frame_rate',
                          '-of', 'json', path], capture_output=True, text=True).stdout
    j = json.loads(out or '{}'); st = j.get('streams', [])
    if 'format' not in j: return None
    v = next((s for s in st if s['codec_type'] == 'video'), {}); a = next((s for s in st if s['codec_type'] == 'audio'), {})
    return dict(duration=round(float(j['format']['duration']), 2), size=f"{v.get('width')}x{v.get('height')}", fps=v.get('r_frame_rate'),
                video=v.get('codec_name'), audio=a.get('codec_name'))


items, problems = [], []
for key, m in META.items():
    it = dict(order=int(key[3:5]), key=key, file=f'out/{key}.mp4', date=m['date'], slot_ct=m['slot'], title=m['title'],
              caption=m['caption'], sources=m['sources'], verify_day_of=m['verify'], note=m['note'])
    it['render'] = probe(it['file']); it['status'] = 'rendered' if it['render'] else 'not rendered'
    tags = re.findall(r'#\w+', it['caption'])
    if len(it['title']) > 80: problems.append(f"{key}: title {len(it['title'])} chars")
    if len(it['caption']) > 300: problems.append(f"{key}: caption {len(it['caption'])} chars")
    if len(tags) > 5: problems.append(f"{key}: {len(tags)} hashtags")
    if '?' not in it['caption']: problems.append(f"{key}: no question in caption")
    items.append(it)
items.sort(key=lambda x: x['order'])
manifest = dict(wave='w0', account='The Infinite Domino Effect (book)', timezone='America/Chicago', slots=['20:00', '21:30'],
                notes=['Nothing here is scheduled. Buffer was not touched.',
                       'Households (Marcus & Tia, Ashley & Mike) are illustrative and labelled on screen.',
                       'Badge reads OUT DEC 15 · 12 DAYS (post date Dec 3, 2026); end card stamp OUT DEC 15.'],
                videos=items)
json.dump(manifest, open('out/w0_manifest.json', 'w'), indent=2, ensure_ascii=False)
for it in items: print(it['key'], len(it['title']), len(it['caption']), it['status'], it['render'])
print('\n'.join(problems) or 'limits OK')
