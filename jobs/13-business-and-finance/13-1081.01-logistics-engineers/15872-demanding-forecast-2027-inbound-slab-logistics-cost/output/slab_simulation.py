"""
Inbound slab simulation, Arlington Point berth to the Tensaw Works dock, calendar 2027.

What it does: works every ship in the vessel program through the one slab berth, loads and tows the barges under
agreement HS-MTA-2209, settles laytime by charter, and repeats the year 10,000 times with different ship arrival
dates, weather and river. It writes one file laid out exactly like the "Sim results" sheet of the cost workbook.

How to run:  python3 slab_simulation.py <folder with the source files> sim_results.csv
             add 0.05 at the end for a two-minute trial. A full run takes about half an hour.
Needs:       Python 3 with numpy, pandas and openpyxl. Source files keep their names and column layout.
Then:        open the csv, select all, copy, and paste over "Sim results" in the workbook at cell A1.

What to edit when things change:
  vessel program      save the new revision under the old file name (or change the name in load()); keep TW27-nnn numbers
  dock draft dates    cut_from and cut_to in one()
  laytime terms       TERMS
  restriction rule    restricted_flags();  tow limits: cap=6 / cap=4 in simulate()
  prices              the block headed "prices used only for the spread of the year's total"
"""
import sys, os, numpy as np, pandas as pd
from multiprocessing import Pool
ST=1.10231                       # TS-0417 art. 6.2
T0=pd.Timestamp('2024-12-01')    # hour zero for all clocks
DAY=24.0
DOCK_RATE=365000*12/8760.     # short tons an hour
DOCK_SURGE=36000.             # short tons; largest surge above that rate in the trip log was 35,559
def hrs(x): return (pd.Timestamp(x)-T0)/pd.Timedelta('1h')

# ---------- contract laytime terms (Slab_Charter_Recaps.docx) ----------
TERMS={ # charter: (mt per day, demurrage $/day, despatch share of demurrage, Sundays+holidays excluded)
 'COA-AR-19':(12000,21500,.5,False),'COA-AR-19-27':(12000,24500,.5,False),
 'COA-PN-07':(10000,17000,0.,False),'COA-PN-07-27':(10000,19500,0.,False),
 'CFR-KM':(12000,24000,.5,True),'CFR-KM-27':(12000,27500,.5,True)}
def shex_excluded(ts):
    if ts.dayofweek==6: return True
    if (ts.month,ts.day) in ((1,1),(7,4),(12,25)): return True
    if ts.month==9 and ts.dayofweek==0 and ts.day<=7: return True
    if ts.month==11 and ts.dayofweek==3 and 22<=ts.day<=28: return True
    return False

def restricted_flags(stage):
    """HS-MTA-2209 art. 4.1: on at >=9.0 ft; off after the 2nd consecutive day below 8.5 ft; gaps carry forward."""
    out=[];on=False;below=0
    for x in stage:
        if x==x:
            if not on:
                if x>=9.0: on=True;below=0
                out.append(on);continue
            out.append(True); below=below+1 if x<8.5 else 0
            if below>=2: on=False;below=0
        else: out.append(on)
    return np.array(out)

