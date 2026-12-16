import sys, json
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
def cred(i): c=CRED[i]; return f"사진: {c['artist']} / Wikimedia Commons ({c['lic']}) · {c['place']} 자료사진"
S=[
 dict(kind="cover"),
 dict(label="01",title=["동지팥죽","무료 나눔"],rows=[("날짜","2026.12.19(토)"),("시간","오후 3시 ~ 4시"),("장소","전통가옥 마당 안내소"),("요금","무료 · 선착순"),("팁","준비 수량 소진 시 종료")],
      hook="작은 설, 동지 팥죽",reel=["12.19(토) 오후 3~4시","무료 · 선착순"]),
 dict(label="02",title=["동지책력","새해 달력 받기"],rows=[("시간","낮 12시 ~ 1시"),("장소","전통가옥 마당 안내소"),("요금","무료 · 선착순"),("의미","동지에 새해 달력을 나누던 풍습")],
      hook="2027 새해 달력",reel=["낮 12시~1시","무료 · 선착순"]),
 dict(label="03",title=["팥난로·거북이 키링","동지 부적 찍기"],rows=[("시간","오전 11시 ~ 오후 4시"),("장소","전통공예관"),("요금","무료"),("팥난로","붉은 팥·현미로 만드는 손난로"),("팁","재료 소진 시 종료 · 일찍 가기")],
      hook="무료 전통 체험 3가지",reel=["팥난로·키링·부적","오전 11시~오후 4시 무료"]),
 dict(label="04",title=["인형으로 잇는 마음","옥인동 가옥"],rows=[("시간","낮 12:30 · 오후 1:30 (각 30분)"),("내용","꼭두·덜미 소재 인형 만들기"),("요금","무료 · 현장 선착순")],
      hook="전통 인형 만들기",reel=["12:30 · 13:30 두 번","무료 · 현장 선착순"]),
 dict(label="05",title=["국악 뮤지컬","제비씨의 크리스마스"],rows=[("시간","오후 2시 (40분)"),("장소","민씨 가옥"),("요금","1인 5,000원"),("표","오후 1시부터 행사 안내소 선착순"),("출연","판소리공장 바닥소리")],
      hook="아이랑 보는 어린이 국악",reel=["오후 2시 · 민씨 가옥","1인 5,000원"]),
 dict(label="06",title=["11시 도착","하루 코스 추천"],rows=[("11:00","전통공예관 체험 (팥난로·키링·부적)"),("12:00","마당 안내소 동지책력 받기"),("12:30","옥인동 가옥 인형 만들기"),("14:00","민씨 가옥 국악 뮤지컬"),("15:00","마당 안내소 동지팥죽")],
      hook="놓치지 않는 동선",reel=["체험 → 달력 → 인형","뮤지컬 → 팥죽까지"]),
 dict(kind="end",label="SAVE",title=["동지 주말 나들이","저장해 두기"],rows=[("장소","남산골한옥마을 (중구 필동)"),("교통","지하철 3·4호선 충무로역 인근"),("개방","12월 말까지 09~21시 무료"),("동지","12.22(화) · 올해는 중동지")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["이번 토요일 0원","한옥에서 동지 팥죽"],label="충무로 · 남산골한옥마을 · 무료",
            sub=["12.19(토) 11~16시 · 팥죽 나눔·새해 달력·전통 체험","예약 없이 현장 선착순"],credit=cred(0),page=pg)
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
    s=S[i];W,H=1080,1920;img=bg(W,H,i,120);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(i),fit(cred(i),"Regular",22,800),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"12.19(토) 남산골한옥마을",fit("12.19(토) 남산골한옥마을","Black",50,M),MINT,5)
        for k,l in enumerate(["0원 동지 팥죽","한옥 나들이"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="팥죽·새해 달력·전통 체험 무료" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"공식 발표 기준 · 방문 전 재확인",fit("공식 발표 기준 · 방문 전 재확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=" ".join(s["title"]) if len(" ".join(s["title"]))<=12 else s["title"][0]
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
