import sys, json
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; C={c["key"]:c for c in json.load(open(out+"/photo_credits.json"))}
def cred(k): c=C[k]; return f"사진: {c['artist']} / Wikimedia Commons ({c['lic']}) · DDP 자료사진"
S=[
 dict(kind="cover",ph="ddp2369",fx=0.62),
 dict(ph="ddp2376",fx=0.35,label="01 기본",title=["서울라이트DDP","관람료 0원"],rows=[("기간","2026. 12. 17.(목) ~ 12. 31.(목)"),("시간","매일 18:00~22:00"),("연장","금·토 및 12. 24.~25. 23:00까지"),("장소","DDP 전면 222m 은빛 외벽 · 어울림광장"),("테마","'K-아이코닉 라이트'")],
      hook="222m 은빛 외벽이 통째로 스크린",state="관람 0원",reel=["12.17~31 · 매일 18~22시","금·토·12.24~25는 23시까지"]),
 dict(ph="ddp2369",fx=0.85,label="02 작품",title=["해치·라이언이","외벽에 뜬다"],rows=[("오프닝","모스그래픽 'Open the Box'"),("해치","'Seoulful Winter' 해치 퍼레이드"),("카카오","'FRIENDS UNIVERSE: Finding Stars'"),("아트","오요우 'Greetings from the Seasons'"),("드로잉","성립 'Between the Lines' · DDP 첫 드로잉 아트")],
      hook="해치·카카오프렌즈 미디어아트",state="작품 5편",reel=["라이언이 별 모으러 우주여행","해치 퍼레이드까지"]),
 dict(ph="ddp2376",fx=0.75,label="03 12.24~25",title=["이브·성탄엔","라춘복즈 댄스"],rows=[("날짜","12. 24.(목) ~ 12. 25.(금)"),("내용","라이언·춘식이·복심이 K-pop 댄스 퍼포먼스"),("곡","YENA '캐치캐치' · ATEEZ 'BAD' · IVE 'BANG BANG'"),("시간","이날은 밤 11시까지 상영")],
      hook="크리스마스 특별 콘텐츠",state="이브·성탄",reel=["라이언·춘식이·복심이 댄스","이날은 밤 11시까지"]),
 dict(ph="ddp2369",fx=0.2,label="04 12.31",title=["새해 카운트다운","'2027 First Light'"],rows=[("시간","12. 31. 23:00 ~ 1. 1. 01:00"),("장소","어울림광장 · DDP 전면"),("DJ쇼","SM엔터테인먼트 나이비스(nævis) 미디어파사드"),("라이브","장기하 · 힙노시스테라피"),("자정","불꽃쇼 + 카카오프렌즈 K-POP 퍼포먼스")],
      hook="12월 31일 밤 11시부터",state="12.31",reel=["장기하 라이브 · 자정 불꽃쇼","1월 1일 새벽 1시까지"]),
 dict(kind="end",ph="ddp2376",fx=0.5,label="SAVE",title=["추운 밤 데이트","여기로 정하기"],rows=[("포토존","어울림광장·디자인거리 해치·카카오프렌즈"),("이벤트","주변 매장 2만 원 이상 영수증 → 안내데스크 기념품"),("주의","기념품 소진 시 이벤트 조기 종료"),("쉼터","야외 관람객용 한파쉼터 운영"),("확인","방문 전 서울시·DDP 공지 재확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["크리스마스 밤엔","DDP가 빛난다"],label="동대문 · 서울라이트DDP 2026 겨울",
            sub=["12.17~31 매일 18~22시 · 금·토·12.24~25는 23시까지","DDP 은빛 외벽 미디어아트 · 관람료 0원"],credit=cred(s["ph"]),page=pg,fx=s["fx"])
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
        t(d,(cx,790),"서울라이트DDP · 관람료 0원",fit("서울라이트DDP · 관람료 0원","Black",50,M),MINT,5)
        for k,l in enumerate(["크리스마스 밤엔","DDP가 빛난다"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="연말 야경 데이트 저장 필수" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"서울시 공식 안내 기준 · 방문 전 공지 재확인",fit("서울시 공식 안내 기준 · 방문 전 공지 재확인","Bold",36,M),MINT,4)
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
