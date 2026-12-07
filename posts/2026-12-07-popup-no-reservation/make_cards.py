import os, sys, json, re
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
S=[
 dict(kind="cover",tag="저장 필수",title=["예약 놓쳐도","갈 수 있는","서울 팝업 6"],sub="12월 팝업·크리스마스 마켓, 마감 빠른 순",foot="옆으로 넘겨보기"),
 dict(title="신인감독 김연경2 팝업",hook="12.16 마감! 원더독스 라커룸 재현",rows=[("기간","~ 12.16(수) · 입장 무료"),("시간","월~목 10:30~19:30 / 금~일 ~20:00"),("장소","여의도 더현대 서울 5층"),("입장","현장 웨이팅 가능 · 종료 30분 전 마감")],reel=["~12.16(수) · 입장 무료","더현대 서울 5층 · 현장 웨이팅"]),
 dict(title="산리오 크리스마스 상점",hook="헬로키티 대형 풍선까지 한 번에",rows=[("기간","~ 12.27(일)"),("장소","용산 아이파크몰 리빙파크 6층"),("입장","현장 웨이팅 가능"),("포인트","4층 더 가든 대형 헬로키티 풍선")],reel=["~12.27(일) · 현장 웨이팅","용산 아이파크몰 6층"]),
 dict(title="더현대 크리스마스 빌리지",hook="여의도에서 만나는 뉴욕 거리",rows=[("기간","~ 12.31(목) · 12.18(금) 휴무"),("장소","더현대 서울 5층 사운즈 포레스트"),("입장","더현대Hi 앱 현장 웨이팅 · 무료"),("포인트","고양이 조형물 약 40마리 찾기")],reel=["~12.31(목) · 12.18 휴무","더현대Hi 앱으로 현장 웨이팅"]),
 dict(title="롯데타운 크리스마스 마켓",hook="17m 시계탑과 2층 회전목마",rows=[("기간","~ 2027.1.3(일)"),("시간","매일 11:30 ~ 22:00"),("장소","롯데월드타워 월드파크 잔디광장"),("입장","일반 무료 · 현장 대기(조기 마감 가능)")],reel=["~1.3(일) · 11:30~22:00","잠실 · 일반 입장 무료"]),
 dict(title="T팩토리 성수 연말 전시",hook="예약 없이 무료 + 키링까지",rows=[("기간","~ 2027.1.24(일)"),("시간","11:00 ~ 19:30"),("입장","예약 없이 무료 · 통신사 무관"),("포인트","AI 올해 결산 · 유물 장식 트리")],reel=["~1.24(일) · 11:00~19:30","예약 없이 누구나 무료"]),
 dict(title="신세계스퀘어 & 마켓",hook="명동 밤을 채우는 크리스마스 영상",rows=[("영상","~ 2027.1.31 · 매일 17:00~24:00"),("마켓","본점 홀리데이 마켓 ~ 12.31"),("장소","명동 신세계백화점 본점"),("포인트","외벽에서 3분 40초 영상 상영")],reel=["영상 ~1.31 · 매일 17~24시","본점 홀리데이 마켓 ~12.31"]),
 dict(kind="end",title=["이번 주말","누구랑 갈래?"],lines=["같이 갈 친구 태그하기","저장해두고 하나씩 도장깨기","서울 소식은 @seoul_tour_"],foot="주최 측 발표·보도 기준 · 방문 전 공식 채널 재확인"),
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
        t(d,(cx,790),s["tag"],font("Black",46),MINT,5)
        for k,l in enumerate(["예약 놓쳐도 가는","서울 팝업 6"]): t(d,(cx,910+165*k),l,fit(l,"Black",155,M),[WHITE,YEL][k],11)
        sub=s["sub"] if mode=="reel" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",108,M),YEL,9)
        t(d,(cx,1115),"저장하고 같이 갈 친구 태그",fit("저장하고 같이 갈 친구 태그","Black",50,M),WHITE,6)
        t(d,(cx,1190),"방문 전 공식 채널 재확인",font("Bold",36),MINT,4)
    else:
        d.ellipse([490,735,590,835],fill=YEL); t(d,(cx,783),str(i),font("Black",60),(30,20,60))
        t(d,(cx,890),s["hook"],fit(s["hook"],"Black",50,M),MINT,6); t(d,(cx,985),s["title"],fit(s["title"],"Black",104,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1095+80*k),l,fit(l,"Black",52,M),WHITE,6)
    return img.convert("RGB")
for i in range(len(S)):
    feed(i).save(f"{out}/feed/{i+1:02d}.jpg",quality=92); tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
