import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
LBL=["경복궁 설경 자료사진","경복궁 설경 자료사진","창덕궁 인정전 자료사진","덕수궁 야경 자료사진","종묘 자료사진","경복궁 한복 관람객 자료사진","경복궁 설경 자료사진"]
S=[
 dict(kind="cover",tag="저장 필수 📌",title=["고궁","0원·천원","겨울 산책"],sub="한복·나이·날짜만 알면 무료! 궁궐 할인 총정리",foot="옆으로 넘겨보기"),
 dict(title="경복궁",hook="눈 오는 날 1순위 궁궐",rows=[("요금","성인 3,000원 (만 25~64세)"),("휴궁","매주 화요일"),("겨울","09:00~17:00 · 입장 16:00까지"),("0원","한복 입으면 무료 입장")],reel=["성인 3,000원 · 화요일 휴궁","겨울 09~17시 · 입장 16시까지"]),
 dict(title="창덕궁",hook="후원은 따로 예약 필수",rows=[("요금","전각 3,000원 · 후원 5,000원"),("휴궁","매주 월요일"),("겨울","11~1월 09:00~17:30 · 입장 16:30"),("꿀팁","후원 관람은 별도 예약")],reel=["전각 3,000원 · 후원 5,000원","월요일 휴궁 · 후원은 예약 필수"]),
 dict(title="덕수궁",hook="1,000원으로 밤 9시까지",rows=[("요금","성인 1,000원 (만 25~64세)"),("휴궁","매주 월요일"),("시간","09:00~21:00 · 매표 20:00까지"),("할인","중구민 관람료 50%")],reel=["성인 1,000원 · 월요일 휴궁","09~21시 · 매표 20시까지"]),
 dict(title="종묘",hook="토요일엔 자유관람",rows=[("요금","성인 1,000원 (만 25~64세)"),("휴관","매주 화요일"),("겨울","11~1월 09:00~17:30 · 입장 16:30"),("관람","평일 해설 시간제 · 토 자유관람")],reel=["성인 1,000원 · 화요일 휴관","토요일은 예약 없이 자유관람"]),
 dict(title="0원 입장 조건",hook="이 중 하나면 무료!",rows=[("나이","만 24세 이하 · 만 65세 이상 내국인"),("한복","한복 입으면 무료"),("가족","임산부+보호자 1인 · 다자녀카드 부모"),("12/30","마지막 수요일 '문화가 있는 날' 전원 무료")],reel=["만 24세 이하·65세 이상 내국인","한복 착용 · 12/30 문화가 있는 날"]),
 dict(kind="end",title=["누구랑","궁궐 갈 거야?"],lines=["같이 갈 사람 태그하기","저장해두고 눈 오는 날 가기","서울 소식은 @seoul_tour_"],foot="국가유산청·서울시 안내 기준 · 방문 전 재확인 · 사진은 장소 자료사진"),
]
def t(d,xy,s,f,fill,stroke=0,anchor="mm"): d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor=anchor)
def fit(s,w,z,m):
    while z>20 and font(w,z).getlength(s)>m: z-=2
    return font(w,z)
def bg(W,H,i,dark):
    im=Image.open(CRED[i]["file"]).convert("RGB"); sc=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*sc)+1,int(im.height*sc)+1),Image.LANCZOS)
    cx=CRED[i].get("cx",.5); l=int((im.width-W)*cx); u=(im.height-H)//2
    return Image.alpha_composite(im.crop((l,u,l+W,u+H)).convert("RGBA"),Image.new("RGBA",(W,H),(8,6,28,dark)))
def cred(i): return f"사진: {CRED[i]['artist']} / Wikimedia Commons ({CRED[i]['lic']}) · {LBL[i]}"
def feed(i):
    s=S[i];W,H=1080,1350;img=bg(W,H,i,85);d=ImageDraw.Draw(img);cx=540
    t(d,(cx,70),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2); t(d,(1020,70),f"{i+1}/{len(S)}",font("Bold",28),WHITE,2,"rm")
    if s.get("kind")=="cover":
        d.rounded_rectangle([370,190,710,262],36,fill=PINK); t(d,(cx,224),"저장 필수",font("Black",38),WHITE)
        for k,l in enumerate(s["title"]): t(d,(cx,420+185*k),l,fit(l,"Black",170,960),YEL if k<2 else WHITE,10)
        t(d,(cx,1030),s["sub"],fit(s["sub"],"Bold",48,960),WHITE,5); t(d,(cx,1220),s["foot"],font("Bold",42),MINT,4)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,330+145*k),l,fit(l,"Black",120,960),YEL,9)
        for k,l in enumerate(s["lines"]):
            y=700+140*k; d.rounded_rectangle([110,y-52,970,y+52],52,fill=(255,255,255)); t(d,(cx,y),l,fit(l,"Black",46,800),(30,20,60))
        t(d,(cx,1220),s["foot"],fit(s["foot"],"Bold",30,980),WHITE,3)
    else:
        d.ellipse([482,150,598,266],fill=YEL); t(d,(cx,206),str(i),font("Black",70),(30,20,60))
        t(d,(cx,345),s["hook"],fit(s["hook"],"Bold",48,940),MINT,5); t(d,(cx,470),s["title"],fit(s["title"],"Black",108,980),YEL,9)
        ov=Image.new("RGBA",img.size); ImageDraw.Draw(ov).rounded_rectangle([80,590,1000,1130],40,fill=(10,8,30,185),outline=(255,255,255,110),width=3)
        img.alpha_composite(ov);d=ImageDraw.Draw(img)
        for k,(a,b) in enumerate(s["rows"]):
            y=680+120*k; t(d,(125,y),a,fit(a,"Black",34,150),PINK,0,"lm"); t(d,(295,y),b,fit(b,"Bold",46,670),WHITE,0,"lm")
        t(d,(cx,1225),"저장하고 같이 갈 사람 태그!",font("Bold",38),WHITE,4)
    t(d,(cx,1322),cred(i),fit(cred(i),"Regular",20,1040),WHITE,2); return img.convert("RGB")
def tall(i,mode="reel"):
    s=S[i];W,H=1080,1920;img=bg(W,H,i,105);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(i),fit(cred(i),"Regular",20,1000),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"한복·나이·날짜만 알면!",font("Black",50),MINT,5)
        for k,l in enumerate(["고궁","0원·천원"]): t(d,(cx,910+165*k),l,fit(l,"Black",155,M),[WHITE,YEL][k],11)
        sub="겨울 궁궐 할인 총정리" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",108,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"방문 전 공식 안내 재확인",font("Bold",36),MINT,4)
    else:
        d.ellipse([490,735,590,835],fill=YEL); t(d,(cx,783),str(i),font("Black",60),(30,20,60))
        t(d,(cx,890),s["hook"],fit(s["hook"],"Black",50,M),MINT,6); t(d,(cx,985),s["title"],fit(s["title"],"Black",104,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1095+80*k),l,fit(l,"Black",52,M),WHITE,6)
    return img.convert("RGB")
for i in range(len(S)):
    feed(i).save(f"{out}/feed/{i+1:02d}.jpg",quality=92); tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