class Data: pass
def load(inp):
    D=Data(); p=lambda f: os.path.join(inp,f)
    t=pd.read_csv(p('Barge_Trip_Log_2025-2026.csv'),parse_dates=['placed_at_terminal','loaded','departed_terminal','arrived_mill_dock','unloaded','released_empty_at_terminal'])
    t.columns=['trip','barge','source','pl','ld','st','tow','dep','arr','un','rel','bd','n','hw']
    d=pd.read_csv(p('Terminal_Daily_Log_2025-2026.csv'),parse_dates=['date']); d.columns=['date','v','hrs','wx','mt','dir','gr']
    g=pd.read_csv(p('River_Gauge_TW1_Daily_2016-2026.csv'),parse_dates=['date']); g.columns=['date','s','r']; g['hw']=restricted_flags(g.s)
    v=pd.read_excel(p('Vessel_Log_2025-2026.xlsx'),sheet_name=0,header=3); v.columns=['v','name','sup','ch','lo','lc','nor','st','en','mt','stn','rem']
    pr=pd.read_excel(p('Slab_Vessel_Program_2027_rev4.xlsx'),sheet_name=0,header=3); pr.columns=['mon','v','sup','port','ch','lo','lc','mt','grade','status','rem']
    D.t,D.d,D.g,D.v=t,d,g,v; D.prog=pr[pr.v.str.startswith('TW')].reset_index(drop=True)
    H=pd.Timedelta('1h'); t['hw']=t.hw.notna()
    # barge cycle legs, by restriction status on the day the tow leaves
    D.loadleg=((t.ld-t.pl)/H).values
    tw=t.drop_duplicates('tow')
    D.river={h:((x.arr-x.dep)/H).values for h,x in tw.groupby('hw')}
    D.dock={h:((x.un-x.arr)/H).values for h,x in t.groupby('hw')}
    D.ret={h:((x.rel-x.un)/H).values for h,x in t.groupby('hw')}
    k=t.groupby('tow').agg(dep=('dep','first'),n=('trip','size'),f=('ld','min'),l=('ld','max'),hw=('hw','first'))
    D.lagfull=((k.dep-k.l)/H)[(k.n==6)|(k.hw&(k.n==4))].values
    D.lagfull=D.lagfull[D.lagfull<20]
    D.lagshort=((k.dep-k.f)/H-36)[(k.n<6)&~k.hw].values; D.lagshort=D.lagshort[D.lagshort>0]
    D.full=t.st[t.st>1550].values; D.payload96=D.full.mean()
    # discharge rate (mt per weather-free hour) and share landed on the apron, full berth days
    f=d[(d.hrs>=24)].copy(); f['hw']=g.set_index('date').hw.reindex(f.date).values.astype(bool); f['rate']=f.mt/(f.hrs-f.wx); f['gs']=f.gr/(f.dir+f.gr)
    D.rate={h:x.rate.values for h,x in f.groupby('hw')}; D.gs={h:x.gs.values for h,x in f.groupby('hw')}
    w=d.drop_duplicates('date'); D.wx={m:x.wx.values for m,x in w.groupby(w.date.dt.month)}
    # berth change time and arrival offset from laycan opening, by charter family
    vv=v.dropna(subset=['en']).sort_values('st').reset_index(drop=True); prev=vv.en.shift()
    q=(prev>vv.nor); base=prev.where(q,vv.nor); lag=((vv.st-base)/H); D.berthlag={b:lag[q==b].iloc[1 if not b else 0:].values for b in (False,True)}
    v2=v.dropna(subset=['nor']); off=(v2.nor-v2.lo)/pd.Timedelta('1D'); D.off={c[:6]:off[v2.ch==c].values for c in v2.ch.unique()}
    # river blocks
    gg=g.set_index('date').hw; D.hw=gg
    ja=gg[(gg.index.month<=4)].groupby(gg[(gg.index.month<=4)].index.year).sum(); D.ja=ja
    yrs=list(ja.sort_values(kind='stable').index); n=len(yrs)
    D.outlook=(.40,.33,.27); e=np.array([0,n/3,2*n/3,n]); wt={}
    for i,y in enumerate(yrs): wt[y]=sum(D.outlook[k]*max(0,min(i+1,e[k+1])-max(i,e[k]))/(n/3) for k in range(3))
    D.wt=wt
    # 24-month calendar Dec 2024.. used for month lookups
    D.days=pd.date_range(T0,'2028-06-30'); D.monidx=(D.days.year-2024)*12+D.days.month-12   # Dec24=0, Jan25=1 ... Jan27=25
    D.shex=np.array([shex_excluded(x) for x in D.days]); D.mon=np.array(D.days.month)
    D.mstart=np.array([hrs(x) for x in pd.date_range(T0,'2028-07-01',freq='MS')])
    return D

