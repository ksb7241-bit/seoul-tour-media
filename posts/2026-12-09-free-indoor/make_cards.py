import os, sys, json, re
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
S=[
 dict(kind="cover",tag="입장료 0원",title=["추운 날","실내 나들이","서울 6곳"],sub="퇴근하고 가도 되는 밤 9시 요일까지 정리",foot="옆으로 넘겨보기"),
 dict(title="국립중앙박물관",hook="수·토는 밤 9시까지",rows=[("수·토","09:30 ~ 21:00"),("그 외","09:30 ~ 17:30"),("가격","상설전시 무료 (일부 특별전 유료)"),("장소","용산구 서빙고로 137")],reel=["상설전시 무료","수·토 09:30 ~ 21:00"]),
 dict(title="별마당 도서관",hook="밤 10시까지, 책은 마음껏",rows=[("시간","10:30 ~ 22:00"),("가격","누구나 무료"),("장소","삼성역 스타필드 코엑스몰"),("포인트","크리스마스 트리 ~1.31")],reel=["삼성역 코엑스몰 · 무료","매일 밤 10시까지"]),
 dict(title="대한민국역사박물관",hook="8층 옥상에서 보는 경복궁 뷰",rows=[("수·토","10:00 ~ 21:00"),("그 외","10:00 ~ 18:00"),("가격","무료"),("포인트","8층 옥상정원 꼭 올라가기")],reel=["8층 옥상정원도 무료","수·토는 밤 9시까지"]),
 dict(title="서울역사박물관",hook="불 켜진 서울이 한눈에, 도시모형",rows=[("금요일","09:00 ~ 21:00"),("화~일","09:00 ~ 18:00 · 월 휴관"),("가격","무료"),("장소","종로구 새문안로 55")],reel=["무료 · 월요일 휴관","금요일은 밤 9시까지"]),
 dict(title="국립고궁박물관",hook="조선 왕실 보물 구경",rows=[("토요일","09:30 ~ 21:00"),("그 외","09:30 ~ 17:30"),("가격","무료"),("휴관","매월 마지막 월요일 (12.28)")],reel=["경복궁 바로 옆 · 무료","토요일은 밤 9시까지"]),
 dict(title="서울공예박물관",hook="안국역 데이트 코스에 쏙",rows=[("시간","10:00 ~ 18:00"),("휴관","매주 월요일"),("가격","예약 없이 무료"),("장소","종로구 율곡로3길 4")],reel=["안국역 근처 · 예약 없이 무료","10:00 ~ 18:00 · 월 휴관"]),
 dict(kind="end",title=["이번 주말","어디부터 갈래?"],lines=["같이 갈 사람 태그하기","저장해두고 추운 날 꺼내보기","서울 소식은 @seoul_tour_"],foot="각 기관·서울시 안내 기준 · 1.1 등 휴관일은 방문 전 확인"),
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
        t(d,(cx,790),"추운 날 서울",font("Black",46),MINT,5)
        for k,l in enumerate(["입장료 0원","실내 나들이 6"]): t(d,(cx,910+165*k),l,fit(l,"Black",155,M),[WHITE,YEL][k],11)
        sub=s["sub"] if mode=="reel" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",108,M),YEL,9)
        t(d,(cx,1115),"저장해두고 추운 날 꺼내보기",fit("저장해두고 추운 날 꺼내보기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"휴관일은 방문 전 확인",font("Bold",36),MINT,4)
    else:
        d.ellipse([490,735,590,835],fill=YEL); t(d,(cx,783),str(i),font("Black",60),(30,20,60))
        t(d,(cx,890),s["hook"],fit(s["hook"],"Black",50,M),MINT,6); t(d,(cx,985),s["title"],fit(s["title"],"Black",104,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1095+80*k),l,fit(l,"Black",52,M),WHITE,6)
    return img.convert("RGB")
for i in range(len(S)):
    feed(i).save(f"{out}/feed/{i+1:02d}.jpg",quality=92); tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
