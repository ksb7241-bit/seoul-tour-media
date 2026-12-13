import os, sys, json
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
LBL="서울빛초롱축제 이전 행사 자료사진"
S=[
 dict(kind="cover",title=["청계천이","52일간","빛 터널로"],sub="서울빛초롱축제 12/11~1/31 · 매일 18~23시 · 무료",foot="옆으로 넘겨보기"),
 dict(title="기본 정보 한 장 정리",hook="예약 없이 그냥 걸어가면 끝",rows=[("기간","12/11(금) ~ 2027.1/31(일), 52일"),("점등","매일 18:00~23:00"),("요금","무료"),("구간","청계광장 ~ 삼일교 (4개 구역)")],reel=["12/11~1/31 · 매일 18~23시","입장 무료 · 청계광장~삼일교"]),
 dict(title="1구역 '한양서곡'",hook="청계광장 ~ 광통교",rows=[("궁중","경복궁 근정전 대형 LED 궁중 연희"),("영상","산책로 벽면 100m 미디어월"),("한지","한지 등으로 만든 인물 조형물")],reel=["근정전 LED 궁중 연희","100m 미디어월"]),
 dict(title="2구역 '아날로그 랩소디'",hook="광통교 ~ 광교",rows=[("추억","한지로 만든 옛 브라운관 TV"),("화면","130인치 LED로 옛 TV 명장면"),("포인트","부모님과 같이 가면 반응 최고")],reel=["한지 브라운관 TV","옛 TV 명장면 상영"]),
 dict(title="3구역 '네온 소나타'",hook="광교 ~ 장통교",rows=[("인생샷","100m 빛 터널 '마이 소울 로드'"),("서울","시청·DDP·한강버스·해치"),("네온","K-POP·야장·등산 서울 일상")],reel=["100m 빛 터널","'마이 소울 로드'"]),
 dict(title="4구역 '빛의 환상곡'",hook="장통교 ~ 삼일교",rows=[("성","삼일교 위 '판타지아 캐슬'"),("다리 밑","'미래의 빛' 별빛 우주 공간"),("마무리","마지막 구역까지 꼭 걷기")],reel=["삼일교 '판타지아 캐슬'","다리 밑 별빛 우주"]),
 dict(title="캐릭터 찾기 + 꿀팁",hook="아이랑 가도, 데이트로 가도",rows=[("포켓몬","포켓몬 300여 마리 '포켓몬 트리 빌리지'"),("콜라보","쿠키런·바나나맛우유·화천 얼곰이"),("평일","주말·개막 직후보다 평일 저녁이 여유"),("준비","물길 옆 바람 강해요, 장갑·목도리")],reel=["포켓몬 트리 빌리지·쿠키런","평일 저녁이 덜 붐벼요"]),
 dict(kind="end",title=["연말 데이트","여기로 확정!"],lines=["같이 걸을 사람 태그하기","저장해두고 퇴근길에 꺼내 보기","서울 겨울 놀거리는 @seoul_tour_"],foot="한국관광공사·서울시/서울관광재단 발표 기준 · 현장 따라 바뀔 수 있음 · 사진은 이전 축제 자료사진"),
]
def t(d,xy,s,f,fill,stroke=0,anchor="mm"): d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor=anchor)
def fit(s,w,z,m):
    while z>14 and font(w,z).getlength(s)>m: z-=2
    return font(w,z)
def crop(c,W,H):
    im=Image.open(c["file"]).convert("RGB"); sc=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*sc)+1,int(im.height*sc)+1),Image.LANCZOS)
    l=int((im.width-W)*c.get("cx",.5)); u=(im.height-H)//2
    return im.crop((l,u,l+W,u+H))
def bg(W,H,i,dark):
    return Image.alpha_composite(crop(CRED[i],W,H).convert("RGBA"),Image.new("RGBA",(W,H),(8,6,28,dark)))
def cred(i):
    y=CRED[i]["title"]
    return f"사진: {CRED[i]['artist']} / Wikimedia Commons ({CRED[i]['lic']}) · {LBL}"
def rowsbox(img,rows,top,bottom,lab_w=170):
    ov=Image.new("RGBA",img.size); ImageDraw.Draw(ov).rounded_rectangle([80,top,1000,bottom],40,fill=(10,8,30,185),outline=(255,255,255,110),width=3)
    img.alpha_composite(ov);d=ImageDraw.Draw(img); n=len(rows); step=(bottom-top-60)/n
    for k,(a,b) in enumerate(rows):
        y=top+30+step*(k+.5)
        if a: t(d,(120,y),a,fit(a,"Black",34,lab_w),PINK,0,"lm")
        t(d,(120+lab_w+20,y),b,fit(b,"Bold",44 if n<5 else 40,880-lab_w-40),WHITE,0,"lm")
    return d
def feed(i):
    s=S[i];W,H=1080,1350;img=bg(W,H,i,85);d=ImageDraw.Draw(img);cx=540
    t(d,(cx,70),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2); t(d,(1020,70),f"{i+1}/{len(S)}",font("Bold",28),WHITE,2,"rm")
    if s.get("kind")=="cover":
        d.rounded_rectangle([370,190,710,262],36,fill=PINK); t(d,(cx,224),"저장 필수",font("Black",38),WHITE)
        for k,l in enumerate(s["title"]): t(d,(cx,420+180*k),l,fit(l,"Black",160,960),YEL if k<2 else WHITE,10)
        t(d,(cx,1030),s["sub"],fit(s["sub"],"Bold",46,980),WHITE,5); t(d,(cx,1220),s["foot"],font("Bold",42),MINT,4)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,330+145*k),l,fit(l,"Black",120,960),YEL,9)
        for k,l in enumerate(s["lines"]):
            y=700+140*k; d.rounded_rectangle([110,y-52,970,y+52],52,fill=(255,255,255)); t(d,(cx,y),l,fit(l,"Black",46,800),NAVY)
        t(d,(cx,1220),s["foot"],fit(s["foot"],"Bold",30,980),WHITE,3)
    else:
        d.ellipse([482,150,598,266],fill=YEL); t(d,(cx,206),str(i),font("Black",70),NAVY)
        t(d,(cx,345),s["hook"],fit(s["hook"],"Bold",48,940),MINT,5); t(d,(cx,450),s["title"],fit(s["title"],"Black",100,980),YEL,9)
        d=rowsbox(img,s["rows"],560,1150 if len(s["rows"])<4 else 1170, 170)
        t(d,(cx,1245),"저장하고 같이 갈 사람 태그!",font("Bold",38),WHITE,4)
    t(d,(cx,1322),cred(i),fit(cred(i),"Regular",20,1040),WHITE,2); return img.convert("RGB")
def tall(i,mode="reel"):
    s=S[i];W,H=1080,1920;img=bg(W,H,i,105);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(i),fit(cred(i),"Regular",20,1000),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"서울빛초롱축제 2026",font("Black",50),MINT,5)
        for k,l in enumerate(["청계천이","빛 터널로"]): t(d,(cx,910+165*k),l,fit(l,"Black",150,M),[WHITE,YEL][k],11)
        sub="12/11~1/31 · 매일 18~23시 · 무료" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 걸을 사람 태그하기",fit("같이 걸을 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"사진은 이전 축제 자료사진",font("Bold",36),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6); t(d,(cx,1040),s["title"],fit(s["title"],"Black",100,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(len(S)):
    feed(i).save(f"{out}/feed/{i+1:02d}.jpg",quality=92); tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
