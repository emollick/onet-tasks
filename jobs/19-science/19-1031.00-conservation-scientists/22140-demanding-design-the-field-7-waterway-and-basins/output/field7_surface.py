"""Field 7 gully control, WO 118264. Survey-surface work behind the design workbook.

What it does
  1. Stage-storage behind ridges A and B from the 21 April 2026 shots, ridge body left out (workbook sheet 6)
  2. Waterway and ridge earthwork, grass width along the line (sheets 10, 17, 18)
  3. Cover over the outlet pipe every 20 ft (sheet 13)
  4. Independent routing of the 10-year storm through both basins (sheet 20)
Run:  python3 field7_surface.py <survey PNEZD csv> <base dxf>
Needs numpy, scipy, ezdxf. Change the DESIGN block to follow a change in the workbook.
"""
import csv, sys, collections
from math import pi, sqrt
import numpy as np, ezdxf
from scipy.spatial import Delaunay
from scipy.interpolate import LinearNDInterpolator

# ---------------- DESIGN (ft, NAVD 88; station along staked centerline, offset + east) ----------------
PVI = [(13.05,856.90),(270,862.17),(320,863.29),(400,864.50),(550,865.97),(800,868.57),(900,872.98),(1200,885.13),(1240,887.05)]
WID = [(13.05,14),(285,14),(312,28),(328,28),(355,20),(1200,20),(1240,20)]
SIDE = 8.0; TOPSOIL = 0.5; STRIP = 0.8
BAS = dict(
  A=dict(pool=898.75, top=899.75, west=3701, east=3702, sta=1700, crest_w=(-92,-112), orifice=5.5, plate=892.25, sed=4342.5, areas=('OS','A1')),
  B=dict(pool=891.80, top=892.80, west=3281, east=3282, sta=1280, crest_w=(-84,-112), orifice=5.0, plate=885.75, sed=3003.75, areas=('B1',)))
PIPE_OFF = 48.0                                            # outlet pipe line east of centerline
PIPE = [(15,[(-4,854.75),(320,855.80),(350,855.90)]),(12,[(350,856.15),(500,862.60),(800,866.80),(985,871.05),(1190,882.40),(1305,884.30)]),(10,[(1305,884.47),(1725,891.00)])]
OD = {10:11.4, 12:14.5, 15:17.6}
AREA = dict(OS=(4.9,89.0,0.2183), A1=(5.8,82.0,0.4571), B1=(8.9,82.0,0.5397))   # ac, CN, Tc h (sheet 3)
P10 = 3.40
# -------------------------------------------------------------------------------------------------------

survey, base = sys.argv[1], sys.argv[2]
PTS = [(int(r['P']),float(r['N']),float(r['E']),float(r['Z']),r['D']) for r in csv.DictReader(open(survey))]
BYNO = {p:(e,n,z) for p,n,e,z,d in PTS}
AL = next(np.array([(p[0],p[1]) for p in e.get_points('xy')]) for e in ezdxf.readfile(base).modelspace() if e.dxf.layer=='C-ALGN' and e.dxftype()=='LWPOLYLINE')
SEG = np.diff(AL,axis=0); SL = np.hypot(*SEG.T); ST = np.r_[0,np.cumsum(SL)]

def to_xy(s,o=0.0):
    i = min(max(np.searchsorted(ST,s,'right')-1,0),len(SL)-1); u = SEG[i]/SL[i]
    return AL[i]+u*(s-ST[i])+np.array([u[1],-u[0]])*o

def to_so(E,N):
    q = np.array([E,N]); t = ((q-AL[:-1])*SEG).sum(1)/SL**2; c = np.clip(t,0,1); c[0]=min(t[0],1); c[-1]=max(t[-1],0)
    p = AL[:-1]+SEG*c[:,None]; i = np.hypot(*(q-p).T).argmin(); u = SEG[i]/SL[i]; w = q-p[i]
    return ST[i]+c[i]*SL[i], w[0]*u[1]-w[1]*u[0]

ground_codes = lambda d: d=='GS' or d.startswith(('TOB GLY','TOE GLY','STK')) or (d.startswith('CL ') and 'RD' not in d)
gp = np.array([(e,n,z) for p,n,e,z,d in PTS if ground_codes(d)])
TIN = LinearNDInterpolator(Delaunay(gp[:,:2]),gp[:,2])

