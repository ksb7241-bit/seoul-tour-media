import sys, json
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; C={c["key"]:c for c in json.load(open(out+"/photo_credits.json"))}
def cred(k):
    c=C[k]; return f"사진: {c['artist']} / Wikimedia Commons ({c['lic']}) · 자료사진"
S=[
 dict(kind="cover",ph="b22907",fx=0.6),
 dict(ph="sinseol",fx=0.5,label="01 따릉이",title=["30일권","7천 원 → 3천 원"],
      rows=[("가격","30일 정기권(2시간권) 7,000원 → 3,000원"),("할인","약 57% · 12. 21.(월)부터"),("대상","기후동행패스 이용 서울시민"),("이용","서울 전역 따릉이 대여소")],
      hook="기후동행패스 쓰면",state="57% 할인",reel=["30일 정기권(2시간권)","7,000원 → 3,000원"]),
 dict(ph="station",fx=0.5,fy=0.45,label="02 사는 법",title=["티머니GO 앱에서","바로 결제"],
      rows=[("1단계","'티머니GO' 앱 가입"),("2단계","기후동행패스 등록·이용 여부 확인"),("3단계","결제하면 끝"),("조건","첫 달은 그냥 할인 · 다음 달부터 대중교통 월 15회↑"),("환불","사용 전이면 구매 후 7일 안 전액")],
      hook="구매는 이렇게",state="티머니GO",reel=["앱 가입 → 패스 확인 → 결제","다음 달부터 대중교통 월 15회↑"]),
 dict(ph="line4",fx=0.45,label="03 제대군인",title=["군필이면","청년 할인 만 42세까지"],
      rows=[("시작","2027. 1. 1.부터"),("나이","복무 1년 미만 만 40세 · 1~2년 만 41세 · 2년↑ 만 42세"),("정률형","환급률 20% → 30%"),("정액형","일반형 +7,000원 · 플러스형 +10,000원 더 환급"),("신청","12. 21.부터 모두의카드 앱·누리집 '제대군인 혜택 신청'")],
      hook="교통비 환급 늘어나요",state="1월 1일부터",reel=["환급률 20% → 30%","복무기간 따라 만 40~42세"]),
 dict(ph="b640",fx=0.55,label="04 청소년",title=["청소년 단기권","충전 오늘까지"],
      rows=[("종료","기후동행카드 청소년 단기권"),("충전","12. 25.(금) 오늘까지"),("이용","12. 31.(목)까지"),("대신","모두의카드 12. 1.부터 만 13세 이상 가입"),("환급","서울 13~18세 정률형 20%")],
      hook="중·고등학생 주목",state="오늘 마감",reel=["충전 12.25 · 이용 12.31까지","모두의카드로 갈아타기"]),
 dict(kind="end",ph="b31590",fx=0.5,label="SAVE",title=["따릉이 타는 친구","태그해 주세요"],
      rows=[("패스","기후동행패스 = 모두의카드 + 서울 특화 혜택"),("관광객","1·2·3·5·7일 단기권은 내년에도 운영"),("판매처","따릉이 앱 등으로 늘릴 예정"),("기준","서울시 발표(12. 16.) · 공식 안내 재확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["따릉이 한 달","3천 원 됐다"],label="서울 · 기후동행패스 혜택 확대",
            sub=["30일권 7,000원 → 3,000원 · 12. 21.부터","군필 청년 교통비 환급도 1. 1.부터 더 커져요"],credit=cred(s["ph"]),page=pg,fx=s["fx"])
    else:
        import re as _re
        rows=[(k,_re.sub(r"(\d)원",lambda m:m.group(1)+"\u200b원",v)) for k,v in s["rows"]]
        im=editorial_slide(ph,s["title"],label=s["label"],rows=rows,
            sub=(["저장하고 같이 탈 친구 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 같이 탈 친구 태그!"]),
            credit=cred(s["ph"]),page=pg,dark=True,fx=s["fx"],fy=s.get("fy",0.5))
    im.convert("RGB").save(f"{out}/feed/{i+1:02d}.jpg",quality=92)
def t(d,xy,s,f,fill,stroke=0,anchor="mm"): d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor=anchor)
def fit(s,w,z,m):
    while z>14 and font(w,z).getlength(s)>m: z-=2
    return font(w,z)
def bg(W,H,s,dark):
    im=Image.open(C[s["ph"]]["file"]).convert("RGB"); sc=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*sc)+1,int(im.height*sc)+1),Image.LANCZOS)
    l=int(min(max(im.width*s["fx"]-W/2,0),im.width-W)); u=(im.height-H)//2; im=im.crop((l,u,l+W,u+H))
    return Image.alpha_composite(im.convert("RGBA"),Image.new("RGBA",(W,H),(8,6,28,dark)))
def tall(i,mode="reel"):
    s=S[i];W,H=1080,1920;img=bg(W,H,s,130);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(s["ph"]),fit(cred(s["ph"]),"Regular",22,800),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"서울 기후동행패스 혜택 확대",fit("서울 기후동행패스 혜택 확대","Black",50,M),MINT,5)
        for k,l in enumerate(["따릉이 한 달","3천 원 됐다"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="30일권 7,000원 → 3,000원" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"저장하고 팔로우 @seoul_tour_",fit("저장하고 팔로우 @seoul_tour_","Black",50,M),WHITE,6)
        t(d,(cx,1190),"서울시 발표 기준 · 공식 안내 재확인",fit("서울시 발표 기준 · 공식 안내 재확인","Bold",36,M),MINT,4)
    else:
        d.rounded_rectangle([360,800,720,880],radius=40,fill=MINT); t(d,(cx,840),s["state"],fit(s["state"],"Black",44,330),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=s["title"][-1] if i==1 else s["title"][0]
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
