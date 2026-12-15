import sys, json
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
def art(c): return c["artist"].replace("User:","")
def cred(i): c=CRED[i]; return f"사진: {art(c)} / Wikimedia Commons ({c['lic']}) · {c['place']} 자료사진"
S=[
 dict(kind="cover"),
 dict(label="01",title=["금·토는","밤 12시 반까지"],rows=[("기간","2026.12.18(금) ~ 2027.2.9(화) · 54일"),("일~목","10:00 ~ 21:30"),("금·토","10:00 ~ 다음 날 00:30"),("12/24·31","10:00 ~ 다음 날 01:00"),("포인트","금 3시간·토 1시간 30분 연장")],
      hook="올해 운영 시간",reel=["12.18(금) ~ 2.9(화)","금·토 밤 00:30까지"]),
 dict(label="02",title=["1시간 1,000원","장비 대여 포함"],rows=[("요금","1인 1시간 1,000원"),("포함","스케이트화·헬멧·무릎보호대"),("개장일","12/18(금) 무료"),("할인","다자녀 등 할인"),("대상","2020년생 이전 출생 · 180mm부터 대여")],
      hook="2004년 첫 개장 때 그 가격",reel=["스케이트화·헬멧·무릎보호대","개장일 12/18 무료"]),
 dict(label="03",title=["예약은","매주 월요일 10시"],rows=[("인원","회차당 600명"),("나눔","온라인 300명 · 현장 300명"),("온라인","매주 월 10시 다음 주 이용분 오픈"),("예약처","네이버 예약"),("외국인","여권 본인인증으로 사전 예약")],
      hook="온라인 300 + 현장 300",reel=["매주 월 오전 10시","다음 주 이용분 오픈"]),
 dict(label="04",title=["성탄전야·송년제야","새벽 1시까지"],rows=[("12/24","성탄전야 다음 날 01:00까지"),("12/31","송년제야 다음 날 01:00까지"),("행사","성탄전야·송년제야·설 연휴 문화행사"),("팁","새해 카운트다운은 빙판 위에서")],
      hook="연말 밤 스케이트",reel=["12/24·12/31","다음 날 새벽 1시까지"]),
 dict(label="05",title=["타고 나서","딸기·해치 굿즈"],rows=[("마켓","서로장터 '딸기 아이스마켓'"),("굿즈","해치 굿즈숍 · 올해 처음"),("카페","서울배달+땡겨요 사전 주문·결제"),("테마","해치 허그(HECHI HUG)")],
      hook="올해 새로 생긴 것",reel=["딸기 아이스마켓","해치 굿즈숍 첫 운영"]),
 dict(kind="end",label="SAVE",title=["천 원 겨울 데이트","저장해 두기"],rows=[("장소","서울광장 · 시청역 5번 출구"),("휴장","비·폭설·강풍, 미세먼지 비상저감조치 때"),("안전","간호사·구급차 상시 배치"),("문의","다산콜센터 02-120 · @seoul_on_ice")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["천 원에 장비까지","서울광장 스케이트장"],label="시청 · 놀거리",
            sub=["2026.12.18(금) ~ 2027.2.9(화) · 54일간","1시간 1,000원 · 금·토 밤 00:30까지"],credit=cred(0),page=pg)
    else:
        im=editorial_slide(CRED[i]["file"],s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 같이 갈 사람 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 같이 갈 사람 태그!"]),
            credit=cred(i),page=pg,dark=True)
    im.convert("RGB").save(f"{out}/feed/{i+1:02d}.jpg",quality=92)
def t(d,xy,s,f,fill,stroke=0,anchor="mm"): d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor=anchor)
def fit(s,w,z,m):
    while z>14 and font(w,z).getlength(s)>m: z-=2
    return font(w,z)
def bg(W,H,i,dark):
    im=Image.open(CRED[i]["file"]).convert("RGB"); sc=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*sc)+1,int(im.height*sc)+1),Image.LANCZOS)
    l=(im.width-W)//2; u=(im.height-H)//2; im=im.crop((l,u,l+W,u+H))
    return Image.alpha_composite(im.convert("RGBA"),Image.new("RGBA",(W,H),(8,6,28,dark)))
def tall(i,mode="reel"):
    s=S[i];W,H=1080,1920;img=bg(W,H,i,120);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(i),fit(cred(i),"Regular",22,800),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"12.18(금) 개장 · 54일간",fit("12.18(금) 개장 · 54일간","Black",50,M),MINT,5)
        for k,l in enumerate(["천 원에 장비까지","서울광장 스케이트장"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="1시간 1,000원 · 시청역 5번 출구" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"서울시 공식 발표 기준 · 방문 전 재확인",fit("서울시 공식 발표 기준 · 방문 전 재확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=" ".join(s["title"]); t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
