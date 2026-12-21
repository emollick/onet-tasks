import sys, openpyxl, os, json, collections, statistics
d=sys.argv[1]; out=sys.argv[2]
def rows(f):
    wb=openpyxl.load_workbook(os.path.join(d,f+".xlsx"),read_only=True); ws=wb.active
    it=ws.iter_rows(values_only=True); h=next(it)
    for r in it: yield dict(zip(h,r))
occ={}
for r in rows("Occupation Data"):
    occ[r['O*NET-SOC Code']]={'code':r['O*NET-SOC Code'],'title':r['Title'],'desc':r['Description'],'zone':None,'titles':[],'tasks':[]}
for r in rows("Job Zones"): occ[r['O*NET-SOC Code']]['zone']=r['Job Zone']
for r in rows("Sample of Reported Titles"): occ[r['O*NET-SOC Code']]['titles'].append(r['Reported Job Title'])
sw=collections.defaultdict(list)
for r in rows("Software Skills"):
    sw[r['O*NET-SOC Code']].append((r['In Demand']!='Y',r['Hot Technology']!='Y',r['Workplace Example']))
for c,l in sw.items(): occ[c]['software']=[x[2] for x in sorted(l)][:14]
tasks={}
for r in rows("Task Statements"):
    t={'id':r['Task ID'],'occ':r['O*NET-SOC Code'],'text':r['Task'],'type':r['Task Type'],'im':None,'rt':None,'ft':{},'dwa':[]}
    tasks[(t['occ'],t['id'])]=t; occ[t['occ']]['tasks'].append(t['id'])
for r in rows("Task Ratings"):
    t=tasks.get((r['O*NET-SOC Code'],r['Task ID']))
    if not t: continue
    if r['Scale ID']=='IM': t['im']=r['Data Value']
    elif r['Scale ID']=='RT': t['rt']=r['Data Value']
    elif r['Scale ID']=='FT': t['ft'][r['Category']]=r['Data Value']
for r in rows("Tasks to DWAs"):
    t=tasks.get((r['O*NET-SOC Code'],r['Task ID']))
    if t: t['dwa'].append(r['DWA Element ID'])
dwa={}
for r in rows("GWAs to IWAs to DWAs"):
    dwa[r['DWA Element ID']]=dict(gwa=r['GWA Element Name'],iwa=r['IWA Element Name'],dwa=r['DWA Element Name'])
json.dump({'occ':occ,'tasks':list(tasks.values()),'dwa':dwa},open(out,'w'))
n=[len(o['tasks']) for o in occ.values()]
print('occupations',len(occ),'with tasks',sum(x>0 for x in n),'without',sum(x==0 for x in n))
print('tasks',len(tasks),'unique ids',len({k[1] for k in tasks}),'per occ mean',statistics.mean([x for x in n if x]),'max',max(n))
print('type',collections.Counter(t['type'] for t in tasks.values()))
print('with IM',sum(t['im'] is not None for t in tasks.values()),'with DWA',sum(bool(t['dwa']) for t in tasks.values()))
print('zones',collections.Counter(o['zone'] for o in occ.values() if o['tasks']))
print('no task examples',[o['title'] for o in occ.values() if not o['tasks']][:100])
