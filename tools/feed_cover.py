"""캐러셀(피드 4:5) 1장(표지) 전용 디자인 — 계정 주인 지시 12/13 (참고: @ddmguide 그리드 스타일).
사진을 꽉 채우고, 아래쪽을 어둡게 그라데이션한 뒤 글씨를 왼쪽 정렬로 아래에 둔다.
  - 작은 라벨(위치·분류) → 큰 흰 제목 2줄(테두리 없음, 굵은 고딕) → 작은 설명 1~2줄 → 맨 아래 출처(왼쪽)·쪽수(오른쪽)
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
from PIL import Image, ImageDraw, ImageFont, ImageOps

F = "/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
def _font(w, s): return ImageFont.truetype(F % w, s, index=1)
WHITE = (255, 255, 255)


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


def _fit(lines, weight, size, maxw, minsize=56):
    while size > minsize and max(_font(weight, size).getlength(l) for l in lines) > maxw:
        size -= 2
    return _font(weight, size)


def editorial_cover(photo, title, label="", sub=(), credit="", page="", brand="SEOUL TOUR",
                    W=1080, H=1350, fx=0.5, fy=0.5):
    """title: 1~3줄 리스트(2줄 권장, 줄당 12자 안팎). sub: 0~2줄. 모두 왼쪽 정렬."""
    img = _shade(_photo(photo, W, H, fx, fy))
    d = ImageDraw.Draw(img)
    M = 64                      # 좌우 여백
    maxw = W - 2 * M
    # 맨 위 작은 브랜드
    d.text((M, 52), brand, font=_font("Bold", 24), fill=(255, 255, 255, 230), anchor="lm")
    # 맨 아래: 출처(왼쪽) · 쪽수(오른쪽)
    y = H - 46
    if credit:
        d.text((M, y), credit, font=_font("Regular", 22), fill=(215, 215, 215), anchor="lm")
    if page:
        d.text((W - M, y), page, font=_font("Regular", 22), fill=(215, 215, 215), anchor="rm")
    y -= 58
    # 설명 줄 (아래에서 위로)
    fs = _font("Medium", 34)
    for line in reversed(list(sub)):
        d.text((M, y), line, font=fs, fill=(240, 240, 240), anchor="ls")
        y -= 48
    y -= 16
    # 제목 (아래에서 위로)
    ft = _fit(title, "Bold", 92, maxw)
    lh = int(ft.size * 1.18)
    for line in reversed(title):
        d.text((M + 2, y + 3), line, font=ft, fill=(0, 0, 0, 110), anchor="ls")  # 아주 옅은 그림자
        d.text((M, y), line, font=ft, fill=WHITE, anchor="ls")
        y -= lh
    # 라벨
    if label:
        y += lh - ft.size - 26
        d.text((M, y), label, font=_font("Medium", 30), fill=(235, 235, 235), anchor="ls")
    return img.convert("RGB")


if __name__ == "__main__":
    import sys, json
    a = json.loads(sys.argv[2])
    editorial_cover(sys.argv[1], **a).save(sys.argv[3], quality=92)
