import sys, json
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; C={c["key"]:c for c in json.load(open(out+"/photo_credits.json"))}
def cred(k):
    c=C[k]; return f"사진: {c['artist']} / Wikimedia Commons ({c['lic']}) · 자료사진"
S=[
 dict(kind="cover",ph="ssc1",fx=0.4),
 dict(ph="ssc2",fx=0.45,label="01 서울시립과학관",title=["입장료가","아예 0원"],
      rows=[("위치","노원구 한글비석로 160 · 7호선 하계역"),("시간","화~일 09:30~17:30"),("휴관","매주 월요일 · 1월 1일 · 설날·추석 당일"),("포인트","2025. 7.부터 관람료 무료 · 일부 체험만 유료")],
      hook="노원 · 관람료 무료",state="입장 0원",reel=["노원 한글비석로 160 · 하계역","화~일 09:30~17:30 · 월 휴관"]),
 dict(ph="ssc1",fx=0.75,label="02 과학 방탈출",title=["화성 지진을 막아라","'마스퀘이크'"],
      rows=[("기간","2027. 1. 6.(수)~2. 28.(일)"),("장소","서울시립과학관 3층 로비"),("시간","수~일 13~17시 · 30분 간격 · 팀 최대 4명"),("요금","팀당 3,000원 · 초3 이상 · 서울시 공공서비스예약")],
      hook="겨울방학 한정",state="1. 6.~2. 28.",reel=["과학 방탈출 '마스퀘이크'","팀당 3,000원 · 초3 이상"]),
 dict(ph="robot2",fx=0.5,label="03 서울로봇인공지능과학관",title=["로봇·AI 과학관","창동 RAIM"],
      rows=[("위치","도봉구 마들로13길 56 · 1·4호선 창동역"),("시간","화~일 09:30~17:30"),("휴관","월요일 · 1월 1일 · 설날·추석 당일"),("포인트","입장료 무료 · 로봇 체험은 인터넷 사전예약")],
      hook="창동 · 입장 무료",state="입장 0원",reel=["도봉 마들로13길 56 · 창동역","화~일 09:30~17:30 · 체험 예약"]),
 dict(ph="gs1",fx=0.6,label="04 강서별빛우주과학관",title=["돔 천문대에서","별 보기"],
      rows=[("위치","강서구 금낭화로 178 · 5호선 방화역"),("시간","화~일 09:30~18:00 (입장 17:30)"),("휴관","월요일 · 1월 1일 · 설날·추석 당일"),("요금","어린이·청소년 1,000원 · 성인 2,000원")],
      hook="방화 · 천원으로 우주",state="1,000원~",reel=["강서 금낭화로 178 · 방화역","어린이 1,000원 · 성인 2,000원"]),
 dict(kind="end",ph="robot1",fx=0.5,label="SAVE",title=["같이 갈 사람","태그해 주세요"],
      rows=[("한 줄","노원 0원 · 창동 0원 · 강서 1,000원부터"),("방학 특템","마스퀘이크 방탈출 1. 6. 시작 · 예약 필수"),("오늘 1/1","세 곳 모두 휴관 · 1/2(토)부터 가세요"),("기준","서울시립과학관 누리집 · 내 손안에 서울 기준")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["겨울방학 아이랑","0원·천원 과학관 3"],label="서울 · 놀거리 · 겨울방학",
            sub=["노원 서울시립과학관 · 창동 로봇AI과학관 · 강서 별빛우주과학관","입장 0원~2,000원 · 방학 한정 과학 방탈출까지"],credit=cred(s["ph"]),page=pg,fx=s["fx"])
    else:
        im=editorial_slide(ph,s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 같이 갈 사람 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 같이 갈 사람 태그!"]),
            credit=cred(s["ph"]),page=pg,dark=True,fx=s["fx"],fy=s.get("fy",0.5))
    im.convert("RGB").save(f"{out}/feed/{i+1:02d}.jpg",quality=92)
def t(d,xy,s,f,fill,stroke=0,anchor="mm"): d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor=anchor)
def fit(s,w,z,m):
    while z>14 and font(w,z).getlength(s)>m: z-=2
    return font(w,z)
def bg(W,H,s,dark):
    im=Image.open(C[s["ph"]]["file"]).convert("RGB"); sc=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*sc)+1,int(im.height*sc)+1),Image.LANCZOS)
    l=int(min(max(im.width*s["fx"]-W/2,0),im.width-W)); u=(im.height-H)//2; im=im.crop((l,u,l+W,u+H))
    return Image.alpha_composite(im.convert("RGBA"),Image.new("RGBA",(W,H),(8,6,28,dark)))
def tall(i,mode="reel"):
    s=S[i];W,H=1080,1920;img=bg(W,H,s,130);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(s["ph"]),fit(cred(s["ph"]),"Regular",22,800),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"겨울방학 아이랑 · 실내 나들이",fit("겨울방학 아이랑 · 실내 나들이","Black",50,M),MINT,5)
        for k,l in enumerate(["0원·천원 과학관","서울 3곳"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="노원 · 창동 · 강서 + 과학 방탈출" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"저장하고 팔로우 @seoul_tour_",fit("저장하고 팔로우 @seoul_tour_","Black",50,M),WHITE,6)
        t(d,(cx,1190),"1/1 휴관 · 방문 전 누리집 확인",fit("1/1 휴관 · 방문 전 누리집 확인","Bold",36,M),MINT,4)
    else:
        d.rounded_rectangle([360,800,720,880],radius=40,fill=MINT); t(d,(cx,840),s["state"],fit(s["state"],"Black",44,330),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=s["label"][3:]
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
