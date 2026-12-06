import random, math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = "/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
KR = 1  # KR face index in the ttc
def font(w, s): return ImageFont.truetype(F % w, s, index=KR)

YEL = (255, 232, 64); WHITE = (255, 255, 255); PINK = (255, 120, 170); MINT = (120, 240, 210)

slides = [
    dict(kind="cover", tag="모르면 손해 💸", title=["올겨울 서울", "0원·천원", "꿀혜택 6"],
         sub="윈터페스티벌 기간, 이렇게 아껴서 노세요", foot="👉 옆으로 넘겨보기"),
    dict(no=1, title="서울광장 스케이트장", hook="1시간 천 원, 장비 대여까지 포함",
         rows=[("📅", "12.18(금) ~ 2.9(화)"), ("💰", "1,000원 (스케이트화·헬멧 포함)"),
               ("✍️", "네이버 예약 12.11(금) 10시 오픈"), ("💡", "개장일 12.18은 무료!")]),
    dict(no=2, title="시청 하늘전망대 야경", hook="예약·입장료 없는 무료 야경 명소",
         rows=[("📅", "12.11 ~ 2.9 · 일요일도 개방"), ("⏰", "월~목 ~21시 · 금·토 ~22시"),
               ("📍", "서울시청 본관 8·9층"), ("💡", "12.24·12.31은 자정까지")]),
    dict(no=3, title="종로·중구 밤 5% 페이백", hook="서울사랑상품권으로 저녁 먹으면",
         rows=[("⏰", "17:00 ~ 24:00 결제분"), ("📍", "종로구·중구 상권"),
               ("💰", "결제금액 5% 페이백"), ("📅", "서울윈터페스티벌 기간 중")]),
    dict(no=4, title="공연 관람권 10% 할인", hook="종로·중구 영수증 인증하면",
         rows=[("🎭", "세종문화회관 시즌공연"), ("🎭", "서울시향 정기공연·신년음악회"),
               ("🎭", "대학로극장 쿼드 공연"), ("💡", "종로·중구 가게 영수증 인증")]),
    dict(no=5, title="스탬프 투어 바우처", hook="5곳 중 3곳 돌면 상권 바우처",
         rows=[("📍", "광화문 마켓 · 서울라이트 광화문"), ("📍", "서울빛초롱축제 · 서울광장 스케이트장"),
               ("📍", "서울라이트 DDP"), ("🎁", "3곳 스탬프 → 인근 상권 바우처")]),
    dict(no=6, title="문화가 있는 날 영화", hook="12월엔 이 두 번의 수요일!",
         rows=[("📅", "12.9(수) · 12.30(수)"), ("⏰", "오후 5시 ~ 9시"),
               ("💰", "성인 1만 원 · 청소년 8천 원"), ("💡", "IMAX·4DX 등 특별관 제외 가능")]),
    dict(kind="end", title=["같이 아낄 친구", "태그해 주세요!"],
         lines=["💬 데이트 메이트 태그하기", "📌 저장해두고 12월 계획 짜기", "➕ 서울 소식은 @seoul_tour_"],
         foot="※ 서울시·문체부 공식 발표 기준, 방문 전 재확인"),
]

import json
CRED = json.load(open(os.environ.get("CRED","/home/claude/photos/credits.json")))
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
    off = (H - 1350) // 2  # vertical offset so 9:16 keeps content centered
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
            text(d, (140, y), {"📅": "날짜", "⏰": "시간", "📍": "장소", "💡": "포인트", "✍️": "신청", "💰": "혜택", "🎭": "대상", "🎁": "보상"}[ic],
                 font("Black", 34), PINK, anchor="lm")
            text(d, (300, y), val, fit(val, "Bold", 46, W - 400), WHITE, anchor="lm")
            y += 120
        text(d, (cx, S(1250)), "📌 저장하고 같이 갈 사람 태그!", font("Bold", 36), (255, 255, 255))
    if mode == "feed":
        text(d, (W - 60, S(70)), f"{idx+1}/{total}", font("Bold", 28), (255, 255, 255), anchor="rm")
    text(d, (W // 2, H - 28), credit(idx), font("Regular", 20), (235, 235, 235), stroke=2, anchor="mm")
    return img.convert("RGB")

out = sys.argv[1]
os.makedirs(out + "/feed", exist_ok=True); os.makedirs(out + "/reel", exist_ok=True)
for i, sl in enumerate(slides):
    render(sl, 1080, 1350, i, len(slides)).save(f"{out}/feed/{i+1:02d}.jpg", quality=92)
    render(sl, 1080, 1920, i, len(slides), "reel").save(f"{out}/reel/{i+1:02d}.jpg", quality=92)
render(slides[0], 1080, 1920, 0, len(slides), "story").save(f"{out}/story.jpg", quality=92)
print("ok", len(slides))
