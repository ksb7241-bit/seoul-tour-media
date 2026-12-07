import os, sys, json, re
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
S=[
 dict(kind="cover",tag="저장 필수",title=["서울 한파","생존 꿀팁","6가지"],sub="12.31 마감되는 난방비 지원까지 한 번에",foot="옆으로 넘겨보기"),
 dict(title="가까운 한파쉼터 찾기",hook="밖에서 너무 추울 때",rows=[("방법","'서울안전누리' 접속"),("확인","지도에서 한파쉼터 위치 보기"),("전화","다산콜 120 문의"),("포인트","운영시간은 쉼터마다 달라요")],reel=["'서울안전누리' 지도에서 확인","모르겠으면 다산콜 120"]),
 dict(title="수도 얼기 전에 물 틀기",hook="영하 10도 아래로 떨어지는 날",rows=[("물 양","33초에 종이컵 1컵만큼"),("0~-10도","45초에 종이컵 1컵만큼"),("보온","계량기함은 마른 헌 옷으로 채우기"),("틈새","바깥은 테이프로 밀폐")],reel=["33초에 종이컵 1컵만큼 졸졸","계량기함은 헌 옷으로 채우기"]),
 dict(title="언 수도에 뜨거운 물 금지",hook="50도 넘으면 계량기 고장나요",rows=[("금지","50도 이상 뜨거운 물"),("1단계","따뜻한 물수건으로 감싸기"),("2단계","미지근한 물부터 천천히"),("신고","120 또는 관할 수도사업소")],reel=["미지근한 물로 천천히 녹이기","동파 신고는 120"]),
 dict(title="내 집·가게 앞 눈 치우기",hook="언제까지 치워야 할까?",rows=[("낮","눈 그친 후 4시간 이내"),("밤","다음 날 오전 11시까지"),("폭설","하루 10cm 이상은 24시간 이내"),("제설함","'서울안전누리'에서 위치 확인")],reel=["낮: 그친 후 4시간 이내","밤: 다음 날 오전 11시까지"]),
 dict(title="가스 아끼고 마일리지 받기",hook="매월 1,000명 추첨",rows=[("대상","서울 도시가스 개별난방 가구"),("조건","작년 같은 달보다 사용량 절감"),("혜택","1,000 에코마일리지 (추첨)"),("인증","12월 절감분은 1월에 인증")],reel=["작년보다 도시가스 덜 쓰면","1,000 에코마일리지 추첨"]),
 dict(title="에너지바우처 12.31 마감",hook="올해 1인 29만 5,200원부터",rows=[("대상","기초수급 + 세대원 기준 충족"),("세대원","어르신·영유아·장애인·한부모 등"),("금액","1인 295,200 ~ 4인↑ 701,300원"),("신청","주소지 행정복지센터")],reel=["기초수급 + 세대원 기준 충족 시","주소지 행정복지센터 신청"]),
 dict(kind="end",title=["추위 많이 타는","친구 태그하기!"],lines=["부모님께 공유하기","저장해두고 한파 때 꺼내보기","서울 소식은 @seoul_tour_"],foot="서울시·한국에너지공단 안내 기준 · 자세한 자격은 공식 공고 확인"),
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
def cred(i): return f"사진: Korea.net / KOCIS (Jeon Han) / Wikimedia Commons ({CRED[i]['lic']}) · 자료사진"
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
        t(d,(cx,1225),"저장하고 추위 타는 친구 태그!",font("Bold",38),WHITE,4)
    t(d,(cx,1322),cred(i),font("Regular",20),WHITE,2); return img.convert("RGB")
def tall(i,mode="reel"):
    s=S[i];W,H=1080,1920;img=bg(W,H,i,105);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(i),font("Regular",20),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),s["tag"],font("Black",46),MINT,5)
        for k,l in enumerate(["서울 한파","생존 꿀팁 6"]): t(d,(cx,910+165*k),l,fit(l,"Black",155,M),[WHITE,YEL][k],11)
        sub=s["sub"] if mode=="reel" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",108,M),YEL,9)
        t(d,(cx,1115),"저장해두고 한파 때 꺼내보기",fit("저장해두고 한파 때 꺼내보기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"자세한 자격은 공식 공고 확인",font("Bold",36),MINT,4)
    else:
        d.ellipse([490,735,590,835],fill=YEL); t(d,(cx,783),str(i),font("Black",60),(30,20,60))
        t(d,(cx,890),s["hook"],fit(s["hook"],"Black",50,M),MINT,6); t(d,(cx,985),s["title"],fit(s["title"],"Black",104,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1095+80*k),l,fit(l,"Black",52,M),WHITE,6)
    return img.convert("RGB")
for i in range(len(S)):
    feed(i).save(f"{out}/feed/{i+1:02d}.jpg",quality=92); tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
