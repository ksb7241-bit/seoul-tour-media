import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
LBL=["세종문화회관(아뜰리에 광화) 자료사진","세종문화회관(아뜰리에 광화) 자료사진","노들섬·한강대교 자료사진","서울로 7017 야경 자료사진","세종문화회관(아뜰리에 광화) 자료사진","서울로 7017 야경 자료사진"]
S=[
 dict(kind="cover",tag="저장 필수 📌",title=["겨울밤","미디어아트","산책 코스"],sub="광화문 말고 여기도! 서울 밤을 물들이는 빛 전시",foot="옆으로 넘겨보기"),
 dict(title="아뜰리에 광화",hook="세종문화회관 외벽이 캔버스로",rows=[("기간","2026.12.1 ~ 2027.3.19"),("시간","매일 18:00 ~ 23:00"),("장소","세종문화회관 외벽 (세종대로 175)"),("교통","광화문역 9번 출구 도보 2분")],reel=["세종문화회관 외벽 · 18~23시","~ 2027.3.19 · 광화문역 9번"]),
 dict(title="아뜰리에 노들",hook="한강대교 아래 '공명하는 도시'",rows=[("기간","2026.12.1 ~ 2027.2.28"),("시간","매일 18:00 ~ 23:00"),("장소","노들섬 남단 한강대교 하부"),("교통","노들역 3번 출구 도보 10분")],reel=["노들섬 남단 한강대교 하부","18~23시 · ~ 2027.2.28"]),
 dict(title="서울로 밤 산책",hook="서울역 옆 '서울로 미디어캔버스'까지",rows=[("작품","'서울, 추억' 애니메이션 6점 등"),("기간","2026.12.1 ~ 2027.2.28 · 18~23시"),("화면","우리은행 중림동금융센터 상층부"),("교통","서울역 2번 출구 도보 5분")],reel=["서울로 7017 따라 미디어캔버스","18~23시 · 서울역 2번 출구"]),
 dict(title="가기 전 꿀팁",hook="지금 가면 특별전까지 한 번에",rows=[("특별전","~ 2027.1.10 서울라이트 연계 45점"),("가이드","현장 QR로 '해치' 오디오 가이드"),("더 보기","해치마당 미디어월 · 오간수교"),("코스","광화 → 해치마당 → 서울로")],reel=["~ 1.10 서울라이트 연계 특별전","현장 QR로 해치 오디오 가이드"]),
 dict(kind="end",title=["누구랑","보러 갈 거야?"],lines=["같이 갈 사람 태그하기","저장해두고 밤 산책 코스로","서울 소식은 @seoul_tour_"],foot="서울시 공식 발표(11.30·12.7) 기준 · 사진은 장소 자료사진"),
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
        t(d,(cx,790),"광화문 말고 여기도!",font("Black",50),MINT,5)
        for k,l in enumerate(["겨울밤","미디어아트"]): t(d,(cx,910+165*k),l,fit(l,"Black",155,M),[WHITE,YEL][k],11)
        sub="서울 밤 산책 코스 3곳" if mode!="story" else "프로필에서 새 게시물 확인하기"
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
