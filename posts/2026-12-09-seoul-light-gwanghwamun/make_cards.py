import os, sys, json, re
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
S=[
 dict(kind="cover",tag="이번 금요일 개막",title=["광화문이","빛으로","물든다"],sub="서울라이트 광화문 12.11 ~ 1.10 200% 즐기기",foot="옆으로 넘겨보기"),
 dict(title="서울라이트 광화문",hook="12.11(금) 개막 · 31일간",rows=[("기간","12.11 ~ 2027.1.10"),("장소","광화문광장 일대"),("주제","윤슬 : 시간의 수면"),("개막식","12.12(토) 18:00 통합 개막식")],reel=["12.11 ~ 2027.1.10","12.12(토) 18시 통합 개막식"]),
 dict(title="광화문 미디어파사드",hook="지붕·성문 모양 맞춤 영상 6편",rows=[("기간","12.11 ~ 1.3"),("시간","매일 18:00부터 정각·30분"),("횟수","하루 10회 · 마지막 22:30"),("특별작","INCIDENCE 포함 총 6편")],reel=["매일 18:00부터 30분마다","마지막 회차 22:30"]),
 dict(title="광장 빛 작품 4",hook="세종대왕상 → 광화문 쪽으로 걷기",rows=[("입구","빛의 발원 (7.3m)"),("터널","빛의 물길 (30m)"),("물결","빛의 여울 (지름 15m)"),("포토존","빛의 구름 · 2027 양띠 해")],reel=["30m 빛 터널 + 15m 물결 조명","2027 양띠 포토존까지"]),
 dict(title="2027 신년 카운트다운",hook="올해 마지막 밤은 광화문에서",rows=[("날짜","12.31(목) 22:45 ~ 00:30"),("장소","광화문광장 북측 야외무대"),("무대","래이부 · 최재림 등"),("새해","자정 후 QWER 첫 무대")],reel=["12.31(목) 22:45 ~ 1.1 00:30","자정 후 QWER 새해 첫 무대"]),
 dict(kind="end",title=["누구랑","보러 갈래?"],lines=["같이 갈 사람 태그하기","저장해두고 금요일에 꺼내보기","서울 소식은 @seoul_tour_"],foot="서울시 공식 발표(12.3) 기준 · 사진은 이전 행사 자료사진"),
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
        t(d,(cx,790),"이번 금요일 12.11 개막",font("Black",46),MINT,5)
        for k,l in enumerate(["광화문","빛축제 가이드"]): t(d,(cx,910+165*k),l,fit(l,"Black",155,M),[WHITE,YEL][k],11)
        sub=s["sub"] if mode=="reel" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",108,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"일정은 방문 전 재확인",font("Bold",36),MINT,4)
    else:
        d.ellipse([490,735,590,835],fill=YEL); t(d,(cx,783),str(i),font("Black",60),(30,20,60))
        t(d,(cx,890),s["hook"],fit(s["hook"],"Black",50,M),MINT,6); t(d,(cx,985),s["title"],fit(s["title"],"Black",104,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1095+80*k),l,fit(l,"Black",52,M),WHITE,6)
    return img.convert("RGB")
for i in range(len(S)):
    feed(i).save(f"{out}/feed/{i+1:02d}.jpg",quality=92); tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
