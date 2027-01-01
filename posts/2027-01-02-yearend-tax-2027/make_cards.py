import sys, json
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; C={c["key"]:c for c in json.load(open(out+"/photo_credits.json"))}
def cred(k):
    c=C[k]; return f"사진: {c['artist']} / Wikimedia Commons ({c['lic']}) · {c['place']} 자료사진"
S=[
 dict(kind="cover",ph="sogong",fx=0.5),
 dict(ph="sogong",fx=0.3,label="01 일정",title=["1월 15일(금)","간소화 서비스 열려요"],
      rows=[("개통","2027. 1. 15.(금) 홈택스·손택스"),("일괄제공","회사가 신청했다면 근로자 동의 1. 19.(화)까지"),("회사 수령","1. 20.부터 회사가 간소화 자료 일괄 제공받음"),("대상","2026년 1~12월 쓴 돈 · 2026년 귀속 연말정산")],
      hook="직장인 필수 일정",state="1. 15. 개통",reel=["홈택스·손택스 간소화 서비스","일괄제공 동의는 1. 19.까지"]),
 dict(ph="myeong",fx=0.5,label="02 카드 공제",title=["아이 있으면","카드 공제 한도 UP"],
      rows=[("7천 이하","기본 300만 원 → 자녀 1명 350만 · 2명 이상 400만"),("7천 초과","기본 250만 원 → 자녀 1명 275만 · 2명 이상 300만"),("기준","총급여(7천만 원) 기준 · 신용카드 등 소득공제"),("포인트","자녀 수에 따라 기본 한도가 늘어나요")],
      hook="자녀 있는 직장인",state="최대 400만",reel=["카드 공제 기본 한도","자녀 2명 이상이면 400만 원"]),
 dict(ph="hapjeong",fx=0.5,label="03 월세",title=["주말부부도","각자 월세 공제"],
      rows=[("대상","서로 다른 시·군·구에 사는 무주택 맞벌이 부부"),("조건","각자 총급여 8천만 원 이하 · 15% 또는 17%"),("한도","부부 합산 연 1,000만 원"),("다자녀","3자녀 이상은 100㎡ 이하 주택까지 (지역 무관)")],
      hook="무주택 맞벌이 부부",state="각자 공제",reel=["주소 다른 맞벌이 부부","각자 월세 세액공제"]),
 dict(ph="sangdong",fx=0.5,label="04 아이 교육·보육",title=["태권도·피아노 학원비","공제 돼요"],
      rows=[("학원비","9세 미만(초2 이하) 자녀 예체능 학원·체육시설"),("공제율","교육비 세액공제 15%"),("보육수당","6세 이하 자녀 1인당 월 20만 원 비과세"),("맞벌이","보육수당 비과세는 부부 각각 적용")],
      hook="초2 이하 자녀",state="15% 공제",reel=["예체능 학원비 15% 공제","보육수당 자녀 1인당 월 20만"]),
 dict(ph="yonsei",fx=0.5,label="05 대학생 교육비",title=["알바하는 대학생 자녀","교육비 공제 OK"],
      rows=[("변경","부양가족 교육비 공제 소득요건 폐지"),("전에는","소득 100만 원(총급여 500만 원) 넘으면 제외"),("한도","대학생 1인당 연 900만 원"),("공제율","교육비 납입액의 15%")],
      hook="대학생 자녀·형제",state="소득요건 폐지",reel=["알바 소득 있어도","대학 등록금 15% 공제"]),
 dict(ph="gotgam",fx=0.5,label="06 고향사랑기부",title=["20만 원 기부하면","14만4천 원 돌려받기"],
      rows=[("변경","10만 원 초과~20만 원 이하 구간 공제율 40%로"),("지방세 포함","44% · 20만 원 기부 시 최대 14만4천 원 공제"),("덤","답례품은 따로 받아요"),("그 위","20만 원 초과~2천만 원 이하는 15%(16.5%)")],
      hook="고향사랑기부제",state="공제율 40%",reel=["10~20만 원 구간 공제율 40%","20만 원 기부 → 최대 14.4만 공제"]),
 dict(kind="end",ph="crowd",fx=0.5,label="SAVE",title=["같이 챙길 동료","태그해 주세요"],
      rows=[("일정","1. 15.(금) 간소화 개통 · 일괄제공 동의 1. 19.까지"),("카드","자녀 1명 350만 · 2명 이상 400만 (7천만 원 이하)"),("새로","주말부부 월세 · 예체능 학원비 · 대학생 소득요건 폐지"),("기준","국세청 보도자료(2026. 12. 16.) · 자세한 요건은 국세청 안내 확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["2027 연말정산","이것 모르면 손해"],label="생활정보 · 13월의 월급",
            sub=["1. 15.(금) 간소화 개통 · 국세청 2026. 12. 16. 발표 기준","카드 한도·주말부부 월세·학원비·고향사랑기부 달라진 점"],credit=cred(s["ph"]),page=pg,fx=s["fx"])
    else:
        im=editorial_slide(ph,s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 같이 챙길 사람 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 같이 챙길 사람 태그!"]),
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
    s=S[i];W,H=1080,1920;img=bg(W,H,s,140);d=ImageDraw.Draw(img);cx=540;M=820
    c=cred(s["ph"]); t(d,(cx,150),c,fit(c,"Regular",22,800),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"직장인 13월의 월급 · 1. 15. 개통",fit("직장인 13월의 월급 · 1. 15. 개통","Black",50,M),MINT,5)
        for k,l in enumerate(["2027 연말정산","달라진 점 정리"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="카드 한도 · 월세 · 학원비 · 고향사랑" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"저장하고 팔로우 @seoul_tour_",fit("저장하고 팔로우 @seoul_tour_","Black",50,M),WHITE,6)
        t(d,(cx,1190),"국세청 발표 기준 · 요건은 국세청 안내 확인",fit("국세청 발표 기준 · 요건은 국세청 안내 확인","Bold",36,M),MINT,4)
    else:
        d.rounded_rectangle([340,800,740,880],radius=40,fill=MINT); t(d,(cx,840),s["state"],fit(s["state"],"Black",44,370),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=s["label"][3:]
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
