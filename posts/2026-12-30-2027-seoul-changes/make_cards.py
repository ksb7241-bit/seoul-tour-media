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
 dict(kind="cover",ph="lib_ch",fx=0.55),
 dict(ph="c001",fx=0.5,label="01 결혼",title=["혼인신고하면","100만 원"],
      rows=[("대상","2027. 1. 1. 이후 혼인신고한 부부 (소득 무관)"),("금액","가구당 100만 원 (1인 50만 원)"),("신청","7월부터 온·오프라인 신청 예정"),("기한","1. 1.~6. 30. 신고 부부는 2028. 6. 30.까지")],
      hook="새해 결혼 예정이면",state="100만 원",reel=["1.1 이후 혼인신고 · 소득 무관","가구당 100만 원 · 7월부터 신청"]),
 dict(ph="c005",fx=0.5,label="02 출산",title=["첫째 1,000만 원","셋째 1,500만 원"],
      rows=[("대상","2027년에 태어난 아이"),("금액","첫째 1,000만 · 둘째 1,200만 · 셋째 이상 1,500만 원"),("방식","첫만남이용권+부모급여 통합 '아이맞이 지원금'"),("지급","7월부터 분기별로 나눠 현금 지급")],
      hook="2027년생 아기",state="최대 1,500만",reel=["2027년 출생아 '아이맞이 지원금'","첫째 1,000만 · 둘째 1,200만 · 셋째+ 1,500만"]),
 dict(ph="lib01",fx=0.5,label="03 4050",title=["낀세대 연금","10년 최대 240만 원"],
      rows=[("대상","만 40세 이상 55세 미만 취업자 1만 명"),("기준","1인 가구 중위소득 100% 이하 · 본인 재산 4억 900만 원 이하"),("방식","IRP에 월 8만 원 이상 저축 → 서울시가 월 2만 원 추가"),("시작","4월부터 · 최대 10년 총 240만 원")],
      hook="40·50대 직장인",state="4월 시작",reel=["만 40~54세 취업자 1만 명","IRP 월 8만 원 → 시가 월 2만 원 더"]),
 dict(ph="c003",fx=0.5,label="04 전세",title=["전세사기 위험 보고서","모든 시민 무료"],
      rows=[("변경","청년만 → 모든 서울시민으로 확대"),("규모","무료 지원 연 3천 건 → 1만 건"),("시작","3월부터"),("팁","전세 계약 전에 집 위험도 미리 확인")],
      hook="이사 앞두고 있다면",state="3월부터",reel=["청년만 → 모든 서울시민","무료 연 3천 건 → 1만 건"]),
 dict(ph="c001",fx=0.85,label="05 입원",title=["서울형 입원 생활비","하루 10만 2,050원"],
      rows=[("변경","1일 96,960원 → 102,050원으로 인상"),("시작","1월부터"),("의미","아파서 일 못 하는 날의 생활비 지원 확대"),("확인","대상·신청은 서울시 공식 공고 확인")],
      hook="1월부터 오른다",state="1월부터",reel=["1일 96,960원 → 102,050원","1월부터 인상"]),
 dict(ph="libin",fx=0.5,label="06 밤",title=["서울도서관","밤에도 연다"],
      rows=[("서울도서관","주 6일(화~일) 야간 개방 상설화"),("박물관 등","서울역사박물관 등 7곳 주 5일(화·수·금~일)"),("시작","1~2월부터"),("참고","올해 하반기 시범 운영은 오후 9시까지")],
      hook="퇴근 후 문화생활",state="1~2월부터",reel=["서울도서관 주 6일 야간 개방","서울역사박물관 등 7곳 주 5일"]),
 dict(kind="end",ph="night",fx=0.4,label="SAVE",title=["받을 사람","태그해 주세요"],
      rows=[("한 줄","혼인 100만 · 출산 최대 1,500만 · 4050 연금 · 전세 보고서 무료"),("책자","'2027 달라지는 서울생활' 12. 31. 공개 · 서울시 누리집"),("종이책","1월 초 시청·구청·동주민센터·공공도서관"),("기준","서울시 12. 29. 발표 보도 · 자세한 자격은 공식 공고 확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["2027년부터 서울 살면","받는 돈 달라진다"],label="서울 · 2027 달라지는 서울생활",
            sub=["혼인 100만 원 · 출산 최대 1,500만 원 · 4050 연금","서울시 12. 29. 발표 · 새로 받는 돈·혜택 6"],credit=cred(s["ph"]),page=pg,fx=s["fx"])
    else:
        import re as _re
        rows=[(k,_re.sub(r"(\d)원",lambda m:m.group(1)+"\u200b원",v)) for k,v in s["rows"]]
        im=editorial_slide(ph,s["title"],label=s["label"],rows=rows,
            sub=(["저장하고 받을 사람 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 받을 사람 태그!"]),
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
        t(d,(cx,790),"2027 달라지는 서울생활",fit("2027 달라지는 서울생활","Black",50,M),MINT,5)
        for k,l in enumerate(["새해부터","받는 돈 6"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="혼인 100만 · 출산 1,500만" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"저장하고 팔로우 @seoul_tour_",fit("저장하고 팔로우 @seoul_tour_","Black",50,M),WHITE,6)
        t(d,(cx,1190),"서울시 발표 기준 · 공식 공고 재확인",fit("서울시 발표 기준 · 공식 공고 재확인","Bold",36,M),MINT,4)
    else:
        d.rounded_rectangle([360,800,720,880],radius=40,fill=MINT); t(d,(cx,840),s["state"],fit(s["state"],"Black",44,330),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=s["title"][-1] if i in (1,3,5) else s["title"][0]
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