rows = collections.defaultdict(dict); SECT = [0,50,100,150,200,250,300,320]+list(range(350,1251,50))+list(range(1280,2031,30))
for p,n,e,z,d in PTS:
    if ground_codes(d):
        s,o = to_so(e,n); k = min(SECT,key=lambda x:abs(x-s))
        if abs(k-s)<4: rows[k][round(o,1)] = z
K = sorted(rows); ROW = {k:np.array(sorted(rows[k].items())) for k in K}

def ground(s,o):
    """Existing ground, straight line between surveyed cross-sections."""
    s,o = np.broadcast_arrays(np.clip(np.asarray(s,float),K[0],K[-1]),np.asarray(o,float)); out = np.empty(s.shape)
    for a,b in zip(K,K[1:]):
        m = (s>=a)&(s<=b)
        if m.any():
            za = np.interp(o[m],*ROW[a].T); zz = np.interp(o[m],*ROW[b].T); out[m] = za+(zz-za)*(s[m]-a)/(b-a)
    return out

zb = lambda s: np.interp(s,*zip(*PVI)); bw = lambda s: np.interp(s,*zip(*WID))
fin = lambda s,o: zb(s)+np.maximum(np.abs(o)-bw(s)/2,0)/SIDE
def edge(s,side):
    o = np.arange(bw(s)/2,75,.25); k = np.where((fin(s,o)>=ground(s,side*o)-1e-6)&(o>=8.5))[0]; return o[k[0]]

