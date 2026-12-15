import sys, json
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
def art(c): return c["artist"].replace("User:","")
def cred(i): c=CRED[i]; return f"사진: {art(c)} / Wikimedia Commons ({c['lic']}) · {c['place']} 자료사진"
S=[
 dict(kind="cover"),
 dict(label="01",title=["단청 입은 돔","봄ON한강"],rows=[("기간","12.19(토) ~ 12.27(일) · 13:00~20:00"),("장소","여의도한강공원 이벤트 광장"),("요금","무료 · 사전예약 없이 현장 참여"),("체험","과일 찹쌀떡 만들기 1일 100명 선착순"),("포인트","12/24 18시부터 포토돔에 꽃눈")],
      hook="0원 · 대형 돔 2개",reel=["12.19~27 · 13~20시","여의도 · 무료"]),
 dict(label="02",title=["새해 소망 연","만들기 0원"],rows=[("일시","12.26(토)~27(일) · 13:00~18:00"),("장소","여의도한강공원 한강버스 선착장 옆"),("연 만들기","무료 · 서울시공공서비스예약 하루 300명"),("대회","오래 연 날리기 · 현장 선착순 30명")],
      hook="한강바람축제",reel=["12.26~27 · 13~18시","무료 · 사전예약"]),
 dict(label="03",title=["한강 크루즈","축제 할인가"],rows=[("주간","12.19·20·25~27 14시 · 갈매기 먹이 주기"),("요금","대인 17,500원 · 소인 11,900원"),("불꽃","12/24 18시 선셋불꽃크루즈 1회"),("요금","대인 48,300원 · 소인 34,300원"),("예약","한강페스티벌 전용 페이지 · 1일 전까지")],
      hook="겨울빛 서울크루즈",reel=["12/24 불꽃 크루즈","여의도 선착장"]),
 dict(label="04",title=["반포에서","루돌프 요트"],rows=[("장소","반포한강공원 (세빛섬 일대)"),("루돌프","골든블루마리나 · 네이버 예약·현장"),("첫눈 요팅","현대요트 · 센터피스 만들기·핫초코"),("할인","일부 날짜 빼고 정상가 대비 20~30%"),("휴무","12/21(월)")],
      hook="요트도 축제 할인",reel=["정상가 대비 20~30%","반포한강공원"]),
 dict(label="05",title=["군함 안에","얼음왕국"],rows=[("기간","~2027.1.31 · 10:00~18:00"),("장소","망원 서울함공원"),("요금","어린이 1천 · 청소년 2천 · 성인 3천 원"),("휴관","매주 월요일 · 1월 1일")],
      hook="최대 3천 원",reel=["1천~3천 원","~1.31 · 월 휴관"]),
 dict(kind="end",label="SAVE",title=["연말 한강 데이트","저장해 두기"],rows=[("축제","2026 한강페스티벌_겨울 12.19~12.27"),("0원","봄ON한강 돔 · 소망 연 만들기"),("할인","크루즈 할인가 · 요트 20~30%"),("문의","다산콜 120 · 미래한강본부")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["0원부터 즐기는","한강 겨울축제 9일"],label="여의도·반포 · 할인정보",
            sub=["2026 한강페스티벌_겨울 · 12.19(토)~12.27(일)","무료 돔·연 만들기 + 크루즈·요트 할인"],credit=cred(0),page=pg)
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
        t(d,(cx,790),"한강페스티벌_겨울 · 12.19~27",fit("한강페스티벌_겨울 · 12.19~27","Black",50,M),MINT,5)
        for k,l in enumerate(["0원부터 즐기는","한강 겨울축제"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="여의도·반포 · 무료+할인" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"서울시 공식 발표 기준 · 방문 전 재확인",fit("서울시 공식 발표 기준 · 방문 전 재확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=" ".join(s["title"]); t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
