import sys, json, re
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; C={c["key"]:c for c in json.load(open(out+"/photo_credits.json"))}
def credp(k): return f"사진: {C[k]['artist']} / Wikimedia Commons ({C[k]['lic']}) · {C[k]['year']} 축제 자료사진"
S=[
 dict(kind="cover",ph="d",fx=0.5),
 dict(ph="e",fx=0.5,label="01 기본 정보",title=["청계천 1.2km","빛의 산책로"],
      rows=[("기간","2026. 12. 11.(금) ~ 2027. 1. 31.(일)"),("시간","매일 18:00 ~ 23:00"),("장소","청계광장 ~ 삼일교 (청계천 약 1.2km)"),("입장","무료")],
      hook="제18회 · 지금 열려 있어요",state="1월 31일까지",reel=["매일 18:00~23:00","청계광장~삼일교 · 무료"]),
 dict(ph="a",fx=0.5,label="02 1·2구역",title=["한양서곡","아날로그 랩소디"],
      rows=[("1구역","한양서곡 (청계광장~광통교)"),("볼거리","광화문·근정전 재현물, 육조거리, 미디어월"),("2구역","아날로그 랩소디 (광통교~광교)"),("볼거리","대형 브라운관 TV 조형물, 산대희 AR 체험")],
      hook="시작은 궁궐부터",state="1·2구역",reel=["광화문·근정전 재현","대형 브라운관 TV 조형물"]),
 dict(ph="b",fx=0.5,label="03 3구역",title=["네온소나타","포켓몬 트리 빌리지"],
      rows=[("구간","광교 ~ 장통교"),("볼거리","포켓몬 트리 빌리지"),("이색","폐파이프·폐고무로 만든 빛 작품"),("깜짝","청계천에 재현된 한강버스")],
      hook="가장 붐비는 구간",state="3구역",reel=["포켓몬 트리 빌리지","청계천 위 한강버스"]),
 dict(ph="f",fx=0.5,label="04 4구역",title=["빛의 환상곡","캐릭터 총출동"],
      rows=[("구간","장통교 ~ 삼일교"),("볼거리","화천산천어축제 얼곰이의 겨울 초대"),("캐릭터","쿠키런 캐릭터 조형물"),("포토존","뮤지컬 레베카 알파벳 조형물")],
      hook="마지막까지 볼거리",state="4구역",reel=["얼곰이 · 쿠키런","레베카 알파벳 조형물"]),
 dict(kind="end",ph="c",fx=0.5,label="SAVE",title=["불빛 산책 갈 친구","태그해 주세요"],
      rows=[("입장","금·토·일·공휴일은 진입로 4곳만 개방"),("꿀팁","포켓몬 트리가 목표면 4구역(삼일교)부터 역순으로"),("기부","나눔 부스 5,000원 기부하면 해치 풍선"),("기준","서울시 미디어허브(12월) · 방문 전 재확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["청계천 1.2km가","빛으로 물든다"],label="종로·중구 · 서울 겨울축제",
            sub=["2026 서울빛초롱축제 · 무료","2026. 12. 11. ~ 2027. 1. 31. · 18~23시"],credit=credp(s["ph"]),page=pg,fx=s["fx"])
    else:
        rows=[(k,re.sub(r"(\d)원",lambda m:m.group(1)+"\u200b원",v)) for k,v in s["rows"]]
        im=editorial_slide(ph,s["title"],label=s["label"],rows=rows,
            sub=(["저장하고 같이 갈 친구 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 같이 갈 친구 태그!"]),
            credit=credp(s["ph"]),page=pg,dark=True,fx=s["fx"],fy=s.get("fy",0.5))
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
    c=credp(s["ph"])
    t(d,(cx,150),c,fit(c,"Regular",24,800),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"청계천 · 서울 겨울축제",fit("청계천 · 서울 겨울축제","Black",50,M),MINT,5)
        for k,l in enumerate(["청계천이","빛으로 물든다"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="2026 서울빛초롱축제 · 1. 31.까지" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"저장하고 팔로우 @seoul_tour_",fit("저장하고 팔로우 @seoul_tour_","Black",50,M),WHITE,6)
        t(d,(cx,1190),"주말엔 진입로 4곳만 열려요",fit("주말엔 진입로 4곳만 열려요","Bold",36,M),MINT,4)
    else:
        d.rounded_rectangle([340,800,740,880],radius=40,fill=MINT); t(d,(cx,840),s["state"],fit(s["state"],"Black",44,370),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=s["title"][0]+(" "+s["title"][1] if len(s["title"][0]+s["title"][1])<=9 else "")
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
