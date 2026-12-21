"""
Test every crew and safety rule against the Schedule sheet of the finished workbook.
Shares no code with the program that drew the schedule.

    python check_workbook.py ../Kettleson_2026_creel_workbook.xlsx
"""
import openpyxl,datetime as dt,sys,collections
def audit(path):
    ws=openpyxl.load_workbook(path,data_only=False)['Schedule']
    hdr=None;R=[]
    for r in ws.iter_rows(values_only=True):
        if r[0]=='Shift': hdr=r;continue
        if hdr and r[0] and str(r[0]).startswith('K26-'): R.append(dict(zip(hdr,r)))
    def T(x): 
        h,m=map(int,x.split(':'));return h*60+m
    SUN=dict(zip([dt.date(2026,5,9)+dt.timedelta(7*k) for k in range(21)],"20:40 20:49 20:57 21:04 21:10 21:14 21:17 21:18 21:17 21:14 21:09 21:02 20:54 20:44 20:33 20:21 20:08 19:55 19:41 19:27 19:13".split()))
    out=[];A=lambda n,ok,d='':out.append((n,'OK' if ok else 'FAIL',d))
    D=[r['Date'].date() if isinstance(r['Date'],dt.datetime) else r['Date'] for r in R]
    A('One shift a day at most',len(set(D))==len(D),f'{len(D)} shifts on {len(set(D))} days')
    A('Dates inside May 9 to September 27',min(D)>=dt.date(2026,5,9) and max(D)<=dt.date(2026,9,27),f'{min(D):%b %-d} to {max(D):%b %-d}')
    hrs=sum(8*(2 if r['Second person'] else 1) for r in R);A('Paid hours, 8 per person per shift',hrs<=880,f'{hrs} of 880');A('Hours column agrees',hrs==sum(r['Paid hours'] for r in R))
    w=[T(r['Off water'])-T(r['On water']) for r in R];A('On the water 7.0 hours or less',max(w)<=420,f'longest {max(w)/60:.1f} h')
    A('On water 06:00 or later, off by 24:00',min(T(r['On water']) for r in R)>=360 and max(T(r['Off water']) for r in R)<=1440)
    bad=[]
    alone=[]
    for r,d in zip(R,D):
        s=SUN[max(k for k in SUN if k<=d)];s='19:11' if d==dt.date(2026,9,27) else s
        if r['Sunset']!=s:bad.append(d)
        if T(r['Off water'])>T(s) and not r['Second person']:bad.append(d)
        if not r['Second person']: alone.append(T(s)-T(r['Off water']))
    A('Two aboard on every shift that runs past sunset (F-12, App. B)',not bad,f'closest lead-alone finish {min(alone)} min before sunset')
    gaps=[((D[k+1]-D[k]).days*1440+T(R[k+1]['On water'])-30-T(R[k]['Off water'])-30)/60 for k in range(len(R)-1)]
    A('At least 9 h between paid end and next paid start',min(gaps)>=9,f'shortest {min(gaps):.1f} h')
    mon=lambda d:d-dt.timedelta(d.weekday());W=collections.defaultdict(set)
    for d in D:W[mon(d)].add(d.weekday())
    weeks=[dt.date(2026,5,11)+dt.timedelta(7*k) for k in range(20)]
    A('Lead: five shifts a week at most',max(len(W[x]) for x in weeks)<=5,f'most {max(len(W[x]) for x in weeks)}')
    A('Lead: two days off in a row every Monday-Sunday week',all(any(k not in W[x] and k+1 not in W[x] for k in range(6)) for x in weeks))
    om=[d for r,d in zip(R,D) if r['Second person']=='Omar Alvarez'];c=collections.Counter(mon(d) for d in om)
    A('Omar: June 1 to August 28, two a week at most',min(om)>=dt.date(2026,6,1) and max(om)<=dt.date(2026,8,28) and max(c.values())<=2,f'{len(om)} evenings')
    em=[d for r,d in zip(R,D) if r['Second person']=='Emeka Payne'];A('Emeka: six evenings at most, outside Omar\'s dates',len(em)<=6 and all(not dt.date(2026,6,1)<=d<=dt.date(2026,8,28) for d in em),', '.join(f'{d:%b %-d}' for d in em))
    A('Both opener days worked',{dt.date(2026,5,9),dt.date(2026,5,10)}<=set(D))
    bad=[]
    for r in R:
        for k in (1,2):
            s=T(r[f'Count {k} start']);e=s+(75 if s>=19*60 and r['Second person'] and k==2 else 65)
            if s<T(r['On water']) or e>T(r['Off water']):bad.append(r['Shift'])
        if T(r['Count 2 start'])<T(r['Count 1 start'])+65:bad.append(r['Shift'])
    A('Both counts fit inside the shift and do not overlap',not bad,'65 min by day, 75 allowed after dark')
    ff=[r for r,d in zip(R,D) if d==dt.date(2026,7,4)];A('Off the water before the July 4 north basin closure (21:00)',all(T(r['Off water'])<=1260 for r in ff))
    return out
if __name__=='__main__':
    for x in audit(sys.argv[1]): print(*x, sep=' | ')
