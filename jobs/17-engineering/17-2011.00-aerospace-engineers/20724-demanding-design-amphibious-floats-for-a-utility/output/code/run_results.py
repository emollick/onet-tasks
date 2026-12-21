"""Runs every calculation that is not live in the workbook and writes results.json"""
import json, sys, time
from concept import *
def clean(o):
    if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [clean(v) for v in o]
    if isinstance(o, np.ndarray): return clean(o.tolist())
    if isinstance(o, np.bool_): return bool(o)
    if isinstance(o, np.generic): return o.item()
    return o
def voxel(c, W, e, cg, flood, h=0.5):
    """independent check: fill both floats with small cubes, count those below the waterplane"""
    f = make(c)[0]; xs = np.arange(h/2, c['L'], h); ys = np.arange(-c['B']/2+h/2, c['B']/2, h); zs = np.arange(h/2, 30, h)
    Y, Z = np.meshgrid(ys, zs, indexing='ij'); o = f.at(xs); V = 0; M = np.zeros(3); edges = [0]+c['bh']+[c['L']+1]
    for side, fc in ((-1, flood[0]), (1, flood[1])):
        for x, (X, zk, yc, zc, ye, ze, zd) in zip(xs, o):
            if any(edges[k] <= x < edges[k+1] for k in fc): continue
            a = np.abs(Y); half = np.where(Z <= zc, yc*np.clip((Z-zk)/(zc-zk), 0, 1), yc+(ye-yc)*(Z-zc)/(ze-zc))
            ok = (a <= half) & (Z >= zk) & (Z <= np.where(a <= ye, zd+(ze-zd)*a/ye, ze))
            for (x0, x1, hw, zt) in f.boxes:
                if x0 < x < x1: ok &= ~((a < hw) & (Z < zt))
            y = Y+side*c['spacing']/2; ok &= (e['n'][0]*x+e['n'][1]*y+e['n'][2]*Z) < e['d']
            V += ok.sum(); M += np.array([ok.sum()*x, y[ok].sum(), Z[ok].sum()])
    cb = M/V; lever = np.linalg.norm(np.cross(np.asarray(cg)-cb, e['n']))
    return dict(buoyancy=V*h**3*RHO, cb=cb, lever=lever)
if __name__ == '__main__':
    t = time.time(); c = C; f, s = make(c)
    R = dict(config=c, step=STEP(c), kl=f.kl, kb=f.kb, kd=f.kd, comp=f.comp_volumes()*RHO)
    R['gross_noboxes'] = Float(c['L'], c['B'], c['D'], 130, 30, boxes=False).gross()*RHO
    p = Float(200, 30, 24, 108, 30, boxes=False); R['parent'] = p.gross()*RHO
    for g in ('down', 'up'):
        e = empty(c, g); R['empty_'+g] = dict(W=e[0], fs=e[1], wl=e[2], items=e[3])
    R['hullcg'] = hull_cg(c)
    R['intact'] = intact(c); R['gear'] = gear(c); R['hangar'] = hangar(c); R['water'] = water_loads(c)
    R['yaw'] = float_yaw(c); R['vent'] = vent_geo(c)
    R['damage'] = json.load(open('results.json'))['damage'] if '--keep-damage' in sys.argv else damage(c)
    R['checks'] = []
    for W, fs, fl in ((3800, 42., ((), ())), (3800, 49., ((7, 8), ())), (2900, 35., ((0, 1), ()))):
        x, z = to_keel(c, fs, wl_max(c, W)); cg = np.array([x, 0, z]); e0 = s.equilibrium(W, cg); e = s.equilibrium(W, cg, fl, (e0['trim'], 0))
        v = voxel(c, W, e, cg, fl); R['checks'].append(dict(W=W, fs=fs, flood=[i+1 for i in fl[0]], trim=e['trim'], heel=-e['heel'], **v))
    json.dump(clean(R), open('results.json', 'w'), indent=1); print('seconds', time.time()-t)
    D = R['damage']; print(len(D), all(d['ok'] for d in D), min(D, key=lambda d: d['GM']), min(D, key=lambda d: d.get('rm', 0)), min(D, key=lambda d: d.get('rng', 0)), max(D, key=lambda d: d['heel']))
    for k in R['checks']: print(k)
