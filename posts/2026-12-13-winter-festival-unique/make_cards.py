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
 dict(label="01",title=["겨울잠자기대회","DDP에서 꿀잠 승부"],rows=[("날짜","12/20(일) 오후 6시"),("장소","DDP 아트홀 1관 · 300명"),("신청","12/14(월)까지 온라인 · 결과 12/16"),("방식","30분 간격 4번 심박 측정, 변화 적으면 우승"),("시상","금·은·동상 + 베스트드레서상")],
      hook="신청 내일 마감!",reel=["12/20(일) 18시 · DDP","신청은 12/14까지"]),
 dict(label="02",title=["한강 나이트 사우나","청담대교 아래 핀란드식"],rows=[("기간","12/24(목) ~ 12/31(목)"),("시간","매일 16:00 ~ 22:00 · 하루 6회"),("장소","뚝섬한강공원 청담대교 하부"),("예약","12/30까지 사전예약 · 남은 회차 현장"),("준비","사우나에서 입을 옷 직접 챙기기")],
      hook="한겨울 한강에 야외 사우나",reel=["12/24~31 · 16~22시","회차당 최대 70명"]),
 dict(label="03",title=["로맨틱 한강","크리스마스마켓"],rows=[("기간","12/24(목) ~ 12/27(일), 4일만"),("마감","매일 21:00까지 (시작 시간 누리집 확인)"),("장소","뚝섬한강공원 한강플플(자벌레)·청담대교 하부"),("즐길것","마켓·푸드트럭·버스킹·포토존")],
      hook="사우나 끝나고 바로 옆 마켓",reel=["12/24~27 · 뚝섬한강공원","마켓·푸드트럭·버스킹"]),
 dict(label="04",title=["크리스마스·새해","광화문광장"],rows=[("12/25","K-퍼포먼스 경연 결선"),("12/25","거리 퍼레이드 (광화문·청계천)"),("1/2","새해 복(福) 놀이"),("1/3","한복 런웨이 (시민 참여)")],
      hook="결선 우승팀은 제야의 종 무대로",reel=["12/25 K-퍼포먼스 결선","1/3 한복 런웨이"]),
 dict(kind="end",label="SAVE",title=["연말 일정","저장해두기"],rows=[("12/14","겨울잠자기대회 신청 마감"),("12/20","겨울잠자기대회 · DDP"),("12/24~","한강 사우나 · 크리스마스마켓"),("12/25","광화문 결선 · 퍼레이드")]),
]
N=len(S)
for i,s in enumerate(S):
    pg=f"{i+1}/{N}"
    if s.get("kind")=="cover":
        im=editorial_cover(CRED[0]["file"],["한강에 야외 사우나,","DDP엔 겨울잠 대회?"],label="서울윈터페스티벌 · 이색 체험",
            sub=["겨울잠자기대회 신청 12/14 마감","한강 사우나·크리스마스마켓 12/24부터"],credit=cred(0),page=pg)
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
        t(d,(cx,790),"서울윈터페스티벌 이색 체험",fit("서울윈터페스티벌 이색 체험","Black",50,M),MINT,5)
        for k,l in enumerate(["한강 사우나에","겨울잠 대회?"]): t(d,(cx,910+165*k),l,fit(l,"Black",140,M),[WHITE,YEL][k],11)
        sub="겨울잠 대회 신청 12/14 마감" if mode!="story" else "프로필에서 새 게시물 확인하기"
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
