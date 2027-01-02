"""서울 음식별 맛집 티어표 릴스 (계정 주인 지시 1/2: 주 1회, 카카오맵 평점 기준)
사용: python3 tools/tier_reel.py <post_dir>   (post_dir/tier.json 필요)
결과: tier_board.jpg(최종 표), reel_silent.mp4(1080x1920 30fps, 소리 없음), cover.jpg(9:16 썸네일), feed/01.jpg(4:5 표)
tier.json 예:
{"title":"서울 칼국수 티어표","kicker":"카카오맵 평점으로 줄 세운","photo":"src/food.jpg",
 "tiers":[{"t":"S","label":["이번 주말에","갈 집"],"items":[{"name":"엄마손칼국수","area":"봉천동","score":4.8,"count":169}]},...],
 "lines":{"open":"...","B":"...","A":"...","S":"...","end":"..."},
 "foot":"카카오맵 평점·평가 수 기준(1/2 조회, 평가 50건 이상) · 음식 사진은 자료 사진",
 "credit":"사진 Kinkreet / Wikimedia Commons (CC BY-SA 4.0)"}
"""
import sys, json, os, subprocess, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
def font(w, s): return ImageFont.truetype(F % w, s, index=1)
COL = {"S": ((206, 38, 48), (247, 232, 200), (150, 22, 30)),
       "A": ((232, 128, 58), (60, 24, 12), (178, 82, 30)),
       "B": ((242, 201, 76), (52, 36, 10), (168, 132, 34))}
CREAM = (247, 232, 200); DARK = (22, 16, 14)

def tw(f, s):
    b = f.getbbox(s); return b[2] - b[0]

def fit(s, w, size, maxw, minsize=24):
    while size > minsize and tw(font(w, size), s) > maxw: size -= 2
    return font(w, size)

def cover_crop(img, w, h, fx=0.5, fy=0.5):
    iw, ih = img.size; sc = max(w / iw, h / ih)
    img = img.resize((int(iw * sc + 1), int(ih * sc + 1)), Image.LANCZOS)
    x = int((img.width - w) * fx); y = int((img.height - h) * fy)
    return img.crop((x, y, x + w, y + h))

def layout(spec):
    n = sum(len(t["items"]) for t in spec["tiers"])
    top, bottom = 350, 1600
    gap_t = 14
    rowh = int((bottom - top - gap_t * (len(spec["tiers"]) - 1)) / n)
    rows = []; y = top; blocks = []
    for t in spec["tiers"]:
        y0 = y
        for it in t["items"]:
            rows.append((t["t"], it, y, rowh)); y += rowh
        blocks.append((t, y0, y)); y += gap_t
    return rows, blocks, rowh

def base_board(spec, photo):
    img = Image.new("RGB", (W, H), DARK)
    # 배경: 음식 사진을 어둡게 흐리게
    bg = cover_crop(photo, W, H).filter(ImageFilter.GaussianBlur(28))
    bg = Image.blend(bg, Image.new("RGB", (W, H), DARK), 0.78); img.paste(bg)
    d = ImageDraw.Draw(img)
    # 헤더
    d.rounded_rectangle((36, 120, W - 36, 322), 14, fill=(196, 34, 42))
    d.rounded_rectangle((36, 300, W - 36, 322), 0, fill=(150, 22, 30))
    k = spec.get("kicker", "")
    fk = font("Bold", 40); d.text(((W - tw(fk, k)) / 2, 138), k, font=fk, fill=(250, 214, 120))
    ft = fit(spec["title"], "Black", 104, W - 120)
    d.text(((W - tw(ft, spec["title"])) / 2, 180), spec["title"], font=ft, fill=CREAM)
    # 오른쪽 음식 사진 기둥
    rows, blocks, rowh = layout(spec)
    px0, px1 = 760, W - 30
    top, bot = rows[0][2], rows[-1][2] + rows[-1][3]
    col = cover_crop(photo, px1 - px0, bot - top)
    img.paste(col, (px0, top))
    d.rectangle((px0 - 8, top - 8, px1 + 8, bot + 8), outline=(150, 112, 40), width=8)
    # 왼쪽 티어 블록
    for t, y0, y1 in blocks:
        c, tc, dk = COL[t["t"]]
        d.rounded_rectangle((30, y0 + 3, 200, y1 - 3), 10, fill=c)
        fl = font("Black", min(150, int((y1 - y0) * 0.6)))
        lt = t["t"]; lw = tw(fl, lt); bb = fl.getbbox(lt)
        ly = y0 + (y1 - y0) * 0.42 - (bb[3] + bb[1]) / 2
        d.text((115 - lw / 2, ly), lt, font=fl, fill=tc)
        fs = font("Bold", 26)
        for i, s in enumerate(t["label"]):
            d.text((115 - tw(fs, s) / 2, ly + bb[3] + 8 + i * 32), s, font=fs, fill=tc)
    return img, rows