def settle(nor,en,mt,ch,wx,shex):
    """Laytime statement. Reproduces every statement 'agreed in full' in the settlement log to the cent."""
    rate,dem,dh,sx=TERMS[ch]; allowed=mt/rate*24.; cur=nor+12.; used=0.
    while cur<en:
        k=int(cur//24); e=min(en,(k+1)*24.); f=0. if (sx and shex[k]) else 1-wx[k]/24.
        h=(e-cur)*f
        if used+h>allowed and f>0: return (en-(cur+(allowed-used)/f))/24.*dem
        used+=h; cur=e
    return -(allowed-used)/24.*dem*dh

def simulate(D,rng,ra,vessels,hwf,wx,payload_cut,m0,nm,fixed_nor=None,outage=None):
    """vessels: list of (id, charter, laycan-open hour, mt). payload_cut(hour)->st less per barge.
       m0 = first month index reported, nm months. Returns dict of monthly arrays."""
    ms=D.mstart; R={k:np.zeros(nm) for k in ('st','gr','tows','assist','bd','unl','loads','dem','dem_n','demAR','demPN','demKM','desp')}
    def mi(h): return int(np.searchsorted(ms,h,side='right'))-1
    # arrivals
    A=[]
    for i,(vid,ch,lo,mt) in enumerate(vessels):
        o=D.off[ch[:6]]; nor=fixed_nor[i] if fixed_nor is not None and fixed_nor[i] is not None else lo+24*max(0.2,(ra.choice(o)+ra.normal(0,.5)))
        A.append((nor,i))
    A.sort(); prev=-1e9; loads=[]; apron=0.; share={}; dtl=[]
    for nor,i in A:
        vid,ch,lo,mt=vessels[i]; q=prev>nor; st=max(prev,nor)+rng.choice(D.berthlag[q])
        if outage and st<outage[1] and st>=outage[0]: st=outage[1]+rng.random()*6
        left=mt; cur=st; direct=0.; tl=[st]; cum=[0.]
        while left>1e-6:
            k=int(cur//24); e=(k+1)*24.; r=bool(hwf[k]); rt=rng.choice(D.rate[r])*(1-wx[k]/24.)
            if outage and outage[0]<=cur<outage[1]: rt=0.
            q_=rt*(e-cur); m=min(q_,left); e=cur+m/rt if m<q_ else e
            s=m*ST; gr=s*rng.choice(D.gs[r]); direct+=s-gr; apron+=gr
            mm=mi(cur)-m0
            if 0<=mm<nm: R['st'][mm]+=s; R['gr'][mm]+=gr; share[(vid,mm)]=share.get((vid,mm),0)+m
            left-=m; cur=e; tl.append(cur); cum.append(direct)
        en=cur; a=settle(nor,en,mt,ch,wx,D.shex); mm=mi(en)-m0
        if 0<=mm<nm: R['dem'][mm]+=a; R['dem_n'][mm]+=1; R['dem'+{'COA-AR':'AR','COA-PN':'PN','CFR-KM':'KM'}[ch[:6]]][mm]+=a; R['desp'][mm]+=min(a,0.)
        dtl.append((vid,nor,st,en,a))
        # direct barges: placed about 12 h ahead of their slot in the discharge
        done=0.; W=[]
        while done<direct-.05:
            cut=payload_cut(float(np.interp(done,cum,tl))); w=min(rng.choice(D.full)-cut,direct-done); W.append((done,w)); done+=w
        pos=np.interp([x[0] for x in W],cum,tl); L=rng.choice(D.loadleg,len(W)); dd=rng.normal(-12.3,3.6,len(W))
        for j,(x,w) in enumerate(W):
            late=rng.uniform(5,30) if j==len(W)-1 and w<1440 else 0
            p=pos[j]+dd[j]+late; loads.append((p+L[j],p,w))
        # apron slab reloaded once the hatch is finished, full barges only; the rest waits for the next ship
        c=en+rng.uniform(7,32)
        while apron>1712-payload_cut(c):
            cut=payload_cut(c); w=rng.choice(D.full)-cut; apron-=w; p=c-rng.choice(D.loadleg); loads.append((c,p,w)); c+=rng.uniform(1,21)
        prev=en
    loads.sort(); n=len(loads); i=0; trips=[]
    while i<n:
        f0=loads[i][0]; cap=6
        for _ in range(2):
            j=i
            while j<n and j-i<cap and loads[j][0]<=f0+36: j+=1
            full=(j-i)==cap; dep=loads[j-1][0]+rng.choice(D.lagfull) if full else f0+36+rng.choice(D.lagshort)
            r=bool(hwf[int(dep//24)])
            if r and cap==6: cap=4; continue
            break
        if not r and cap==4: r=bool(hwf[int(dep//24)])
        k=j-i; mm=mi(dep)-m0
        if 0<=mm<nm: R['tows'][mm]+=1; R['assist'][mm]+=r; R['loads'][mm]+=k
        arr=dep+rng.choice(D.river[r]); un=arr+rng.choice(D.dock[r],k); ret=rng.choice(D.ret[r],k)
        for x in range(k): trips.append((un[x],loads[i+x][1],loads[i+x][2],ret[x]))
        i=j
    # Mill Dock limit: 365,000 st a month (R. Lynch), with room for the largest surge seen in the 2025-26 log
    trips.sort(); level=0.; clock=-1e9; R['dockwait']=np.zeros(nm)
    for un,a,w,ret in trips:
        t=max(un,clock); level=max(0.,level-DOCK_RATE*(t-clock)); 
        if level+w>DOCK_SURGE: x=(level+w-DOCK_SURGE)/DOCK_RATE; t+=x; level-=x*DOCK_RATE
        level+=w; clock=t; u=mi(t)-m0
        if 0<=u<nm: R['unl'][u]+=w; R['dockwait'][u]+=(t-un)/24.
        e=t+ret; ma=mi(a)
        while True:
            z=min(e,ms[ma+1])
            if 0<=ma-m0<nm: R['bd'][ma-m0]+=(z-a)/24.
            a=z; ma+=1
            if a>=e: break
    R['share']=share; R['dtl']=dtl; return R

# ---------------- 2027 set-up -----------------
M27=25; NM=14                     # report Dec 2026 (index 0) .. Jan 2028 (index 13)
def vessels_2027(D): return [(x.v,x.ch,hrs(x.lo),float(x.mt)) for x in D.prog.itertuples()]
def rescale(V,n27):
    """Same size/supplier mix and spacing, different number of 2027 liftings."""
    a=[x for x in V if x[0].startswith('TW26')]; b=[x for x in V if x[0].startswith('TW27')]; n=len(b)
    lo=np.array([x[2] for x in b]); u=(np.arange(n27)+.5)*n/n27-.5; l2=np.interp(u,np.arange(n),lo); s=np.clip(np.round(u).astype(int),0,n-1)
    return a+[(f'X{i:03d}',b[k][1],l2[i],b[k][3]) for i,k in enumerate(s)]
def river_2027(D,rng,force=None,even=False):
    """Daily restriction flags for Dec 2026 - Jun 2028. Jan-Jul comes from one historical year, weighted by the
       40/33/27 outlook; Aug-Dec from another; so no winter is counted twice."""
    yrs=np.array(list(D.wt)); w=np.array([D.wt[y] for y in yrs]); w=w/w.sum()
    y1=force if force else int(rng.choice(yrs) if even else rng.choice(yrs,p=w)); y2=int(rng.integers(2016,2026)); y0=y1-1 if y1>2016 else int(rng.integers(2016,2026))
    f=np.zeros(len(D.days),bool)
    def put(yr,y,a,b):
        for k in range(int(hrs(f'{yr}-{a}-01')//24),int(hrs(f'{yr}-{b}-01')//24) if b<=12 else int(hrs(f'{yr+1}-01-01')//24)):
            x=D.days[k]; dd=28 if (x.month==2 and x.day==29) else x.day
            f[k]=D.hw.get(pd.Timestamp(y,x.month,dd),False)
    put(2026,y0,12,13); put(2027,y1,1,8); put(2027,y2,8,13); y3=int(rng.integers(2016,2027)); put(2028,y3,1,3)
    return f,y1,y2
def weather(D,rng):
    w=np.zeros(len(D.days)); k0=int(hrs('2026-11-30')//24)
    for k in range(k0,len(w)): w[k]=rng.choice(D.wx[D.mon[k]])
    return w
CUT=6*195*35/12*62.4/2000                         # st per barge for 6 in of draft; see Draft sheet
G=None
def _init(inp): 
    global G; G=load(inp)
def one(a):
    seed,kw=a; D=G; V=vessels_2027(D)
    env,ra,rng=[np.random.default_rng([seed,k]) for k in (1,2,3)]   # separate streams so cases share rivers, weather and arrivals
    if kw.get('n27'): V=rescale(V,kw['n27'])
    V=[x for x in V if x[0] not in kw.get('drop',[])]
    for x in kw.get('extra',[]): V=V+[tuple(x)]
    f,y1,y2=river_2027(D,env,kw.get('force'),kw.get('even',False)); wx=weather(D,env)
    a0,b0=hrs(kw.get('cut_from','2026-12-30')),hrs(kw.get('cut_to','2027-06-29')); pc=lambda h: CUT if a0<=h<b0 else 0.
    fn=[hrs('2026-11-30 15:05')]+[None]*(len(V)-1)          # TW26-041 had arrived when the log closed
    og=None
    if kw.get('outage'): s=hrs('2027-01-05')+env.random()*340*24; og=(s,s+kw['outage']*24)
    r=simulate(D,rng,ra,V,f,wx,pc,M27-1,NM,fn,og)
    r.update(y1=y1,y2=y2,seed=seed,hwd=np.array([f[int(hrs(x)//24):int(hrs(x+pd.offsets.MonthBegin(1))//24)].sum() for x in pd.date_range('2026-12-01','2028-01-01',freq='MS')]))
    z=[(x[1],x[2],x[3],x[4]) for x in r.pop('dtl')]; r['wait']=np.array([(x[1]-x[0])/24 for x in z],dtype='f4'); r['berth']=np.array([(x[2]-x[1])/24 for x in z],dtype='f4'); r['demv']=np.array([x[3] for x in z],dtype='f4')
    if not kw.get('share'): r.pop('share')
    return r
def run(inp,n,seed=1,**kw):
    with Pool(initializer=_init,initargs=(inp,)) as p: return p.map(one,[(seed*1_000_000+i,kw) for i in range(n)],chunksize=20)

# ---------------- prices used only for the spread of the year's total (the workbook re-prices the forecast itself) -----
DIESEL_HIST=[3.31,3.38,3.42,3.36,3.29,3.25,3.31,3.42,3.45,3.47,3.43,3.46,3.41,3.37,3.40,3.49,3.58,3.63,3.66,3.61,3.58,3.62,3.64,3.57]
DIESEL_LAG=np.array([3.52,3.50,3.54,3.60,3.64,3.66,3.65,3.63,3.66,3.70,3.68,3.62])   # Dec 2026 .. Nov 2027, sets Jan .. Dec surcharge
_F=.6*169.9/164.2+.4*152.1/148.6; TOW=round(11790*_F); ASSIST=round(3250*_F)
R1=np.array([5.98,5.34,4.81]); R2=np.round(R1*1.029+1e-9,2); REH=np.array([3.25]*6+[round(3.25*1.029+1e-9,2)]*6)
WHARF=np.array([1.49]*9+[1.55]*3); MDAYS=np.array([31,28,31,30,31,30,31,31,30,31,30,31]); HIRE,SUPP=388.,620.
CYTD_NOV=209050.2+245867.8+180827.9+210394.6+163804.9     # short tons discharged Jul-Nov 2026, GL 5410
DOCK_FIX,DOCK_VAR,DOCK_SE=299025.956*1.03**2,1.043*1.03**2,5540*1.03**2     # 'Dock cost fit' sheet
FLEETS=[24,30,36,42,48,54,60]; NOM=30
def stack(r,k): return np.array([x[k] for x in r])
def tier(c0,c1,r):
    b=[0,1.5e6,2.5e6,1e12]; return sum(r[k]*np.clip(np.minimum(c1,b[k+1])-np.maximum(c0,b[k]),0,None) for k in range(3))
def fsc(p): return .008*np.maximum(0,np.floor(np.round((p-2.70)/.05,6)))
def cost(r,N=NOM,random=False):
    n=len(r); st=stack(r,'st'); T=st[:,1:13]; L={}
    c=np.cumsum(np.c_[CYTD_NOV+st[:,0],T[:,:6]],1); c2=np.cumsum(np.c_[np.zeros(n),T[:,6:]],1)
    L['5410']=np.c_[tier(c[:,:-1],c[:,1:],R1),tier(c2[:,:-1],c2[:,1:],R2)]
    L['5412']=stack(r,'gr')[:,1:13]*REH; L['5415']=T*WHARF
    L['5420']=stack(r,'tows')[:,1:13]*TOW; L['5422']=stack(r,'assist')[:,1:13]*ASSIST
    p=DIESEL_LAG; nz=0
    if random:
        g=np.random.default_rng(99); p=p+np.cumsum(g.normal(0,np.diff(DIESEL_HIST).std(ddof=1),(n,12)),1); nz=g.normal(0,DOCK_SE,(n,12))
    L['5424']=L['5420']*fsc(p); L['5430']=np.tile(N*MDAYS*HIRE,(n,1)); L['5432']=np.maximum(0,stack(r,'bd')[:,1:13]-N*MDAYS)*SUPP
    L['5440']=stack(r,'dem')[:,1:13]; L['5450']=DOCK_FIX+DOCK_VAR*stack(r,'unl')[:,1:13]+nz
    return L
def total(L): return sum(x.sum(1) for x in L.values())
def qbins(a,k): return np.array([x.mean() for x in np.array_split(np.sort(a),k)])

SHIP=62000.                      # one ship-equivalent, short tons
MONTHS=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
CASES=[  # name, replications, settings
 ('base',10000,dict(share=True)),
 ('nocut',3000,dict(cut_from='2030-01-01',cut_to='2030-01-02')),
 ('nocut2026',3000,dict(cut_from='2030-01-01',cut_to='2030-01-02',force=2026)),
 ('latedredge',2000,dict(cut_to='2028-06-01')),('outage7',3000,dict(outage=7)),
 ('mix_mayoct',3000,dict(extra=[('A1','CFR-KM-27',hrs('2027-05-24'),52000.),('A2','CFR-KM-27',hrs('2027-10-18'),53000.)]))
 ]+[(f'n{k}',2000,dict(n27=k)) for k in (50,53,56,59,65,68,71)]+[
 ('mix_2mar',3000,dict(extra=[('A1','COA-AR-19-27',hrs('2027-03-04'),56300.),('A2','COA-AR-19-27',hrs('2027-03-18'),56300.)])),
 ('mix_d2apr',3000,dict(drop=['TW27-020','TW27-022']))]
def month_cases(D):
    out=[]; P=D.prog
    for m in range(1,13):
        lo=hrs(f'2027-{m:02d}-06'); out.append((f'add{m:02d}',2000,dict(extra=[('ADD','COA-AR-19-27',lo,56300.)])))
        c=P[P.v.str.startswith('TW27')&(P.ch=='COA-AR-19-27')]; i=int(np.argmin([abs(hrs(x)-lo) for x in c.lo])); out.append((f'drop{m:02d}',2000,dict(drop=[c.v.iloc[i]])))
    return out

def grid(get,D):
    """Lay the results out exactly as the workbook's 'Sim results' sheet (columns C=Dec 2026, D..O=Jan..Dec 2027, P=year)."""
    G_=[]; pos={}
    def row(*x): G_.append(list(x)); return len(G_)
    b=get('base'); n=len(b)
    row('Simulation results (worked out outside Excel; pasted as values)')
    row(f'{n:,} simulated years of the revision 4 program. Method, test against 2025-26 and expiry rules: see "Read me". Re-run with slab_simulation.py and paste the new file over this sheet at A1.')
    row()
    row('1. Expected monthly drivers, revision 4 program','Unit','Dec 2026',*[m+' 2027' for m in MONTHS],'Year 2027')
    def drv(key,lab,unit,a,yr=True):
        pos[key]=row(lab,unit,*[float(x) for x in a[:13]],float(np.sum(a[1:13])) if yr else None)
    mn=lambda k: stack(b,k).mean(0)
    T=mn('st'); drv('T','Short tons discharged','st',T); drv('gr','Short tons landed on the apron','st',mn('gr')); drv('loads','Barge loads departing','loads',mn('loads')); drv('tows','Tows departing','tows',mn('tows'))
    drv('assist','Tows departing on a restricted day','tows',mn('assist')); drv('unl','Short tons unloaded at the Mill Dock','st',mn('unl')); drv('bd','Barge-days used','barge-days',mn('bd'))
    drv('demAR','Demurrage less despatch - Aroeira ships','USD',mn('demAR')); drv('demPN','Demurrage less despatch - Panuco ships','USD',mn('demPN')); drv('demKM','Demurrage less despatch - Kestrel ships','USD',mn('demKM'))
    drv('desp','  of which despatch earned (all ships)','USD',mn('desp')); drv('hwd','Restricted days on the river','days',mn('hwd')); drv('ships','Ships completing discharge','ships',mn('dem_n')); drv('dockwait','Barge-days lost waiting behind the 365,000 t/month dock limit','barge-days',mn('dockwait'))
    row()
    B2={k:stack(b[:2000],k)[:,1:13].mean(0) for k in ('st','dem','bd')}
    def effect(c):
        r=get(c); x=abs((stack(r,'st')[:,1:13].mean(0)-B2['st']).sum())/SHIP
        return (stack(r,'dem')[:,1:13].mean(0)-B2['dem'])/x,(stack(r,'bd')[:,1:13].mean(0)-B2['bd'])/x
    E={s:[effect(f'{s}{m:02d}') for m in range(1,13)] for s in ('add','drop')}
    for key,s,j,lab in (('demP','add',0,'2a. Demurrage added, USD, by ONE EXTRA ship-equivalent (62,000 st)'),('demM','drop',0,'2b. Demurrage change, USD, from ONE SHIP-EQUIVALENT FEWER'),('bdP','add',1,'2c. Barge-days added by ONE EXTRA ship-equivalent'),('bdM','drop',1,'2d. Barge-days change from ONE SHIP-EQUIVALENT FEWER')):
        row(lab+' - column = month the ship is added or dropped, row = month the effect lands','','',*MONTHS); pos[key]=len(G_)+1
        for k in range(12): row(MONTHS[k],'','',*[float(E[s][m][j][k]) for m in range(12)])
        row()
    # convexity
    row('3. Multiplier when several ships are added or dropped','Net ships','Demurrage','Barge-days','Checked against'); pos['phi']=len(G_)+1
    pts=[]
    for k in (50,53,56,59,65,68,71):
        r=get(f'n{k}'); dT=stack(r,'st')[:,1:13].mean(0)-B2['st']; s='add' if dT.sum()>0 else 'drop'; x=dT/SHIP
        li=[sum((E['add'] if x[m]>0 else E['drop'])[m][j].sum()*abs(x[m]) for m in range(12)) for j in (0,1)]
        pts.append((float(x.sum()),float((stack(r,'dem')[:,1:13].mean(0)-B2['dem']).sum()/li[0]),float((stack(r,'bd')[:,1:13].mean(0)-B2['bd']).sum()/li[1]),f'{k} ships evenly re-spaced'))
    i59=[i for i,p in enumerate(pts) if p[3].startswith('59')][0]; p=pts[i59]; pts[i59]=(p[0],1.3,1.0,'59 ships re-spaced (1.84) averaged with two April ships simply dropped (0.71)')
    pts+= [(-1.,1.,1.,'single ships'),(1.,1.,1.,'single ships')]; pts.sort(); row('',-999.,pts[0][1],pts[0][2],'held flat below the tested range')
    for p in pts: row('',*p)
    row('',999.,pts[-1][1],pts[-1][2],'held flat above the tested range'); pos['phiN']=len(pts)+2; row()
    # bins
    row('4. Barge-days in the month: 100 equally likely outcomes','','',*MONTHS); pos['bins']=len(G_)+1; bb=np.array([qbins(stack(b,'bd')[:,m],100) for m in range(1,13)]).T
    for i,x in enumerate(bb): row(f'outcome {i+1}','','',*[float(y) for y in x])
    row()
    # distribution
    row("5. Year's total cost: 200 equally likely outcomes, USD, at plan prices",'','',*[f'{N} barges' for N in FLEETS]); pos['distH']=len(G_); pos['dist']=len(G_)+1
    tt={N:total(cost(b,N,True)) for N in FLEETS}; qq=np.array([qbins(tt[N],200) for N in FLEETS]).T
    for i,x in enumerate(qq): row(f'outcome {i+1}','','',*[float(y) for y in x])
    pos['pct']=len(G_)+1; row('Average of all simulated years','','',*[float(tt[N].mean()) for N in FLEETS])
    for q in (10,50,80,90): row(f'{q}th percentile of all simulated years','','',*[float(np.percentile(tt[N],q)) for N in FLEETS])
    row('Share of simulated years above the average','','',*[float((tt[N]>tt[N].mean()).mean()) for N in FLEETS]); row()
    # river years
    Lb=cost(b); t0=total(Lb); y=np.array([x['y1'] for x in b]); ja=stack(b,'hwd')[:,1:5].sum(1)
    row('6. Cost of 2027 if January-July repeats a past river year, USD','Chance used','Restricted days Jan-Apr','Total cost','Against forecast','Demurrage','All other lines'); pos['river']=len(G_)+1
    for q in sorted(D.wt,key=lambda q:D.ja[q]):
        m=y==q; row(int(q),float(D.wt[q]),float(D.ja[q]),float(t0[m].mean()),float(t0[m].mean()-t0.mean()),float(Lb['5440'].sum(1)[m].mean()-Lb['5440'].sum(1).mean()),float((t0-Lb['5440'].sum(1))[m].mean()-(t0-Lb['5440'].sum(1)).mean()))
    row()
    # case differences by line, paired on the same simulated years
    keys=list(Lb); row('7. Other cases: change from the forecast by account, USD (same simulated years)','Change in tons',*keys,'Total'); pos['case']=len(G_)+1; pos['caseN']={}
    lab={'nocut':'No draft limit at the dock all year','nocut2026':'No draft limit and the 2026 river again','latedredge':'Dredging not finished in 2027: 9-0 all year','outage7':'Berth 2 East closed for seven days, random date','mix_mayoct':'The two withdrawn Kestrel ships come back',
         'n50':'50 ships','n53':'53 ships','n56':'56 ships','n59':'59 ships','n65':'65 ships','n68':'68 ships','n71':'71 ships','mix_2mar':'Two extra ships in March','mix_d2apr':'Two April ships dropped'}
    for c in lab:
        r=get(c); k=len(r); L=cost(r); B={j:Lb[j][:k].sum(1).mean() for j in keys}; d=[float(L[j].sum(1).mean()-B[j]) for j in keys]
        pos['caseN'][c]=row(lab[c],float(stack(r,'st')[:,1:13].sum(1).mean()-stack(b[:k],'st')[:,1:13].sum(1).mean()),*d,float(sum(d)))
    row()
    row('8. Barge hire plus supplementary, USD, if the year brings a different number of ships','','',*[f'{N} barges' for N in FLEETS]); pos['nom']=len(G_)+1
    for c,nn in (('n50',50),('n53',53),('n56',56),('n59',59),('base',62),('n65',65),('n68',68),('latedredge','62, 9-0 all year')):
        r=get(c); row(f'{nn} ships','','',*[float((cost(r,N)['5430']+cost(r,N)['5432']).sum(1).mean()) for N in FLEETS])
    row()
    row('9. Spread of barge hire plus supplementary at 62 ships, USD','','',*[f'{N} barges' for N in FLEETS]); pos['nomsp']=len(G_)+1
    h={N:(cost(b,N)['5430']+cost(b,N)['5432']).sum(1) for N in FLEETS}
    for q in (10,50,90): row(f'{q}th percentile','','',*[float(np.percentile(h[N],q)) for N in FLEETS])
    row('Share of simulated years in which this number is cheaper than 30','','',*[float((h[N]<h[30]).mean()) for N in FLEETS])
    sh={}
    for x in b:
        for (v,m),q in x['share'].items(): sh[(v,m)]=sh.get((v,m),0)+q/n
    mt={x.v:x.mt for x in D.prog.itertuples()}; row()
    row("10. Share of each ship's cargo expected to be discharged in each month (copy into the Ships sheet)",'','Dec 2026',*[m+' 2027' for m in MONTHS]); pos['share']=len(G_)+1
    for v in mt: row(v,'',*[float(sh.get((v,m),0)/mt[v]) for m in range(13)])
    stats=dict(mean=float(tt[NOM].mean()),p80=float(np.percentile(tt[NOM],80)),p10=float(np.percentile(tt[NOM],10)),p50=float(np.percentile(tt[NOM],50)),p90=float(np.percentile(tt[NOM],90)),p95=float(np.percentile(tt[NOM],95)),above=float((tt[NOM]>tt[NOM].mean()).mean()),wait=float(np.mean([x['wait'][5:].mean() for x in b])),unlP=(stack(b,'unl')[:,1:13]>350000).mean(0).tolist())
    return G_,pos,stats
if __name__=='__main__':
    import csv,time
    if len(sys.argv)<3: sys.exit('usage: python3 slab_simulation.py <folder with the source files> <output csv> [scale, default 1.0; 0.05 for a quick trial]')
    inp,out=sys.argv[1],sys.argv[2]; sc=float(sys.argv[3]) if len(sys.argv)>3 else 1.; D=load(inp); R={}
    for c,n,kw in CASES+month_cases(D):
        t=time.time(); R[c]=run(inp,max(60,int(n*sc)),seed=7,**kw); print(c,len(R[c]),f'{time.time()-t:.0f}s',flush=True)
    g_,_,s=grid(lambda c:R[c],D)
    with open(out,'w',newline='') as f: csv.writer(f).writerows(g_)
    print('expected total at plan prices',round(s['mean']),' 80th percentile',round(s['p80']),' reserve',round(s['p80']-s['mean']))
