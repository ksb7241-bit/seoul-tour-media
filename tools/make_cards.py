import random, math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = "/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
KR = 1  # KR face index in the ttc
def font(w, s): return ImageFont.truetype(F % w, s, index=KR)

YEL = (255, 232, 64); WHITE = (255, 255, 255); PINK = (255, 120, 170); MINT = (120, 240, 210)

slides = [
    dict(kind="cover", tag="저장 필수 📌", title=["2026 서울", "겨울축제", "캘린더"],
         sub="연말 데이트·약속 장소 여기서 다 정하세요", foot="👉 옆으로 넘겨보기"),
    dict(no=1, title="서울윈터페스티벌 개막식", hook="빛 퍼레이드 + 점등식",
         rows=[("📅", "12.12(토) 18:00"), ("📍", "광화문광장 특설무대"), ("💡", "뮤지컬 갈라쇼·시민합창단·점등식")]),
    dict(no=2, title="서울빛초롱축제", hook="청계천 1.2km 빛의 산책길",
         rows=[("📅", "12.11 ~ 12.31"), ("⏰", "18:00 ~ 22:00 · 무료"), ("📍", "청계광장 ~ 삼일교"),
               ("💡", "평일 18~19시가 덜 붐벼요")]),
    dict(no=3, title="광화문 마켓", hook="산타마을 콘셉트 크리스마스 마켓",
         rows=[("📅", "12.11 ~ 1.10"), ("⏰", "일~목 17:30~22:00"), ("⏰", "금·토 17:30~22:30 · 무료"),
               ("📍", "광화문광장 · 세종로공원")]),
    dict(no=4, title="커튼 콜 가든 겨울시즌", hook="낮에도 가는 도심 겨울정원",
         rows=[("📅", "~ 1.3 (휴일 없음)"), ("⏰", "매일 11:00 ~ 21:00"), ("📍", "세종문화회관 뒤뜰 예술의 정원")]),
    dict(no=5, title="겨울잠자기대회", hook="DDP에서 제일 푹 자는 사람 뽑기 😴",
         rows=[("✍️", "12.4 ~ 12.14 (300명)"), ("📅", "12.20(일) 18:00~20:00"), ("📍", "DDP 아트홀 1관"),
               ("💡", "심박수로 '가장 푹 잠든 사람' 선발")]),
    dict(no=6, title="로맨틱 한강 크리스마스마켓", hook="크리스마스엔 한강으로 🎄",
         rows=[("📅", "12.24 ~ 12.27"), ("⏰", "14:00 ~ 21:00"), ("📍", "뚝섬한강공원 자벌레·청담대교 하부"),
               ("💡", "푸드트럭·버스킹·포토존")]),
    dict(no=7, title="한강 나이트 사우나", hook="한겨울 한강 야외 사우나 ♨️",
         rows=[("📅", "12.24 ~ 12.31"), ("✍️", "사전신청 필수"), ("📍", "뚝섬한강공원")]),
    dict(no=8, title="새해 카운트다운", hook="2027년은 광화문에서 맞이하기",
         rows=[("📅", "12.31(목)"), ("📍", "광화문광장 일대"), ("💡", "미디어파사드·공연·불꽃쇼")]),
    dict(kind="end", title=["누구랑 갈지", "벌써 정했다면?"],
         lines=["💬 같이 갈 사람 태그하기", "📌 저장해두고 약속 잡기", "➕ 서울 소식은 @seoul_tour_"],
         foot="※ 일정은 서울시 공식 발표 기준, 방문 전 재확인"),
]

import json
CRED = json.load(open("/home/claude/photos/credits.json"))
def photo_bg(W, H, i):
    im = Image.open(CRED[i]["file"]).convert("RGB")
    sc = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
    l, t = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((l, t, l + W, t + H)).convert("RGBA")
    ov = Image.new("RGBA", (W, H))
    od = ImageDraw.Draw(ov)
    for y in range(H):
        a = int(25 + 150 * abs(y / H - 0.5) ** 1.3)
        od.line([(0, y), (W, y)], fill=(8, 6, 28, min(a + 45, 170)))
    return Image.alpha_composite(im, ov)
def credit(i):
    c = CRED[i]; who = c["artist"] or "Unknown"
    return f"사진: {who} / Wikimedia Commons ({c['lic']}) · 자료사진"
def background(W, H, seed):
    rnd = random.Random(seed)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    top, bot = (12, 14, 46), (58, 18, 70)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    for _ in range(38):
        r = rnd.randint(18, 90)
        x, y = rnd.randint(-50, W + 50), rnd.randint(-50, H + 50)
        c = rnd.choice([(255, 210, 90), (255, 140, 180), (140, 200, 255), (255, 255, 220)])
        g.ellipse([x - r, y - r, x + r, y + r], fill=c + (rnd.randint(40, 95),))
    glow = glow.filter(ImageFilter.GaussianBlur(22))
    img = Image.alpha_composite(img.convert("RGBA"), glow)
    sp = ImageDraw.Draw(img)
    for _ in range(140):
        x, y, r = rnd.randint(0, W), rnd.randint(0, H), rnd.choice([1, 1, 2, 3])
        sp.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rnd.randint(120, 255)))
    return img