def stage(b,dx=2.0):
    W,E = np.array(BYNO[b['west']][:2]),np.array(BYNO[b['east']][:2]); L = np.hypot(*(E-W)); u = (E-W)/L; n = np.array([-u[1],u[0]]); n = n if n[1]>0 else -n
    A,B = np.meshgrid(np.arange(-70,L+70,dx)+dx/2,np.arange(0,420,dx)+dx/2); Z = TIN(W[0]+A*u[0]+B*n[0],W[1]+A*u[1]+B*n[1])
    face = b['top']-np.maximum(B-3,0)/3; net = np.where(np.isnan(Z),np.nan,np.fmax(Z,face)); out = []
    for z in np.arange(np.nanmin(Z)//.1*.1,b['top']+.05,.1):
        h = np.where(np.isnan(net),0,np.maximum(z-net,0)); g = np.where(np.isnan(Z),0,np.maximum(z-Z,0)); out.append((z,(h>0).sum()*dx*dx,g.sum()*dx*dx,h.sum()*dx*dx))
    return np.array(out)

print('1. STAGE-STORAGE  el, area sq ft, natural cu ft, net of ridge cu ft'); STG = {}
for k,b in BAS.items():
    STG[k] = stage(b); print(' Basin',k,' net at pool %.2f = %.0f cu ft'%(b['pool'],np.interp(b['pool'],STG[k][:,0],STG[k][:,3])))
    for r in STG[k][::5]: print('   %.1f %8.0f %8.0f %8.0f'%tuple(r))

print('2. WATERWAY EARTHWORK, cu yd, after stripping 0.8 ft, to 0.5 ft below finished grade'); oo = np.arange(-40,40.01,.5)
def earth(a,b):
    t = collections.Counter()
    for s in np.arange(a+2.5,b,5.):
        g = ground(s,oo); l,r = edge(s,-1),edge(s,1); m = (oo>=-l)&(oo<=r); strip = np.where(np.abs(oo)>6,STRIP,0)*m; d = (g-strip-fin(s,oo)+TOPSOIL)*m; w = 2.5/27
        t['strip']+=strip.sum()*w; t['cut']+=np.maximum(d,0).sum()*w; t['fill']+=np.maximum(-d,0).sum()*w; t['acres']+=(l+r)*5/43560; t['acres over 40 ft']+=max(l+r-40,0)*5/43560; t['bottom+4 sq yd']+=(bw(s)+4)*5/9
    return {k:round(float(v),3) for k,v in t.items()}
for a,b in ((13.05,800),(800,1240),(13.05,1240)): print('  %.0f to %.0f'%(a,b),earth(a,b))
print('  grass width:',' '.join('%d:%.1f'%(s,edge(s,-1)+edge(s,1)) for s in list(range(25,1201,50))+[320,330]))
for k,b in BAS.items():
    vol = foot = 0.; half = np.arange(-40,40,.5); we = b['crest_w'][0]+5
    for x in np.arange(we,130,1.):
        g = ground(b['sta']+half,x); h = b['top']-g[80]
        if h<=0: break
        top = b['top']-np.maximum(np.abs(half)-3,0)/3; m = top>g; built = b['top']+.1*h-np.maximum(np.abs(half)-3,0)*1.1/3
        vol += np.where(m,built-g+STRIP,0).sum()*.5; foot += m.sum()*.5
    print('  ridge',k,'fill built 10%% high %.0f cu yd, footprint %.0f sq ft'%(vol/27,foot))

print('3. OUTLET PIPE COVER'); low = (9,0)
for D,run in PIPE:
    for s in np.arange(run[0][0],run[-1][0]+.1,20.):
        o = PIPE_OFF if s<=1190 else max(0,PIPE_OFF*(1305-s)/115); inv = np.interp(s,*zip(*run)); c = float(ground(max(s,0),o))-(inv-(OD[D]-D)/24+OD[D]/12); low = min(low,(c,s))
print('  least cover %.2f ft near station %.0f'%low)

print('4. ROUTING CHECK')
M = np.array([[0,0],[2,.022],[4,.048],[6,.080],[7,.098],[8,.120],[8.5,.133],[9,.147],[9.5,.163],[9.75,.172],[10,.181],[10.5,.204],[11,.235],[11.5,.283],[11.75,.357],[12,.663],[12.5,.735],[13,.772],[13.5,.799],[14,.820],[16,.880],[20,.952],[24,1.]])
U = np.array([[0,0],[.1,.03],[.2,.1],[.3,.19],[.4,.31],[.5,.47],[.6,.66],[.7,.82],[.8,.93],[.9,.99],[1,1],[1.1,.99],[1.2,.93],[1.3,.86],[1.4,.78],[1.5,.68],[1.6,.56],[1.7,.46],[1.8,.39],[1.9,.33],[2,.28],[2.2,.207],[2.4,.147],[2.6,.107],[2.8,.077],[3,.055],[3.2,.04],[3.4,.029],[3.6,.021],[3.8,.015],[4,.011],[4.5,.005],[5,0]])
dt = .05; T = np.arange(0,60+dt/2,dt)
def hydrograph(a):
    ac,cn,tc = AREA[a]; S = 1000/cn-10; p = np.interp(T,*M.T)*P10; q = np.where(p>.2*S,(p-.2*S)**2/(p+.8*S),0); Tp = dt/2+.6*tc
    u = np.interp(np.arange(0,5*Tp+dt,dt)/Tp,*U.T); u *= ac*3630/(u.sum()*dt*3600); return np.convolve(np.diff(q,prepend=0),u)[:len(T)]
for k,b in BAS.items():
    I = sum(hydrograph(a) for a in b['areas']); el,vo = STG[k][:,0],STG[k][:,3]; z0 = np.interp(b['sed'],vo,el); ar = pi*(b['orifice']/12)**2/4
    qo = lambda z: .6*ar*sqrt(max(64.4*(z-b['plate']),0)); V=b['sed']; O=0.; rec=[(z0,V,0.)]
    for i in range(1,len(T)):
        rhs = V+((I[i]+I[i-1])/2-O/2)*dt*3600; g = lambda v: v+qo(np.interp(v,vo,el))*dt*1800-rhs
        if g(b['sed'])>=0: V,z,O = b['sed'],z0,min(qo(z0),(I[i]+I[i-1])/2)
        else:
            lo,hi = b['sed'],vo[-1]
            for _ in range(50):
                m = (lo+hi)/2; lo,hi = (m,hi) if g(m)<0 else (lo,m)
            V=(lo+hi)/2; z=np.interp(V,vo,el); O=qo(z)
        rec.append((z,V,O))
    rec = np.array(rec); print('  Basin %s: inflow %.2f cfs, sediment el %.2f, peak pool %.2f, orifice %.2f cfs, back to sediment at hour %.1f'%(k,I.max(),z0,rec[:,0].max(),rec[:,2].max(),T[np.where(rec[:,1]>b['sed']+1)[0][-1]]))
