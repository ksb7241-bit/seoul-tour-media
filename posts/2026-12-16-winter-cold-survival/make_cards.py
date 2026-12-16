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
 dict(label="01",title=["광화문광장에","에어돔 쉼터 '온기소'"],rows=[("정체","난방·휴식 되는 이동식 에어돔 한파쉼터"),("기간","2026년 12월 ~ 2027년 2월 (서울시 계획)"),("장소","광화문광장·홍제폭포 등 사람 많은 곳"),("동네","한파쉼터 1,461곳 · 기후동행쉼터 409곳"),("찾기","서울안전누리 지도에서 위치 확인")],
      hook="추울 땐 돔 안으로",reel=["12~2월 · 광화문광장·홍제폭포","동네 한파쉼터 1,461곳"]),
 dict(label="02",title=["버스 기다릴 땐","엉뜨 온열의자"],rows=[("작동","바깥 기온 18℃ 이하면 자동 작동"),("온도","의자 약 38℃ (화상 방지 설정)"),("시간","중앙차로 정류소 오전 4시 ~ 자정"),("기간","보통 11월 ~ 3월 · 자치구별 다름"),("범위","서울 시내버스 정류소 약 98%")],
      hook="정류장 의자가 따뜻한 이유",reel=["18℃ 이하 자동 · 약 38℃","중앙차로 04시 ~ 자정"]),
 dict(label="03",title=["12월 31일 마감","에너지바우처"],rows=[("대상","생계·의료·주거·교육급여 수급 + 노인·영유아 등 세대"),("1인 세대","295,200원"),("2인 세대","407,500원"),("3인 세대","532,700원"),("4인 이상","701,300원"),("신청","동주민센터 방문 · 복지로 온라인")],
      sub=["사용 2027.5.31까지 · 문의 1600-3190"],hook="난방비 최대 70만 원대",reel=["1인 295,200원 ~ 4인+ 701,300원","12/31까지 주민센터·복지로"]),
 dict(label="04",title=["눈 오는 출근길","이렇게 바뀐다"],rows=[("지하철역","주변 312곳 제설전담팀 신설"),("제설제","살포 시간 60분 이내로 단축"),("2단계","출퇴근 집중배차 30분 연장"),("3단계","60분 연장 · 지하철 중단 시 대체버스"),("확인","TOPIS(topis.seoul.go.kr) 운행정보")],
      hook="폭설 땐 배차 연장",reel=["지하철역 312곳 제설전담팀","출퇴근 배차 30~60분 연장"]),
 dict(kind="end",label="SAVE",title=["추위 타는 친구","꼭 공유하기"],rows=[("온기소","광화문광장·홍제폭포 등 12~2월"),("온열의자","18℃ 이하 자동 · 약 38℃"),("바우처","12/31 마감 · 동주민센터·복지로"),("동파","수도계량기 보온 · 24시간 긴급복구"),("문의","다산콜센터 120 · 공식 공고 확인")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["꽁꽁 언 서울,","덜 춥게 사는 법"],label="서울 전역 · 생활정보",
            sub=["온기소·온열의자·에너지바우처(12/31 마감)","서울시 겨울철 종합대책 2026.11.15~2027.3.15"],credit=cred(0),page=pg)
    else:
        im=editorial_slide(CRED[i]["file"],s["title"],label=s["label"],rows=s["rows"],
            sub=(["저장하고 추위 타는 친구 태그! · 팔로우 @seoul_tour_"] if s.get("kind")=="end" else s.get("sub",["저장하고 추위 타는 친구 태그!"])),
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
        t(d,(cx,790),"서울시 겨울철 종합대책",fit("서울시 겨울철 종합대책","Black",50,M),MINT,5)
        for k,l in enumerate(["꽁꽁 언 서울","덜 춥게 사는 법"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="에너지바우처 12/31 마감" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"추위 타는 친구 태그하기",fit("추위 타는 친구 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"서울시 공식 발표 기준 · 방문 전 재확인",fit("서울시 공식 발표 기준 · 방문 전 재확인","Bold",36,M),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6)
        t(d,(cx,1040),s["title"][0],fit(s["title"][0],"Black",96,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(N): tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
