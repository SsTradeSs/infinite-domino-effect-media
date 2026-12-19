"""Render a chunk of an episode's frames with Blender (a gpuq job; one job per --chunks range).
Queue job: {python} <wave4>\\render.py <wave4> {out} {blender} {start} {end} [episode] [res_pct] [samples] [step] [gpu|cpu]
Renders frames start..end that fall on the step grid (1, 1+step, ...), so chunks never overlap or leave gaps.
step 'even' renders only the even frames (to fill full-rate windows after a step-2 pass).
step 'times' (v10): start..end are 1-based line numbers into <wave4>\\times_<episode>.txt (one comma list of
scene times in ms, from compose --times); each is rendered at its exact time as {out}\\oNNNNNN.jpg.
Writes {out}\\fNNNN.jpg; frames already on disk are skipped, so a cut-off chunk resumes."""
import os, subprocess, sys, time

here, out, blender, start, end = sys.argv[1:6]
ep = sys.argv[6] if len(sys.argv) > 6 else 'pilot1'
res = sys.argv[7] if len(sys.argv) > 7 else '100'
samples = sys.argv[8] if len(sys.argv) > 8 else '96'
step_arg = sys.argv[9] if len(sys.argv) > 9 else '2'
dev = sys.argv[10] if len(sys.argv) > 10 else 'gpu'
if step_arg == 'times':
    ms = open(os.path.join(here, f'times_{ep}.txt')).read().strip().split(',')[int(start) - 1:int(end)]
    todo = [m for m in ms if not os.path.exists(os.path.join(out, f'o{int(m):06d}.jpg'))]
    if not todo:
        print('nothing left to render', start, end, flush=True); sys.exit(0)
    env = dict(os.environ, IDH_EP=ep, IDH_TIMES=','.join(todo))
    if dev == 'gpu':
        env['IDH_GPU'] = '1'
    cmd = [blender, '-b', '--python', os.path.join(here, 'domino_house.py'), '--', out, res, samples, '1', '1', '1']
    print(' '.join(cmd), len(todo), 'exact times', flush=True)
    t = time.time(); code = subprocess.run(cmd, env=env).returncode
    done = [m for m in todo if os.path.exists(os.path.join(out, f'o{int(m):06d}.jpg'))]
    print(f'rendered {len(done)}/{len(todo)} exact times in {time.time() - t:.0f} s on the {dev} (exit {code})', flush=True)
    sys.exit(code or (0 if len(done) == len(todo) else 3))
if step_arg == 'even':     # the in-between frames for full-rate windows (cuts, fast moves): odd frames come from the step-2 pass
    frames = [f for f in range(int(start), int(end) + 1) if f % 2 == 0]
else:
    step = int(step_arg)
    frames = [f for f in range(int(start), int(end) + 1) if (f - 1) % step == 0]
todo = [f for f in frames if not os.path.exists(os.path.join(out, f'f{f:04d}.jpg'))]
if not todo:
    print('nothing left to render', start, end, flush=True); sys.exit(0)
env = dict(os.environ, IDH_EP=ep, IDH_FRAMES=','.join(map(str, todo)))
if dev == 'gpu':
    env['IDH_GPU'] = '1'
cmd = [blender, '-b', '--python', os.path.join(here, 'domino_house.py'), '--', out, res, samples, '1', '1', '1']
print(' '.join(cmd), len(todo), 'frames', flush=True)
t = time.time()
code = subprocess.run(cmd, env=env).returncode
done = [f for f in todo if os.path.exists(os.path.join(out, f'f{f:04d}.jpg'))]
print(f'rendered {len(done)}/{len(todo)} frames in {time.time() - t:.0f} s on the {dev} (exit {code})', flush=True)
sys.exit(code or (0 if len(done) == len(todo) else 3))
