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
 dict(kind="cover",ph="sejong",fx=0.35),
 dict(ph="labor",fx=0.35,label="01 최저임금",title=["최저시급","1만700원"],rows=[("시급","10,700원"),("올해보다","+380원 (3.7%)"),("월급 · 209시간 기준","2,236,300원"),("일급 · 8시간 기준","85,600원"),("적용","2027. 1. 1.부터")],
      hook="알바·사회초년생 필수",state="1월 1일부터",reel=["월 209시간 기준 223만6300원","올해보다 380원(3.7%) 인상"]),
 dict(ph="welfare",fx=0.45,label="02 국민연금",title=["국민연금","보험료율 10%"],rows=[("요율","9.5% → 10%"),("시작","2027년 1월분 보험료부터"),("월 소득 300만 원 직장인","본인 15만 원"),("올해보다","+7,500원 / 월"),("앞으로","매년 0.5%p ↑ · 2033년 13%")],
      hook="1월 월급명세서 확인",state="9.5% → 10%",reel=["월 300만 원이면 본인 부담 7,500원 ↑","2033년까지 매년 0.5%p씩"]),
 dict(ph="ftc",fx=0.35,label="03 해외 쇼핑몰",title=["해외 쇼핑몰도","한국어로 문의"],rows=[("시행","2027. 1. 21.부터"),("대상","매출 1조 원↑ 또는 국내 이용자 100만 명↑ 해외 사업자"),("내용","국내대리인 지정 · 전화·이메일 직접 연락"),("응대","9~18시 한국어 전화 응대"),("계도","시행 후 3개월 계도기간")],
      hook="해외직구 하는 사람 필독",state="1월 21일부터",reel=["대형 해외 쇼핑몰 국내대리인 지정","전화·이메일로 한국어 문의"]),
 dict(kind="end",ph="hall",fx=0.5,label="SAVE",title=["1월 첫 월급날","다시 꺼내보기"],rows=[("저장","1월 월급명세서 받으면 시급·연금 확인"),("공유","알바·사회초년생 친구 태그"),("확인","자세한 기준은 각 기관 공식 안내")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["2027년 1월부터","내 지갑 이렇게 바뀐다"],label="생활정보 · 2027 새해 달라지는 것",
            sub=["최저임금 · 국민연금 · 해외 쇼핑몰","새해 1월부터 바로 적용되는 3가지"],credit=cred(s["ph"]),page=pg,fx=s["fx"])
    else:
        im=editorial_slide(ph,s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 같이 갈 사람 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 알바·직장인 친구 태그!"]),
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
        t(d,(cx,790),"2027 새해 달라지는 것",fit("2027 새해 달라지는 것","Black",50,M),MINT,5)
        for k,l in enumerate(["1월부터","내 지갑 바뀐다"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="최저임금·국민연금·해외직구 저장 필수" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"알바·사회초년생 친구 태그",fit("알바·사회초년생 친구 태그","Black",50,M),WHITE,6)
        t(d,(cx,1190),"정부 공식 발표 기준 · 공고 재확인",fit("정부 공식 발표 기준 · 공고 재확인","Bold",36,M),MINT,4)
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
