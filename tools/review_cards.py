"""서울투어 후기형 캐러셀 생성기.
사용: python3 review_cards.py spec.json out_dir
spec: {"credit": "...", "slides": [{"photo": path, "hook": str, "title": str, "addr": str, "park": str, "kind": "cover|photo|menu|end", ...}]}
"""
import json, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageOps

F = "/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
def font(w, s): return ImageFont.truetype(F % w, s, index=1)
YEL = (255, 232, 64); WHITE = (255, 255, 255); MINT = (120, 240, 210); BLACK = (0, 0, 0)
EMO = re.compile("[\U0001F000-\U0001FFFF☀-➿️]")

def text(d, xy, s, f, fill, stroke=0, anchor="mm"):
    d.text(xy, EMO.sub("", s).strip(), font=f, fill=fill, stroke_width=stroke, stroke_fill=BLACK, anchor=anchor)

def fit(s, w, size, maxw):
    while size > 20 and font(w, size).getlength(s) > maxw: size -= 3
    return font(w, size)

def cover(path, W, H, fx=0.5):  # fx: 가로 크롭 중심(0~1)
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    sc = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
    l, t = int(min(max(im.width * fx - W / 2, 0), im.width - W)), (im.height - H) // 2
    return im.crop((l, t, l + W, t + H)).convert("RGBA")

def shade(img, top=0.0, bottom=0.62):
    W, H = img.size
    ov = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(ov)
    start = int(H * 0.45)
    for y in range(start, H):
        a = int(bottom * 255 * ((y - start) / (H - start)) ** 1.2)
        d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    if top:
        for y in range(int(H * 0.18)):
            a = int(top * 255 * (1 - y / (H * 0.18)))
            d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    return Image.alpha_composite(img, ov)

def pin(d, x, y, r=22):
    d.ellipse([x - r, y - r - 10, x + r, y + r - 10], fill=WHITE, outline=BLACK, width=4)
    d.polygon([(x - r + 4, y - 2), (x + r - 4, y - 2), (x, y + r + 14)], fill=WHITE, outline=BLACK)
    d.ellipse([x - 8, y - 18, x + 8, y - 2], fill=BLACK)

