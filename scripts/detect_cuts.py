#!/usr/bin/env python3
"""Detect hard cuts and soft-transition candidates in a video.
Usage: detect_cuts.py VIDEO [out.json]
Hard cut  = single-frame difference far above its local neighbourhood.
Soft/motion burst = several consecutive frames with elevated difference but no single spike
(dissolves, whip pans, fast zooms, animated overlays, caption animation). Review these by eye.
"""
import subprocess, sys, json
import numpy as np

def probe_fps(path):
    r = subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries',
        'stream=r_frame_rate','-of','csv=p=0',path]).decode().strip()
    a, b = r.split('/')
    return float(a) / float(b)

def frame_diffs(path, W=64, H=36):
    p = subprocess.Popen(['ffmpeg','-v','error','-i',path,'-vf',f'scale={W}:{H},format=gray',
                          '-f','rawvideo','-'], stdout=subprocess.PIPE)
    sz = W * H; fr = []
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz: break
        fr.append(np.frombuffer(b, dtype=np.uint8).astype(np.float32))
    fr = np.array(fr)
    return np.abs(np.diff(fr, axis=0)).mean(axis=1), fr.mean(axis=1)

def main():
    path = sys.argv[1]
    fps = probe_fps(path)
    d, lum = frame_diffs(path)
    cuts = []
    for i in range(len(d)):
        nb = np.concatenate([d[max(0, i-8):i], d[i+1:i+9]])
        med = np.median(nb) if len(nb) else 0
        if d[i] > 18 and d[i] > 3.5 * max(med, 1.5):
            if not cuts or i + 1 - cuts[-1] > 2:
                cuts.append(i + 1)
    bursts = []; k = 6
    cs = np.convolve(d, np.ones(k), 'valid')
    i = 0
    while i < len(cs):
        if cs[i] > 6 * k and d[i:i+k].max() < 18:
            j = i
            while j < len(cs) and cs[j] > 4 * k: j += 1
            bursts.append((round(i / fps, 2), round((j + k) / fps, 2)))
            i = j + k
        else:
            i += 1
    flashes = [round((i + 1) / fps, 2) for i in range(1, len(lum) - 1)
               if lum[i] - max(lum[i-1], lum[i+1]) > 40]
    out = {'fps': fps, 'duration': round((len(d) + 1) / fps, 2),
           'hard_cuts_s': [round(c / fps, 2) for c in cuts],
           'soft_or_motion_bursts_s': bursts, 'flash_frames_s': flashes}
    shots = np.diff([0] + out['hard_cuts_s'] + [out['duration']])
    out['stats'] = {'n_cuts': len(cuts), 'cuts_per_min': round(len(cuts) / out['duration'] * 60, 1),
                    'avg_shot_s': round(float(shots.mean()), 2), 'median_shot_s': round(float(np.median(shots)), 2)}
    s = json.dumps(out, indent=1)
    if len(sys.argv) > 2: open(sys.argv[2], 'w').write(s)
    print(s)

if __name__ == '__main__': main()
