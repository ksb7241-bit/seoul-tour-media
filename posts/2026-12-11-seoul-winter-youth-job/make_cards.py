import os, sys, json, re
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
S=[
 dict(kind="cover",tag="12.15(화) 17시 마감",title=["겨울방학","서울시청 알바","208명 모집"],sub="시급 12,757원 · 만근 시 약 151만 원",foot="옆으로 넘겨보기"),
 dict(title="언제 · 어디서 일해?",hook="2027년 1월, 딱 4주",rows=[("기간","2027.1.4(월) ~ 1.30"),("근무","주 5일 · 하루 5시간"),("장소","본청·사업소·소방기관·공사 등"),("규모","117개 근무 분야 · 208명")],reel=["2027.1.4 ~ 1.30 · 4주","주 5일 · 하루 5시간"]),
 dict(title="얼마 받아?",hook="2027년 서울형 생활임금 적용",rows=[("시급","12,757원"),("일급","63,785원"),("만근","실수령 약 151만 원"),("기준","2027 서울형 생활임금")],reel=["시급 12,757원 · 일급 63,785원","만근 시 실수령 약 151만 원"]),
 dict(title="누가 지원할 수 있어?",hook="만 19~29세 서울 청년",rows=[("나이","19~29세"),("출생","1998.1.1 ~ 2008.12.31"),("주소","12.10 기준 서울 주민등록·거주"),("분야","1인 1개 분야만 신청")],reel=["1998.1.1~2008.12.31 출생","12.10 기준 서울 주민등록"]),
 dict(title="9개 직무 중 골라요",hook="전공·관심사 살려서",rows=[("행정","일반행정 · 기획·전문행정"),("IT·홍보","IT·데이터 · 홍보·콘텐츠"),("문화","디자인·문화전시 · 도서·기록물"),("글로벌","글로벌·외국어"),("기술·복지","기술·도시·건축 · 보건·복지")],reel=["행정 · IT·데이터 · 홍보·콘텐츠","디자인 · 외국어 · 건축 · 복지 등"]),
 dict(title="뽑는 방법 & 일정",hook="스펙 말고 전산 추첨!",rows=[("신청","12.10(목) ~ 12.15(화) 17시"),("추첨","12.17(목) 전산 무작위 추첨"),("발표","서류 확인 후 12.24(목)"),("특별","저소득·장애인·다문화 등 별도 선발")],reel=["12.17 전산 추첨 → 12.24 발표","특별선발 탈락해도 일반 재추첨"]),
 dict(title="신청은 여기서",hook="온라인으로만 받아요",rows=[("사이트","서울시 누리집"),("경로","분야별정보 › 행정 › 새소식"),("문의","다산콜센터 120"),("담당","청년성장지원반 02-2133-5687")],reel=["서울시 누리집 › 분야별정보","› 행정 › 새소식에서 신청"]),
 dict(kind="end",title=["방학 알바","같이 넣자!"],lines=["같이 지원할 친구 태그하기","저장해두고 15일 전에 신청","서울 소식은 @seoul_tour_"],foot="서울시 공식 발표(12.9) 기준 · 사진은 서울시청 자료사진"),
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
        n=len(s["rows"]); gap=120 if n<=4 else 96
        for k,(a,b) in enumerate(s["rows"]):
            y=(680 if n<=4 else 672)+gap*k; t(d,(125,y),a,font("Black",34),PINK,0,"lm"); t(d,(295,y),b,fit(b,"Bold",46 if n<=4 else 42,670),WHITE,0,"lm")
        t(d,(cx,1225),"저장하고 같이 지원할 친구 태그!",font("Bold",38),WHITE,4)
    t(d,(cx,1322),cred(i),font("Regular",20),WHITE,2); return img.convert("RGB")
def tall(i,mode="reel"):
    s=S[i];W,H=1080,1920;img=bg(W,H,i,105);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(i),font("Regular",20),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"12.15(화) 17시 마감",font("Black",50),MINT,5)
        for k,l in enumerate(["겨울방학","서울시청 알바"]): t(d,(cx,910+165*k),l,fit(l,"Black",155,M),[WHITE,YEL][k],11)
        sub=s["sub"] if mode=="reel" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",108,M),YEL,9)
        t(d,(cx,1115),"같이 지원할 친구 태그하기",fit("같이 지원할 친구 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"신청 전 공식 공고 재확인",font("Bold",36),MINT,4)
    else:
        d.ellipse([490,735,590,835],fill=YEL); t(d,(cx,783),str(i),font("Black",60),(30,20,60))
        t(d,(cx,890),s["hook"],fit(s["hook"],"Black",50,M),MINT,6); t(d,(cx,985),s["title"],fit(s["title"],"Black",104,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1095+80*k),l,fit(l,"Black",52,M),WHITE,6)
    return img.convert("RGB")
for i in range(len(S)):
    feed(i).save(f"{out}/feed/{i+1:02d}.jpg",quality=92); tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
