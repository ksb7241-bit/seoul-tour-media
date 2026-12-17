import sys, json
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
def cred(i): c=CRED[i]; return f"사진: {c['artist']} / Wikimedia Commons ({c['lic']}) · {c['place']} 자료사진"
S=[
 dict(kind="cover"),
 dict(label="01",title=["딜쿠샤","100년 된 붉은 벽돌집"],rows=[("주소","종로구 사직로2길 17"),("시간","화~일 09:00~18:00"),("휴관","월요일 · 1월 1일"),("요금","무료"),("전시","'딜쿠샤 앳 홈' ~2027.6.27"),("선물","메리 테일러 엽서 증정")],
      hook="1923년 테일러 부부의 집",reel=["화~일 09~18시 · 무료","특별전 '딜쿠샤 앳 홈'"]),
 dict(label="02",title=["홍난파가옥","'봉선화' 작곡가의 집"],rows=[("주소","종로구 송월1길 38"),("시간","11:00~16:00 (11~3월)"),("휴관","일요일 · 법정공휴일"),("요금","무료"),("거리","딜쿠샤에서 도보 약 3분")],
      hook="담쟁이 덮인 작은 서양식 집",reel=["11~16시 · 무료","일요일·공휴일 휴관"]),
 dict(label="03",title=["독립문","서대문독립공원"],rows=[("주소","서대문구 통일로 251"),("교통","3호선 독립문역 4·5번 출구"),("요금","공원 무료"),("팁","방문자센터 안내지·스탬프 투어"),("역사","1896년 착공·1898년 완공")],
      hook="사적 제32호, 독립문 앞에서",reel=["독립문역 4·5번 출구","공원 무료"]),
 dict(label="04",title=["경교장","백범 김구의 마지막 집"],rows=[("주소","종로구 새문안로 29"),("시간","화~일 09:00~18:00"),("입장","17:30 마감"),("휴관","월요일"),("요금","무료"),("교통","5호선 서대문역 4번 출구 약 5분")],
      hook="임시정부 마지막 청사",reel=["화~일 09~18시 · 무료","서대문역 4번 출구"]),
 dict(label="05",title=["반나절 0원 코스","이렇게 걸어요"],rows=[("①","딜쿠샤 (사직로2길)"),("②","→ 도보 3분 → 홍난파가옥"),("③","→ 독립문·서대문독립공원"),("④","→ 경교장 (서대문역 쪽)"),("요일","화~토 방문 추천 (휴관일 피하기)")],
      hook="독립문역 3번 출구에서 출발",reel=["딜쿠샤 → 홍난파가옥","→ 독립문 → 경교장"]),
 dict(kind="end",label="SAVE",title=["반나절 0원 산책","저장해 두기"],rows=[("요금","4곳 모두 무료"),("주의","월요일 대부분 휴관"),("12/25","홍난파가옥 휴관 · 나머지 방문 전 확인"),("교통","3호선 독립문역 · 5호선 서대문역")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["입장료 0원으로","100년 전 서울 산책"],label="독립문역 · 근대 유산 · 무료",
            sub=["딜쿠샤 · 홍난파가옥 · 독립문 · 경교장","4곳 모두 무료 · 반나절 걷기 코스"],credit=cred(0),page=pg)
    else:
        im=editorial_slide(CRED[i]["file"],s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 같이 갈 사람 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 같이 갈 사람 태그!"]),
            credit=cred(i),page=pg,dark=True)
    im.convert("RGB").save(f"{out}/feed/{i+1:02d}.jpg",quality=92)
def t(d,xy,s,f,fill,stroke=0,anchor="mm"): d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor=anchor)
def fit(s,w,z,m):
    while z>14 and font(w,z).getlength(s)>m: z-=2
    return font(w,z)
def bg(W,H,i,dark):
    im=Image.open(CRED[i]["file"]).convert("RGB"); sc=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*sc)+1,int(im.height*sc)+1),Image.LANCZOS)
    l=(im.width-W)//2; u=(im.height-H)//2; im=im.crop((l,u,l+W,u+H))
    return Image.alpha_composite(im.convert("RGBA"),Image.new("RGBA",(W,H),(8,6,28,dark)))
def tall(i,mode="reel"):
    s=S[i];W,H=1080,1920;img=bg(W,H,i,120);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(i),fit(cred(i),"Regular",22,800),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"독립문역 반나절 코스",fit("독립문역 반나절 코스","Black",50,M),MINT,5)
        for k,l in enumerate(["0원으로 걷는","100년 전 서울"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="딜쿠샤·홍난파가옥·독립문·경교장" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"공식 발표 기준 · 방문 전 재확인",fit("공식 발표 기준 · 방문 전 재확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=" ".join(s["title"]) if len(" ".join(s["title"]))<=12 else s["title"][0]
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
