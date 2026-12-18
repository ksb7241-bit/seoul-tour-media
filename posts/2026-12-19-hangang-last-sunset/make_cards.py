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
 dict(label="01",title=["응봉산 팔각정","올해 마지막 해넘이"],rows=[("주소","성동구 독서당로 362"),("교통","경의중앙선 응봉역 1번 출구"),("도보","약 10분"),("전망","서쪽 남산서울타워·용산 스카이라인"),("남동쪽","서울숲·성수대교 방향")],
      hook="한강이 한눈에 보이는 언덕",reel=["응봉역 1번 출구 도보 10분","남산타워·한강 파노라마"]),
 dict(label="02",title=["노들섬","한강대교 사이 노을"],rows=[("주소","용산구 양녕로 445"),("교통","9호선 노들역 2번 출구 도보 9분"),("개방","야외 공간 24시간"),("실내","동절기 화~일 10:00~20:00 (월 휴무)"),("포인트","생태정원 곡선형 좌석")],
      hook="9월 새단장한 수변공간",reel=["노들역 2번 출구 도보 9분","야외 24시간 개방"]),
 dict(label="03",title=["선유도공원","선유정·선유교 노을"],rows=[("주소","영등포구 선유로 343"),("교통","9호선 선유도역 도보 10분"),("시간","06:00~24:00"),("요금","무료"),("포인트","언덕 위 정자 '선유정' · 선유교")],
      hook="양화대교 너머 서쪽 하늘",reel=["06~24시 · 무료","선유도역 도보 10분"]),
 dict(label="04",title=["잠수교","차 없는 다리 첫 겨울"],rows=[("변화","10.26부터 차량 전면 통제"),("통행","보행·자전거는 이용 가능"),("위치","서초구 반포동 · 반포대교 아래층"),("교통","고속터미널역 8-1번 출구 도보 10~15분"),("참고","보행전용교 공사 중 · 통로 6m 이상 확보")],
      hook="서울 첫 한강 보행전용교",reel=["차 없이 걸어서 건너는 다리","공사 중에도 보행 가능"]),
 dict(kind="end",label="SAVE",title=["해 지는 시각","오후 5시 20분 전후"],rows=[("일몰","12월 마지막 주 17:20~17:23 (서울)"),("도착","30분 전 자리 잡기"),("준비","핫팩 · 따뜻한 음료"),("주의","해 지면 기온 뚝, 강바람 대비")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["올해 마지막 노을","한강 어디서 볼까"],label="한강 해넘이 · 저장 필수",
            sub=["응봉산 · 노들섬 · 선유도공원 · 잠수교","12월 말 서울 일몰 오후 5시 20분 전후"],credit=cred(0),page=pg)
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
        t(d,(cx,790),"한강 해넘이 명소 4",fit("한강 해넘이 명소 4","Black",50,M),MINT,5)
        for k,l in enumerate(["올해 마지막 노을","여기서 보자"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="응봉산·노들섬·선유도·잠수교" if mode!="story" else "프로필에서 새 게시물 확인하기"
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
