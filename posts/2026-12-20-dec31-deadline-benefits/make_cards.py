import sys, json
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
def cred(i): c=CRED[i]; return f"사진: {c['artist']} / Wikimedia Commons ({c['lic']}) · {c['place']} 자료사진"
S=[
 dict(kind="cover"),
 dict(label="01",title=["문화누리카드","남은 잔액 확인"],rows=[("기한","2026. 12. 31.(목)까지 사용"),("지원","1인 연 15만 원 (+생애주기 1만 원)"),("대상","기초생활수급자·차상위 (6세 이상)"),("사용처","공연·전시·책·여행·체육"),("잔액","mnuri.kr · 1544-3412")],
      hook="올해 지원금은 올해 안에",reel=["12월 31일(목)까지 사용","잔액 mnuri.kr · 1544-3412"]),
 dict(label="02",title=["고향사랑기부","올해 세액공제 막차"],rows=[("공제","10만 원까지 전액 세액공제"),("구간","10만~20만 원 44% 공제"),("혜택","기부액 30% 이내 답례품"),("조건","내 주소지 외 지자체에만"),("방법","고향사랑e음 · 농협 창구")],
      hook="10만 원 내고 10만 원 공제",reel=["10만 원까지 전액 세액공제","+ 답례품 (기부액 30% 이내)"]),
 dict(label="03",title=["자동차세 2기분","12월 31일 납부 마감"],rows=[("기한","2026. 12. 16.(수) ~ 12. 31.(목)"),("대상","12. 1. 기준 서울 등록 차량 소유자"),("납부","STAX 앱 · 서울시 ETAX"),("간편","카카오페이 · 네이버페이 등"),("ARS","1599-3900")],
      hook="서울 149만 건 고지",reel=["12월 16일 ~ 31일(목)","STAX 앱 · ARS 1599-3900"]),
 dict(label="04",title=["에너지바우처","신청 12월 31일 마감"],rows=[("대상","수급 세대 중 노인·영유아·장애인 등"),("금액","1인 295,200원 ~ 4인+ 701,300원"),("신청","동주민센터 방문 · 복지로"),("사용","2027. 5. 31.까지"),("문의","1600-3190")],
      hook="난방비 지원, 신청해야 받아요",reel=["신청 12월 31일 마감","동주민센터 · 복지로"]),
 dict(kind="end",label="SAVE",title=["12월 31일","지나면 못 받아요"],rows=[("01","문화누리카드 잔액 쓰기"),("02","고향사랑기부 세액공제"),("03","자동차세 2기분 납부"),("04","에너지바우처 신청")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["12월 31일 지나면","사라지는 돈 4"],label="연말 마감 · 저장 필수",
            sub=["문화누리카드 · 고향사랑기부 · 자동차세 · 에너지바우처","2026년 공식 안내 기준 정리"],credit=cred(0),page=pg)
    else:
        im=editorial_slide(CRED[i]["file"],s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 챙겨야 할 사람 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 챙겨야 할 사람 태그!"]),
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
        t(d,(cx,790),"연말 마감 체크리스트",fit("연말 마감 체크리스트","Black",50,M),MINT,5)
        for k,l in enumerate(["12월 31일 지나면","사라지는 돈 4"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="저장하고 하나씩 체크" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"챙겨야 할 사람 태그하기",fit("챙겨야 할 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"공식 안내 기준 · 자격은 공고 확인",fit("공식 안내 기준 · 자격은 공고 확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=" ".join(s["title"]) if len(" ".join(s["title"]))<=12 else s["title"][0]
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