def render(sl, W, H, idx, total, credit, mode):
    credit = sl.get("credit", credit)  # 장마다 다른 출처(방문객 사진 📷 @아이디)
    if mode == "feed" and sl.get("kind", "photo") == "cover":  # 캐러셀 표지: 에디토리얼 스타일(12/13 지시)
        from feed_cover import editorial_cover
        return editorial_cover(sl["photo"], title=sl.get("feed_title") or [sl["hook"], sl["title"]],
                               label=sl.get("label", ""), sub=sl.get("feed_sub") or [x for x in (sl.get("addr"), sl.get("park")) if x],
                               credit=credit, page=f"{idx+1:02d}/{total:02d}", fx=sl.get("fx", 0.5))
    if mode == "feed":  # 캐러셀 2장부터도 표지와 같은 왼쪽 아래 배치(12/13 지시)
        from feed_cover import editorial_slide
        k = sl.get("kind", "photo"); pg = f"{idx+1} / {total}"
        if k == "menu":
            return editorial_slide(sl["photo"], title=[sl["title"]], label="MENU", rows=[tuple(x) for x in sl["items"]],
                                   sub=[sl["note"]] if sl.get("note") else [], credit=credit, page=pg, dark=True, fx=sl.get("fx", 0.5))
        if k == "end":
            t = sl["title"] if isinstance(sl["title"], list) else sl["title"].split("\n")
            return editorial_slide(sl["photo"], title=t, label="SAVE", rows=sl.get("lines", []), credit=credit, page=pg, fx=sl.get("fx", 0.5))
        if k == "info":
            return editorial_slide(sl["photo"], title=sl.get("feed_title") or [sl["title"]], label="INFO", rows=[tuple(x) for x in sl["rows"]],
                                   credit=credit, page=pg, dark=True, fx=sl.get("fx", 0.5))
        return editorial_slide(sl["photo"], title=sl.get("feed_title") or [sl["title"]], label=f"{idx:02d}",
                               rows=sl.get("feed_rows") or ([sl["hook"]] if sl.get("hook") else []), credit=credit, page=pg, fx=sl.get("fx", 0.5))
    img = shade(cover(sl["photo"], W, H, sl.get("fx", 0.5)), top=0.45)
    d = ImageDraw.Draw(img); cx = W // 2
    WW = W if mode == "feed" else W - 240  # 릴스·스토리는 좌우 여백을 똑같이 넓혀 가운데 정렬 유지
    text(d, (cx, 56), "SEOUL TOUR · 서울투어", font("Bold", 28), WHITE, stroke=2)
    if mode == "feed": text(d, (W - 50, 56), f"{idx+1}/{total}", font("Bold", 26), WHITE, stroke=2, anchor="rm")
    k = sl.get("kind", "photo"); base = H - 120 if mode == "feed" else int(H * 0.62)  # 릴스·스토리는 화면 가운데쯤(하단 UI·오른쪽 버튼 위)
    if mode == "feed" and sl.get("feed_base"): base = sl["feed_base"]  # 피드 글씨를 위로 올릴 때
    if k == "cover":
        text(d, (cx, base - 300), sl["hook"], fit(sl["hook"], "Black", 52, WW - 90), WHITE, stroke=6)
        text(d, (cx, base - 190), sl["title"], fit(sl["title"], "Black", 120, WW - 80), YEL, stroke=10)
        aw = fit(sl["addr"], "Black", 50, WW - 200).getlength(sl["addr"])
        pin(d, int(cx - aw / 2 - 45), base - 70)
        text(d, (cx + 20, base - 72), sl["addr"], fit(sl["addr"], "Black", 50, WW - 200), WHITE, stroke=6)
        text(d, (cx, base + 5), sl["park"], font("Black", 40), WHITE, stroke=5)
    elif k == "menu":
        ov = Image.new("RGBA", img.size); od = ImageDraw.Draw(ov)
        top = H // 2 - 70 * len(sl["items"]) // 2 - 110
        mx = 70 if mode == "feed" else 150
        od.rounded_rectangle([mx, top, W - mx, top + 150 + 90 * len(sl["items"])], 36, fill=(10, 8, 20, 185))
        img.alpha_composite(ov); d = ImageDraw.Draw(img)
        text(d, (cx, top + 70), sl["title"], font("Black", 64), YEL, stroke=6)
        y = top + 160
        for n, p in sl["items"]:
            text(d, (mx + 50, y), n, fit(n, "Bold", 44, W - 2 * mx - 300), WHITE, anchor="lm")
            text(d, (W - mx - 50, y), p, font("Black", 46), YEL, anchor="rm")
            y += 90
        if sl.get("note"): text(d, (cx, y + 20), sl["note"], font("Regular", 28), (230, 230, 230))
    elif k == "end":
        text(d, (cx, base - 330), sl["title"], fit(sl["title"], "Black", 96, WW - 80), YEL, stroke=9)
        y = base - 200
        for line in sl["lines"]:
            ov = Image.new("RGBA", img.size); hw = (WW - 220) // 2; ImageDraw.Draw(ov).rounded_rectangle([cx - hw, y - 46, cx + hw, y + 46], 46, fill=(255, 255, 255, 235))
            img.alpha_composite(ov); d = ImageDraw.Draw(img)
            text(d, (cx, y), line, fit(line, "Black", 42, WW - 280), (30, 20, 60)); y += 112
    else:
        text(d, (cx, base - 110), sl["hook"], fit(sl["hook"], "Black", 50, WW - 90), WHITE, stroke=6)
        text(d, (cx, base - 20), sl["title"], fit(sl["title"], "Black", 84, WW - 80), YEL, stroke=8)
    text(d, (cx, H - 26) if mode == "feed" else (cx, 100), credit, font("Regular", 22), (235, 235, 235), stroke=2)
    return img.convert("RGB")

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1])); out = sys.argv[2]
    for m, (W, H) in {"feed": (1080, 1350), "reel": (1080, 1920)}.items():
        os.makedirs(f"{out}/{m}", exist_ok=True)
        for i, sl in enumerate(spec["slides"]):
            render(sl, W, H, i, len(spec["slides"]), spec["credit"], m).save(f"{out}/{m}/{i+1:02d}.jpg", quality=92)
    s0 = dict(spec["slides"][0]); st = render(s0, 1080, 1920, 0, 1, spec["credit"], "story")
    d = ImageDraw.Draw(st); text(d, (540, 240), "프로필에서 새 게시물 확인하기", font("Black", 46), MINT, stroke=5)
    st.save(f"{out}/story.jpg", quality=92)
    print("ok", len(spec["slides"]))


def reel_cover(sl, out, credit=""):
    """릴스 썸네일(9:16). 타이틀(훅)을 크게, 업체명은 작게. 프로필 그리드(가운데 3:4) 안에 들어오게 화면 가운데 배치.
    sl: cover_title(줄 리스트, 크게), cover_sub(업체명, 작게), photo"""
    W, H = 1080, 1920
    img = cover(sl["photo"], W, H, sl.get("fx", 0.5))
    img = Image.alpha_composite(img, Image.new("RGBA", (W, H), (0, 0, 0, 95)))
    d = ImageDraw.Draw(img); cx = W // 2
    lines = sl["cover_title"]; lh = 175
    y = H // 2 - (len(lines) * lh) // 2
    for i, ln in enumerate(lines):
        text(d, (cx, y + i * lh), ln, fit(ln, "Black", 155, W - 90), YEL if i == len(lines) - 1 else WHITE, stroke=12)
    if sl.get("cover_sub"):
        text(d, (cx, y + len(lines) * lh + 10), sl["cover_sub"], fit(sl["cover_sub"], "Black", 66, W - 200), WHITE, stroke=7)
    img.convert("RGB").save(out, quality=92)
