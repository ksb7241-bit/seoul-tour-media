"""캐러셀(피드 4:5) 1장(표지) 전용 디자인 — 계정 주인 지시 12/13 (참고: @ddmguide 그리드 스타일, 12/13 2차: 제목 Black 굵기·줄간격 좁게, 기준일 태그 박스 옵션 tag=).
사진을 꽉 채우고, 아래쪽을 어둡게 그라데이션한 뒤 글씨를 왼쪽 정렬로 아래에 둔다.
  - 민트 라벨 칩(동네·분류) → 큰 제목 2줄(첫 줄 흰색, 마지막 줄 민트, 테두리 없음) → 작은 설명 1~2줄 → 맨 아래 왼쪽 출처, 오른쪽 위 쪽수 알약
  - 다른 계정과 똑같아 보이지 않게(12/13 지시) 민트 칩·민트 강조 줄·쪽수 알약을 서울투어 고유 요소로 쓴다.
  - 노란색·굵은 검정 테두리 글씨는 쓰지 않는다(그건 릴스 썸네일 전용).
릴스(9:16) 장면과 릴스 썸네일(reel_cover)은 기존 디자인 그대로 둔다.

사용:
  from feed_cover import editorial_cover
  img = editorial_cover("photo.jpg", label="성수동 · 이탈리안",
                        title=["성수 골목 2층에 숨은", "다락방 이탈리안"],
                        sub=["뚝섬로9길 20 · 평일 11:30~21:15"],
                        credit="사진: @seongsudarak", page="01/08")
  img.save("feed/01.jpg", quality=92)
"""
import re
from PIL import Image, ImageDraw, ImageFont, ImageOps

F = "/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
def _font(w, s): return ImageFont.truetype(F % w, s, index=1)
WHITE = (255, 255, 255)
ACC = (126, 242, 210)   # 서울투어 민트(브랜드 색)
INK = (14, 34, 30)


def _photo(src, W, H, fx=0.5, fy=0.5):
    im = src if isinstance(src, Image.Image) else Image.open(src)
    im = ImageOps.exif_transpose(im).convert("RGB")
    sc = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
    l = int(min(max(im.width * fx - W / 2, 0), im.width - W))
    t = int(min(max(im.height * fy - H / 2, 0), im.height - H))
    return im.crop((l, t, l + W, t + H)).convert("RGBA")


def _shade(img, start=0.42, strength=0.82):
    W, H = img.size
    ov = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(ov)
    s = int(H * start)
    for y in range(s, H):
        a = int(strength * 255 * ((y - s) / (H - s)) ** 1.15)
        d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    for y in range(int(H * 0.12)):  # 위쪽 라벨 가독성용 아주 옅은 그림자
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(70 * (1 - y / (H * 0.12)))))
    return Image.alpha_composite(img, ov)


TRACK = -0.045  # 제목 자간(글자 크기 비율) — 촘촘하게


def _tw(f, s):
    return sum(f.getlength(c) for c in s) + TRACK * f.size * (len(s) - 1)


def _draw_tracked(d, x, y, s, f, fill):
    for c in s:
        d.text((x, y), c, font=f, fill=fill, anchor="ls")
        x += f.getlength(c) + TRACK * f.size


def _fit(lines, weight, size, maxw, minsize=56):
    while size > minsize and max(_tw(_font(weight, size), l) for l in lines) > maxw:
        size -= 2
    return _font(weight, size)


def editorial_cover(photo, title, label="", sub=(), credit="", page="", brand="SEOUL TOUR · 서울투어", tag="",
                    W=1080, H=1350, fx=0.5, fy=0.5):
    """title: 1~3줄 리스트(2줄 권장, 줄당 12자 안팎). sub: 0~2줄. 모두 왼쪽 정렬."""
    img = _shade(_photo(photo, W, H, fx, fy))
    d = ImageDraw.Draw(img)
    M = 64                      # 좌우 여백
    maxw = W - 2 * M
    # 맨 위 왼쪽: 작은 브랜드 또는 기준일 태그(박스)
    if tag:
        ft_ = _font("Bold", 24); w_ = ft_.getlength(tag)
        d.rectangle([M - 10, 34, M + w_ + 10, 70], fill=(0, 0, 0, 150))
        d.text((M, 52), tag, font=ft_, fill=WHITE, anchor="lm")
    else:
        d.text((M, 52), brand, font=_font("Bold", 24), fill=(255, 255, 255, 230), anchor="lm")
    # 맨 아래: 출처(왼쪽) · 쪽수(오른쪽)
    y = H - 46
    if credit:
        d.text((M, y), credit, font=_font("Regular", 22), fill=(215, 215, 215), anchor="lm")
    if page:  # 서울투어 고유: 쪽수는 오른쪽 위 둥근 알약
        fp = _font("Bold", 24); pw = fp.getlength(page)
        d.rounded_rectangle([W - M - pw - 28, 32, W - M, 72], 20, fill=(0, 0, 0, 140))
        d.text((W - M - 14, 52), page, font=fp, fill=WHITE, anchor="rm")
    y -= 54
    # 설명 줄 (아래에서 위로)
    fs = _font("Bold", 34)
    for line in reversed(list(sub)):
        d.text((M, y), line, font=fs, fill=(240, 240, 240), anchor="ls")
        y -= 46
    y -= 22
    # 제목 (아래에서 위로)
    ft = _fit(title, "Black", 104, maxw)
    lh = int(ft.size * 1.12)
    for i, line in enumerate(reversed(title)):
        _draw_tracked(d, M, y, line, ft, ACC if i == 0 and len(title) > 1 else WHITE)  # 마지막 줄은 민트 강조
        y -= lh
    # 라벨
    if label:
        y += lh - ft.size - 34
        fl = _font("Bold", 26); lw = fl.getlength(label)
        d.rounded_rectangle([M, y - 30, M + lw + 32, y + 12], 21, fill=ACC)
        d.text((M + 16, y - 9), label, font=fl, fill=INK, anchor="lm")
    return img.convert("RGB")


