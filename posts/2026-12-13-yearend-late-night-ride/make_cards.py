import os, sys, json
from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc"
font=lambda w,s: ImageFont.truetype(F%w,s,index=1)
YEL=(255,232,64);WHITE=(255,255,255);PINK=(255,120,170);MINT=(120,240,210);NAVY=(30,20,60)
out=sys.argv[1]; CRED=json.load(open(out+"/photo_credits.json"))
LBL=["강남역 중앙버스정류장 자료사진","서울 택시 자료사진",None,"서울 시내버스 자료사진","서울역 광장 자료사진","강남역 자료사진"]
GRID=["서울역","용산역","강남역","수서역"]
S=[
 dict(kind="cover",title=["연말 모임","막차 놓쳐도","귀갓길 OK"],sub="12/17부터 버스 새벽 1시 · 심야택시 1천 대 · 임시 승차대",foot="옆으로 넘겨보기"),
 dict(title="심야 택시 1천 대 더",hook="목·금 밤 택시 잡기 전쟁 대비",rows=[("언제","매주 목·금 22:00~다음 날 02:00"),("규모","시간당 평균 24,200대 목표 (11월 23,200대)"),("단속","승차거부·부당요금 12/26까지 17곳"),("문의","다산콜센터 120")],reel=["목·금 22시~새벽 2시","시간당 24,200대 목표"]),
 dict(kind="grid",title="임시 택시 승차대 4곳",hook="심야승차지원단이 1:1로 안내",rows=[("날짜","12/17(목) · 18(금) · 24(목)"),("시간","23:30~다음 날 01:00")],reel=["12/17·18·24 밤 23:30~01:00","서울역·용산역·강남역·수서역"]),
 dict(title="버스 막차 새벽 1시",hook="11개 거점 지나는 87개 노선 (거점 정류소 기준)",rows=[("기간","12/17(목)~12/31(목)"),("제외","일요일·공휴일 (12/25 성탄절)"),("거점","홍대입구·강남역·종로2가·영등포·신촌·역삼"),("","여의도·건대입구·서울역·명동·구로역"),("올빼미","14개 노선 140→168대 (화~토)")],reel=["12/17~31 · 일요일·공휴일 제외","올빼미버스도 168대로 증차"]),
 dict(title="12월 귀갓길 달력",hook="캡처해두고 약속 날짜 잡기",rows=[("12/17 목","버스 막차 연장 시작 · 승차대 운영"),("12/18 금","임시 택시 승차대 운영"),("12/24 목","임시 택시 승차대 (마지막)"),("12/25 금","성탄절은 버스 연장 없음"),("12/31 목","버스 막차 연장 마지막 날")],reel=["17·18·24일 택시 승차대","25일·일요일은 버스 연장 없음"]),
 dict(kind="end",title=["송년회 단톡방에","공유 필수!"],lines=["같이 귀가할 친구 태그하기","저장해두고 막차 전에 꺼내 보기","서울 생활 꿀팁은 @seoul_tour_"],foot="서울시 공식 발표(12/9~10) 기준 · 현장 상황 따라 바뀔 수 있음 · 사진은 장소 자료사진"),
]
def t(d,xy,s,f,fill,stroke=0,anchor="mm"): d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0),anchor=anchor)
def fit(s,w,z,m):
    while z>14 and font(w,z).getlength(s)>m: z-=2
    return font(w,z)
def crop(c,W,H):
    im=Image.open(c["file"]).convert("RGB"); sc=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*sc)+1,int(im.height*sc)+1),Image.LANCZOS)
    l=int((im.width-W)*c.get("cx",.5)); u=(im.height-H)//2
    return im.crop((l,u,l+W,u+H))
def bg(W,H,i,dark):
    if S[i].get("kind")=="grid":
        base=Image.new("RGBA",(W,H),(12,10,30,255)); return base
    return Image.alpha_composite(crop(CRED[i],W,H).convert("RGBA"),Image.new("RGBA",(W,H),(8,6,28,dark)))
