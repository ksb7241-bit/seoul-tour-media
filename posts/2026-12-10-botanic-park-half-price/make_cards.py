import os, sys, json, re
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
S=[
 dict(kind="cover",tag="저장 필수",title=["K-패스 있으면","서울식물원","반값!"],sub="추운 날 따뜻한 온실 · 반값·무료 꿀팁 총정리",foot="옆으로 넘겨보기"),
 dict(title="입장료 & 무료 대상",hook="온실+주제정원 통합 입장권",rows=[("어른","5,000원 (만 19~64세)"),("청소년","3,000원 · 어린이 2,000원"),("무료","만 6세 미만 · 만 65세 이상"),("무료","다둥이행복카드 가족 등")],reel=["어른 5,000원","만 6세 미만·65세 이상 무료"]),
 dict(title="교통카드로 50% 할인",hook="서울 시민이라면 꼭 챙기기",rows=[("대상","기후동행패스·모두의카드·K-패스"),("할인","어른 5,000원 → 2,500원"),("방법","매표소에서 카드+신분증 확인"),("참고","서울 거주자 · 기후동행카드 단기권 포함")],reel=["기후동행패스·K-패스·모두의카드","어른 5,000원 → 2,500원"]),
 dict(title="12월 야간개장",hook="올해 마지막 밤의 온실",rows=[("날짜","12.11~12 · 12.24~27"),("시간","18:30 ~ 20:30"),("요금","1인 5,000원 (36개월 미만 무료)"),("예약","서울시 공공서비스예약 선착순")],reel=["12.11~12 · 12.24~27 18:30~20:30","5,000원 · 사전예약 필수"]),
 dict(title="겨울축제 '헤세의 정원'",hook="12.13(일)까지 · 식물문화센터",rows=[("기간","12.3 ~ 12.13"),("전시","헤세의 정원·서재 재현 특별전"),("강연","12.12(토) · 12.13(일) 정원 인문학"),("예약","프로그램은 공공서비스예약")],reel=["12.3~12.13 헤세 정원 특별전","12.12·13 정원 인문학 강연"]),
 dict(title="0원 구역도 있어요",hook="입장권 없이 걷는 겨울 산책",rows=[("무료","열린숲 · 호수원 · 습지원"),("운영","연중 개방"),("유료","온실 · 주제정원만 입장권"),("팁","호수원 산책 후 온실 들르기")],reel=["열린숲·호수원·습지원 0원","온실·주제정원만 유료"]),
 dict(title="가기 전 체크",hook="겨울엔 문 닫는 시간이 빨라요",rows=[("시간","09:30~17:00 (입장 16:00까지)"),("휴원","매주 월요일"),("지하철","마곡나루역 3·4번 출구 연결"),("도보","양천향교역 8번 출구 10분")],reel=["09:30~17:00 · 매주 월요일 휴원","마곡나루역 3·4번 출구 연결"]),
 dict(kind="end",title=["누구랑","갈 거야?"],lines=["같이 갈 사람 태그하기","저장해두고 주말에 꺼내보기","서울 소식은 @seoul_tour_"],foot="서울식물원·서울시 공식 안내 기준 · 사진은 서울식물원 자료사진"),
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
        t(d,(cx,790),"K-패스 있으면 반값!",font("Black",50),MINT,5)
        for k,l in enumerate(["서울식물원","겨울 꿀팁"]): t(d,(cx,910+165*k),l,fit(l,"Black",155,M),[WHITE,YEL][k],11)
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
