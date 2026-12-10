import os, sys, json, re
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
S=[
 dict(kind="cover",tag="오늘 10시 예약 오픈",title=["서울광장","스케이트장","1,000원"],sub="12.18 개장 · 올해 달라진 점까지 총정리",foot="옆으로 넘겨보기"),
 dict(title="기간 & 장소",hook="12.18(금) 개장 · 54일간",rows=[("기간","2026.12.18(금) ~ 2027.2.9(화)"),("장소","서울광장 (시청역 5번 출구)"),("개장일","12.18 당일은 무료"),("대상","2020년생 및 이전 출생자")],reel=["12.18(금) ~ 2.9(화)","서울광장 · 시청역 5번 출구"]),
 dict(title="이용료 단돈 1,000원",hook="2004년 첫 개장 때 그대로",rows=[("요금","1인 1시간 1,000원"),("포함","스케이트화·헬멧·무릎보호대 대여"),("할인","다자녀 등 할인"),("신발","180mm부터 대여 가능")],reel=["1인 1시간 1,000원","스케이트화·헬멧·보호대 포함"]),
 dict(title="예약 오늘 10시 오픈",hook="회차당 600명 · 절반은 온라인",rows=[("첫 예약","12.11(금) 오전 10시"),("이후","매주 월 10시 다음 주 이용분"),("온라인","네이버 예약 300명"),("현장","현장 발권 300명")],reel=["첫 예약 12.11(금) 오전 10시","매주 월 10시 다음 주분 오픈"]),
 dict(title="금·토는 밤 12시 반까지",hook="올해 처음! 야간 연장",rows=[("일~목","10:00 ~ 21:30"),("금·토","10:00 ~ 다음 날 00:30"),("특별","12.24 · 12.31 다음 날 01:00"),("팁","퇴근 후 야간 데이트 코스")],reel=["금·토 다음 날 00:30까지","12.24·31은 새벽 1시까지"]),
 dict(title="올해 달라진 점",hook="브랜드 'SEOUL ON ICE' 첫 도입",rows=[("외관","투명 외벽 · 덕수궁 쪽 열린 공간"),("테마","해치 허그(HECHI HUG)"),("먹거리","딸기 아이스마켓 '서로장터'"),("굿즈","해치 굿즈숍")],reel=["해치 허그 테마 · 투명 외벽","딸기 아이스마켓 '서로장터'"]),
 dict(title="가기 전 체크",hook="날씨 나쁘면 쉬어요",rows=[("중단","비·폭설·강풍 등 기상 악화"),("중단","미세먼지 비상저감조치·초미세먼지 경보"),("안전","간호사·구급차 상시 배치"),("문의","다산콜 120 · @seoul_on_ice")],reel=["눈·비·강풍·미세먼지 땐 중단","방문 전 공식 계정 확인"]),
 dict(kind="end",title=["누구랑","탈 거야?"],lines=["같이 갈 사람 태그하기","저장해두고 예약 알림 맞추기","서울 소식은 @seoul_tour_"],foot="서울시 공식 발표(12.1) 기준 · 사진은 서울광장 스케이트장 자료사진"),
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
        t(d,(cx,1225),"저장하고 같이 갈 사람 태그!",font("Bold",38),WHITE,4)
    t(d,(cx,1322),cred(i),font("Regular",20),WHITE,2); return img.convert("RGB")
def tall(i,mode="reel"):
    s=S[i];W,H=1080,1920;img=bg(W,H,i,105);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(i),font("Regular",20),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"오늘 10시 예약 오픈",font("Black",50),MINT,5)
        for k,l in enumerate(["서울광장","스케이트장"]): t(d,(cx,910+165*k),l,fit(l,"Black",155,M),[WHITE,YEL][k],11)
        sub=s["sub"] if mode=="reel" else "프로필에서 새 게시물 확인하기"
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
