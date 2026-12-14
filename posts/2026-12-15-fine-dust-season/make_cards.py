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
 dict(label="01",title=["5등급 차량","평일 운행제한"],rows=[("지역","서울 전역"),("시간","평일 오전 6시 ~ 오후 9시"),("대상","저공해 조치 안 한 배출가스 5등급 차량"),("과태료","위반 시 1일 1회 10만 원"),("제외","저감장치 부착 등 법령상 제외 차량")],
      hook="평일 낮엔 운행 주의",reel=["평일 06~21시 · 서울 전역","위반 시 하루 10만 원"]),
 dict(label="02",title=["내 차도 5등급?","먼저 조회하기"],rows=[("등급 조회","자동차배출가스 종합전산시스템 · 1833-7435"),("주차","서울 시영주차장 99곳 5등급 주차요금 50% 할증"),("할증 제외","저공해 조치·국가유공자·장애인 차량 등")],
      hook="주차요금도 50% 할증",reel=["시영주차장 99곳 50% 할증","등급 조회 1833-7435"]),
 dict(label="03",title=["지하철역","공기질도 점검"],rows=[("지하철역","미세먼지 높은 36곳 서울시·자치구 합동 점검"),("실내","다중이용시설 900곳 실내공기질 점검"),("포함","지하철역·어린이·노인 이용시설 등"),("확인","서울시 대기환경정보 · 에어코리아")],
      hook="실내 공기도 챙긴다",reel=["지하철역 36곳 합동 점검","다중이용시설 900곳"]),
 dict(label="04",title=["가스 덜 쓰면","에코마일리지"],rows=[("대상","도시가스 개별난방 가구 세대원"),("조건","전년 같은 달보다 사용량 절감 (요금 기준 아님)"),("혜택","매월 1,000명 추첨 · 1,000 에코마일리지"),("인증","다음 달 고지서·가스앱 사용량 캡처 제출 (2027.1~4월)"),("문의","서울시 대기정책과 02-2133-3635")],
      hook="난방 절감 시민 이벤트",reel=["매월 1,000명 추첨","1,000 에코마일리지"]),
 dict(kind="end",label="SAVE",title=["차 있는 친구","꼭 알려주기"],rows=[("기간","2026.12.1 ~ 2027.3.31"),("운행제한","5등급 평일 06~21시 · 1일 10만 원"),("주차","시영주차장 99곳 50% 할증"),("문의","다산콜센터 120 · 공식 공고 확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["평일 아침 6시부터","과태료 10만 원?"],label="서울 전역 · 생활정보",
            sub=["제8차 미세먼지 계절관리제 · 2026.12.1~2027.3.31","5등급 차 운전자·가족이라면 꼭 확인"],credit=cred(0),page=pg)
    else:
        im=editorial_slide(CRED[i]["file"],s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 차 있는 친구 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 차 있는 친구 태그!"]),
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
        t(d,(cx,790),"미세먼지 계절관리제 · 5등급 차",fit("미세먼지 계절관리제 · 5등급 차","Black",50,M),MINT,5)
        for k,l in enumerate(["평일 6~21시","과태료 10만 원"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="서울 전역 · 2027.3.31까지" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"차 있는 친구 태그하기",fit("차 있는 친구 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"서울시 공식 발표 기준 · 방문 전 재확인",fit("서울시 공식 발표 기준 · 방문 전 재확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        t(d,(cx,1040),s["title"][0],fit(s["title"][0],"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
