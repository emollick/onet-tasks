"""Directional stability increment of a ventral fin, vortex lattice on the side silhouette aft of FS 160, calibrated on the
flight test fin slope (2.9 per rad on 19.2 sq ft)."""
import numpy as np
from vlm import panels, solve
FIN = [(172,64.6),(190,69),(216,113.5),(240,113.5),(247,84),(246,53)]
LOW = [(160,33.5),(200,43),(236,51)]; TOP = [(160,68.0),(188,63.5),(236,60)]
def xl(z, pts): z_=[p[1] for p in pts]; x_=[p[0] for p in pts]; o=np.argsort(z_); return np.interp(z, np.array(z_)[o], np.array(x_)[o])
def strips(vent=None, fin=True, body=True, nc=8, dz=3.0):
    """vent: list of 4 points (root LE, tip LE, tip TE, root TE) in FS, WL"""
    P=[]
    def add(z0,z1,l0,l1,t0,t1):
        P.extend(panels((l0,l1),(t0,t1),(z0,z1),nc,max(1,int(round((z1-z0)/dz)))))
    if vent:
        rl,tl,tt,rt=vent
        vl=lambda z: np.interp(z,[tl[1],rl[1]],[tl[0],rl[0]]); vt=lambda z: np.interp(z,[tt[1],rt[1]],[tt[0],rt[0]])
        zt=tl[1]; zs=sorted({zt,33.5,rl[1],43.0,rt[1]})
        for z0,z1 in zip(zs[:-1],zs[1:]):
            m=(z0+z1)/2; e=1e-6
            if m<33.5: add(z0,z1,vl(z0),vl(z1),vt(z0),vt(z1))
            else: add(z0,z1,160,160,vt(z0),vt(z1))
    else:
        for z0,z1 in ((33.5,43.),(43.,51.)): add(z0,z1,160,160,xl(z0+1e-6,LOW)+2,xl(z1-1e-6,LOW))
    add(51.,60.,160,160,236,240)
    if fin:
        add(60.,69.,172,190,246,246.5); add(69.,84.,190,190+26*15/44.5,246.5,247); add(84.,113.5,190+26*15/44.5,216,247,240)
    return P
def yaw(vent=None, fin=True, xcg=49.0):
    P=strips(vent,fin); F,x=solve(P); return F.sum()/144, (F*(x-xcg)).sum()/1728     # sq ft/rad, cu ft/rad
def area(v): x=np.array([p[0] for p in v]); z=np.array([p[1] for p in v]); return abs((x*np.roll(z,-1)-z*np.roll(x,-1)).sum())/288
def low(x): return np.interp(x,[p[0] for p in LOW],[p[1] for p in LOW])
def ventral(xr0, xt0, xt1, xr1, zt): return [(xr0,low(xr0)),(xt0,zt),(xt1,zt),(xr1,low(xr1))]
def increment(v):
    Y0,N0=yaw(None,False); Y1,N1=yaw(None,True); Y2,N2=yaw(v,True)
    k=2.9*19.2*(219-49)/12/(N1-N0)                  # test / lattice
    poly=v[:1]+v[1:]
    S=area([v[0],v[1],v[2],v[3],(200,43.0)] if v[0][0]<200 else v)
    return dict(S=S, fin_lattice=(N1-N0), k=k, dN=N2-N1, dCn=(N2-N1)/(176.1*36), dCn_k=(N2-N1)*k/(176.1*36), Yfin=Y1-Y0, Yv=Y2-Y1)
if __name__=='__main__':
    for v in (ventral(178,190,234,236,24),ventral(178,192,234,236,20),ventral(172,190,236,236,18),ventral(184,196,234,236,20),ventral(178,192,234,236,16)):
        r=increment(v); print(v,{a:round(float(b),4) for a,b in r.items()}, 'slope/S',round(r['Yv']/r['S'],2),'arm',r['dN']/r['Yv']*12)
