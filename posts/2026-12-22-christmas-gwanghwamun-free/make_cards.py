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
 dict(label="01",title=["세종문화회관","커튼콜 가든"],rows=[("요금","입장 무료 · 예약 없이"),("시간","매일 11:00~21:00 (휴일 없음)"),("장소","세종문화회관 뒤뜰 '예술의정원'"),("포인트","높이 5m 초대형 산타 포토존"),("먹거리","붕어빵·호떡·군고구마·뱅쇼 (별도 구매)")],
      hook="5m 산타랑 크리스마스 사진",reel=["입장 무료 · 매일 11~21시","~2027.1.3 · 광화문역 8번 출구"]),
 dict(label="02",title=["광화문","미디어파사드"],rows=[("요금","무료"),("시간","매일 18:00부터 정각·30분마다"),("횟수","하루 10회 · 마지막 22:30"),("기간","~2027. 1. 3."),("장소","광화문 지붕·성문 (광화문광장)")],
      hook="해 지면 광화문이 스크린",reel=["무료 · 18시부터 30분마다","마지막 회차 22:30"]),
 dict(label="03",title=["서울시청","하늘전망대 야경"],rows=[("요금","무료 · 예약 없이"),("이브","12/24(목) 자정까지 연장"),("당일","12/25(금) 22:00까지"),("주말","토 09:00~22:00 · 일 10:00~21:00"),("입구","본관 1층 로봇카페 옆 전용 엘리베이터")],
      hook="이브엔 자정까지 열어요",reel=["무료 · 12/24 자정까지","12/25 밤 10시까지"]),
 dict(label="04",title=["서울광장","스케이트장"],rows=[("요금","1시간 1,000원 · 장비 대여 포함"),("이브","12/24(목) 다음 날 01:00까지"),("당일","12/25(금) 10:00~다음 날 00:30"),("예약","회차당 온라인 300·현장 300명"),("장소","서울광장 · 시청역 5번 출구")],
      hook="천 원으로 크리스마스 마무리",reel=["1시간 1,000원 · 장비 포함","12/25 밤 12시 반까지"]),
 dict(kind="end",label="SAVE",title=["크리스마스 코스","이 순서로 걸어요"],rows=[("오후","커튼콜 가든 산타 포토존"),("18:00~","광화문 미디어파사드"),("밤","시청 하늘전망대 야경"),("마무리","서울광장 스케이트 천 원")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["크리스마스에 0원,","광화문~시청 코스"],label="광화문·시청 · 크리스마스",
            sub=["산타 포토존 · 미디어파사드 · 하늘전망대 · 천 원 스케이트","12/24 이브·12/25 당일 시간까지 정리"],credit=cred(0),page=pg)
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
        t(d,(cx,790),"크리스마스 이브·당일",fit("크리스마스 이브·당일","Black",50,M),MINT,5)
        for k,l in enumerate(["크리스마스 0원","광화문~시청 코스"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="시간표까지 저장 필수" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 걸을 사람 태그하기",fit("같이 걸을 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"서울시 공식 안내 기준 · 방문 전 재확인",fit("서울시 공식 안내 기준 · 방문 전 재확인","Bold",36,M),MINT,4)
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
