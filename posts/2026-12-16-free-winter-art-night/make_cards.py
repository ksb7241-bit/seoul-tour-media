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
 dict(label="01",title=["요모조모 이슬기","서울시립미술관"],rows=[("기간","2026.11.26 ~ 2027.2.28"),("장소","서소문본관 1층 · 중구 덕수궁길 61"),("시간","화~목 10~20시 · 금 ~21시 · 주말 10~18시"),("요금","무료 · 예약 없이 관람"),("포인트","작품 70여 점 · 지름 11m '느린 물'")],
      hook="국공립미술관 첫 개인전",reel=["예약 없이 무료 · 2.28까지","지름 11m '느린 물'"]),
 dict(label="02",title=["에퀴녹스: 추분_춘분","서울공예박물관"],rows=[("기간","2026.9.22 ~ 2027.3.7"),("장소","전시1동 3층 · 종로구 율곡로3길 4"),("시간","화~일 10:00~18:00 · 월 휴관"),("요금","무료 · 사전예약 없이 자유관람"),("가는 길","안국역 1번 출구에서 137m")],
      hook="디자이너 장응복 개인전",reel=["무료 · 3.7까지","안국역 1번 출구 137m"]),
 dict(label="03",title=["시청 하늘전망대","밤 9시까지 연장"],rows=[("기간","2026.12.11 ~ 2027.2.9"),("월~목","07:30 ~ 21:00"),("금·토","09:00 ~ 22:00"),("일","10:00 ~ 21:00 · 이번 겨울 새로 개방"),("12/24·31","자정까지 (12/25는 22시)")],
      hook="무료 야경 명소",reel=["무료 · 예약 없이","12/24·31은 자정까지"]),
 dict(label="04",title=["퇴근 후 0원 코스","미술관 → 전망대"],rows=[("1","서울시립미술관 (화~목 20시·금 21시까지)"),("2","시청 하늘전망대 (월~목 21시·금 22시까지)"),("입구","시청 본관 1층 로봇카페 옆 전용 엘리베이터"),("뷰","덕수궁·성공회 서울주교좌성당"),("요금","둘 다 무료 · 예약 없이")],
      hook="평일 저녁 데이트",reel=["미술관 보고 야경까지","둘 다 무료"]),
 dict(kind="end",label="SAVE",title=["0원 겨울 데이트","저장해 두기"],rows=[("휴관","미술관·박물관 매주 월요일"),("미술관","서울시립미술관 sema.seoul.go.kr"),("박물관","서울공예박물관 02-6450-7000"),("전망대","서울시청 본관 서측 8·9층")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["예약 없이 0원","겨울 전시·야경 3곳"],label="시청 · 안국 · 무료 혜택",
            sub=["서울시립미술관 · 서울공예박물관 · 시청 하늘전망대","퇴근 후 밤 9시까지 무료로"],credit=cred(0),page=pg)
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
        t(d,(cx,790),"예약 없이 0원 · 올겨울",fit("예약 없이 0원 · 올겨울","Black",50,M),MINT,5)
        for k,l in enumerate(["0원 겨울 데이트","전시·야경 3곳"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="미술관·공예박물관·하늘전망대" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"공식 발표 기준 · 방문 전 재확인",fit("공식 발표 기준 · 방문 전 재확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=" ".join(s["title"]); t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
