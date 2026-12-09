import sys, json, urllib.request, urllib.error, urllib.parse, re
UA={"User-Agent":"SeoulTourMedia/1.1 (https://github.com/ksb7241-bit/seoul-tour-media; ksb7241@users.noreply.github.com) curl/8"}
def search(q, n=15):
    p={"action":"query","format":"json","generator":"search","gsrsearch":f"filetype:bitmap {q}","gsrnamespace":6,"gsrlimit":n,
       "prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":1600}
    import time
    for i in range(5):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(p),headers=UA),timeout=30)); break
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(8*(i+1))
    out=[]
    for pg in r.get("query",{}).get("pages",{}).values():
        ii=pg["imageinfo"][0]; m=ii.get("extmetadata",{})
        lic=m.get("LicenseShortName",{}).get("value","")
        artist=re.sub("<[^>]+>","",m.get("Artist",{}).get("value","")).strip()
        if not re.match(r"^(CC0|CC BY \d|CC BY-SA|Public domain)",lic): continue
        if ii["width"]<1200: continue
        out.append(dict(title=pg["title"],lic=lic,artist=artist,w=ii["width"],h=ii["height"],thumb=ii.get("thumburl"),page=ii["descriptionurl"]))
    return out
if __name__=="__main__":
    for x in search(sys.argv[1]): print(json.dumps(x,ensure_ascii=False))
