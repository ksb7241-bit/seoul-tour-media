import sys, json
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; C={c["key"]:c for c in json.load(open(out+"/photo_credits.json"))}
def cred(k): c=C[k]; return f"사진: {c['artist']} / Wikimedia Commons ({c['lic']}) · 자료사진"
S=[
 dict(kind="cover",ph="newyear",fx=0.62),
 dict(ph="groupef",fx=0.72,label="01 시간표",title=["밤 11시 54분","석촌호수에서 시작"],rows=[("23:00","유튜브 '롯데월드몰' 채널 생중계 시작"),("23:54","석촌호수 동호 송년 불꽃쇼"),("자정","60초 카운트다운 → 메인 불꽃쇼"),("피날레","새해 피날레까지 전체 약 16분"),("XR","자정, 타워 옆 밤하늘에 신년 인사")],
      hook="12월 31일 밤 잠실",state="23:54 시작",reel=["석촌호수 송년 불꽃 → 60초 카운트다운","메인 불꽃 · 새해 피날레 약 16분"]),
 dict(ph="newyear",fx=0.4,label="02 규모",title=["555m 타워가","통째로 불꽃"],rows=[("불꽃","총 2만8000발"),("발사","최상단 랜턴부 포함 타워 6개 층 + 석촌호수 동호"),("연출","고출력 레이저 · 미디어아트"),("영상","몰·타워 외벽에 소공동→잠실 롯데 60년 영상"),("기념","롯데 창립 60주년 · 타워 개장 10주년")],
      hook="지난해보다 연출 구간 확대",state="2만8000발",reel=["타워 6개 층 + 석촌호수 동호","레이저 · 미디어아트까지"]),
 dict(ph="nightlake",fx=0.5,label="03 통제",title=["밤 10시부터","타워 단지 통제"],rows=[("22시~","롯데월드타워 단지 전면 통제"),("호수","불꽃 안전 반경 석촌호수 동호 일부 통제 예정"),("안전구역","석촌호수 동호·서호·주변 대로까지"),("인력","안전 인력 1000여 명 (지난해 약 4배)"),("관리","AI 영상 분석 카메라·드론·IoT 인파 측정")],
      hook="가기 전 꼭 알아둘 것",state="22시 통제",reel=["석촌호수 동호 일부 통제 예정","안전 인력 1000여 명 배치"]),
 dict(ph="seokchon",fx=0.72,label="04 롯데월드",title=["롯데월드는","새벽 0시 30분까지"],rows=[("연장","롯데월드 어드벤처 1. 1. 00:30까지 운영"),("관람권","매직아일랜드 카운트다운 관람 전용권"),("수량","1000명 한정 판매"),("호텔","롯데호텔 월드 카운트다운 패키지"),("확인","가격·예매는 각 공식 채널에서 확인")],
      hook="놀이공원에서 새해 맞기",state="1000명 한정",reel=["매직아일랜드 카운트다운 관람권","1월 1일 0시 30분까지 운영"]),
 dict(kind="end",ph="plaza",fx=0.5,label="SAVE",title=["못 가도 OK","집에서 생중계"],rows=[("생중계","12. 31. 23:00부터 유튜브 '롯데월드몰' 채널"),("음악","롯데월드타워 홈페이지 배경음악 실시간 송출"),("팁","인파 몰리니 일찍 도착 · 방한 준비"),("확인","교통 통제·대중교통은 당일 공지 재확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["12월 31일 밤 잠실에","불꽃 2만8000발"],label="잠실 · 2027 롯데월드타워 더 카운트다운",
            sub=["12. 31.(목) 밤 11시 54분 시작 · 약 16분","타워 6개 층 + 석촌호수 동호에서 쏜다"],credit=cred(s["ph"]),page=pg,fx=s["fx"])
    else:
        im=editorial_slide(ph,s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 같이 갈 사람 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 같이 갈 사람 태그!"]),
            credit=cred(s["ph"]),page=pg,dark=True,fx=s["fx"])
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
    s=S[i];W,H=1080,1920;img=bg(W,H,s,125);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(s["ph"]),fit(cred(s["ph"]),"Regular",22,800),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"2027 롯데월드타워 더 카운트다운",fit("2027 롯데월드타워 더 카운트다운","Black",50,M),MINT,5)
        for k,l in enumerate(["12월 31일 밤","불꽃 2만8천발"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="새해 카운트다운 저장 필수" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"롯데 발표 기준 · 당일 공지 재확인",fit("롯데 발표 기준 · 당일 공지 재확인","Bold",36,M),MINT,4)
    else:
        d.rounded_rectangle([360,800,720,880],radius=40,fill=MINT); t(d,(cx,840),s["state"],fit(s["state"],"Black",44,330),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=s["title"][0]
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