def grid(img,box,gap=12):
    x0,y0,x1,y1=box; w=(x1-x0-gap)//2; h=(y1-y0-gap)//2; d=ImageDraw.Draw(img)
    for k,c in enumerate(CRED[2]):
        x=x0+(k%2)*(w+gap); y=y0+(k//2)*(h+gap); img.paste(crop(c,w,h),(x,y))
        lb=GRID[k]; f=font("Black",36); tw=f.getlength(lb)
        d.rounded_rectangle([x+14,y+14,x+14+tw+36,y+70],26,fill=YEL); t(d,(x+32+tw/2,y+42),lb,f,NAVY)
def cred(i):
    if S[i].get("kind")=="grid":
        return "사진: Sharon Hahn Darlin (CC BY 2.0) · Mobius6, LERK (CC BY-SA 4.0) · Kth696586 (CC BY-SA 3.0) / Wikimedia Commons · 역 자료사진"
    return f"사진: {CRED[i]['artist']} / Wikimedia Commons ({CRED[i]['lic']}) · {LBL[i]}"
def rowsbox(img,rows,top,bottom,lab_w=170):
    ov=Image.new("RGBA",img.size); ImageDraw.Draw(ov).rounded_rectangle([80,top,1000,bottom],40,fill=(10,8,30,185),outline=(255,255,255,110),width=3)
    img.alpha_composite(ov);d=ImageDraw.Draw(img); n=len(rows); step=(bottom-top-60)/n
    for k,(a,b) in enumerate(rows):
        y=top+30+step*(k+.5)
        if a: t(d,(120,y),a,fit(a,"Black",34,lab_w),PINK,0,"lm")
        t(d,(120+lab_w+20,y),b,fit(b,"Bold",44 if n<5 else 40,880-lab_w-40),WHITE,0,"lm")
    return d
def feed(i):
    s=S[i];W,H=1080,1350;img=bg(W,H,i,85);d=ImageDraw.Draw(img);cx=540
    if s.get("kind")=="grid":
        grid(img,(60,525,1020,1000)); d=ImageDraw.Draw(img)
    t(d,(cx,70),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2); t(d,(1020,70),f"{i+1}/{len(S)}",font("Bold",28),WHITE,2,"rm")
    if s.get("kind")=="cover":
        d.rounded_rectangle([370,190,710,262],36,fill=PINK); t(d,(cx,224),"저장 필수",font("Black",38),WHITE)
        for k,l in enumerate(s["title"]): t(d,(cx,420+180*k),l,fit(l,"Black",160,960),YEL if k<2 else WHITE,10)
        t(d,(cx,1030),s["sub"],fit(s["sub"],"Bold",46,980),WHITE,5); t(d,(cx,1220),s["foot"],font("Bold",42),MINT,4)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,330+145*k),l,fit(l,"Black",120,960),YEL,9)
        for k,l in enumerate(s["lines"]):
            y=700+140*k; d.rounded_rectangle([110,y-52,970,y+52],52,fill=(255,255,255)); t(d,(cx,y),l,fit(l,"Black",46,800),NAVY)
        t(d,(cx,1220),s["foot"],fit(s["foot"],"Bold",30,980),WHITE,3)
    else:
        d.ellipse([482,150,598,266],fill=YEL); t(d,(cx,206),str(i),font("Black",70),NAVY)
        t(d,(cx,345),s["hook"],fit(s["hook"],"Bold",48,940),MINT,5); t(d,(cx,450),s["title"],fit(s["title"],"Black",100,980),YEL,9)
        if s.get("kind")=="grid": d=rowsbox(img,s["rows"],1020,1190)
        else: d=rowsbox(img,s["rows"],560,1150 if len(s["rows"])<5 else 1170, 190 if i==4 else 150)
        t(d,(cx,1245),"저장하고 같이 귀가할 친구 태그!",font("Bold",38),WHITE,4)
    t(d,(cx,1322),cred(i),fit(cred(i),"Regular",20,1040),WHITE,2); return img.convert("RGB")
def tall(i,mode="reel"):
    s=S[i];W,H=1080,1920;img=bg(W,H,i,105);d=ImageDraw.Draw(img);cx=540;M=820
    if s.get("kind")=="grid":
        grid(img,(130,300,950,760)); d=ImageDraw.Draw(img)
    t(d,(cx,150),cred(i),fit(cred(i),"Regular",20,1000),WHITE,2); t(d,(cx,250),"SEOUL TOUR · 서울투어",font("Bold",30),WHITE,2)
    if s.get("kind")=="cover":
        t(d,(cx,790),"연말 모임 귀갓길 꿀팁!",font("Black",50),MINT,5)
        for k,l in enumerate(["막차 놓쳐도","귀갓길 OK"]): t(d,(cx,910+165*k),l,fit(l,"Black",150,M),[WHITE,YEL][k],11)
        sub="버스 새벽 1시 · 심야택시 1천 대" if mode!="story" else "프로필에서 새 게시물 확인하기"
        t(d,(cx,1215),sub,fit(sub,"Black",52,M),MINT if mode=="story" else WHITE,6)
    elif s.get("kind")=="end":
        for k,l in enumerate(s["title"]): t(d,(cx,880+120*k),l,fit(l,"Black",100,M),YEL,9)
        t(d,(cx,1115),"같이 귀가할 친구 태그하기",fit("같이 귀가할 친구 태그하기","Black",50,M),WHITE,6)
        t(d,(cx,1190),"서울시 공식 발표 기준",font("Bold",36),MINT,4)
    else:
        d.ellipse([490,795,590,895],fill=YEL); t(d,(cx,843),str(i),font("Black",60),NAVY)
        t(d,(cx,945),s["hook"],fit(s["hook"],"Black",46,M),MINT,6); t(d,(cx,1040),s["title"],fit(s["title"],"Black",100,M),YEL,9)
        for k,l in enumerate(s["reel"]): t(d,(cx,1140+75*k),l,fit(l,"Black",50,M),WHITE,6)
    return img.convert("RGB")
for i in range(len(S)):
    feed(i).save(f"{out}/feed/{i+1:02d}.jpg",quality=92); tall(i).save(f"{out}/reel/{i+1:02d}.jpg",quality=92)
tall(0,"story").save(f"{out}/story.jpg",quality=92)
tall(0,"cover").save(f"{out}/cover.jpg",quality=92)
