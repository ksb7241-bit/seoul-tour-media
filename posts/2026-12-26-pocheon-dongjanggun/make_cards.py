import sys, json, re
sys.path.insert(0, "tools")
from feed_cover import editorial_cover, editorial_slide
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; C={c["key"]:c for c in json.load(open(out+"/photo_credits.json"))}
def cred(k): return f"📷 @{C[k]['ig']} (지난 시즌 방문 사진, 허락 받아 사용)"
def credp(k): return f"사진: @{C[k]['ig']} · 지난 시즌 방문 사진(허락 받음)"
S=[
 dict(kind="cover",ph="r2",fx=0.5),
 dict(ph="r1",fx=0.3,label="01 기본 정보",title=["포천 백운계곡","동장군 축제 48일간"],
      rows=[("기간","2026. 12. 24.(목) ~ 2027. 2. 9.(화)"),("장소","포천시 이동면 포화로 259 백운계곡관광단지"),("요금","유료 · 프로그램별 요금은 현장 확인"),("문의","백운계곡상인협동조합 031-536-9917")],
      hook="제22회 · 지금 열려 있어요",state="2월 9일까지",reel=["12. 24. ~ 2. 9. 48일간","포천 백운계곡관광단지"]),
 dict(ph="r3",fx=0.55,label="02 즐길 거리",title=["얼음 조형물 사이","겨울 놀거리 가득"],
      rows=[("포토존","대형 얼음 트리 포토존"),("썰매","튜브 눈썰매 · 어린이 눈썰매 · 회전썰매 · 전통썰매"),("놀이","바이킹 · 유로번지 · 에어바운스 · 4D라이더"),("체험","전통 팽이치기 · 모닥불 체험구이")],
      hook="아이랑 가기 좋은",state="얼음 조형물",reel=["대형 얼음 트리 포토존","눈썰매 · 회전썰매 · 바이킹"]),
 dict(ph="r4",fx=0.5,label="03 낚시",title=["송어·빙어","손맛 보기"],
      rows=[("야외","송어낚시 · 얼음낚시(빙상)"),("실내","실내 송어 낚시 · 실내 빙어 낚시 · 빙어 뜰채낚시"),("주의","얼음 위 낚시터·전통썰매장은 날씨 따라 개장 결정"),("정상","눈썰매장 · 어린이 놀이시설은 정상 운영")],
      hook="겨울 축제 하이라이트",state="결빙 따라 운영",reel=["실내 송어 · 빙어 낚시","얼음 위 낚시는 당일 확인"]),
 dict(ph="r5",fx=0.5,label="04 먹거리",title=["잡은 송어로","한 상 차리기"],
      rows=[("송어회","35,000원"),("회떠주기","송어 회떠주기 5,000원"),("빙어튀김","18,000원 · 체험빙어튀김 5,000원"),("간식","우동·떡볶이 6,000원 · 오뎅 3,000원(3개)")],
      hook="놓치면 아쉬운",state="송어 먹거리",reel=["송어회 35,000원","빙어튀김 18,000원"]),
 dict(kind="end",ph="r1",fx=0.75,label="SAVE",title=["겨울 나들이 갈 친구","태그해 주세요"],
      rows=[("연계","축제 이용객 → 허브아일랜드 불빛동화 입장료 35% 할인"),("체크","얼음 체험은 날씨 따라 바뀌니 출발 전 전화 확인"),("기준","한국관광공사 축제 정보·주최 측 발표 · 방문 전 재확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"; ph=C[s["ph"]]["file"]
    if s.get("kind")=="cover":
        im=editorial_cover(ph,["얼음 기둥 숲에서","송어 낚는 겨울축제"],label="포천 · 서울 근교 겨울축제",
            sub=["제22회 포천 백운계곡 동장군 축제","2026. 12. 24. ~ 2027. 2. 9. · 48일간"],credit=credp(s["ph"]),page=pg,fx=s["fx"])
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
        t(d,(cx,790),"포천 · 서울 근교 겨울축제",fit("포천 · 서울 근교 겨울축제","Black",50,M),MINT,5)
        for k,l in enumerate(["얼음 숲에서","송어 낚는 축제"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="백운계곡 동장군 축제 · 2. 9.까지" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"저장하고 팔로우 @seoul_tour_",fit("저장하고 팔로우 @seoul_tour_","Black",50,M),WHITE,6)
        t(d,(cx,1190),"얼음 체험은 출발 전 전화 확인",fit("얼음 체험은 출발 전 전화 확인","Bold",36,M),MINT,4)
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
