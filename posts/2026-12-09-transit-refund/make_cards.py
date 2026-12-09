import os, sys, json, re
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
S=[
 dict(kind="cover",tag="12월까지",title=["교통비","50% 환급","시간표"],sub="모두의카드(K-패스)로 이 시간에 타면 더 돌려받아요",foot="옆으로 넘겨보기"),
 dict(title="이 시간에 타세요",hook="환급률 +30%p 붙는 하루 4시간",rows=[("새벽","05:30 ~ 06:30"),("오전","09:00 ~ 10:00"),("오후","16:00 ~ 17:00"),("저녁","19:00 ~ 20:00")],reel=["05:30~06:30 · 09:00~10:00","16:00~17:00 · 19:00~20:00"]),
 dict(title="얼마나 돌려받나",hook="그 시간에 탄 요금 환급률",rows=[("일반","50% (평소 20%)"),("청년","60% (평소 30%) · 어르신·두 자녀도"),("세 자녀","80% (평소 50%)"),("저소득","83.3% (평소 53.3%)")],reel=["일반 50% · 청년 60%","세 자녀 80% · 저소득 83.3%"]),
 dict(title="많이 타면 이 방식",hook="월 기준금액 넘으면 초과분 전액 환급",rows=[("일반","월 62,000원 초과분"),("청년","월 55,000원 · 어르신·두 자녀도"),("다자녀","45,000원 · 세 자녀·저소득"),("조건","1회 요금 3,000원 미만 이용")],reel=["일반 월 62,000원 · 청년 55,000원","넘게 쓴 돈은 전액 환급"]),
 dict(title="신분당선·GTX도",hook="장거리 출퇴근러는 플러스형",rows=[("일반","월 100,000원 초과분 환급"),("청년","월 90,000원 · 어르신·두 자녀도"),("다자녀","80,000원 · 세 자녀·저소득"),("선택","제일 유리한 방식 자동 적용")],reel=["광역버스까지 월 10만 원 초과분 환급","유리한 방식은 자동 적용"]),
 dict(title="신청은 이렇게",hook="카드만 만들고 등록 안 하면 환급 0원",rows=[("1단계","모두의카드(K-패스) 발급"),("2단계","K-패스 앱·누리집에 카드 등록"),("3단계","월 15회 이상 타기 (첫 달 예외)"),("서울","청년 혜택 만 39세까지 (기후동행패스)")],reel=["카드 발급 → K-패스 앱 등록","월 15회 이상 타면 환급"]),
 dict(kind="end",title=["매일 같이","출근하는 친구는?"],lines=["9시 출근 친구 태그하기","저장해두고 시간 맞춰 타기","서울 소식은 @seoul_tour_"],foot="국토교통부·서울시 안내 기준 · 자세한 자격은 공식 공고 확인"),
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
def cred(i): return f"사진: {CRED[i]['artist']} / Wikimedia Commons ({CRED[i]['lic']}) · 자료사진"
def feed(i):
    s=S[i];W,H=1080,1350;img=bg(W,H,i,85);d=ImageDraw.Draw(img);cx=540
    t(d,(cx,70),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2); t(d,(1020,70),f"{i+1}/{len(S)}",font("Bold",28),WHITE,2,"rm")
    if s.get("kind")=="cover":
        d.rounded_rectangle([370,190,710,262],36,fill=PINK); t(d,(cx,224),s["tag"],font("Black",38),WHITE)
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
            y=680+120*k; t(d,(125,y),a,font("Black",34),PINK,0,"lm"); t(d,(295,y),b,fit(b,"Bold",46,670),WHITE,0,"lm")
        t(d,(cx,1225),"저장하고 출근 메이트 태그!",font("Bold",38),WHITE,4)
    t(d,(cx,1322),cred(i),font("Regular",20),WHITE,2); return img.convert("RGB")
def tall(i,mode="reel"):
    s=S[i];W,H=1080,1920;img=bg(W,H,i,105);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(i),font("Regular",20),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"12월까지 · K-패스",font("Black",46),MINT,5)
        for k,l in enumerate(["교통비 50%","환급 시간표"]): t(d,(cx,910+165*k),l,fit(l,"Black",155,M),[WHITE,YEL][k],11)
        sub=s["sub"] if mode=="reel" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",108,M),YEL,9)
        t(d,(cx,1115),"저장해두고 시간 맞춰 타기",fit("저장해두고 시간 맞춰 타기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"자세한 자격은 공식 공고 확인",font("Bold",36),MINT,4)
    else:
        d.ellipse([490,735,590,835],fill=YEL); t(d,(cx,783),str(i),font("Black",60),(30,20,60))
        t(d,(cx,890),s["hook"],fit(s["hook"],"Black",50,M),MINT,6); t(d,(cx,985),s["title"],fit(s["title"],"Black",104,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1095+80*k),l,fit(l,"Black",52,M),WHITE,6)
    return img.convert("RGB")
for i in range(len(S)):
    feed(i).save(f"{out}/feed/{i+1:02d}.jpg",quality=92); tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
