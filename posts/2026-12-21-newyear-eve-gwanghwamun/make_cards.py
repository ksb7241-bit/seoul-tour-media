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
 dict(label="01",title=["광화문광장","2027 신년 카운트다운"],rows=[("일시","12.31(목) 22:00 ~ 1.1(금) 00:30"),("장소","광화문광장 북측 야외무대"),("순서","송년 공연 → 미디어 카운트다운 → 신년 공연"),("출연","최재림 · QWER · 안세권 · 래이부 등"),("자정","광화문·명동 16곳 카운트다운 영상 동시 상영")],
      hook="자정 뒤 QWER 새해 첫 무대",reel=["12.31 밤 10시 ~ 새벽 0시 30분","최재림 · QWER · 안세권"]),
 dict(label="02",title=["서울광장 스케이트장","12월 31일은 새벽 1시까지"],rows=[("12.31","10:00 ~ 다음 날 01:00 연장 운영"),("요금","1시간 천 원 · 장비 대여 포함"),("예약","회차당 온라인 300 · 현장 300명"),("위치","서울광장 · 시청역 5번 출구"),("기간","~ 2027.2.9(화)")],
      hook="빙판 위에서 맞는 새해",reel=["12월 31일은 새벽 1시까지","1시간 1,000원"]),
 dict(label="TIP",title=["귀갓길까지","미리 체크"],rows=[("통제","카운트다운 당일 교통 통제 시행될 수 있음"),("막차","12/31 막차 연장·종각역 무정차는 별도 공지"),("가까운 역","광화문역 · 시청역 · 종각역"),("일출","1.1 서울 일출 오전 7시 47분")],
      hook="막차 연장은 서울시 공지 확인",reel=["당일 교통 통제 가능","막차 연장은 별도 공지"]),
 dict(kind="end",label="SAVE",title=["12월 31일 밤","광화문 동선"],rows=[("22:00","광화문광장 송년 공연 시작"),("00:00","카운트다운 · 16곳 동시 상영"),("자정 뒤","QWER 새해 첫 무대 (~00:30)"),("~01:00","서울광장 스케이트장")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["12월 31일 밤","광화문에서 새해 맞기"],label="새해맞이 · 저장 필수",
            sub=["광화문광장 신년 카운트다운 22:00~00:30","서울광장 스케이트장은 새벽 1시까지"],credit=cred(0),page=pg)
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
        t(d,(cx,790),"12월 31일 밤 광화문",fit("12월 31일 밤 광화문","Black",50,M),MINT,5)
        for k,l in enumerate(["새해 카운트다운","여기서 하자"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="광화문광장 · 서울광장" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"공식 발표 기준 · 방문 전 재확인",fit("공식 발표 기준 · 방문 전 재확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); lb=str(int(s["label"])) if s["label"].isdigit() else s["label"]; t(d,(cx,843),lb,fit(lb,"Black",60,84),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=" ".join(s["title"]) if len(" ".join(s["title"]))<=12 else s["title"][0]
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
