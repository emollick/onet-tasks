import json,re,sys,time,html,os
from concurrent.futures import ThreadPoolExecutor
import requests
D=json.load(open(sys.argv[1])); out=sys.argv[2]
done={}
if os.path.exists(out):
    for l in open(out):
        r=json.loads(l)
        if r.get('http')==200: done[r['code']]=r
todo=[c for c in D['occ'] if c not in done]
s=requests.Session(); s.headers['User-Agent']='research-data-fetch/1.0'
def field(t,label):
    m=re.search(r'<dt[^>]*>\s*'+label+r'.*?</dt>\s*<dd[^>]*>(.*?)</dd>',t,re.S)
    if not m: return None
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',m.group(1)))).strip()
def get(c):
    for k in range(4):
        try:
            r=s.get('https://www.onetonline.org/link/summary/'+c,timeout=40)
            if r.status_code==200: break
        except Exception as e: r=None
        time.sleep(3*(k+1))
    time.sleep(0.8)
    if r is None: return dict(code=c,http=0)
    t=r.text; i=t.find('id="WagesEmployment"'); seg=t[i:i+60000] if i>0 else ''
    yr=re.search(r'Median wages\s*<small[^>]*>\((\d{4})\)',seg)
    return dict(code=c,http=r.status_code,wage=field(seg,'Median wages'),emp=field(seg,'Employment'),growth=field(seg,'Projected growth'),openings=field(seg,'Projected job openings'),inds=field(seg,'Top industries'),wyear=yr and yr.group(1),
        note=(re.search(r'(data collected from|data for)[^<]{0,160}',re.sub(r'<[^>]+>','',seg)) or [None])[0])
with ThreadPoolExecutor(3) as ex, open(out,'a') as f:
    for r in ex.map(get,todo): f.write(json.dumps(r)+'\n'); f.flush()
print('done',len(todo))
