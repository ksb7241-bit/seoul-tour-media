import sys, json, re
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; C={c["key"]:c for c in json.load(open(out+"/photo_credits.json"))}
def credp(k): return f"사진: {C[k]['artist']} / Wikimedia Commons ({C[k]['lic']}) · {C[k]['year']} 자료사진"
S=[
 dict(kind="cover",ph="a",fx=0.6),
 dict(ph="c",fx=0.5,label="01 기본 정보",title=["서울 온 아이스","2월 9일까지"],
      rows=[("기간","2026. 12. 18.(금) ~ 2027. 2. 9.(화) · 54일간"),("시간","일~목 10:00~21:30 · 금·토 ~다음날 00:30"),("요금","1시간 1,000원 (스케이트화·헬멧·무릎보호대 포함)"),("대상","2020년생 이전 출생자 · 180mm부터 대여")],
      hook="올해도 1,000원 그대로",state="2월 9일까지",reel=["1시간 1,000원","장비 대여까지 포함"]),
 dict(ph="d",fx=0.5,label="02 예매",title=["회차당 600명","예매 꿀팁"],
      rows=[("정원","회차당 600명 (온라인 300 · 현장 300)"),("온라인","네이버 예매 · 매주 월요일 10시에 다음 주 오픈"),("현장","매표소 발권 · 회차 시작 전까지 취소 가능"),("매진","온라인 매진이면 현장 잔여분 구매")],
      hook="헛걸음 안 하려면",state="매주 월 10시",reel=["네이버 예매 매주 월 10시","현장 300명분도 있어요"]),
 dict(ph="b",fx=1.0,label="03 즐길 거리",title=["안 타도 즐기는","링크 밖 놀거리"],
      rows=[("딸기","딸기 아이스마켓 11~21시 · 1/2까지 충남 공주 딸기"),("간식","매점·카페 유자라떼·화이트 초코·식혜"),("굿즈","해치 굿즈샵 60여 종 · 캡슐뽑기 · 포토존"),("이용","부대시설은 이용권 없이도 이용 가능")],
      hook="스케이트 못 타도 OK",state="이용권 없이",reel=["딸기 아이스마켓","해치 굿즈샵 · 포토존"]),
 dict(ph="a",fx=0.25,label="04 12월 31일",title=["빙판 위에서","새해 카운트다운"],
      rows=[("연장","12월 31일은 다음날 01:00까지 운영"),("영상","보신각·광화문광장·DDP와 카운트다운 동시 송출"),("공연","오후 5시부터 마술 공연·바이올린·기타 연주"),("사연","'SSUL ON ICE' 사연 LED 전광판 송출")],
      hook="연말 데이트 코스",state="12. 31.",reel=["31일은 새벽 1시까지","카운트다운 영상 송출"]),
 dict(kind="end",ph="c",fx=0.6,label="SAVE",title=["같이 탈 친구","태그해 주세요"],
      rows=[("교통","1·2호선 시청역 5번 출구"),("문의","다산콜센터 02-120 · seoulskate.kr"),("체크","야외 시설이라 날씨·미세먼지에 따라 운영 변동"),("기준","서울시 미디어허브(12월) · 방문 전 재확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["단돈 1,000원에","서울광장 스케이트"],label="시청 · 서울 겨울 놀거리",
            sub=["서울광장 스케이트장 서울 온 아이스","2026. 12. 18. ~ 2027. 2. 9. · 1시간 1,000원"],credit=credp(s["ph"]),page=pg,fx=s["fx"])
    else:
        rows=[(k,re.sub(r"(\d)원",lambda m:m.group(1)+"\u200b원",v)) for k,v in s["rows"]]
        im=editorial_slide(ph,s["title"],label=s["label"],rows=rows,
            sub=(["저장하고 같이 갈 친구 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 같이 갈 친구 태그!"]),
            credit=credp(s["ph"]),page=pg,dark=True,fx=s["fx"],fy=s.get("fy",0.5))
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
    c=credp(s["ph"])
    t(d,(cx,150),c,fit(c,"Regular",24,800),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"시청 · 서울 겨울 놀거리",fit("시청 · 서울 겨울 놀거리","Black",50,M),MINT,5)
        for k,l in enumerate(["단돈 천원","서울광장 스케이트"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="서울 온 아이스 · 2. 9.까지" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"저장하고 팔로우 @seoul_tour_",fit("저장하고 팔로우 @seoul_tour_","Black",50,M),WHITE,6)
        t(d,(cx,1190),"예매는 매주 월요일 10시",fit("예매는 매주 월요일 10시","Bold",36,M),MINT,4)
    else:
        d.rounded_rectangle([340,800,740,880],radius=40,fill=MINT); t(d,(cx,840),s["state"],fit(s["state"],"Black",44,370),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=s["title"][0]+(" "+s["title"][1] if len(s["title"][0]+s["title"][1])<=9 else "")
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
