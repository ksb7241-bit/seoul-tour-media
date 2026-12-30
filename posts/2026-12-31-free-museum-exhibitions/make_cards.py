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
 dict(kind="cover",ph="folk1",fx=0.5),
 dict(ph="folk3",fx=0.75,label="01 국립민속박물관",title=["양띠 해 첫 전시","'함께해, 양!'"],
      rows=[("기간","~2027. 3. 1.(월)"),("장소","기획전시실 2 · 경복궁 안 (종로구)"),("시간","11~2월 09:00~17:00 · 매주 월요일 휴관"),("포인트","2027 양띠 해 맞이 양 이야기 104점 · 무료")],
      hook="정미년 양띠 해 맞이",state="~3. 1.",reel=["국립민속박물관 '함께해, 양!'","관람료 무료 (경복궁 관람료 별도)"]),
 dict(ph="pal",fx=0.5,label="02 국립고궁박물관",title=["만국박람회,","세계 앞에 선 조선"],
      rows=[("기간","2026. 12. 5.~2027. 2. 21.(일)"),("장소","2층 기획전시실1 · 경복궁 옆"),("시간","09:30~17:30 · 매월 마지막 주 월요일 휴관"),("포인트","도슨트 오전 11시·오후 3시 · 무료")],
      hook="조선은 세계에 뭘 들고 갔을까",state="~2. 21.",reel=["'만국박람회, 세계 앞에 선","조선과 대한제국' · 관람 무료"]),
 dict(ph="bj1",fx=0.45,label="03 한성백제박물관",title=["국보 삼국사기","50권 전권 공개"],
      rows=[("기간","2026. 11. 27.~2027. 2. 21.(일)"),("장소","기획전시실 1·2 · 송파 올림픽공원"),("휴관","매주 월요일 · 1월 1일"),("참고","삼국유사 원본은 12. 27.까지, 지금은 영인본")],
      hook="삼국사기·삼국유사 한자리에",state="~2. 21.",reel=["'삼국사기·삼국유사,","백제를 기록하다' · 관람 무료"]),
 dict(ph="much",fx=0.45,label="04 대한민국역사박물관",title=["한글날 100년","'일구이륙 무한이륙'"],
      rows=[("기간","2026. 10. 2.~2027. 2. 9.(화)"),("장소","3층 주제관 · 광화문 (세종대로 198)"),("휴관","1월 1일 · 설날·추석 당일"),("포인트","국립한글박물관 공동 · 한글날 자료 116건")],
      hook="가장 먼저 끝나요",state="~2. 9.",reel=["한글날 제정 100주년 특별전","광화문 대한민국역사박물관 3층"]),
 dict(kind="end",ph="folk2",fx=0.5,label="SAVE",title=["같이 갈 사람","태그해 주세요"],
      rows=[("한 줄","양 · 만국박람회 · 삼국사기 · 한글 100년 — 모두 무료"),("마감순","2. 9. 한글 → 2. 21. 고궁·백제 → 3. 1. 양"),("1월 1일","한성백제·대한민국역사박물관 휴관"),("기준","각 박물관 발표·보도 기준 · 방문 전 누리집 확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["새해 첫 나들이","입장료 0원 특별전 4"],label="서울 · 할인정보 · 무료 전시",
            sub=["양띠 해 '함께해, 양!' · 만국박람회 · 삼국사기 전권 · 한글 100년","모두 관람료 무료 · 2월까지 (양 전시는 3. 1.까지)"],credit=cred(s["ph"]),page=pg,fx=s["fx"])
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
        t(d,(cx,790),"새해 첫 나들이 · 관람료 무료",fit("새해 첫 나들이 · 관람료 무료","Black",50,M),MINT,5)
        for k,l in enumerate(["입장료 0원","특별전 4"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="양 · 만국박람회 · 삼국사기 · 한글" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"저장하고 팔로우 @seoul_tour_",fit("저장하고 팔로우 @seoul_tour_","Black",50,M),WHITE,6)
        t(d,(cx,1190),"방문 전 휴관일 누리집 확인",fit("방문 전 휴관일 누리집 확인","Bold",36,M),MINT,4)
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