def draw_row(d, kind, it, y, h, revealed):
    c, tc, dk = COL[kind]
    x0, x1 = 214, 744
    d.rounded_rectangle((x0, y + 4, x1, y + h - 4), 8, fill=c if revealed else dk, outline=dk, width=3)
    if not revealed:
        fq = font("Black", int(h * 0.62)); d.text(((x0 + x1) / 2 - tw(fq, "?") / 2, y + h * 0.08), "?", font=fq, fill=CREAM); return
    # 왼쪽 점수 태그
    d.rounded_rectangle((x0, y + 4, x0 + 128, y + h - 4), 8, fill=dk)
    fsc = font("Black", int(h * 0.36)); s = f"★{it['score']:.1f}"
    d.text((x0 + 64 - tw(fsc, s) / 2, y + h * 0.12), s, font=fsc, fill=CREAM)
    fcn = font("Bold", int(h * 0.2)); s2 = f"평가 {it['count']:,}"
    d.text((x0 + 64 - tw(fcn, s2) / 2, y + h * 0.58), s2, font=fcn, fill=CREAM)
    txtc = CREAM if kind == "S" else DARK
    fn = fit(it["name"], "Black", int(h * 0.44), x1 - x0 - 160)
    d.text((x1 - 16 - tw(fn, it["name"]), y + h * 0.04), it["name"], font=fn, fill=txtc)
    fa = font("Bold", int(h * 0.24)); a = it["area"]
    d.text((x1 - 16 - tw(fa, a), y + h * 0.58), a, font=fa, fill=txtc)

def board(base, rows, nrev, order):
    img = base.copy(); d = ImageDraw.Draw(img)
    shown = set(order[:nrev])
    for i, (k, it, y, h) in enumerate(rows):
        draw_row(d, k, it, y, h, i in shown)
    return img

def bubble(img, text, style=0, y=1655):
    d = ImageDraw.Draw(img)
    hi = text.split("*")  # *강조* 표기
    f = font("Black", 64)
    parts = [(p, i % 2 == 1) for i, p in enumerate(hi) if p]
    wsum = sum(tw(f, p) for p, _ in parts)
    while wsum > W - 180:
        f = font("Black", f.size - 4); wsum = sum(tw(f, p) for p, _ in parts)
    bx0 = (W - wsum) / 2 - 40; bx1 = (W + wsum) / 2 + 40
    if style == 0:
        d.rounded_rectangle((bx0, y, bx1, y + 110), 14, fill=(250, 244, 230), outline=(40, 30, 24), width=5)
        base_c, hi_c = (28, 22, 20), (196, 34, 42)
    else:
        d.rounded_rectangle((bx0, y, bx1, y + 110), 14, fill=(22, 36, 84), outline=(240, 240, 240), width=5)
        base_c, hi_c = (255, 255, 255), (255, 222, 80)
    x = (W - wsum) / 2
    for p, h in parts:
        d.text((x, y + 14), p, font=f, fill=hi_c if h else base_c); x += tw(f, p)

