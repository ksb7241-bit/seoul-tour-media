"""릴스 영상(소리 없음) 만들기: reel/NN.jpg 를 천천히 다가가는 화면 + 0.4초 디졸브로 이어 붙인다.
사용: python3 tools/make_reel.py <post_dir> [장당 초=4.2]
결과: <post_dir>/reel_silent.mp4 (1080x1920, 30fps, 소리 없음 — 음악·나레이션은 캡컷에서 넣는다)
"""
import sys, glob, subprocess, os
d = sys.argv[1]; per = float(sys.argv[2]) if len(sys.argv) > 2 else 4.2
imgs = sorted(glob.glob(f"{d}/reel/[0-9][0-9].jpg")); n = len(imgs); fps = 30; xf = 0.4
args = []; flt = []
for i, p in enumerate(imgs):
    fr = int((per + xf) * fps)
    args += ["-loop", "1", "-t", f"{per + xf:.2f}", "-i", p]
    z = "1+0.08*on/%d" % fr if i % 2 == 0 else "1.08-0.08*on/%d" % fr
    flt.append(f"[{i}:v]scale=2160:3840,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps={fps},setsar=1,format=yuv420p[v{i}]")
last = "v0"; off = per
for i in range(1, n):
    flt.append(f"[{last}][v{i}]xfade=transition=fade:duration={xf}:offset={off:.2f}[x{i}]")
    last = f"x{i}"; off += per
out = f"{d}/reel_silent.mp4"
cmd = ["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", ";".join(flt), "-map", f"[{last}]",
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-t", f"{per * n + xf:.2f}", out]
subprocess.run(cmd, check=True)
print(out, round(per * n + xf, 2), "s")