if __name__ == "__main__":
    import sys, json
    a = json.loads(sys.argv[2])
    editorial_cover(sys.argv[1], **a).save(sys.argv[3], quality=92)


def editorial_slide(photo, title, label="", rows=(), sub=(), credit="", page="",
                    brand="SEOUL TOUR · 서울투어", W=1080, H=1350, fx=0.5, fy=0.5, dark=False):
    """캐러셀 2장부터(본문·메뉴·마지막 장) — 표지와 같은 왼쪽 아래 배치·민트 요소.
    label: 민트 칩(예: '01', '메뉴', '위치·주차'), title: 1~2줄 리스트(마지막 줄 민트),
    rows: [(항목, 내용)] 또는 [내용] — 항목은 민트 작은 글씨, 내용은 흰 글씨. 메뉴는 (메뉴명, 가격).
    dark=True 면 사진을 더 어둡게(글이 많은 장)."""
    img = _shade(_photo(photo, W, H, fx, fy), start=0.25 if dark or len(rows) > 3 else 0.38,
                 strength=0.9 if dark or len(rows) > 3 else 0.84)
    d = ImageDraw.Draw(img)
    M = 64; maxw = W - 2 * M
    d.text((M, 52), brand, font=_font("Bold", 24), fill=(255, 255, 255, 230), anchor="lm")
    if page:
        fp = _font("Bold", 24); pw = fp.getlength(page)
        d.rounded_rectangle([W - M - pw - 28, 32, W - M, 72], 20, fill=(0, 0, 0, 140))
        d.text((W - M - 14, 52), page, font=fp, fill=WHITE, anchor="rm")
    y = H - 46
    if credit:
        d.text((M, y), credit, font=_font("Regular", 22), fill=(215, 215, 215), anchor="lm")
    y -= 54
    fs = _font("Bold", 30)
    for line in reversed(list(sub)):
        d.text((M, y), line, font=fs, fill=(225, 225, 225), anchor="ls"); y -= 42
    if sub: y -= 14
    fk, fv = _font("Bold", 28), _font("Bold", 40)
    for r in reversed(list(rows)):
        k, v = (r if isinstance(r, (list, tuple)) else ("", r))
        if isinstance(r, (list, tuple)) and (len(k) > 6 or re.search(r"\d[\d,]*\s*원", v)):   # 메뉴형: 이름 왼쪽, 가격 오른쪽
            d.text((M, y), k, font=fv, fill=WHITE, anchor="ls")
            d.text((W - M, y), v, font=fv, fill=ACC, anchor="rs")
        elif k:
            d.text((M, y), k, font=fk, fill=ACC, anchor="ls")
            d.text((M + 150, y), v, font=_fitw(v, 40, maxw - 150), fill=WHITE, anchor="ls")
        else:
            d.text((M, y), v, font=_fitw(v, 40, maxw), fill=WHITE, anchor="ls")
        d.line([(M, y + 18), (W - M, y + 18)], fill=(255, 255, 255, 60), width=1)
        y -= 66
    if rows: y -= 20
    ft = _fit(title, "Black", 92, maxw)
    lh = int(ft.size * 1.12)
    for i, line in enumerate(reversed(title)):
        _draw_tracked(d, M, y, line, ft, ACC if i == 0 and len(title) > 1 else WHITE)
        y -= lh
    if label:
        y += lh - ft.size - 34
        fl = _font("Bold", 26); lw = fl.getlength(label)
        d.rounded_rectangle([M, y - 30, M + lw + 32, y + 12], 21, fill=ACC)
        d.text((M + 16, y - 9), label, font=fl, fill=INK, anchor="lm")
    return img.convert("RGB")


def _fitw(s, size, maxw):
    f = _font("Bold", size)
    while size > 24 and f.getlength(s) > maxw:
        size -= 2; f = _font("Bold", size)
    return f
