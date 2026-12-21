import re,json,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
ids="10002524 10000130 10001981 10002324 10002379 10000113 cut40-1k cut40-500 10001708 742844 10001109 10000583 10000114 10001980 10000492 10002380 10000913 10002377 10000912 10000165 10000914 10001709 10002534 10000994 10001710 10002456 10002378 10001339 10000104 10002526".split()
H={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130 Safari/537.36'}
def get(i):
    for k in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request(f'https://item.rakuten.co.jp/kawasui/{i}/',headers=H),timeout=25).read()
            open(f'_raw/{i}.html','wb').write(b);break
        except Exception as e: time.sleep(3)
    t=b.decode('euc-jp','ignore');g=lambda r:(re.search(r,t) or [None,None])[1]
    pr=sorted({int(x) for x in re.findall(r'"taxIncludedPrice":(\d+)',t)})
    return i,dict(sg='"isSocialGift":true' in t,prices=pr,name=g(r'<meta property="og:title" content="([^"]*)"'),img=g(r'<meta property="og:image" content="([^"]*)"'),
      noshi=('のし' in t or '熨斗' in t),box='化粧箱' in t,joon='常温' in t,
      sku=re.findall(r'"skuName":"([^"]{1,40})"',t)[:12] or re.findall(r'"selectorValues":\[([^\]]{1,200})\]',t)[:6])
with ThreadPoolExecutor(4) as ex: d=dict(ex.map(get,ids))
json.dump(d,open('tools/items.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for i,v in d.items(): print(i,'G' if v['sg'] else '-',v['prices'][:1],v['prices'][-1:], 'のし' if v['noshi'] else '','箱' if v['box'] else '', (v['name'] or '')[6:80])
