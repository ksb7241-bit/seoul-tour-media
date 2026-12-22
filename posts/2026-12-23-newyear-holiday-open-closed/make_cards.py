import sys, json
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60);RED=(255,120,120)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
def cred(i): c=CRED[i]; return f"사진: {c['artist']} / Wikimedia Commons ({c['lic']}) · {c['place']} 자료사진"
S=[
 dict(kind="cover"),
 dict(label="01 휴관",title=["국립중앙박물관","1월 1일 휴관"],rows=[("1/1(금)","휴관 · 매년 1월 1일·설·추석 당일 쉼"),("1/2(토)","09:30~21:00 (입장 20:30까지)"),("1/3(일)","09:30~17:30 (입장 17:00까지)"),("요금","상설전시 무료 · 유료 특별전은 별도"),("변경","올해 3월부터 개관 30분 앞당김(09:30)")],
      hook="용산 국중박",state="1/1 휴관",reel=["1/2(토)는 밤 9시까지","상설전시 무료"]),
 dict(label="02 휴관",title=["국립고궁박물관","1월 1일 휴관"],rows=[("1/1(금)","휴관 · 1월 1일·설·추석 당일 쉼"),("1/2(토)","09:30~21:00 (입장 20:30까지)"),("1/3(일)","09:30~17:30 (입장 17:00까지)"),("요금","무료"),("주의","올해부터 매월 마지막 월요일 휴관 → 1/25(월)")],
      hook="경복궁 옆 왕실 박물관",state="1/1 휴관",reel=["1/2(토)는 밤 9시까지","1/25(월)도 휴관"]),
 dict(label="03 휴관",title=["서울역사박물관","1/1·월요일 휴관"],rows=[("1/1(금)","휴관 · 1월 1일·매주 월요일 쉼"),("1/2~1/3","09:00~18:00 자유관람"),("요금","무료"),("위치","종로구 새문안로 55 · 광화문 근처"),("팁","1/4(월)도 휴관이니 주말에")],
      hook="광화문 옆 무료 박물관",state="1/1 휴관",reel=["1/2~3 09:00~18:00","1/4(월)도 휴관"]),
 dict(label="04 운영",title=["경복궁","1월 1일 관람 OK"],rows=[("1/1(금)","관람 가능 · 휴궁은 매주 화요일"),("시간","11~2월 09:00~17:00 (입장 16:00까지)"),("요금","성인(만 25~64세) 3,000원"),("0원","만 24세 이하·만 65세 이상 내국인"),("0원","한복 착용 관람객")],
      hook="새해 첫날 고궁 산책",state="1/1 운영",reel=["09:00~17:00 · 입장 16시까지","한복 입으면 0원"]),
 dict(label="05 운영",title=["서울광장","스케이트장"],rows=[("12/31(목)","10:00~다음날 01:00 연장"),("금·토","10:00~다음날 00:30 (1/1·1/2)"),("1/3(일)","10:00~21:30"),("요금","1시간 1,000원 · 스케이트 대여 포함"),("기간","~2027. 2. 9.")],
      hook="천 원으로 새해 첫 스케이트",state="1/1 운영",reel=["1/1(금) 밤 00:30까지","1시간 1,000원"]),
 dict(kind="end",label="SAVE",title=["연휴 나들이 전","이것만 체크"],rows=[("박물관","국중박·고궁박·역사박 1/1 휴관"),("추천","박물관은 1/2(토)부터 · 밤 9시까지"),("1/1","경복궁·서울광장 스케이트장 운영"),("주의","1/4(월) 서울역사박물관 휴관"),("확인","방문 전 공식 누리집 공지 확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["1월 1일에 가면","헛걸음하는 곳"],label="새해 연휴 1.1~1.3 · 운영 체크",
            sub=["국립중앙박물관·고궁박물관·서울역사박물관은 1/1 휴관","경복궁·서울광장 스케이트장은 1/1에도 운영"],credit=cred(0),page=pg)
    else:
        im=editorial_slide(CRED[i]["file"],s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 같이 갈 사람 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 같이 갈 사람 태그!"]),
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
    s=S[i];W,H=1080,1920;img=bg(W,H,i,125);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(i),fit(cred(i),"Regular",22,800),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"새해 연휴 1.1~1.3 운영 체크",fit("새해 연휴 1.1~1.3 운영 체크","Black",50,M),MINT,5)
        for k,l in enumerate(["1월 1일에 가면","헛걸음하는 곳"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="쉬는 곳·여는 곳 5 저장 필수" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 나들이 갈 사람 태그하기",fit("같이 나들이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"공식 안내 기준 · 방문 전 누리집 재확인",fit("공식 안내 기준 · 방문 전 누리집 재확인","Bold",36,M),MINT,4)
    else:
        col=RED if "휴관" in s["state"] else MINT
        d.rounded_rectangle([390,800,690,880],radius=40,fill=col); t(d,(cx,840),s["state"],font("Black",44),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=" ".join(s["title"][:1]) if s["title"][0]!="서울광장" else "서울광장 스케이트장"
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
