"""the pages whose texts hold signs that nobody can read, for legible.js. usage: ctrl_list.py <site>"""
import json,re,sys,os,pathlib
D=sys.argv[1]+'/data/'; C=re.compile('[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f-]'); o=[]
def walk(v):
    if isinstance(v,str): yield v
    elif isinstance(v,list):
        for x in v: yield from walk(x)
    elif isinstance(v,dict):
        for x in v.values(): yield from walk(x)
on=json.load(open(D+'team.json')).get('on',[]) if os.path.exists(D+'team.json') else []
for f in sorted(os.listdir(D)):
    if not re.match(r'(e|h)\d+\.json$|rv\w{8}\.json$',f): continue
    for i,v in json.load(open(D+f,encoding='utf8')).items():
        if any(C.search(s) for s in walk(v)):
            k,n=(i[0],i[1:]) if f[0]=='r' else (f[0],i); o.append(f"task-{n}{'-demanding' if k=='h' else ''}{'+team' if f[0]=='r' and k in on else ''}")
pathlib.Path(__file__).with_name('ctrl_list.json').write_text(json.dumps(sorted(set(o)))); print(len(set(o)))
