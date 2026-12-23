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
 dict(label="01 서울",title=["서울식물원","열대·지중해 온실"],rows=[("위치","강서구 마곡동로 161 · 마곡나루역 3·4번 출구 연결"),("시간","겨울 10:00~17:00 · 매주 월요일 휴관"),("요금","전시온실 성인 5,000원"),("전시","온실 '겨울과 식물사이' ~2027. 1. 31."),("0원","씨앗도서관 씨앗·열매 기획전 ~2. 28.")],
      hook="마곡나루역 바로 연결",state="성인 5,000원",reel=["온실 겨울 전시 1.31까지","매주 월요일 휴관"]),
 dict(label="02 서울",title=["창경궁 대온실","1909년 유리온실"],rows=[("위치","종로구 창경궁로 185 · 혜화역 4번 출구 도보 10분"),("시간","09:00~21:00 (입장 20:00) · 월요일 휴궁"),("주의","12~1월 대온실 내부는 18시부터 비개방"),("요금","성인 1,000원 · 매주 수요일 무료"),("0원","만 24세 이하·만 65세 이상·한복 착용")],
      hook="우리나라 첫 서양식 온실",state="수요일 0원",reel=["궁은 밤 9시까지","온실 내부는 18시 전에"]),
 dict(label="03 경기",title=["수원 일월수목원","유리 전시온실"],rows=[("위치","수원 장안구 일월로 61 · 성균관대역·화서역에서 버스"),("시간","09:30~17:30 (입장 17:00) · 월요일 휴원"),("요금","성인 4,000원 · 수원시민 2,000원"),("0원","6세 이하·65세 이상 (증빙 필요)")],
      hook="수원 도심 속 유리온실",state="성인 4,000원",reel=["09:30~17:30 · 입장 17시","매주 월요일 휴원"]),
 dict(label="04 경기",title=["오산 물향기수목원","입장료 0원"],rows=[("위치","오산 청학로 211"),("시간","11~2월 09:00~17:00 (입장 16:00)"),("휴원","매주 월요일 · 1월 1일 · 설날"),("요금","입장 무료 (2025. 7. 1.부터) · 주차 유료"),("포인트","온실 구경하고 겨울 숲길 산책")],
      hook="입장료 없는 수목원",state="입장 0원",reel=["09:00~17:00 · 입장 16시","월요일·1/1 휴원"]),
 dict(kind="end",label="SAVE",title=["주말 실내 나들이","여기로 정하기"],rows=[("데이트","창경궁 대온실 · 궁은 밤 9시까지"),("0원","물향기수목원 · 창경궁 매주 수요일"),("휴무","4곳 모두 월요일 쉼 (공휴일은 공지 확인)"),("1/1","물향기수목원 휴원 · 나머지도 공지 확인"),("확인","방문 전 공식 누리집 공지 확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["밖은 영하인데","여긴 초록 정글"],label="서울·경기 겨울 온실 4 · 실내 나들이",
            sub=["서울식물원 · 창경궁 대온실 · 수원 일월수목원","입장료 0원 오산 물향기수목원까지"],credit=cred(0),page=pg)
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
        t(d,(cx,790),"서울·경기 겨울 온실 4",fit("서울·경기 겨울 온실 4","Black",50,M),MINT,5)
        for k,l in enumerate(["밖은 영하인데","여긴 초록 정글"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="실내 데이트 코스 저장 필수" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 갈 사람 태그하기",fit("같이 갈 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"공식 안내 기준 · 방문 전 공지 재확인",fit("공식 안내 기준 · 방문 전 공지 재확인","Bold",36,M),MINT,4)
    else:
        col=MINT
        d.rounded_rectangle([360,800,720,880],radius=40,fill=col); t(d,(cx,840),s["state"],font("Black",44),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        tt=s["title"][0]
        t(d,(cx,1040),tt,fit(tt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
