"""Render an episode's test stills (the frames listed under "stills" in episodes.json) with Blender.
Queue job: {python} {in}\\wave4\\stills.py {in}\\wave4 {out} {blender} [episode] [res_pct] [samples]
Writes {out}\\fNNNN.jpg. Frames already on disk are skipped, so a re-run resumes."""
import json, os, subprocess, sys, time

here, out, blender = sys.argv[1:4]
ep = sys.argv[4] if len(sys.argv) > 4 else 'pilot1'
res = sys.argv[5] if len(sys.argv) > 5 else '50'
samples = sys.argv[6] if len(sys.argv) > 6 else '64'
frames = json.load(open(os.path.join(here, 'episodes.json'), encoding='utf-8'))[ep]['stills']
env = dict(os.environ, IDH_EP=ep, IDH_FRAMES=','.join(map(str, frames)))
cmd = [blender, '-b', '--python', os.path.join(here, 'domino_house.py'), '--', out, res, samples, '1', '1', '1']
print(' '.join(cmd), flush=True)
t = time.time()
code = subprocess.run(cmd, env=env).returncode
done = [f for f in frames if os.path.exists(os.path.join(out, f'f{f:04d}.jpg'))]
print(f'rendered {len(done)}/{len(frames)} stills in {time.time() - t:.0f} s (exit {code})', flush=True)
sys.exit(code or (0 if len(done) == len(frames) else 3))
