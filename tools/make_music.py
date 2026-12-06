"""서울투어 자체 제작 배경음악(저작권 문제 없는 오리지널). 사용: python3 make_music.py out.wav [seconds] [style]
style: food(경쾌한 펑키 로파이) | chill(잔잔한 로파이)
"""
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter

SR = 44100
out = sys.argv[1]; dur = float(sys.argv[2]) if len(sys.argv) > 2 else 24; style = sys.argv[3] if len(sys.argv) > 3 else "food"
bpm = 108 if style == "food" else 84
beat = 60 / bpm; N = int(SR * dur); mix = np.zeros(N)
rng = np.random.default_rng(7)

def note(f, length, amp=0.2, kind="ep"):
    t = np.arange(int(SR * length)) / SR
    if kind == "ep":  # electric piano
        w = np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*6) + 0.12*np.sin(2*np.pi*3*f*t)*np.exp(-t*9)
        env = np.exp(-t*2.2) * (1 - np.exp(-t*200))
    elif kind == "bass":
        w = np.sin(2*np.pi*f*t) + 0.25*np.sin(2*np.pi*2*f*t)
        env = np.exp(-t*3) * (1 - np.exp(-t*300))
    else:  # pluck lead
        w = np.sign(np.sin(2*np.pi*f*t)) * 0.3 + np.sin(2*np.pi*f*t)
        env = np.exp(-t*8) * (1 - np.exp(-t*400))
    return amp * w * env

def add(sig, start):
    i = int(start * SR)
    if i >= N: return
    j = min(N, i + len(sig)); mix[i:j] += sig[: j - i]

def kick():
    t = np.arange(int(SR*0.35))/SR; f = 110*np.exp(-t*18)+45
    return 0.9*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def snare():
    t = np.arange(int(SR*0.2))/SR; n = rng.standard_normal(len(t))
    n = lfilter([1, -0.6], [1], n)
    return 0.35*n*np.exp(-t*22) + 0.15*np.sin(2*np.pi*190*t)*np.exp(-t*30)
def hat(open_=False):
    t = np.arange(int(SR*(0.12 if open_ else 0.04)))/SR; n = rng.standard_normal(len(t))
    n = n - lfilter([0.2], [1, -0.8], n)
    return 0.12*n*np.exp(-t*(25 if open_ else 90))

midi = lambda m: 440*2**((m-69)/12)
if style == "food":
    prog = [[65, 69, 72, 76], [64, 67, 71, 74], [62, 65, 69, 72], [67, 71, 74, 77]]  # Fmaj7 Em7 Dm7 G7
    roots = [41, 40, 38, 43]
    melody = [77, 76, 74, 72, 74, 76, 79, 77, 76, 74, 72, 71, 72, 74, 76, 74]
else:
    prog = [[62, 65, 69, 72], [67, 71, 74, 77], [60, 64, 67, 71], [57, 60, 64, 67]]
    roots = [38, 43, 36, 45]
    melody = [74, 72, 69, 72, 71, 67, 69, 71, 72, 76, 74, 72, 69, 67, 69, 72]

bar = 4*beat; swing = beat*0.08
nbars = int(dur/bar) + 1
for b in range(nbars):
    t0 = b*bar; ch = prog[b % 4]
    for k in (0, 1.5, 2.5) if style == "food" else (0, 2):
        for m in ch: add(note(midi(m), beat*1.4, 0.07), t0 + k*beat + (swing if k % 1 else 0))
    for k, off in enumerate((0, 1.5, 2, 3.5) if style == "food" else (0, 2.5)):
        add(note(midi(roots[b % 4] + (12 if k == 3 else 0)), beat*0.9, 0.32, "bass"), t0 + off*beat)
    for s in range(4):
        add(kick(), t0 + s*beat) if s in (0, 2) or (style == "food" and s == 2.5) else None
        if s in (1, 3): add(snare(), t0 + s*beat)
        for h in (0, 0.5): add(hat(open_=(style == "food" and h == 0.5 and s == 3)), t0 + (s+h)*beat + (swing if h else 0))
    if b >= 2:  # 멜로디는 2마디 뒤부터
        for q in range(4):
            m = melody[(b*4 + q) % len(melody)]
            add(note(midi(m), beat*0.8, 0.09, "lead"), t0 + q*beat + (beat*0.5 if q % 2 else 0))

# 페이드, 리미터
fade = int(SR*1.5); mix[:int(SR*0.5)] *= np.linspace(0, 1, int(SR*0.5)); mix[-fade:] *= np.linspace(1, 0, fade)
mix = np.tanh(mix*1.4); mix /= np.max(np.abs(mix)) + 1e-9; mix *= 0.85
st = np.stack([mix, np.roll(mix, 220)*0.97], axis=1)
wavfile.write(out, SR, (st*32767).astype(np.int16)); print("ok", out)
