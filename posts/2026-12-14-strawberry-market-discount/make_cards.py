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
 dict(label="01",title=["광화문마켓","서로장터"],rows=[("기간","12/11 ~ 1/10 · 세종로공원"),("~12/20","포천·문경 · 과일모찌·잣엿·딸기요거트"),("12/21~","공주·전남광주 · 딸기·군밤·골드키위·유자"),("12/31~","강원·양평 · 딸기·춘천닭갈비·쌍화차"),("더하기","푸드트럭도 운영")],
      hook="광화문마켓 구경하다 장보기",reel=["12/11~1/10 · 세종로공원","제철 과일·먹거리 최대 30%↓"]),
 dict(label="02",title=["서울광장","아이스링크 딸기마켓"],rows=[("기간","12/18(금) ~ 2/9 · 매일 11~21시"),("첫 주","12/18~25 전북 완주 설향 딸기"),("다음","공주 → 홍성·부여 → 포천 → 진주 …"),("상시","딸기모찌·젤라토·딸기잼"),("포토존","딸기·해치 포토존 + 휴게공간")],
      hook="스케이트 타고 딸기 쇼핑",reel=["12/18~2/9 · 매일 11~21시","주마다 산지가 바뀌는 딸기"]),
 dict(label="03",title=["땡겨요 결제","최대 3천 원 할인"],rows=[("5천 원 이상","1천 원 할인"),("2만 원 이상","2천 원 할인"),("3만 원 이상","3천 원 할인"),("방법","앱 사전 구매 예약 또는 현장 구매")],
      hook="결제 앱 할인 꿀팁",reel=["3만 원 이상 3천 원 할인","사전 예약·현장 구매 OK"]),
 dict(kind="end",label="SAVE",title=["딸기 장터","저장해두기"],rows=[("~1/10","광화문마켓 서로장터 · 세종로공원"),("~2/9","서울광장 딸기마켓 · 12/18 오픈 · 11~21시"),("금~일","의정부지 온기마켓 · 16~21시 (~1/10)"),("할인","최대 30% + 땡겨요 최대 3천 원")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["스케이트 타고","딸기 30% 할인?"],label="광화문·서울광장 · 할인정보",
            sub=["겨울 서로장터 제철 과일 최대 30% 할인","땡겨요로 결제하면 최대 3천 원 할인"],credit=cred(0),page=pg)
    else:
        im=editorial_slide(CRED[i]["file"],s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 같이 갈 사람 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 같이 갈 사람 태그!"]),
            credit=cred(i),page=pg,dark=True)
    im.save(f"{out}/feed/{i+1:02d}.jpg",quality=92)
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
    s=S[i];W,H=1080,1920;img=bg(W,H,i,110);d=ImageDraw.Draw(img);cx=540;M=820
    t(d,(cx,150),cred(i),fit(cred(i),"Regular",22,800),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"광화문·서울광장 겨울 장터",fit("광화문·서울광장 겨울 장터","Black",50,M),MINT,5)
        for k,l in enumerate(["겨울 딸기","최대 30%↓"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="땡겨요 결제 최대 3천 원 할인" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"공식 발표 기준 · 방문 전 재확인",fit("공식 발표 기준 · 방문 전 재확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        t(d,(cx,1040),s["title"][0],fit(s["title"][0],"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
