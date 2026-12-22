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
 dict(label="01",title=["광진 아차산","새해맞이 축제"],rows=[("장소","아차산 어울림광장 · 07:00 레이저 쇼 시작"),("순서","합창 공연 → 덕담 → 카운트다운 → 일출"),("06~10시","소원등·LED 빛터널·포토존·운세 자판기"),("통제","0~9시 동의초 입구~어울림정원 삼거리 차량 X"),("주의","입산객 6천 명 넘으면 입산 통제 (6:30경 예상)")],
      hook="서울 대표 해맞이 산",reel=["1/1 오전 7시 레이저 쇼 시작","입산 통제 전 일찍 출발"]),
 dict(label="02",title=["성동 응봉산","팔각정"],rows=[("프로그램","새해 첫 북 타고 · 축하공연"),("체험","새해 소원지 작성"),("포인트","한강·서울숲 내려다보는 낮은 산"),("시간","일출 07:47 전후 · 세부는 성동구청 확인")],
      hook="한강 위로 뜨는 첫 해",reel=["새해 첫 북 타고 · 축하공연","한강 뷰 낮은 산"]),
 dict(label="03",title=["종로 인왕산","청운공원"],rows=[("프로그램","풍물패 길놀이 · 난타·성악·민요"),("체험","새해 소원지 달기"),("포인트","도심 빌딩 사이로 뜨는 해"),("시간","일출 07:47 전후 · 세부는 종로구청 확인")],
      hook="도심 한가운데 일출",reel=["풍물 길놀이 · 난타 · 민요","새해 소원지 달기"]),
 dict(label="04",title=["마포 하늘공원","월드컵공원"],rows=[("프로그램","대북 타고 · 축하공연"),("이벤트","새해 소망 해맞이 퍼포먼스"),("포인트","한강 쪽이 탁 트인 언덕 위 공원"),("시간","일출 07:47 전후 · 세부는 마포구청 확인")],
      hook="탁 트인 언덕 위 첫 해",reel=["대북 타고 · 축하공연","새해 소망 퍼포먼스"]),
 dict(label="05",title=["송파 올림픽공원","몽촌토성 망월봉"],rows=[("프로그램","축하공연 · 희망의 종 타종"),("체험","소원지 · 신년휘호 작성"),("이벤트","주민 새해 소망 영상 상영"),("시간","일출 07:47 전후 · 세부는 송파구청 확인")],
      hook="토성 언덕 위 첫 해",reel=["희망의 종 타종 · 축하공연","소원지 · 신년휘호"]),
 dict(kind="end",label="SAVE",title=["1월 1일","07:47 일출"],rows=[("일출","오전 7시 47분 (한국천문연구원)"),("이동","대중교통 추천 · 차량 통제 구간 있음"),("준비","핫팩·장갑 등 방한용품 필수"),("확인","날씨 따라 변경 → 구청 누리집·전화"),("집에서","12/23부터 웹게임 '랜선 해맞이'")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["새해 첫 해,","서울 어디서 볼까"],label="서울 해맞이 · 2027 정미년",
            sub=["서울시 발표 해맞이 행사 15곳 중 5곳 골라 정리","1월 1일 일출 오전 7시 47분 예상"],credit=cred(0),page=pg)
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
        t(d,(cx,790),"2027 정미년 해맞이",fit("2027 정미년 해맞이","Black",50,M),MINT,5)
        for k,l in enumerate(["새해 첫 해","서울 어디서 볼까"]): t(d,(cx,910+165*k),l,fit(l,"Black",130,M),[WHITE,YEL][k],11)
        sub="해맞이 명소 5곳 저장 필수" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 첫 해 볼 사람 태그하기",fit("같이 첫 해 볼 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"서울시 발표 기준 · 방문 전 구청 재확인",fit("서울시 발표 기준 · 방문 전 구청 재확인","Bold",36,M),MINT,4)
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