def card(photo, kind, it, t):
    # 전체 화면 카드: 음식 사진 천천히 줌 + 가운데 이름판
    z = 1.0 + 0.08 * t
    bg = cover_crop(photo, int(W / z), int(H / z)).resize((W, H), Image.LANCZOS)
    img = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.18)
    d = ImageDraw.Draw(img)
    c, tc, dk = COL[kind]
    y0, y1 = 560, 900
    d.rounded_rectangle((20, y0, W - 20, y1), 18, fill=c, outline=dk, width=8)
    fl = font("Black", 250); d.text((60, y0 + 10), kind, font=fl, fill=tc)
    fn = fit(it["name"], "Black", 130, W - 330)
    txtc = CREAM if kind == "S" else DARK
    d.text((300, y0 + 40), it["name"], font=fn, fill=txtc)
    fa = font("Black", 60); s = f"{it['area']}  ★{it['score']:.1f} · 평가 {it['count']:,}"
    fa = fit(s, "Black", 60, W - 340); d.text((300, y0 + 220), s, font=fa, fill=txtc)
    return img

def render(pdir):
    spec = json.load(open(f"{pdir}/tier.json", encoding="utf-8"))
    photo = Image.open(f"{pdir}/{spec['photo']}").convert("RGB")
    base, rows = base_board(spec, photo)
    n = len(rows)
    order = list(range(n - 1, -1, -1))  # 아래(B)부터 위(S)로 공개
    L = spec["lines"]
    seq = []  # (frames, fn)
    def add(sec, fn, static=True): seq.append((int(sec * FPS), fn, static))
    # 오프닝: 빈 표 + 훅
    add(2.2, lambda t: (lambda im: (bubble(im, L["open"], 0), im)[1])(board(base, rows, 0, order)))
    last_tier = None
    for k, idx in enumerate(order):
        kind, it, y, h = rows[idx]
        add(1.0, lambda t, kind=kind, it=it: card(photo, kind, it, t), static=False)
        line = L.get(kind) if kind != last_tier else None
        last_tier = kind
        cap = line or it.get("line")
        def bfn(t, k=k, cap=cap, kind=kind):
            im = board(base, rows, k + 1, order)
            if cap: bubble(im, cap, 1 if kind != "S" else 0)
            return im
        add(1.15, bfn)
    def endfn(t):
        im = board(base, rows, n, order); bubble(im, L["end"], 0)
        d = ImageDraw.Draw(im); ff = font("Bold", 28); s = spec["foot"]
        d.text(((W - tw(ff, s)) / 2, 1785), s, font=ff, fill=(235, 225, 210))
        fc = font("Regular", 24); c = spec["credit"]; d.text(((W - tw(fc, c)) / 2, 1825), c, font=fc, fill=(200, 190, 180))
        return im
    add(4.0, endfn)
    out = f"{pdir}/reel_silent.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    total = 0
    for frames, fn, st in seq:
        cached = fn(0).tobytes() if st else None
        for i in range(frames):
            buf = cached if st else fn(i / max(1, frames - 1)).tobytes()
            p.stdin.write(buf); total += 1
    p.stdin.close(); p.wait()
    final = endfn(1)
    final.save(f"{pdir}/tier_board.jpg", quality=92)
    # 썸네일(9:16): 최종 표에서 말풍선 빼고 제목 강조
    cov = board(base, rows, n, order); cov.save(f"{pdir}/cover.jpg", quality=92)
    os.makedirs(f"{pdir}/feed", exist_ok=True)
    reg = cov.crop((0, 100, W, 1640)); sc = 1310 / reg.height
    reg = reg.resize((int(W * sc), 1310), Image.LANCZOS)
    fe = cover_crop(photo, W, 1350).filter(ImageFilter.GaussianBlur(28))
    fe = Image.blend(fe, Image.new("RGB", (W, 1350), DARK), 0.78)
    fe.paste(reg, ((W - reg.width) // 2, 20)); fe.save(f"{pdir}/feed/01.jpg", quality=92)
    print(out, round(total / FPS, 1), "s")

if __name__ == "__main__":
    render(sys.argv[1])
