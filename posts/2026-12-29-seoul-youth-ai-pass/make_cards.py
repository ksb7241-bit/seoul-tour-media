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
 dict(kind="cover",ph="a01",fx=0.5),
 dict(ph="plaza",fx=0.5,label="01 누가",title=["서울 사는","98~08년생"],
      rows=[("나이","19~29세 (2027년 기준 1998~2008년생)"),("거주","서울에 주민등록된 청년"),("인원","총 50만 명"),("선정","50만 명 넘으면 사회배려청년 우선 + 선착순")],
      hook="이 나이면 해당",state="50만 명",reel=["서울 거주 19~29세","1998~2008년생 50만 명"]),
 dict(ph="m002",fx=0.5,label="02 뭘 주나",title=["유료 AI 기능","1년 무료"],
      rows=[("지원","상용 AI 유료 버전 기능을 쓰는 전용 계정"),("기간","2027. 2. ~ 2028. 1. (12개월)"),("추가","맞춤형 AI 교육"),("비용","무료")],
      hook="받으면 이게 돼요",state="12개월",reel=["상용 AI 유료 기능 전용 계정","2027.2 ~ 2028.1 · 맞춤 교육"]),
 dict(ph="m004",fx=0.5,fy=0.5,label="03 언제",title=["일반 청년은","1월 4일 10시부터"],
      rows=[("본접수","2027. 1. 4.(월) 10:00 ~ 1. 29.(금) 17:00"),("우선접수","사회배려청년 12. 21. ~ 1. 29. 17:00 (지금 접수 중)"),("주의","12. 31. 23:00~23:59 접수 불가"),("변경","본접수 1. 18. → 1. 4.로 2주 앞당김")],
      hook="신청 기간",state="1.4 ~ 1.29",reel=["본접수 1.4(월) 10시 ~ 1.29(금) 17시","사회배려청년 우선접수 지금 진행 중"]),
 dict(ph="ch2026",fx=0.5,label="04 어디서",title=["청년몽땅정보통에서","신청"],
      rows=[("신청처","서울시 '청년몽땅정보통' 누리집"),("결과","2027년 2월 마이페이지에서 확인"),("우선접수","기초수급·차상위·한부모·장애·보훈 청년 등"),("문의","다산콜센터 120")],
      hook="신청은 여기서",state="선착순",reel=["서울시 '청년몽땅정보통'","결과는 2월 마이페이지"]),
 dict(kind="end",ph="a01",fx=0.35,label="SAVE",title=["AI 쓰는 친구","태그해 주세요"],
      rows=[("한 줄","서울 19~29세 · 유료 AI 1년 무료 · 50만 명"),("본접수","1. 4. 10:00 ~ 1. 29. 17:00"),("팁","50만 명 넘으면 선착순 → 첫날 신청 추천"),("기준","서울시 발표(12. 18. · 12. 24. 수정) · 자세한 자격은 공식 공고 확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["유료 AI 1년 공짜,","서울 청년 50만 명"],label="서울 · 청년 AI 성장권",
            sub=["서울 사는 1998~2008년생 · 2027. 2.부터 12개월","일반 청년 신청 1. 4.(월) 10시 ~ 1. 29.(금)"],credit=cred(s["ph"]),page=pg,fx=s["fx"])
    else:
        import re as _re
        rows=[(k,_re.sub(r"(\d)원",lambda m:m.group(1)+"\u200b원",v)) for k,v in s["rows"]]
        im=editorial_slide(ph,s["title"],label=s["label"],rows=rows,
            sub=(["저장하고 AI 쓰는 친구 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 AI 쓰는 친구 태그!"]),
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
        t(d,(cx,790),"서울시 청년 AI 성장권",fit("서울시 청년 AI 성장권","Black",50,M),MINT,5)
        for k,l in enumerate(["유료 AI 1년","공짜로 준다"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="서울 19~29세 · 50만 명" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"저장하고 팔로우 @seoul_tour_",fit("저장하고 팔로우 @seoul_tour_","Black",50,M),WHITE,6)
        t(d,(cx,1190),"서울시 발표 기준 · 공식 공고 재확인",fit("서울시 발표 기준 · 공식 공고 재확인","Bold",36,M),MINT,4)
    else:
        d.rounded_rectangle([360,800,720,880],radius=40,fill=MINT); t(d,(cx,840),s["state"],fit(s["state"],"Black",44,330),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=s["title"][-1] if i in (1,2,3) else s["title"][0]
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
