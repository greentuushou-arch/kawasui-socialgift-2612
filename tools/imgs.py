import json,re,urllib.request,io
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
d=json.load(open('tools/items.json',encoding='utf-8'))
H={'User-Agent':'Mozilla/5.0'}
def cands(i):
    t=open(f'_raw/{i}.html','rb').read().decode('euc-jp','ignore')
    u=[d[i]['img'].split('?')[0]]+re.findall(r'https://(?:tshop|shop)\.r10s\.jp/kawasui/cabinet/[^"\'\s?\\<>]+\.jpg',t)
    out=[]
    for x in u:
        x=x.replace('tshop.r10s.jp','shop.r10s.jp')
        if x not in out: out.append(x)
    return out[:8]
def fetch(a):
    i,k,u=a
    try:
        im=Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=20).read())).convert('RGB')
        return a,im
    except Exception: return a,None
jobs=[(i,k,u) for i in d for k,u in enumerate(cands(i))]
with ThreadPoolExecutor(8) as ex: r=dict(ex.map(fetch,jobs))
W=150;ids=list(d);s=Image.new('RGB',(8*W+80,len(ids)*(W+2)),'white');dr=ImageDraw.Draw(s);m={}
for n,i in enumerate(ids):
    dr.text((2,n*(W+2)+60),i,fill='black');m[i]=[]
    for (ii,k,u),im in r.items():
        if ii!=i or im is None: continue
        m[i].append(u);t=im.copy();t.thumbnail((W-3,W-3));s.paste(t,(80+k*W,n*(W+2)))
s.save('_raw/sheet.jpg',quality=80);json.dump({i:[u for (ii,k,u) in sorted(r) if ii==i] for i in ids},open('_raw/cands.json','w'),indent=0)
