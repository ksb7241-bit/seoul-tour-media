import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
LBL=["스타필드 수원 별마당도서관 자료사진","광명동굴 내부 자료사진","스타필드 수원 별마당도서관 자료사진","국립현대미술관 과천 '다다익선' 자료사진","의왕 철도박물관 입구 자료사진","광명동굴 내부 자료사진"]
S=[
 dict(kind="cover",tag="저장 필수 📌",title=["추운 날엔","실내로!","근교 당일치기"],sub="광명·수원·과천·의왕 0원~1만 원 실내 나들이 4",foot="옆으로 넘겨보기"),
 dict(title="광명동굴",hook="한겨울에도 동굴 안은 연평균 12도",rows=[("요금","어른 10,000원 · 청소년 5,000원"),("시간","09:00~18:00 · 입장 17:00까지"),("휴무","매주 월요일"),("꿀팁","광명시민은 어른 5,000원")],reel=["어른 1만 원 · 월요일 휴장","09~18시 · 입장 17시까지"]),
 dict(title="별마당도서관 수원",hook="22m 책장 숲, 입장 0원",rows=[("요금","무료"),("시간","10:00~22:00 · 연중무휴"),("장소","스타필드 수원 4층 (장안구 수성로 175)"),("주차","6시간 이내 무료")],reel=["입장 무료 · 연중무휴","10~22시 · 스타필드 수원 4층"]),
 dict(title="국립현대미술관 과천",hook="백남준 '다다익선'이 있는 미술관",rows=[("요금","전시 관람권 3,000원"),("0원","만 24세 미만·65세 이상·대학생"),("시간","화~일 10:00~18:00 · 월 휴관"),("12/30","마지막 수요일 '문화가 있는 날' 무료")],reel=["관람권 3,000원 · 월요일 휴관","만 24세 미만·대학생 무료"]),
 dict(title="의왕 철도박물관",hook="진짜 기차 보러 가는 2,000원 나들이",rows=[("요금","성인 2,000원 · 만 4~18세 1,000원"),("겨울","09:00~17:00 · 입장 16:30까지"),("휴관","매주 월요일"),("가는 길","1호선 의왕역 2번 출구 도보 10분")],reel=["성인 2,000원 · 월요일 휴관","겨울 09~17시 · 1호선 의왕역"]),
 dict(kind="end",title=["이번 주말","어디로 갈까?"],lines=["같이 갈 사람 태그하기","저장해두고 추운 날 꺼내 보기","서울 근교 소식은 @seoul_tour_"],foot="각 기관 공식 안내 기준 · 방문 전 재확인 · 사진은 장소 자료사진"),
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
        t(d,(cx,790),"영하권엔 실내 나들이!",font("Black",50),MINT,5)
        for k,l in enumerate(["추운 날엔","실내 당일치기"]): t(d,(cx,910+165*k),l,fit(l,"Black",155,M),[WHITE,YEL][k],11)
        sub="0원~1만 원 근교 실내 나들이 4" if mode!="story" else "프로필에서 새 게시물 확인하기"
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
