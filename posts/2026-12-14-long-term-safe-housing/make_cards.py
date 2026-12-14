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
 dict(label="01",title=["보증금 최대","7천만 원 무이자"],rows=[("1.5억 초과","전세보증금의 40% · 최대 7,000만 원"),("1.5억 이하","전세보증금의 50% · 최대 6,000만 원"),("기간","최장 10년 무이자 지원"),("재계약","10% 이내 인상분의 30% 무이자")],
      hook="이자 0원으로 보증금 지원",reel=["1.5억 초과 40%·최대 7천만 원","1.5억 이하 50%·최대 6천만 원"]),
 dict(label="02",title=["7,000호 모집","누가 신청하나?"],rows=[("청년","3,000호 · 만 19~39세 무주택 · 소득 100% 이하"),("일반","1,750호 · 서울 거주 무주택세대 · 100% 이하"),("신혼","1,200호 · 7년 이내·예비부부 · 120%/맞벌이 180%"),("중장년","500호 · 만 40~64세 무주택 · 100% 이하 (신설)"),("기타","등록임대 만료가구 500호 · 세대통합 50호")],
      hook="청년·신혼·중장년까지",reel=["청년 3,000 · 일반 1,750","신혼·예비부부 1,200 · 중장년 500"]),
 dict(label="03",title=["집은 내가","직접 고른다"],rows=[("방식","원하는 전세집을 골라 지원 받는 방식"),("주택","전용 85㎡ 이하 · 보증금 4억 9천만 원 이하"),("집 찾기","당첨 발표(2027.3.18) 후 약 1년간"),("신혼","자녀 있는 신혼부부 1순위")],
      hook="내가 고른 집에 지원",reel=["전용 85㎡·보증금 4.9억 이하","발표 후 약 1년간 집 찾기"]),
 dict(label="04",title=["12/16(수) 17시","접수 마감"],rows=[("접수","12/14(월) 10시 ~ 12/16(수) 17시"),("어디서","SH 인터넷 청약시스템 (온라인)"),("서류","12/24까지 등기우편 제출"),("발표","2027년 3월 18일"),("문의","SH 콜센터 1600-3456")],
      hook="이번 주 수요일 마감",reel=["12/16(수) 오후 5시까지","SH 인터넷 청약시스템"]),
 dict(kind="end",label="SAVE",title=["마감 전에","저장해두기"],rows=[("지원","보증금 40~50% · 최대 7천만 원 무이자"),("대상","청년·일반·신혼·예비부부·중장년 등"),("접수","12/16(수) 17시까지 온라인"),("확인","자세한 자격은 SH 공식 공고")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["전세보증금 7천만 원","무이자로 지원?"],label="서울시·SH · 정책지원금",
            sub=["장기안심주택 7,000호 · 12/16(수) 17시 접수 마감","청년·신혼·예비부부·중장년까지"],credit=cred(0),page=pg)
    else:
        im=editorial_slide(CRED[i]["file"],s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 이사 준비하는 친구 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 이사 준비하는 친구 태그!"]),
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
        t(d,(cx,790),"서울시 장기안심주택 7,000호",fit("서울시 장기안심주택 7,000호","Black",50,M),MINT,5)
        for k,l in enumerate(["전세보증금","최대 7천 무이자"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="12/16(수) 17시 접수 마감" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"이사 준비하는 친구 태그하기",fit("이사 준비하는 친구 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"공식 발표 기준 · 자세한 자격은 공식 공고 확인",fit("공식 발표 기준 · 자세한 자격은 공식 공고 확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        t(d,(cx,1040),s["title"][0],fit(s["title"][0],"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
