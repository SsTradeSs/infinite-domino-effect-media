"""3D storytelling check (Sam, Dec 16): every word of the narration must be covered by a story development
that happens on screen. usage: python storycheck.py [episode]  -> PASS/FAIL per episode."""
import json, os, re, sys
E = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes.json'), encoding='utf-8'))
norm = lambda t: re.sub(r'[^a-z0-9$ ]', ' ', t.lower().replace("'", '')).split()
bad_any = False
for key, ep in E.items():
    if len(sys.argv) > 1 and key not in sys.argv[1:]: continue
    said, story = norm(ep['say']), sorted(ep.get('story', []), key=lambda e: e['at'])
    shown = [w for ev in story for w in norm(ev['say'])]
    issues = []
    if shown != said:
        i = next((k for k, (a, b) in enumerate(zip(said, shown)) if a != b), min(len(said), len(shown)))
        issues.append(f'narration not covered from word {i}: "{" ".join(said[i:i + 8])}..." (story has "{" ".join(shown[i:i + 8])}...")')
    times = [e['at'] for e in story]
    if any(t > ep['length'] for t in times): issues.append('a development is after the end')
    print(('PASS ' if not issues else 'FAIL ') + key, f'{len(story)} developments', '; '.join(issues))
    bad_any |= bool(issues)
sys.exit(1 if bad_any else 0)
