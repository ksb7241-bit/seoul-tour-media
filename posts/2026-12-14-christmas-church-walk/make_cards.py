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
 dict(label="01",title=["중림동 약현성당","국내 첫 벽돌 성당"],rows=[("위치","서울 중구 청파로 447-1 · 서울역·충정로역 사이"),("역사","1892년 준공 · 국내 최초 근대식 벽돌 성당 · 사적"),("설계","명동대성당과 같은 코스트 신부"),("포인트","오후 4~5시, 장미창으로 드는 빛")],
      hook="코스 시작은 서울역 근처",reel=["1892년 국내 첫 벽돌 성당","오후 4~5시 장미창 빛 맛집"]),
 dict(label="02",title=["정동제일교회","벧엘예배당"],rows=[("위치","서울 중구 정동길 46 · 덕수궁 돌담길 따라"),("역사","1895년 착공 · 최초의 현대식 개신교 교회 건물"),("문화유산","사적 · 붉은 벽돌 고딕 창의 빅토리아풍"),("포인트","정동길 산책하며 들르기 좋은 곳")],
      hook="덕수궁 돌담길 따라 걷다 보면",reel=["최초의 현대식 개신교 교회 건물","정동길 산책 코스로 딱"]),
 dict(label="03",title=["성공회","서울주교좌성당"],rows=[("위치","서울 중구 세종대로21길 15 · 덕수궁·서울도서관 옆"),("역사","1926년 축성 → 1996년 원설계대로 완공"),("양식","로마네스크 + 기와 얹은 종탑"),("포인트","은은한 오방색 톤 스테인드글라스")],
      hook="올해로 축성 100년",rt="성공회 서울주교좌성당",reel=["로마네스크 + 기와 종탑","오방색 스테인드글라스"]),
 dict(label="04",title=["명동대성당","순수 고딕의 정석"],rows=[("위치","서울 중구 명동길 74"),("역사","1892년 착공 · 1898년 준공 · 사적"),("양식","국내 유일의 순수 고딕 벽돌 건물"),("연계","청계천 서울빛초롱축제(~1/31, 18~23시)까지")],
      hook="코스 마지막은 명동",reel=["1898년 준공 순수 고딕 성당","빛초롱축제까지 이어 걷기"]),
 dict(kind="end",label="SAVE",title=["성탄 데이트","코스 저장하기"],rows=[("코스","약현성당 → 정동교회 → 성공회 → 명동성당"),("매너","미사·예배 중엔 조용히, 내부 촬영은 안내 따르기"),("일정","성탄 미사·예배 시간은 각 성당·교회 공지 확인"),("팁","해 질 무렵 출발하면 명동에서 야경까지")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["크리스마스엔","100년 성당 산책"],label="서울 중구 · 연말 데이트 코스",
            sub=["약현성당 → 정동교회 → 성공회 → 명동대성당","서울역·시청·명동을 잇는 걷기 코스"],credit=cred(0),page=pg)
    else:
        im=editorial_slide(CRED[i]["file"],s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 같이 걸을 사람 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else ["저장하고 같이 갈 사람 태그!"]),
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
        t(d,(cx,790),"서울 연말 데이트 코스",fit("서울 연말 데이트 코스","Black",50,M),MINT,5)
        for k,l in enumerate(["크리스마스엔","성당 산책"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="100년 역사 성당·교회 4곳" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 걸을 사람 태그하기",fit("같이 걸을 사람 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"미사·예배 중엔 조용히 · 일정은 각 성당 공지 확인",fit("미사·예배 중엔 조용히 · 일정은 각 성당 공지 확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        rt=s.get("rt",s["title"][0]); t(d,(cx,1040),rt,fit(rt,"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