import re
EMO=re.compile("[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F]")
def text(d, xy, s, f, fill, stroke=0, sc=(0, 0, 0), anchor="mm"):
    s = EMO.sub("", s).strip()
    d.text(xy, s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc, anchor=anchor)

def fit(s, weight, size, maxw):
    while size > 20:
        f = font(weight, size)
        if f.getlength(s) <= maxw: return f
        size -= 4
    return font(weight, size)

def render(sl, W, H, idx, total, mode="feed"):
    img = photo_bg(W, H, idx)
    d = ImageDraw.Draw(img)
    cx = W // 2
    off = 0 if H == 1350 else 140  # 릴스·스토리: 내용을 위쪽에 둬서 하단 UI에 안 가리게
    S = lambda y: y + off
    # brand badge
    text(d, (cx, S(70)), "SEOUL TOUR · 서울투어", font("Bold", 30), (255, 255, 255, 200))
    if sl.get("kind") == "cover":
        d.rounded_rectangle([cx - 170, S(190), cx + 170, S(262)], 36, fill=PINK)
        text(d, (cx, S(226)), sl["tag"], font("Black", 38), WHITE)
        y = S(420)
        for i, line in enumerate(sl["title"]):
            f = fit(line, "Black", 170, W - 120)
            text(d, (cx, y), line, f, YEL if i < 2 else WHITE, stroke=10)
            y += 185
        text(d, (cx, S(1050)), sl["sub"], fit(sl["sub"], "Bold", 44, W - 120), WHITE, stroke=4)
        text(d, (cx, S(1240)), {"feed": sl["foot"], "reel": "끝까지 보고 저장하기", "story": "프로필에서 새 게시물 확인하기"}[mode], font("Bold", 42), MINT, stroke=4)
    elif sl.get("kind") == "end":
        y = S(330)
        for line in sl["title"]:
            text(d, (cx, y), line, fit(line, "Black", 120, W - 120), YEL, stroke=9)
            y += 145
        y = S(720)
        for line in sl["lines"]:
            d.rounded_rectangle([110, y - 52, W - 110, y + 52], 52, fill=(255, 255, 255, 235))
            text(d, (cx, y), line, fit(line, "Black", 46, W - 280), (30, 20, 60))
            y += 140
        text(d, (cx, S(1270)), sl["foot"], font("Regular", 28), (230, 230, 240))
    else:
        d.ellipse([cx - 58, S(150), cx + 58, S(266)], fill=YEL)
        text(d, (cx, S(208)), str(sl["no"]), font("Black", 70), (30, 20, 60))
        text(d, (cx, S(345)), sl["hook"], fit(sl["hook"], "Bold", 46, W - 140), MINT, stroke=4)
        text(d, (cx, S(470)), sl["title"], fit(sl["title"], "Black", 108, W - 100), YEL, stroke=9)
        box_top = S(590)
        box_h = 120 * len(sl["rows"]) + 60
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).rounded_rectangle([80, box_top, W - 80, box_top + box_h], 40, fill=(10, 8, 30, 150),
                            outline=(255, 255, 255, 110), width=3)
        img.alpha_composite(ov); d = ImageDraw.Draw(img)
        y = box_top + 90
        for ic, val in sl["rows"]:
            text(d, (140, y), {"📅": "날짜", "⏰": "시간", "📍": "장소", "💡": "포인트", "✍️": "신청"}[ic],
                 font("Black", 34), PINK, anchor="lm")
            text(d, (300, y), val, fit(val, "Bold", 46, W - 400), WHITE, anchor="lm")
            y += 120
        text(d, (cx, S(1250)), "📌 저장하고 같이 갈 사람 태그!", font("Bold", 36), (255, 255, 255))
    if mode == "feed":
        text(d, (W - 60, S(70)), f"{idx+1}/{total}", font("Bold", 28), (255, 255, 255), anchor="rm")
    text(d, (W // 2, H - 28) if mode == "feed" else (W // 2, 100), credit(idx), font("Regular", 20), (235, 235, 235), stroke=2, anchor="mm")
    return img.convert("RGB")

out = sys.argv[1]
os.makedirs(out + "/feed", exist_ok=True); os.makedirs(out + "/reel", exist_ok=True)
for i, sl in enumerate(slides):
    render(sl, 1080, 1350, i, len(slides)).save(f"{out}/feed/{i+1:02d}.jpg", quality=92)
    render(sl, 1080, 1920, i, len(slides), "reel").save(f"{out}/reel/{i+1:02d}.jpg", quality=92)
render(slides[0], 1080, 1920, 0, len(slides), "story").save(f"{out}/story.jpg", quality=92)
print("ok", len(slides))
