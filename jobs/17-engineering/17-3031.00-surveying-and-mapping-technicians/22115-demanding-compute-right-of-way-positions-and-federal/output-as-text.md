# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## tl6391\_calc.py

[Open the file](output/tl6391_calc.py) · Python code, 23 KB

```
"""
TL 6391  -  Exhibit B computations, secs. 6 and 7, T16S R3E SBM   (LSM-14, Rev 6)

Reads the control / Zone 6 table and the road file from the job folder, carries the
field-book observations below (FB 3317, FB 3318) and computes corners, section breakdown,
structures, centerline, crossings and acreage.  solve() takes the corner choices as
arguments so every alternative in the memo runs through the same code.

Run:  python3 tl6391_calc.py  <folder with the job files>
Needs Python 3 with openpyxl and shapely.
"""
import csv, math, sys, os
import openpyxl
from shapely.geometry import Polygon, LineString, Point, MultiPolygon
from shapely.ops import unary_union

SQFT_AC = 43560.0
CH = 66.0

# ---------------------------------------------------------------- small helpers
def dms(d, m=0, s=0): return d + m/60 + s/3600
def P(txt):                         # '180-42-32' -> degrees
    d, m, s = txt.split('-'); return dms(int(d), int(m), float(s))
def inv(a, b):                      # grid azimuth (deg), grid distance;  points are (N, E)
    dn, de = b[0]-a[0], b[1]-a[1]
    return math.degrees(math.atan2(de, dn)) % 360, math.hypot(dn, de)
def pol(a, az, d):
    return (a[0]+d*math.cos(math.radians(az)), a[1]+d*math.sin(math.radians(az)))
def ratio(a, b, r):                 # point at fraction r from a to b
    return (a[0]+r*(b[0]-a[0]), a[1]+r*(b[1]-a[1]))
def isect(a, b, c, d):              # intersection of line a-b with line c-d
    x1, y1, x2, y2 = a[1], a[0], b[1], b[0]
    x3, y3, x4, y4 = c[1], c[0], d[1], d[0]
    den = (x2-x1)*(y4-y3)-(y2-y1)*(x4-x3)
    t = ((x3-x1)*(y4-y3)-(y3-y1)*(x4-x3))/den
    return (y1+t*(y2-y1), x1+t*(x2-x1))

# ---------------------------------------------------------------- job files
class Job:
    def __init__(s, folder):
        wb = openpyxl.load_workbook(os.path.join(folder, 'TL6391_control_and_zone6_table.xlsx'), data_only=True)
        s.ctl = {}
        for r in wb['Control'].iter_rows(min_row=4, values_only=True):
            if isinstance(r[1], (int, float)): s.ctl[r[0]] = dict(N=r[1], E=r[2], el=r[3], h=r[4], mon=r[5])
        rows = list(wb['Zone 6 table'].iter_rows(values_only=True))
        g = lambda lab: next(r[1] for r in rows if r[0] and str(r[0]).startswith(lab))
        s.N0, s.E0, s.Rb, s.n = g('Northing at origin'), g('Easting at central'), g('Mapping radius at origin'), g('Cone constant')
        s.Rm = g('Mean radius')
        s.tab = []
        for r in rows:
            if r[0] and str(r[0]).startswith('32°') and isinstance(r[1], (int, float)):
                s.tab.append((32*60+int(str(r[0])[3:5]), r[1], r[3]))     # minutes, R, k
        s.hmean = sum(c['h'] for c in s.ctl.values())/len(s.ctl)
        s.kmean = sum(s.k(s.ll((c['N'], c['E']))[0]) for c in s.ctl.values())/len(s.ctl)
        s.ef = s.Rm/(s.Rm+s.hmean)
        s.cf = s.kmean*s.ef                              # grid = surface x cf
        s.roads = {'A': [], 'B': []}
        with open(os.path.join(folder, 'TL6391_road_CL.csv')) as f:
            for r in csv.DictReader(f):
                s.roads[r['desc'].split()[1]].append((int(r['pt']), float(r['northing']), float(r['easting']), float(r['elev']), r['code']))
    # --- projection, from the Zone 6 table
    def ll(s, p):
        u, v = s.Rb+s.N0-p[0], p[1]-s.E0
        R = math.hypot(u, v); th = math.degrees(math.atan2(v, u))
        for (m1, R1, k1), (m2, R2, k2) in zip(s.tab, s.tab[1:]):
            if R2 <= R <= R1:
                return (m1+(R1-R)/(R1-R2))/60, 116.25 - th/s.n       # lat N, lon W (positive)
        raise ValueError('latitude outside table')
    def k(s, lat):
        m = lat*60
        for (m1, R1, k1), (m2, R2, k2) in zip(s.tab, s.tab[1:]):
            if m1 <= m <= m2: return k1+(k2-k1)*(m-m1)
    def theta(s, p):                                     # convergence; true az = grid az + theta
        return math.degrees(math.atan2(p[1]-s.E0, s.Rb+s.N0-p[0]))
    def course(s, a, b):                                 # true azimuth at mid-course, surface distance
        az, d = inv(a, b)
        return (az + s.theta(((a[0]+b[0])/2, (a[1]+b[1])/2))) % 360, d/s.cf

# ---------------------------------------------------------------- FB 3317, structure ties
# setup: (HI, backsight, [ (point, HR dir, HR rev, Z dir, Z rev, slope dir, slope rev, HT, circumference or 0) ... ])
FB3317 = {
 'CP-1': (5.21, 'CP-2', [
  ('BS CP-2','0-00-00','179-59-58','93-30-20','266-29-40',1503.35,1503.36,5.00,0),
  ('STR-41 ctr','180-42-32','0-42-29','93-52-10','266-07-51',377.83,377.82,5.00,0),
  ('STR-42 W','22-53-07','202-53-03','90-10-39','269-49-23',240.44,240.44,5.00,0),
  ('STR-42 E','25-38-18','205-38-21','90-15-29','269-44-31',243.43,243.43,5.00,0),
  ('STR-43 W','13-53-49','193-53-50','92-40-04','267-19-46',767.62,767.61,5.00,0),
  ('STR-43 E','14-47-25','194-47-25','92-42-00','267-18-06',768.56,768.57,5.00,0),
  ('STR-44 ctr','12-22-00','192-22-03','93-56-00','266-03-59',1381.70,1381.70,5.00,0)]),
 'CP-2': (5.34, 'CP-1', [
  ('BS CP-1','0-00-00','180-00-03','86-30-56','273-29-04',1503.31,1503.33,5.00,0),
  ('STR-44 ctr','297-33-38','117-33-33','90-32-55','269-27-04',333.03,333.03,5.00,0),
  ('STR-45 face','185-08-54','5-08-53','91-10-22','268-49-35',512.21,512.19,4.50,9.42),
  ('STR-46 face','171-02-55','351-02-57','89-09-34','270-50-20',1105.88,1105.89,4.50,9.45)]),
 'CP-3': (5.18, 'CP-4', [
  ('BS CP-4','0-00-00','180-00-03','93-16-17','266-43-41',1836.71,1836.70,5.00,0),
  ('STR-46 face','212-48-57','32-48-57','92-38-43','267-21-14',502.58,502.58,4.50,9.45),
  ('STR-47 face','337-25-27','157-25-23','90-23-20','269-36-37',323.14,323.14,4.50,9.74),
  ('STR-48 face','0-23-17','180-23-16','91-49-17','268-10-35',920.60,920.61,4.50,10.05)]),
 'CP-4': (5.40, 'CP-3', [
  ('BS CP-3','0-00-00','180-00-01','86-44-40','273-15-12',1836.68,1836.68,5.00,0),
  ('STR-49 face','323-47-33','143-47-32','87-31-59','272-28-08',248.45,248.45,4.50,9.74),
  ('STR-50 ctr','211-48-35','31-48-35','92-33-39','267-26-19',535.42,535.42,5.00,0),
  ('STR-51 W','214-58-22','34-58-24','89-13-52','270-45-59',1133.51,1133.50,5.00,0),
  ('STR-51 E','215-34-44','35-34-47','89-11-54','270-48-06',1132.88,1132.87,5.00,0)]),
 'CP-5': (5.27, 'CP-4', [
  ('BS CP-4','0-00-00','179-59-57','92-41-27','267-18-25',1757.64,1757.63,5.00,0),
  ('STR-50 ctr','359-38-17','179-38-23','94-57-48','265-02-08',1225.50,1225.51,5.00,0),
  ('STR-52 W','305-36-35','125-36-26','90-23-35','269-36-31',179.09,179.09,5.00,0),
  ('STR-52 E','303-53-39','123-53-45','90-09-09','269-50-54',189.74,189.75,5.00,0),
  # first STR 53 W leg set is void in the book (phone company pole) - not carried
  ('STR-53 W','203-43-39','23-43-33','84-53-50','275-06-13',563.32,563.31,5.00,0),
  ('STR-53 E','204-53-40','24-53-43','84-52-15','275-07-47',566.85,566.86,5.00,0),
  ('STR-54 ctr','195-51-16','15-51-13','87-37-16','272-22-49',1111.14,1111.14,5.00,0)]),
 'CP-6': (5.09, 'CP-7', [
  ('BS CP-7','0-00-00','180-00-03','87-22-28','272-37-29',1291.70,1291.71,5.00,0),
  ('STR-54 ctr','217-21-33','37-21-40','89-53-59','270-06-03',680.07,680.08,5.00,0),
  ('STR-55 W','287-55-24','107-55-28','92-43-02','267-16-52',189.20,189.19,5.00,0),
  ('STR-55 E','287-39-34','107-39-28','92-43-45','267-16-13',177.22,177.22,5.00,0),
  ('STR-56 W','2-53-18','182-53-18','89-20-35','270-39-23',580.68,580.67,5.00,0),
  ('STR-56 E','4-00-57','184-00-56','89-19-15','270-40-48',576.90,576.91,5.00,0)]),
 'CP-7': (5.33, 'CP-6', [
  ('BS CP-6','0-00-00','180-00-02','92-38-41','267-21-17',1291.72,1291.73,5.00,0),
  ('STR-57 ctr','291-50-37','111-50-34','90-18-48','269-41-11',296.83,296.82,5.00,0),
  ('STR-58 face','165-59-04','345-59-08','87-31-05','272-28-57',476.43,476.44,4.50,9.42)]),
 'CP-8': (5.25, 'CP-7', [
  ('BS CP-7','0-00-00','180-00-00','88-10-29','271-49-24',1543.37,1543.38,5.00,0),
  ('STR-59 face','7-29-05','187-29-08','84-08-31','275-51-33',481.21,481.21,4.50,9.45),
  ('STR-60 face','136-43-48','316-43-49','93-08-16','266-51-46',312.89,312.89,4.50,9.74),
  ('STR-61 ctr','157-43-49','337-43-49','93-51-53','266-08-00',933.01,933.02,5.00,0)]),
}
TYPE = {41:'3-pole wood, angle',44:'3-pole wood, angle',50:'3-pole wood, angle',54:'3-pole steel, angle',57:'3-pole wood, angle',61:'3-pole wood, angle'}
for i in (42,43,51,52,53,55,56): TYPE[i] = '2-pole wood H-frame, tangent'
for i in (45,46,47,48,49,58,59,60): TYPE[i] = 'Steel monopole, tangent'
ANGLES = [41,44,50,54,57,61]

def reduce_ties(job):
    out = []
    for stn, (hi, bs, obs) in FB3317.items():
        c, b = job.ctl[stn], job.ctl[bs]
        azbs = inv((c['N'],c['E']), (b['N'],b['E']))[0]
        ef = job.Rm/(job.Rm+c['h']); k = job.k(job.ll((c['N'],c['E']))[0])
        h0 = None
        for (pt, hd, hr, zd, zr, sd, sr, ht, circ) in obs:
            hrv = (P(hr)+180) % 360
            d = (hrv-P(hd)+180) % 360-180
            hm = P(hd)+d/2
            if pt.startswith('BS'): h0 = hm
            z = (P(zd)+360-P(zr))/2
            sl = (sd+sr)/2
            rad = circ/(2*math.pi)
            hdist = sl*math.sin(math.radians(z))
            g = (hdist+rad)*ef*k
            az = (azbs+hm-h0) % 360
            n, e = pol((c['N'],c['E']), az, g)
            el = c['el']+hi+sl*math.cos(math.radians(z))-ht
            out.append(dict(stn=stn,bs=bs,hi=hi,pt=pt,hd=hd,hr=hr,zd=zd,zr=zr,sd=sd,sr=sr,ht=ht,circ=circ,
                            azbs=azbs,hm=(hm-h0)%360,z=z,sl=sl,hdist=hdist,rad=rad,ef=ef,k=k,g=g,az=az,N=n,E=e,el=el))
    return out

def structures(ties):
    s = {}
    for i in range(41, 62):
        c = [t for t in ties if t['pt'].startswith(f'STR-{i} ')]
        s[i] = dict(N=sum(t['N'] for t in c)/len(c), E=sum(t['E'] for t in c)/len(c), el=sum(t['el'] for t in c)/len(c), shots=c)
    return s

# ---------------------------------------------------------------- FB 3318, corner search, and Job 94-118
FB3318 = {'C-1 as it lies':(1866289.63,6416575.66,2852.3),'C-2':(1866267.43,6418999.33,2893.9),'C-3':(1866247.67,6421650.93,2671.3),
 'C-4':(1868939.90,6416579.58,2804.1),'C-6':(1871592.41,6416601.32,2851.4),'T1':(1868890.32,6421658.30,2795.4),
 'T2':(1868790.56,6421594.53,2799.5),'T3':(1868801.57,6421570.89,2800.8),'7A':(1871547.95,6419048.84,2760.5),
 '7B':(1871572.71,6419012.96,2758.9),'C-8 loose stone':(1871499.76,6421700.28,3008.2),'C-9':(1871540.12,6424312.15,2871.1),
 'C-10':(1871520.36,6426958.71,2821.0),'C-12 pipe':(1874123.89,6421706.97,2959.9),'C-13':(1876787.74,6416609.48,2968.3),
 'C-14':(1876769.82,6419070.07,3067.6)}
J94 = {'1':(1866290.12,6416574.00),'2':(1866265.28,6419001.56),'3':(1866245.48,6421653.14),'4':(1868937.71,6416581.78),
 '6':(1871590.26,6416603.59),'7':(1871545.81,6419051.06),'9':(1871537.95,6424314.36),'12':(1874121.75,6421709.18),
 '13':(1876785.57,6416611.70),'14':(1876767.59,6419072.35),'15':(1876745.84,6421715.88),
 '902':(1867430.21,6418758.79),'906':(1870684.21,6420013.12),'911':(1875181.59,6422722.80)}
PAIRS = [('902','CP-2'),('906','MPGE 94-06'),('911','MPGE 94-11')]
CHECKS = [('2','C-2'),('3','C-3'),('4','C-4'),('6','C-6'),('7','7A'),('9','C-9'),('12','C-12 pipe'),('13','C-13'),('14','C-14')]
BT1 = (41.0, 63.0)        # N 41 E, 63 lks   (live oak, 14 in.)
BT2 = (207.0, 118.0)      # S 27 W, 118 lks  (live oak, 10 in.)

def shift94(job):
    d = [(job.ctl[c]['N']-J94[p][0], job.ctl[c]['E']-J94[p][1]) for p, c in PAIRS]
    return sum(x[0] for x in d)/3, sum(x[1] for x in d)/3

def from_tree(job, tree, brg_links, tp):
    az_true, lks = brg_links
    return pol(tree, az_true-job.theta(tp)+180, lks*CH/100*job.cf)

def corners(job, c1='1994', c5='trees', c7='stone', c8='double', c12='prop', c15='1994'):
    f = {k: v[:2] for k, v in FB3318.items()}
    sh = shift94(job); C = {}
    C[1] = (J94['1'][0]+sh[0], J94['1'][1]+sh[1]) if c1 == '1994' else f['C-1 as it lies']
    for i in (2,3,4,6,9,10,13,14): C[i] = f[f'C-{i}']
    C[7] = f['7B'] if c7 == 'stone' else f['7A']
    C[15] = (J94['15'][0]+sh[0], J94['15'][1]+sh[1]) if c15 == '1994' else J94['15']
    # C-5 from the bearing trees
    a = from_tree(job, f['T1'], BT1, f['T1']); b = from_tree(job, f['T2'], BT2, f['T2'])
    b3 = from_tree(job, f['T3'], BT2, f['T3'])
    C['5a'], C['5b'], C['5c'] = a, b, b3
    if c5 == 'trees': C[5] = ratio(a, b, .5)
    elif c5 == 'T1': C[5] = a
    elif c5 == 'T2': C[5] = b
    elif c5 == 'T1T3': C[5] = ratio(a, b3, .5)
    # C-8 double proportion, on the true cardinal directions
    south, rec_s = (C[5], 40.00) if 5 in C else (C[3], 80.00)
    A = ratio(south, C[15], rec_s/(rec_s+78.10))
    B = ratio(C[7], C[9], 40.00/80.00)
    az_e, az_n = 90-job.theta(A), -job.theta(B)      # grid azimuths of true east and true north
    D = isect(A, pol(A, az_e, 1000), B, pol(B, az_n, 1000))
    C['8A'], C['8B'] = A, B
    C[8] = D if c8 == 'double' else f['C-8 loose stone']
    if 5 not in C: C[5] = ratio(C[3], C[8], .5)
    C[11] = ratio(C[6], C[13], 40.00/78.52)
    C[12] = ratio(C[8], C[15], 40.00/78.10) if c12 == 'prop' else f['C-12 pipe']
    return C

# ---------------------------------------------------------------- section breakdown
def breakdown(C):
    B = {}; m = lambda a, b: ratio(a, b, .5)
    # section 7
    B['CTR-7'] = isect(C[2], C[7], C[4], C[5])
    B['SX-6-7-W'] = ratio(C[7], C[6], 20.00/36.92)                 # sec. 6/7 line, lot line, 20.00 ch W of C-7
    B['SX-7-CW'] = ratio(B['CTR-7'], C[4], 20.00/36.75)
    B['SX-7-18-W'] = ratio(C[2], C[1], 20.00/36.58)
    B['SX-6-7-E'] = m(C[7], C[8]); B['SX-7-CE'] = m(B['CTR-7'], C[5]); B['SX-7-18-E'] = m(C[2], C[3])
    B['SX-7-12-N'] = m(C[4], C[6]); B['SX-7-12-S'] = m(C[1], C[4])
    B['SX-7-CN'] = m(B['CTR-7'], C[7]); B['SX-7-CS'] = m(C[2], B['CTR-7'])
    B['SX-7-8-N'] = m(C[5], C[8]); B['SX-7-8-S'] = m(C[3], C[5])
    B['SX-7-NW'] = isect(B['SX-6-7-W'], B['SX-7-CW'], B['SX-7-12-N'], B['SX-7-CN'])
    B['SX-7-SW'] = isect(B['SX-7-18-W'], B['SX-7-CW'], B['SX-7-12-S'], B['SX-7-CS'])
    B['SX-7-NE'] = isect(B['SX-6-7-E'], B['SX-7-CE'], B['SX-7-CN'], B['SX-7-8-N'])
    B['SX-7-SE'] = isect(B['SX-7-18-E'], B['SX-7-CE'], B['SX-7-CS'], B['SX-7-8-S'])
    # section 6
    B['CTR-6'] = isect(C[7], C[14], C[11], C[12])
    B['SX-6-CW'] = ratio(B['CTR-6'], C[11], 20.00/37.05)
    B['SX-6-CE'] = m(B['CTR-6'], C[12])
    B['SX-6-31-W'] = ratio(C[14], C[13], 20.00/37.18); B['SX-6-31-E'] = m(C[14], C[15])
    B['SX-6-CN'] = ratio(B['CTR-6'], C[14], 20.00/38.31); B['SX-6-CS'] = m(C[7], B['CTR-6'])
    B['SX-5-6-N'] = ratio(C[12], C[15], 20.00/38.10); B['SX-5-6-S'] = m(C[8], C[12])
    B['SX-1-6-N'] = ratio(C[11], C[13], 20.00/38.52); B['SX-1-6-S'] = m(C[6], C[11])
    B['SX-6-NE'] = isect(B['SX-6-31-E'], B['SX-6-CE'], B['SX-6-CN'], B['SX-5-6-N'])
    B['SX-6-NW'] = isect(B['SX-6-31-W'], B['SX-6-CW'], B['SX-1-6-N'], B['SX-6-CN'])
    B['SX-6-SE'] = isect(B['SX-6-7-E'], B['SX-6-CE'], B['SX-6-CS'], B['SX-5-6-S'])
    B['SX-6-SW'] = isect(B['SX-6-7-W'], B['SX-6-CW'], B['SX-1-6-S'], B['SX-6-CS'])
    return B

def parcels(C, B):
    g = lambda *k: [C[x] if isinstance(x, int) else B[x] for x in k]
    return {
     (6,'Lot 1'): g('SX-6-31-E',15,'SX-5-6-N','SX-6-NE'),        (6,'Lot 2'): g(14,'SX-6-31-E','SX-6-NE','SX-6-CN'),
     (6,'Lot 3'): g('SX-6-31-W',14,'SX-6-CN','SX-6-NW'),        (6,'Lot 4'): g(13,'SX-6-31-W','SX-6-NW','SX-1-6-N'),
     (6,'Lot 5'): g('SX-1-6-N','SX-6-NW','SX-6-CW',11),        (6,'SE¼NW¼'): g('SX-6-NW','SX-6-CN','CTR-6','SX-6-CW'),
     (6,'SW¼NE¼'): g('SX-6-CN','SX-6-NE','SX-6-CE','CTR-6'),  (6,'SE¼NE¼'): g('SX-6-NE','SX-5-6-N',12,'SX-6-CE'),
     (6,'Lot 6'): g(11,'SX-6-CW','SX-6-SW','SX-1-6-S'),        (6,'NE¼SW¼'): g('SX-6-CW','CTR-6','SX-6-CS','SX-6-SW'),
     (6,'NW¼SE¼'): g('CTR-6','SX-6-CE','SX-6-SE','SX-6-CS'),  (6,'NE¼SE¼'): g('SX-6-CE',12,'SX-5-6-S','SX-6-SE'),
     (6,'Lot 7'): g('SX-1-6-S','SX-6-SW','SX-6-7-W',6),         (6,'SE¼SW¼'): g('SX-6-SW','SX-6-CS',7,'SX-6-7-W'),
     (6,'SW¼SE¼'): g('SX-6-CS','SX-6-SE','SX-6-7-E',7),        (6,'SE¼SE¼'): g('SX-6-SE','SX-5-6-S',8,'SX-6-7-E'),
     (7,'Lot 1'): g(6,'SX-6-7-W','SX-7-NW','SX-7-12-N'),         (7,'NE¼NW¼'): g('SX-6-7-W',7,'SX-7-CN','SX-7-NW'),
     (7,'NW¼NE¼'): g(7,'SX-6-7-E','SX-7-NE','SX-7-CN'),        (7,'NE¼NE¼'): g('SX-6-7-E',8,'SX-7-8-N','SX-7-NE'),
     (7,'Lot 2'): g('SX-7-12-N','SX-7-NW','SX-7-CW',4),         (7,'SE¼NW¼'): g('SX-7-NW','SX-7-CN','CTR-7','SX-7-CW'),
     (7,'SW¼NE¼'): g('SX-7-CN','SX-7-NE','SX-7-CE','CTR-7'),  (7,'SE¼NE¼'): g('SX-7-NE','SX-7-8-N',5,'SX-7-CE'),
     (7,'Lot 3'): g(4,'SX-7-CW','SX-7-SW','SX-7-12-S'),         (7,'NE¼SW¼'): g('SX-7-CW','CTR-7','SX-7-CS','SX-7-SW'),
     (7,'NW¼SE¼'): g('CTR-7','SX-7-CE','SX-7-SE','SX-7-CS'),  (7,'NE¼SE¼'): g('SX-7-CE',5,'SX-7-8-S','SX-7-SE'),
     (7,'Lot 4'): g('SX-7-12-S','SX-7-SW','SX-7-18-W',1),         (7,'SE¼SW¼'): g('SX-7-SW','SX-7-CS',2,'SX-7-18-W'),
     (7,'SW¼SE¼'): g('SX-7-CS','SX-7-SE','SX-7-18-E',2),        (7,'SE¼SE¼'): g('SX-7-SE','SX-7-8-S',3,'SX-7-18-E')}

# ---------------------------------------------------------------- title, from the abstract
PUBLIC = {(6,'Lot 1'),(6,'Lot 2'),(6,'Lot 3'),(6,'Lot 4'),(6,'SE¼NW¼'),(6,'SE¼SW¼'),(6,'NW¼SE¼'),(6,'SW¼SE¼'),(6,'SE¼SE¼'),
          (6,'SE¼NE¼'),                                              # acquired 1996, CACA 033106
          (7,'NW¼NE¼'),(7,'NE¼NE¼'),(7,'SW¼NE¼'),(7,'SE¼NE¼'),(7,'Lot 4'),(7,'SE¼SW¼')}

# ---------------------------------------------------------------- strips
def strip(pts, half):                                  # mitred parallel sidelines, square ends
    ls = LineString([(e, n) for n, e in pts])
    return ls.buffer(half, cap_style=2, join_style=2, mitre_limit=20)

def arc3(a, b, c, step=4.0):                           # circular arc through BC, POC, EC
    ax, ay, bx, by, cx, cy = a[1], a[0], b[1], b[0], c[1], c[0]
    d = 2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    ux = ((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
    uy = ((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d
    r = math.hypot(ax-ux, ay-uy)
    t = [math.atan2(y-uy, x-ux) for x, y in ((ax,ay),(bx,by),(cx,cy))]
    w = lambda q: (q+math.pi) % (2*math.pi)-math.pi
    tot = w(t[1]-t[0])+w(t[2]-t[1])
    n = max(8, int(abs(tot)*r/step))
    return [(uy+r*math.sin(t[0]+tot*i/n), ux+r*math.cos(t[0]+tot*i/n)) for i in range(n+1)], r, math.degrees(tot), (uy, ux), abs(tot)*r

def road_line(rows):
    pts, crv, i = [], [], 0
    while i < len(rows):
        if rows[i][4] == 'BC':
            a, r, d, ctr, L = arc3(rows[i][1:3], rows[i+1][1:3], rows[i+2][1:3])
            pts += a; crv.append((rows[i][0], rows[i+2][0], r, d, ctr, L)); i += 3
        else: pts.append(rows[i][1:3]); i += 1
    return pts, crv

def polys(g):
    if g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    return [x for x in g.geoms if x.geom_type == 'Polygon' and x.area > 1e-6]

def solve(job, S, **kw):
    C = corners(job, **kw); B = breakdown(C); L = parcels(C, B)
    cl = [(S[i]['N'], S[i]['E']) for i in ANGLES]
    line = strip(cl, 50*job.cf)                         # 50 ft at the surface
    rds = {r: road_line(job.roads[r]) for r in 'AB'}
    rp = {r: strip(rds[r][0], 8*job.cf) for r in 'AB'}
    rows = []
    for key, v in L.items():
        pg = Polygon([(e, n) for n, e in v]); ac = lambda g: g.area/job.cf**2/SQFT_AC
        gl = line.intersection(pg); ga = rp['A'].intersection(pg); gb = rp['B'].intersection(pg)
        ga2, gb2 = ga.difference(line), gb.difference(line)
        rows.append(dict(sec=key[0], sub=key[1], pub=key in PUBLIC, gross=ac(pg), line=ac(gl), roadA=ac(ga2), roadB=ac(gb2),
                         ovl=ac(ga)+ac(gb)-ac(ga2)-ac(gb2), gl=gl, ga=ga2, gb=gb2, pg=pg))
    return dict(C=C, B=B, L=L, cl=cl, line=line, roads=rds, rp=rp, rows=rows, kw=kw)

def crossings(job, r):
    """every place the centerline changes from one subdivision to another, public flag each side"""
    out = []; sta0 = 0
    sec = {k: Polygon([(e, n) for n, e in v]) for k, v in r['L'].items()}
    def where(p):
        for k, g in sec.items():
            if g.contains(Point(p[1], p[0])): return k
        return None
    for i, (a, b) in enumerate(zip(r['cl'], r['cl'][1:])):
        ls = LineString([(a[1], a[0]), (b[1], b[0])]); ts = set()
        for g in sec.values():
            x = ls.intersection(g.exterior)
            for q in getattr(x, 'geoms', [x]):
                if not q.is_empty:
                    for xy in q.coords: ts.add(round(ls.project(Point(xy)), 5))
        ts = sorted(ts); ts = [t for j, t in enumerate(ts) if j == 0 or t-ts[j-1] > .001]
        for t in ts:
            p = ratio(a, b, t/ls.length); f, g = ratio(a, b, (t-.02)/ls.length), ratio(a, b, (t+.02)/ls.length)
            out.append(dict(after=ANGLES[i], to=ANGLES[i+1], N=p[0], E=p[1], dist=t/job.cf, frm=where(f), into=where(g), cum=(sta0+t)/job.cf))
        sta0 += ls.length
    return out

def tot(r, pub=True):
    q = [x for x in r['rows'] if x['pub'] == pub]
    return sum(x['line'] for x in q), sum(x['roadA']+x['roadB'] for x in q), sum(x['ovl'] for x in q)

SCEN = [
 ('Recommended', {}),
 ('C-1 held where the stone lies today', dict(c1='lies')),
 ('C-5 called lost: single proportion C-3 to C-8', dict(c5='prop')),
 ('C-5 from bearing tree T1 alone', dict(c5='T1')),
 ('C-5 using T3 as the second bearing tree', dict(c5='T1T3')),
 ('C-7 at the LS 4127 pipe', dict(c7='pipe')),
 ('C-8 at the fence corner / loose stone', dict(c8='fence')),
 ('C-12 at the LS 4127 pipe', dict(c12='pipe')),
 ('C-8 at the fence corner and C-12 at the pipe', dict(c8='fence', c12='pipe')),
 ('RS 8417 throughout: C-7 pipe, C-8 fence, C-12 pipe', dict(c7='pipe', c8='fence', c12='pipe')),
 ('C-15 from the 1994 sheet with no epoch shift', dict(c15='raw')),
]

if __name__ == '__main__':
    job = Job(sys.argv[1] if len(sys.argv) > 1 else '.')
    ties = reduce_ties(job); S = structures(ties)
    print('mean ell ht %.2f  k %.8f  EF %.8f  CF %.8f' % (job.hmean, job.kmean, job.ef, job.cf))
    print('1994 -> 2017.50 shift', shift94(job))
    for p, c in CHECKS: print('  check', c, *('%.2f' % (FB3318[c][i]-J94[p][i]-shift94(job)[i]) for i in (0, 1)))
    for t in ties:
        if t['pt'].startswith('BS'):
            b = job.ctl[t['bs']]; print('BS', t['stn'], t['bs'], 'dN %.3f dE %.3f dEl %.3f' % (t['N']-b['N'], t['E']-b['E'], t['el']-b['el']))
        print('   %-12s %s %.3f %.3f %.2f  hr %.1f" z %.1f"' % (t['pt'], t['stn'], t['N'], t['E'], t['el'],
              ((P(t['hr'])+180-P(t['hd'])+180) % 360-180)*3600, (P(t['zd'])+P(t['zr'])-360)*3600))
    r = solve(job, S)
    for i in S:
        s = S[i]; la, lo = job.ll((s['N'], s['E'])); print('STR', i, TYPE[i], '%.3f %.3f %.2f %.8f %.8f' % (s['N'], s['E'], s['el'], la, lo))
    for k, v in list(r['C'].items())+list(r['B'].items()): print(k, '%.3f %.3f' % v)
    az0 = None
    for i, (a, b) in enumerate(zip(r['cl'], r['cl'][1:])):
        az, d = job.course(a, b); g = inv(a, b)[0]; print('course', ANGLES[i], ANGLES[i+1], az, d, '' if az0 is None else 'defl %.5f' % (g-az0)); az0 = g
    for x in crossings(job, r): print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in x.items()}, x['frm'] in PUBLIC, x['into'] in PUBLIC)
    for x in r['rows']:
        print(x['sec'], x['sub'], 'PUB' if x['pub'] else 'pvt', '%.2f' % x['gross'], *('%.4f' % x[k] for k in ('line', 'roadA', 'roadB', 'ovl')))
    print('strip total ac', r['line'].area/job.cf**2/SQFT_AC)
    for n, kw in SCEN:
        q = solve(job, S, **kw); a = tot(q); print('%-55s line %.4f road %.4f total %.4f ovl %.4f' % (n, a[0], a[1], a[0]+a[1], a[2]))
```

## TL6391\_ExhibitB\_computations.xlsx

[Open the file](output/TL6391_ExhibitB_computations.xlsx) · Excel workbook, 352 KB

**Sheet: Corners**

| Section and quarter-section corners, secs. 6 and 7, T16S R3E SBM |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CCS83 Zone 6, NAD83(2011) epoch 2017.50, grid, US survey feet. Latitude and longitude on the same datum and epoch. Point numbers are the field crew's. |   |   |   |   |   |   |   |   |   |   |   |   |
| RECOMMENDED POSITIONS. The licensed surveyor in charge approves every corner before it goes on the exhibit (LSM-14 sec. 6). The last column of the first block is for that. |   |   |   |   |   |   |   |   |   |   |   |   |
| Working for the computed corners, the evidence not held, and the record comparison are on sheet Corner work. |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Corner | Northing | Easting | Latitude N | Longitude W | Status | What the position rests on | How it was computed | Approved (PLS initials) | R (ft) | Lat, dec. deg | Lon W, dec. deg |
| C-1 | Cor. secs. 7, 12, 13, 18 | 1,866,292.28 | 6,416,571.76 | 32°47'11.580" N | 116°43'19.560" W | Original position restored | 1884 stone (18x10x6, 4 and 2 notches), tied by static GPS in 1994 when firm in its mound. Grading this fall left it leaning and half out of the ground. Today it lies 4.7 ft SE of the 1994 position. | 1994 coordinate plus the mean epoch shift of the three 1994 marks (Basis). Nine other 1994 ties check the shift to 0.08 ft. |   | 32,045,030.68 | 32.7866 | 116.722 |
| C-2 | 1/4 cor. secs. 7 / 18 | 1,866,267.43 | 6,418,999.33 | 32°47'11.442" N | 116°42'51.124" W | Original stone | Stone 14x9x6, "1/4" on N face, firm, mound N. Matches the notes. FB 3318 p. 1. | Held as shot. |   | 32,045,044.64 | 32.7865 | 116.714 |
| C-3 | Cor. secs. 7, 8, 17, 18 | 1,866,247.67 | 6,421,650.93 | 32°47'11.363" N | 116°42'20.064" W | Original stone | Stone 18x9x6, 4 notches S, 5 E, firm, mound W. Matches the notes. FB 3318 p. 1. | Held as shot. |   | 32,045,052.70 | 32.7865 | 116.706 |
| C-4 | 1/4 cor. secs. 7 / 12 | 1,868,939.90 | 6,416,579.58 | 32°47'37.777" N | 116°43'19.609" W | Original stone | Stone 15x9x6, "1/4" on W face, firm in mound. Matches the notes. FB 3318 p. 1. | Held as shot. |   | 32,042,383.06 | 32.7938 | 116.722 |
| C-5 | 1/4 cor. secs. 7 / 8 | 1,868,859.42 | 6,421,630.54 | 32°47'37.203" N | 116°42'20.437" W | Obliterated; restored from bearing trees | Stone gone under Boulder Hollow Rd. T1 is the live oak called N 41° E, 63 lks; "1/4 S" still reads in the blaze. T2, the burned stump, fits the second call, S 27° W, 118 lks. T3 does not. FB 3318 p. 2. | Record bearing and distance reversed from T1 and from T2, then averaged. The two answers are 1.0 ft apart. |   | 32,042,441.06 | 32.7937 | 116.706 |
| C-6 | Cor. secs. 1, 6, 7, 12 | 1,871,592.41 | 6,416,601.32 | 32°48'04.022" N | 116°43'19.495" W | Original stone | Stone 20x9x8, 5 notches S, 1 N, firm, mound W. Matches the notes. Also held by RS 8417. FB 3318 p. 1. | Held as shot. |   | 32,039,730.48 | 32.8011 | 116.722 |
| C-7 | 1/4 cor. secs. 6 / 7 | 1,871,572.71 | 6,419,012.96 | 32°48'03.934" N | 116°42'51.241" W | Original stone | Stone 7B, 17x9x6, "1/4" on N face, solid, rock scattered N, lichen unbroken to the soil line. Matches the notes. The LS 4127 pipe 43.6 ft SE was set by proportion in 1978 after the stone was not found, and is not held. FB 3318 p. 3. | Held as shot (7B). |   | 32,039,739.35 | 32.8011 | 116.714 |
| C-8 | Cor. secs. 5, 6, 7, 8 | 1,871,531.24 | 6,421,662.44 | 32°48'03.640" N | 116°42'20.200" W | Lost; double proportion | No original evidence. The stone at the fence corner has 4 and 3 notches, not 5 and 5, is the wrong size, is loose, and was not there in 1978 or 1994. The fence corner is occupation only. FB 3318 p. 4. | Latitude between C-5 and C-15, 40.00 of 118.10 ch. Longitude midway between C-7 and C-9, 40.00 of 80.00 ch. |   | 32,039,769.13 | 32.801 | 116.706 |
| C-9 | 1/4 cor. secs. 5 / 8 | 1,871,540.12 | 6,424,312.15 | 32°48'03.841" N | 116°41'49.158" W | Original stone | Stone 15x10x6, "1/4" on N face, firm, mound N. Matches the notes. FB 3318 p. 4. | Held as shot. Controls C-8 from the east. |   | 32,039,748.78 | 32.8011 | 116.697 |
| C-10 | Cor. secs. 4, 5, 8, 9 | 1,871,520.36 | 6,426,958.71 | 32°48'03.757" N | 116°41'18.152" W | Original stone | Stone 17x9x7, 5 notches S, 4 E, firm. Matches the notes. FB 3318 p. 4. | Held as shot. Checks C-9; no acreage rests on it. |   | 32,039,757.30 | 32.801 | 116.688 |
| C-11 | 1/4 cor. secs. 1 / 6 | 1,874,239.04 | 6,416,605.48 | 32°48'30.209" N | 116°43'19.587" W | Lost; single proportion | Original was a post with pits and an earth mound. Fuel break dozed; nothing in a 75 ft search. FB 3318 p. 5. | Between C-6 and C-13, 40.00 of 78.52 ch. |   | 32,037,083.86 | 32.8084 | 116.722 |
| C-12 | 1/4 cor. secs. 5 / 6 | 1,874,203.08 | 6,421,688.67 | 32°48'30.076" N | 116°42'20.029" W | Lost; single proportion | Original was a post with pits and an earth mound; nothing left. The LS 4127 pipe was set midway from the fence corner, not at record proportion, and is not held. FB 3318 p. 5. | Between C-8 and C-15, 40.00 of 78.10 ch. |   | 32,037,097.20 | 32.8084 | 116.706 |
| C-13 | Cor. Tps. 15 &amp; 16 S, Rs. 2 &amp; 3 E | 1,876,787.74 | 6,416,609.48 | 32°48'55.426" N | 116°43'19.675" W | Original stone | Stone 24x12x8, 6 notches all edges, firm. Matches the notes. FB 3318 p. 5. | Held as shot. |   | 32,034,535.16 | 32.8154 | 116.722 |
| C-14 | 1/4 cor. secs. 6 / 31 | 1,876,769.82 | 6,419,070.07 | 32°48'55.358" N | 116°42'50.843" W | Original stone | Stone 16x10x5, "1/4" on N face, firm. Matches the notes. FB 3318 p. 5. | Held as shot. |   | 32,034,542.03 | 32.8154 | 116.714 |
| C-15 | Cor. secs. 5, 6, 31, 32 | 1,876,748.00 | 6,421,713.64 | 32°48'55.258" N | 116°42'19.867" W | Original position restored | Stone destroyed by the 2007 Viejo Grade widening. It was found firm, with marks and mound, and tied by static GPS in 1994. RS 8417 found the same stone in 1978. FB 3318 p. 6. | 1994 coordinate plus the mean epoch shift (Basis). C-14 to C-15 then measures 2644.0 ft; RS 8417 has 2644.02 ft. |   | 32,034,552.19 | 32.8153 | 116.706 |
| Shaded rows are positions computed from other evidence, not a monument shot in place. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Breakdown**

| Section breakdown: section centers and sixteenth points |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same datum and units as Corners. Each section is divided by straight lines between opposite quarter corners. Sixteenth points are midpoints, except on the north and west sides, where the 1885 plat distances are used in proportion to put the shortage in the lots. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each point is on line 1, at the fraction shown: N = N(from) + fraction x (N(to) - N(from)), E likewise. For an intersection, the fraction is where line 1 meets line 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | What it is | Northing | Easting | Latitude N | Longitude W | Line 1 from | Line 1 to | Record part / whole (ch) | Fraction along line 1 | Line 2 from | Line 2 to | Method | R (ft) | Lat, dec. deg | Lon W, dec. deg |
| CTR-7 | Center of sec. 7 | 1,868,901.24 | 6,419,006.10 | 32°47'37.502" N | 116°42'51.182" W | C-2 | C-7 |   | 0.4965 | C-4 | C-5 | Intersection | 32,042,410.82 | 32.7938 | 116.714 |
| SX-6-7-W | W 1/16 cor. secs. 6 / 7 (E line of lots) | 1,871,583.38 | 6,417,706.55 | 32°48'03.982" N | 116°43'06.546" W | C-7 | C-6 | 20.00 / 36.92 | 0.5417 |   |   | Proportion | 32,039,734.52 | 32.8011 | 116.719 |
| SX-7-CW | Center-west 1/16 sec. 7 | 1,868,922.28 | 6,417,685.54 | 32°47'37.652" N | 116°43'06.652" W | CTR-7 | C-4 | 20.00 / 36.75 | 0.5442 |   |   | Proportion | 32,042,395.69 | 32.7938 | 116.719 |
| SX-7-18-W | W 1/16 cor. secs. 7 / 18 | 1,866,281.02 | 6,417,672.06 | 32°47'11.518" N | 116°43'06.671" W | C-2 | C-1 | 20.00 / 36.58 | 0.5467 |   |   | Proportion | 32,045,036.98 | 32.7865 | 116.719 |
| SX-6-7-E | E 1/16 cor. secs. 6 / 7 | 1,871,551.97 | 6,420,337.70 | 32°48'03.787" N | 116°42'35.720" W | C-7 | C-8 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,039,754.21 | 32.8011 | 116.71 |
| SX-7-CE | Center-east 1/16 sec. 7 | 1,868,880.33 | 6,420,318.32 | 32°47'37.353" N | 116°42'35.809" W | CTR-7 | C-5 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,042,425.91 | 32.7937 | 116.71 |
| SX-7-18-E | E 1/16 cor. secs. 7 / 18 | 1,866,257.55 | 6,420,325.13 | 32°47'11.403" N | 116°42'35.594" W | C-2 | C-3 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,045,048.64 | 32.7865 | 116.71 |
| SX-7-12-N | N 1/16 cor. secs. 7 / 12 | 1,870,266.16 | 6,416,590.45 | 32°47'50.899" N | 116°43'19.552" W | C-4 | C-6 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,041,056.77 | 32.7975 | 116.722 |
| SX-7-12-S | S 1/16 cor. secs. 7 / 12 | 1,867,616.09 | 6,416,575.67 | 32°47'24.679" N | 116°43'19.584" W | C-1 | C-4 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,043,706.87 | 32.7902 | 116.722 |
| SX-7-CN | Center-north 1/16 sec. 7 | 1,870,236.97 | 6,419,009.53 | 32°47'50.718" N | 116°42'51.211" W | CTR-7 | C-7 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,041,075.08 | 32.7974 | 116.714 |
| SX-7-CS | Center-south 1/16 sec. 7 | 1,867,584.33 | 6,419,002.71 | 32°47'24.472" N | 116°42'51.153" W | C-2 | CTR-7 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,043,727.73 | 32.7901 | 116.714 |
| SX-7-8-N | N 1/16 cor. secs. 7 / 8 | 1,870,195.33 | 6,421,646.49 | 32°47'50.421" N | 116°42'20.318" W | C-5 | C-8 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,041,105.10 | 32.7973 | 116.706 |
| SX-7-8-S | S 1/16 cor. secs. 7 / 8 | 1,867,553.55 | 6,421,640.73 | 32°47'24.283" N | 116°42'20.250" W | C-3 | C-5 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,043,746.88 | 32.7901 | 116.706 |
| SX-7-NW | NW 1/16 sec. 7 | 1,870,252.82 | 6,417,696.04 | 32°47'50.817" N | 116°43'06.599" W | SX-6-7-W | SX-7-CW |   | 0.5 | SX-7-12-N | SX-7-CN | Intersection | 32,041,065.12 | 32.7974 | 116.719 |
| SX-7-SW | SW 1/16 sec. 7 | 1,867,601.66 | 6,417,678.80 | 32°47'24.585" N | 116°43'06.662" W | SX-7-18-W | SX-7-CW |   | 0.5 | SX-7-12-S | SX-7-CS | Intersection | 32,043,716.33 | 32.7902 | 116.719 |
| SX-7-NE | NE 1/16 sec. 7 | 1,870,216.15 | 6,420,328.01 | 32°47'50.570" N | 116°42'35.765" W | SX-6-7-E | SX-7-CE |   | 0.5 | SX-7-CN | SX-7-8-N | Intersection | 32,041,090.06 | 32.7974 | 116.71 |
| SX-7-SE | SE 1/16 sec. 7 | 1,867,568.94 | 6,420,321.72 | 32°47'24.378" N | 116°42'35.702" W | SX-7-18-E | SX-7-CE |   | 0.5 | SX-7-CS | SX-7-8-S | Intersection | 32,043,737.28 | 32.7901 | 116.71 |
| CTR-6 | Center of sec. 6 | 1,874,221.80 | 6,419,042.07 | 32°48'30.146" N | 116°42'51.038" W | C-7 | C-14 |   | 0.5097 | C-11 | C-12 | Intersection | 32,037,090.15 | 32.8084 | 116.714 |
| SX-6-CW | Center-west 1/16 sec. 6 | 1,874,231.10 | 6,417,726.77 | 32°48'30.180" N | 116°43'06.449" W | CTR-6 | C-11 | 20.00 / 37.05 | 0.5398 |   |   | Proportion | 32,037,086.73 | 32.8084 | 116.719 |
| SX-6-CE | Center-east 1/16 sec. 6 | 1,874,212.44 | 6,420,365.37 | 32°48'30.112" N | 116°42'35.534" W | CTR-6 | C-12 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,037,093.65 | 32.8084 | 116.71 |
| SX-6-31-W | W 1/16 cor. secs. 6 / 31 | 1,876,779.46 | 6,417,746.46 | 32°48'55.395" N | 116°43'06.352" W | C-14 | C-13 | 20.00 / 37.18 | 0.5379 |   |   | Proportion | 32,034,538.31 | 32.8154 | 116.718 |
| SX-6-31-E | E 1/16 cor. secs. 6 / 31 | 1,876,758.91 | 6,420,391.86 | 32°48'55.308" N | 116°42'35.355" W | C-14 | C-15 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,034,547.09 | 32.8154 | 116.71 |
| SX-6-CN | Center-north 1/16 sec. 6 (S line of lots) | 1,875,552.01 | 6,419,056.69 | 32°48'43.308" N | 116°42'50.936" W | CTR-6 | C-14 | 20.00 / 38.31 | 0.5221 |   |   | Proportion | 32,035,759.89 | 32.812 | 116.714 |
| SX-6-CS | Center-south 1/16 sec. 6 | 1,872,897.25 | 6,419,027.52 | 32°48'17.040" N | 116°42'51.140" W | C-7 | CTR-6 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,038,414.75 | 32.8047 | 116.714 |
| SX-5-6-N | N 1/16 cor. secs. 5 / 6 (S line of lots) | 1,875,538.99 | 6,421,701.78 | 32°48'43.295" N | 116°42'19.944" W | C-12 | C-15 | 20.00 / 38.10 | 0.5249 |   |   | Proportion | 32,035,761.24 | 32.812 | 116.706 |
| SX-5-6-S | S 1/16 cor. secs. 5 / 6 | 1,872,867.16 | 6,421,675.56 | 32°48'16.858" N | 116°42'20.114" W | C-8 | C-12 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,038,433.17 | 32.8047 | 116.706 |
| SX-1-6-N | N 1/16 cor. secs. 1 / 6 (S line of lots) | 1,875,562.35 | 6,416,607.56 | 32°48'43.302" N | 116°43'19.632" W | C-11 | C-13 | 20.00 / 38.52 | 0.5192 |   |   | Proportion | 32,035,760.55 | 32.812 | 116.722 |
| SX-1-6-S | S 1/16 cor. secs. 1 / 6 | 1,872,915.72 | 6,416,603.40 | 32°48'17.115" N | 116°43'19.541" W | C-6 | C-11 | 20.00 / 40.00 | 0.5 |   |   | Midpoint | 32,038,407.17 | 32.8048 | 116.722 |
| SX-6-NE | NE 1/16 sec. 6 | 1,875,545.50 | 6,420,379.23 | 32°48'43.302" N | 116°42'35.440" W | SX-6-31-E | SX-6-CE |   | 0.4765 | SX-6-CN | SX-5-6-N | Intersection | 32,035,760.54 | 32.812 | 116.71 |
| SX-6-NW | NW 1/16 sec. 6 | 1,875,557.58 | 6,417,737.02 | 32°48'43.305" N | 116°43'06.399" W | SX-6-31-W | SX-6-CW |   | 0.4795 | SX-1-6-N | SX-6-CN | Intersection | 32,035,760.22 | 32.812 | 116.718 |
| SX-6-SE | SE 1/16 sec. 6 | 1,872,882.21 | 6,420,351.54 | 32°48'16.949" N | 116°42'35.627" W | SX-6-7-E | SX-6-CE |   | 0.5 | SX-6-CS | SX-5-6-S | Intersection | 32,038,423.93 | 32.8047 | 116.71 |
| SX-6-SW | SW 1/16 sec. 6 | 1,872,907.24 | 6,417,716.66 | 32°48'17.081" N | 116°43'06.498" W | SX-6-7-W | SX-6-CW |   | 0.5 | SX-1-6-S | SX-6-CS | Intersection | 32,038,410.63 | 32.8047 | 116.719 |

**Sheet: Structures**

| Structures STR 41 to STR 61 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CCS83 Zone 6, NAD83(2011) epoch 2017.50, grid, US survey feet. Latitude and longitude same datum. Center of structure per LSM-14 sec. 3. Elevation is ground at the pole, NAVD88, to 0.1 ft. |   |   |   |   |   |   |   |   |   |   |   |   |
| Offset is from the straight line between angle structures, plus = right looking ahead. Tangent structures do not bend the centerline. Reductions are on sheet Ties. |   |   |   |   |   |   |   |   |   |   |   |   |
| Structure | Type | Northing | Easting | Elev. (ft) | Latitude N | Longitude W | Offset from centerline (ft) | FB 3317 page | How located | R (ft) | Lat, dec. deg | Lon W, dec. deg |
| STR-41 | 3-pole wood, angle | 1,865,685.66 | 6,418,068.87 | 2912.55 | 32°47'05.645" N | 116°43'01.992" W |   | 1 | Center pole. South of sec. 7, in sec. 18 | 32,045,630.56 | 32.7849 | 116.717 |
| STR-42 | 2-pole wood H-frame, tangent | 1,866,204.13 | 6,418,383.24 | 2937.13 | 32°47'10.789" N | 116°42'58.337" W | 0.1182 | 1 | Midpoint of W and E legs | 32,045,110.68 | 32.7863 | 116.716 |
| STR-43 | 2-pole wood H-frame, tangent | 1,866,658.01 | 6,418,657.96 | 2902.08 | 32°47'15.292" N | 116°42'55.143" W | -0.1944 | 1 | Midpoint of W and E legs | 32,044,655.58 | 32.7876 | 116.715 |
| STR-44 | 3-pole wood, angle | 1,867,181.43 | 6,418,975.42 | 2843.27 | 32°47'20.485" N | 116°42'51.452" W |   | 1, 2 | Center pole, mean of two ties that agree to 0.01 ft | 32,044,130.75 | 32.789 | 116.714 |
| STR-45 | Steel monopole, tangent | 1,867,891.96 | 6,418,985.65 | 2836.47 | 32°47'27.515" N | 116°42'51.369" W | 0.1417 | 2 | Front face plus pole radius | 32,043,420.18 | 32.791 | 116.714 |
| STR-46 | Steel monopole, tangent | 1,868,513.68 | 6,418,994.23 | 2863.17 | 32°47'33.667" N | 116°42'51.301" W | -0.1126 | 2, 3 | Front face plus pole radius, mean of two ties that agree to 0.03 ft | 32,042,798.43 | 32.7927 | 116.714 |
| STR-47 | Steel monopole, tangent | 1,869,251.53 | 6,419,005.04 | 2884.17 | 32°47'40.968" N | 116°42'51.213" W | 0.2157 | 3 | Front face plus pole radius | 32,042,060.53 | 32.7947 | 116.714 |
| STR-48 | Steel monopole, tangent | 1,869,886.86 | 6,419,017.64 | 2857.09 | 32°47'47.254" N | 116°42'51.098" W | 3.7928 | 3 | Front face plus pole radius. New pole stands beside the old one; stub is 3.8 ft W | 32,041,425.15 | 32.7965 | 116.714 |
| STR-49 | Steel monopole, tangent | 1,870,611.11 | 6,419,023.97 | 2792.62 | 32°47'54.421" N | 116°42'51.062" W | -0.1646 | 4 | Front face plus pole radius | 32,040,700.89 | 32.7985 | 116.714 |
| STR-50 | 3-pole wood, angle | 1,871,280.65 | 6,419,033.65 | 2757.5 | 32°48'01.046" N | 116°42'50.983" W |   | 4, 5 | Center pole, mean of two ties that agree to 0.02 ft | 32,040,031.31 | 32.8003 | 116.714 |
| STR-51 | 2-pole wood H-frame, tangent | 1,871,812.26 | 6,419,311.76 | 2796.94 | 32°48'06.318" N | 116°42'47.753" W | 0.2037 | 4 | Midpoint of W and E legs | 32,039,498.47 | 32.8018 | 116.713 |
| STR-52 | 2-pole wood H-frame, tangent | 1,872,277.70 | 6,419,554.55 | 2862.69 | 32°48'10.933" N | 116°42'44.933" W | -0.2478 | 5 | Midpoint of W and E legs | 32,039,031.96 | 32.803 | 116.713 |
| STR-53 | 2-pole wood H-frame, tangent | 1,872,829.67 | 6,419,843.49 | 2913.94 | 32°48'16.407" N | 116°42'41.576" W | 0.1103 | 5 | Midpoint of W and E legs | 32,038,478.71 | 32.8046 | 116.712 |
| STR-54 | 3-pole steel, angle | 1,873,325.64 | 6,420,102.62 | 2909.69 | 32°48'21.326" N | 116°42'38.566" W |   | 5, 6 | Center pole, mean of two ties that agree to 0.01 ft | 32,037,981.61 | 32.8059 | 116.711 |
| STR-55 | 2-pole wood H-frame, tangent | 1,873,669.96 | 6,420,644.80 | 2899.79 | 32°48'24.756" N | 116°42'32.232" W | -0.1452 | 6 | Midpoint of W and E legs | 32,037,634.89 | 32.8069 | 116.709 |
| STR-56 | 2-pole wood H-frame, tangent | 1,873,970.86 | 6,421,119.46 | 2915.25 | 32°48'27.754" N | 116°42'26.686" W | 0.1963 | 6 | Midpoint of W and E legs | 32,037,331.91 | 32.8077 | 116.707 |
| STR-57 | 3-pole wood, angle | 1,874,318.54 | 6,421,666.84 | 2966.38 | 32°48'31.218" N | 116°42'20.291" W |   | 7 | Center pole | 32,036,981.84 | 32.8087 | 116.706 |
| STR-58 | Steel monopole, tangent | 1,875,012.57 | 6,421,685.10 | 2989.13 | 32°48'38.086" N | 116°42'20.112" W | 0.0898 | 7 | Front face plus pole radius | 32,036,287.74 | 32.8106 | 116.706 |
| STR-59 | Steel monopole, tangent | 1,875,619.86 | 6,421,700.69 | 2968.18 | 32°48'44.095" N | 116°42'19.961" W | -0.2172 | 8 | Front face plus pole radius | 32,035,680.38 | 32.8122 | 116.706 |
| STR-60 | Steel monopole, tangent | 1,876,340.57 | 6,421,719.92 | 2901.93 | 32°48'51.227" N | 116°42'19.772" W | 0.1487 | 8 | Front face plus pole radius. East of the sec. 5/6 line, in sec. 5 | 32,034,959.59 | 32.8142 | 116.706 |
| STR-61 | 3-pole wood, angle | 1,876,987.89 | 6,421,736.72 | 2855.66 | 32°48'57.632" N | 116°42'19.609" W |   | 8 | Center pole. North of the township line, in T15S | 32,034,312.21 | 32.816 | 116.705 |
| Shaded rows are the angle structures that carry the centerline. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Centerline**

| Right of way centerline: courses and deflections |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Straight from one angle structure to the next (LSM-14 sec. 3). Bearings are true (geodetic) at mid-course, to the nearest minute. Lengths are surface values in US survey feet. |   |   |   |   |   |   |   |   |   |   |   |
| Deflections come from the grid azimuths of the two courses at the structure, so they can differ from the difference of the rounded bearings by a minute. |   |   |   |   |   |   |   |   |   |   |   |
| From | To | From N | From E | To N | To E | Grid azimuth (deg) | Convergence, mid-course (deg) | True azimuth (deg) | True bearing | Grid length (ft) | Surface length (ft) |
| STR-41 | STR-44 | 1,865,685.66 | 6,418,068.87 | 1,867,181.43 | 6,418,975.42 | 31.2188 | -0.2559 | 30.9628 | N 30°58' E | 1749.05 | 1749.29 |
| STR-44 | STR-50 | 1,867,181.43 | 6,418,975.42 | 1,871,280.65 | 6,419,033.65 | 0.8138 | -0.2551 | 0.5587 | N 0°34' E | 4099.63 | 4100.19 |
| STR-50 | STR-54 | 1,871,280.65 | 6,419,033.65 | 1,873,325.64 | 6,420,102.62 | 27.5974 | -0.2541 | 27.3432 | N 27°21' E | 2307.52 | 2307.84 |
| STR-54 | STR-57 | 1,873,325.64 | 6,420,102.62 | 1,874,318.54 | 6,421,666.84 | 57.5942 | -0.2518 | 57.3425 | N 57°21' E | 1852.74 | 1852.99 |
| STR-57 | STR-61 | 1,874,318.54 | 6,421,666.84 | 1,876,987.89 | 6,421,736.72 | 1.4995 | -0.2503 | 1.2492 | N 1°15' E | 2670.26 | 2670.62 |
| Total, STR-41 to STR-61 |   |   |   |   |   |   |   |   |   | 12679.2 | 12680.9 |
| Angle structure | Deflection (deg) | Deflection | Remarks |   |   |   |   |   |   |   |   |
| STR-41 |   | not computed | End of the survey. The next course was not tied. |   |   |   |   |   |   |   |   |
| STR-44 | -30.405 | 30°24' left |   |   |   |   |   |   |   |   |   |
| STR-50 | 26.7835 | 26°47' right |   |   |   |   |   |   |   |   |   |
| STR-54 | 29.9969 | 30°00' right |   |   |   |   |   |   |   |   |   |
| STR-57 | -56.0948 | 56°06' left |   |   |   |   |   |   |   |   |   |
| STR-61 |   | not computed | End of the survey. The next course was not tied. |   |   |   |   |   |   |   |   |

**Sheet: Crossings**

| Centerline crossings of public land boundaries |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Coordinates CCS83 Zone 6, epoch 2017.50, grid. Distances are surface, US survey feet, measured along the centerline from the angle structure before the crossing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tie = true bearing and surface distance from the crossing to the nearest section or quarter corner. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| X-3 and X-6 cross their land lines at less than one degree. A one-foot sideways move in the corners that fix the line slides X-3 up to about 85 ft and X-6 up to about 60 ft along the centerline, though the acreage hardly changes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | What happens | Land line crossed | Leaves | Enters | Northing | Easting | Latitude N | Longitude W | Angle structure before | Surface dist. from it (ft) | Tie corner | Tie: true bearing | Tie: surface dist. (ft) | Fraction of course | R (ft) |
| X-1 | ENTERS public land | South line of sec. 7 | Sec. 18 (outside) | Sec. 7, SE¼SW¼ | 1,866,273.31 | 6,418,425.03 | 32°47'11.475" N | 116°42'57.851" W | STR-41 | 687.252 | C-2 | S 89°40' E | 574.408 | 0.3929 | 32,045,041.32 |
| X-2 | LEAVES public land | N line of SE¼SW¼ sec. 7 | Sec. 7, SE¼SW¼ | Sec. 7, NE¼SW¼ | 1,867,584.62 | 6,418,981.14 | 32°47'24.474" N | 116°42'51.406" W | STR-44 | 403.278 | C-2 | S 1°03' E | 1317.49 | 0.0984 | 32,043,727.54 |
| X-3 | ENTERS public land | N-S centerline of sec. 7 | Sec. 7, SE¼NW¼ | Sec. 7, SW¼NE¼ | 1,869,438.32 | 6,419,007.48 | 32°47'42.816" N | 116°42'51.194" W | STR-44 | 2257.42 | C-7 | N 0°06' W | 2134.68 | 0.5506 | 32,041,873.74 |
| X-4 | LEAVES public land | E line of NW¼SE¼ sec. 6 | Sec. 6, NW¼SE¼ | Sec. 6, NE¼SE¼ | 1,873,487.63 | 6,420,357.83 | 32°48'22.940" N | 116°42'35.584" W | STR-54 | 302.328 | C-12 | N 61°29' E | 1511.16 | 0.1632 | 32,037,818.48 |
| X-5 | ENTERS public land | E-W centerline of sec. 6 | Sec. 6, NE¼SE¼ | Sec. 6, SE¼NE¼ | 1,874,204.50 | 6,421,487.18 | 32°48'30.082" N | 116°42'22.390" W | STR-54 | 1640.17 | C-12 | S 89°51' E | 201.517 | 0.8851 | 32,037,096.66 |
| X-6 | LEAVES public land | Line between secs. 5 and 6 | Sec. 6, Lot 1 | Sec. 5, W½ (private) | 1,875,721.64 | 6,421,703.57 | 32°48'45.102" N | 116°42'19.932" W | STR-57 | 1403.77 | C-15 | N 0°19' E | 1026.55 | 0.5256 | 32,035,578.59 |
| Other subdivision lines the centerline crosses (ownership does not change) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | What happens | Land line crossed | Leaves | Enters | Northing | Easting | Latitude N | Longitude W | Angle structure before | Surface dist. from it (ft) | Tie corner | Tie: true bearing | Tie: surface dist. (ft) | Fraction of course | R (ft) |
| X-7 | Private both sides | E-W centerline of sec. 7 | Sec. 7, NE¼SW¼ | Sec. 7, SE¼NW¼ | 1,868,901.34 | 6,418,999.85 | 32°47'37.503" N | 116°42'51.255" W | STR-44 | 1720.31 | C-4 | N 89°21' W | 2420.91 | 0.4196 | 32,042,410.75 |
| X-8 | Public both sides | S line of NW¼NE¼ sec. 7 | Sec. 7, SW¼NE¼ | Sec. 7, NW¼NE¼ | 1,870,236.83 | 6,419,018.82 | 32°47'50.717" N | 116°42'51.103" W | STR-44 | 3056.12 | C-7 | N 0°30' W | 1336.08 | 0.7454 | 32,041,075.19 |
| X-9 | Public both sides | Line between secs. 6 and 7 | Sec. 7, NW¼NE¼ | Sec. 6, SW¼SE¼ | 1,871,570.02 | 6,419,184.91 | 32°48'03.915" N | 116°42'49.226" W | STR-50 | 326.561 | C-7 | N 89°21' W | 171.991 | 0.1415 | 32,039,741.27 |
| X-10 | Public both sides | N line of SW¼SE¼ sec. 6 | Sec. 6, SW¼SE¼ | Sec. 6, NW¼SE¼ | 1,872,887.64 | 6,419,873.66 | 32°48'16.982" N | 116°42'41.226" W | STR-50 | 1813.54 | C-7 | S 32°57' W | 1571.79 | 0.7858 | 32,038,420.61 |
| X-11 | Public both sides | S line of Lot 1 sec. 6 | Sec. 6, SE¼NE¼ | Sec. 6, Lot 1 | 1,875,539.01 | 6,421,698.79 | 32°48'43.295" N | 116°42'19.979" W | STR-57 | 1221.05 | C-15 | N 0°27' E | 1209.25 | 0.4572 | 32,035,761.24 |
| After X-6 the centerline stays in sec. 5 for 1,026.7 ft and leaves T16S at the township line. STR 60 is in sec. 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Acreage**

| Right of way acreage by legal subdivision |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Surface acres at the mean ellipsoid height of the control. Line strip 100 ft wide, 50 ft each side of centerline. Access roads 16 ft wide. Areas are carried unrounded from sheet Areas and shown to 0.01 acre. |   |   |   |   |   |   |   |
| Road acreage is only the part outside the 100 ft line strip. The part inside is already in the line column, and BLM adds the two columns for rent. |   |   |   |   |   |   |   |
| EXHIBIT B: PUBLIC LAND ONLY |   |   |   |   |   |   |   |
| Section | Lot or quarter-quarter | Line, 100 ft (acres) | Access roads, 16 ft (acres) | Title | Basis (item numbers are from the title abstract) |   |   |
| 6 | Lot 1 | 1.1967 | 0 | Public | No patent found. Withdrawn for Public Water Reserve 107, 4/17/1926, still of record (item 10). |   |   |
| 6 | SE¼NE¼ | 2.2315 | 0 | Public, acquired 1996 | Patented 1926 (item 11), back to the US by exchange 8/22/1996 (item 21), subject to easements of record. Our 1969 pole line easement is one (item 18). |   |   |
| 6 | NW¼SE¼ | 1.8288 | 0.1234 | Public | No patent found. |   |   |
| 6 | SW¼SE¼ | 3.4136 | 0.4524 | Public | No patent found. State selection rejected 1933 (item 13). |   |   |
| 7 | NW¼NE¼ | 2.2907 | 0 | Public | No patent found. Desert entry relinquished 1924 (item 9). |   |   |
| 7 | SW¼NE¼ | 1.58 | 0.2904 | Public | No patent found. Desert entry relinquished 1924 (item 9). |   |   |
| 7 | SE¼NE¼ | 0 | 0.3907 | Public | No patent found. Desert entry relinquished 1924 (item 9). |   |   |
| 7 | SE¼SW¼ | 3.1044 | 0 | Public | No patent found. |   |   |
| Column totals |   | 15.6457 | 1.2569 |   |   |   |   |
| GRANT TOTAL, acres |   |   | 16.9027 |   | Use this figure. Every figure here is rounded once, from the unrounded areas, so added by hand the printed figures differ by 0.01: the rows add to 15.64 and 1.25, and the two column totals add to 16.91. |   |   |
| Of which SE¼NE¼ sec. 6 (acquired 1996) |   |   | 2.2315 |   | Grant total without it is on sheet Alternatives. |   |   |
| FULL ACCOUNT OF THE STRIP: ALL LANDS |   |   |   |   |   |   |   |
| Section | Lot or quarter-quarter | Title | Line, 100 ft (acres) | Road A outside line strip | Road B outside line strip | Road inside line strip (not added) | Whole subdivision (ac, computed) |
| 6 | Lot 1 | Public | 1.1967 | 0 | 0 | 0 | 36.78 |
| 6 | SE¼NE¼ | Public | 2.2315 | 0 | 0 | 0 | 40.54 |
| 6 | NE¼SE¼ | Private | 3.0713 | 0 | 0 | 0 | 40.52 |
| 6 | NW¼SE¼ | Public | 1.8288 | 0 | 0.1234 | 0.0197 | 40.35 |
| 6 | SW¼SE¼ | Public | 3.4136 | 0 | 0.4524 | 0.0247 | 40.37 |
| 7 | NW¼NE¼ | Public | 2.2907 | 0 | 0 | 0.1227 | 40.54 |
| 7 | SW¼NE¼ | Public | 1.58 | 0.2904 | 0 | 0.4599 | 40.35 |
| 7 | SE¼NE¼ | Public | 0 | 0.3907 | 0 | 0 | 40.36 |
| 7 | NE¼NW¼ | Private | 0.8559 | 0 | 0 | 0 | 40.1 |
| 7 | SE¼NW¼ | Private | 1.4865 | 0 | 0 | 0 | 40.32 |
| 7 | NE¼SW¼ | Private | 1.9324 | 0 | 0 | 0 | 40.04 |
| 7 | SE¼SW¼ | Public | 3.1044 | 0 | 0 | 0 | 40.14 |
| 7 | NE¼SE¼ | Private | 0 | 0.0856 | 0 | 0 | 39.53 |
| 7 | NW¼SE¼ | Private | 1.091 | 0.1837 | 0 | 0 | 39.7 |
| 7 | SW¼SE¼ | Private | 0.2595 | 0 | 0 | 0 | 39.91 |
| Public, secs. 6 and 7 |   |   | 15.6457 | 0.6811 | 0.5758 | 0.627 |   |
| Private, secs. 6 and 7 |   |   | 8.6967 | 0.2693 | 0 | 0 |   |
| All of secs. 6 and 7 |   |   | 24.3424 | 0.9504 | 0.5758 | 0.627 |   |
| CLOSURE OF THE LINE STRIP, STR 41 TO STR 61 |   |   |   |   |   |   |   |
| In secs. 6 and 7 |   |   | 24.3424 |   |   |   |   |
| In sec. 18, south of sec. 7 |   |   | 1.5777 |   |   |   |   |
| In sec. 5, east of the sec. 5/6 line |   |   | 2.64 |   |   |   |   |
| In T15S, north of the township line |   |   | 0.5513 |   |   |   |   |
| Sum of the parts |   |   | 29.1114 |   |   |   |   |
| Whole strip computed as one figure |   |   | 29.1114 |   |   |   |   |
| Difference |   |   | -0 |   |   |   |   |
| Subdivisions of secs. 6 and 7 not listed above are not touched by the line or the roads. The sec. 5 and T15S pieces use the line C-14 to C-15 run on past C-15. |   |   |   |   |   |   |   |

**Sheet: Basis**

| Basis: control, projection, scale and the 1994 epoch shift |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| CCS83 Zone 6, NAD83(2011) epoch 2017.50, grid, US survey feet. Source: TL6391\_control\_and\_zone6\_table.xlsx, JOB94-118\_coordinates.txt. Blue figures are entered from the job files; black figures are formulas. |   |   |   |   |   |   |   |   |   |
| Northing at origin, N0 | 1,640,416.67 |   |   |   |   |   |   |   |   |
| Easting at central meridian, E0 | 6,561,666.67 |   |   |   |   |   |   |   |   |
| Mapping radius at origin, Rb | 32,270,577.81 |   |   |   |   |   |   |   |   |
| Cone constant, sin φ0 | 0.5495 |   |   |   |   |   |   |   |   |
| Mean earth radius | 20906000 |   |   |   |   |   |   |   |   |
| Control point | Northing | Easting | Elev NAVD88 | Ellipsoid ht | Mapping radius R | Latitude, dec. deg | Longitude W, dec. deg | Grid scale k | Elev. factor |
| CP-1 | 1,866,034.98 | 6,418,210.41 | 2937.84 | 2832.44 | 32,045,280.60 | 32.7859 | 116.717 | 1 | 0.9999 |
| CP-2 | 1,867,432.38 | 6,418,756.56 | 2846.12 | 2740.72 | 32,043,880.78 | 32.7897 | 116.715 | 1 | 0.9999 |
| CP-3 | 1,868,980.28 | 6,419,183.39 | 2885.69 | 2780.29 | 32,042,331.00 | 32.794 | 116.714 | 1 | 0.9999 |
| CP-4 | 1,870,781.57 | 6,418,841.46 | 2781.02 | 2675.62 | 32,040,531.24 | 32.7989 | 116.715 | 1 | 0.9999 |
| CP-5 | 1,872,428.66 | 6,419,448.71 | 2863.28 | 2757.88 | 32,038,881.47 | 32.8035 | 116.713 | 1 | 0.9999 |
| CP-6 | 1,873,522.71 | 6,420,753.41 | 2908.41 | 2803.01 | 32,037,781.66 | 32.8065 | 116.709 | 1 | 0.9999 |
| CP-7 | 1,874,569.22 | 6,421,507.97 | 2967.67 | 2862.27 | 32,036,731.86 | 32.8094 | 116.706 | 1 | 0.9999 |
| CP-8 | 1,876,067.40 | 6,421,874.60 | 2918.31 | 2812.91 | 32,035,232.09 | 32.8135 | 116.705 | 1 | 0.9999 |
| MPGE 94-06 | 1,870,686.38 | 6,420,010.88 | 2806.35 | 2700.95 | 32,040,621.24 | 32.7987 | 116.711 | 1 | 0.9999 |
| MPGE 94-11 | 1,875,183.74 | 6,422,720.55 | 2968.21 | 2862.81 | 32,036,112.05 | 32.8111 | 116.702 | 1 | 0.9999 |
| Mean ellipsoid height, all ten control points | 2782.89 |   |   |   |   |   |   |   |   |
| Mean grid scale k | 1 |   |   |   |   |   |   |   |   |
| Elevation factor at mean height | 0.9999 |   |   |   |   |   |   |   |   |
| COMBINED FACTOR (surface = grid / factor) | 0.9999 |   |   |   |   |   |   |   |   |
| One factor is used for the whole job. k varies by about 5 ppm over the line, about 0.01 ft in the longest course. |   |   |   |   |   |   |   |   |   |
| Shift from Job 94-118 (epoch 1991.35) to epoch 2017.50, from the three 1994 marks in both lists |   |   |   |   |   |   |   |   |   |
| 1994 point | 1994 northing | 1994 easting | Now | Now northing | Now easting | dN | dE |   |   |
| 902 | 1,867,430.21 | 6,418,758.79 | CP-2 | 1,867,432.38 | 6,418,756.56 | 2.165 | -2.232 |   |   |
| 906 | 1,870,684.21 | 6,420,013.12 | MPGE 94-06 | 1,870,686.38 | 6,420,010.88 | 2.167 | -2.238 |   |   |
| 911 | 1,875,181.59 | 6,422,722.80 | MPGE 94-11 | 1,875,183.74 | 6,422,720.55 | 2.153 | -2.245 |   |   |
| Mean shift, held |   |   |   |   |   | 2.1617 | -2.2383 |   |   |
| Check: 1994 ties to undisturbed monuments, shifted, against the December 2025 shots |   |   |   |   |   |   |   |   |   |
| 1994 point | 1994 northing | 1994 easting | Now | Now northing | Now easting | Residual N | Residual E |   |   |
| 2 | 1,866,265.28 | 6,419,001.56 | C-2 | 1,866,267.43 | 6,418,999.33 | -0.0117 | 0.0083 |   |   |
| 3 | 1,866,245.48 | 6,421,653.14 | C-3 | 1,866,247.67 | 6,421,650.93 | 0.0283 | 0.0283 |   |   |
| 4 | 1,868,937.71 | 6,416,581.78 | C-4 | 1,868,939.90 | 6,416,579.58 | 0.0283 | 0.0383 |   |   |
| 6 | 1,871,590.26 | 6,416,603.59 | C-6 | 1,871,592.41 | 6,416,601.32 | -0.0117 | -0.0317 |   |   |
| 7 | 1,871,545.81 | 6,419,051.06 | C-7 pipe (7A) | 1,871,547.95 | 6,419,048.84 | -0.0217 | 0.0183 |   |   |
| 9 | 1,871,537.95 | 6,424,314.36 | C-9 | 1,871,540.12 | 6,424,312.15 | 0.0083 | 0.0283 |   |   |
| 12 | 1,874,121.75 | 6,421,709.18 | C-12 pipe | 1,874,123.89 | 6,421,706.97 | -0.0217 | 0.0283 |   |   |
| 13 | 1,876,785.57 | 6,416,611.70 | C-13 | 1,876,787.74 | 6,416,609.48 | 0.0083 | 0.0183 |   |   |
| 14 | 1,876,767.59 | 6,419,072.35 | C-14 | 1,876,769.82 | 6,419,070.07 | 0.0683 | -0.0417 |   |   |
| Zone 6 projection table |   |   |   |   |   |   |   |   |   |
| North latitude | R (ft) | k |   |   |   |   |   |   |   |
| 32°40' | 32,088,649.89 | 1 |   |   |   |   |   |   |   |
| 32°41' | 32,082,585.76 | 1 |   |   |   |   |   |   |   |
| 32°42' | 32,076,521.65 | 1 |   |   |   |   |   |   |   |
| 32°43' | 32,070,457.53 | 1 |   |   |   |   |   |   |   |
| 32°44' | 32,064,393.42 | 1 |   |   |   |   |   |   |   |
| 32°45' | 32,058,329.31 | 1 |   |   |   |   |   |   |   |
| 32°46' | 32,052,265.20 | 1 |   |   |   |   |   |   |   |
| 32°47' | 32,046,201.09 | 1 |   |   |   |   |   |   |   |
| 32°48' | 32,040,136.99 | 1 |   |   |   |   |   |   |   |
| 32°49' | 32,034,072.88 | 1 |   |   |   |   |   |   |   |
| 32°50' | 32,028,008.77 | 1 |   |   |   |   |   |   |   |
| 32°51' | 32,021,944.66 | 1 |   |   |   |   |   |   |   |
| 32°52' | 32,015,880.55 | 1 |   |   |   |   |   |   |   |
| 32°53' | 32,009,816.44 | 1 |   |   |   |   |   |   |   |
| 32°54' | 32,003,752.33 | 1 |   |   |   |   |   |   |   |
| 32°55' | 31,997,688.21 | 1 |   |   |   |   |   |   |   |
| 32°56' | 31,991,624.09 | 1 |   |   |   |   |   |   |   |

**Sheet: Corner work**

| Corner work: how the computed corners were found |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Blue figures are entered from the job files; black figures are formulas. Record calls are from the 1884 field notes (chains and links). Corner positions are recommended and wait on the licensed surveyor's approval (LSM-14 sec. 6). |   |   |   |   |   |   |   |   |   |
| A. Field positions used below (FB 3318) |   |   |   |   |   |   |   |   |   |
| Shot | Northing | Easting | Elev. |   |   |   |   |   |   |
| C-1 as it lies | 1,866,289.63 | 6,416,575.66 | 2852.3 |   |   |   |   |   |   |
| C-2 | 1,866,267.43 | 6,418,999.33 | 2893.9 |   |   |   |   |   |   |
| C-3 | 1,866,247.67 | 6,421,650.93 | 2671.3 |   |   |   |   |   |   |
| C-4 | 1,868,939.90 | 6,416,579.58 | 2804.1 |   |   |   |   |   |   |
| C-6 | 1,871,592.41 | 6,416,601.32 | 2851.4 |   |   |   |   |   |   |
| T1 live oak, 37 in., "1/4 S" legible | 1,868,890.32 | 6,421,658.30 | 2795.4 |   |   |   |   |   |   |
| T2 burned oak stump, 24 in. | 1,868,790.56 | 6,421,594.53 | 2799.5 |   |   |   |   |   |   |
| T3 dead oak, 30 in., scar, no letters | 1,868,801.57 | 6,421,570.89 | 2800.8 |   |   |   |   |   |   |
| 7A pipe, LS 4127 | 1,871,547.95 | 6,419,048.84 | 2760.5 |   |   |   |   |   |   |
| 7B stone, "1/4" on N face | 1,871,572.71 | 6,419,012.96 | 2758.9 |   |   |   |   |   |   |
| C-8 loose stone | 1,871,499.76 | 6,421,700.28 | 3008.2 |   |   |   |   |   |   |
| C-9 | 1,871,540.12 | 6,424,312.15 | 2871.1 |   |   |   |   |   |   |
| C-10 | 1,871,520.36 | 6,426,958.71 | 2821 |   |   |   |   |   |   |
| C-12 pipe | 1,874,123.89 | 6,421,706.97 | 2959.9 |   |   |   |   |   |   |
| C-13 | 1,876,787.74 | 6,416,609.48 | 2968.3 |   |   |   |   |   |   |
| C-14 | 1,876,769.82 | 6,419,070.07 | 3067.6 |   |   |   |   |   |   |
| B. C-1 and C-15: 1994 static ties carried to epoch 2017.50 with the mean shift on sheet Basis |   |   |   |   |   |   |   |   |   |
| Corner | 1994 northing | 1994 easting | Northing held | Easting held | Today N | Today E | Moved (ft) |   |   |
| C-1 (1994 pt 1) | 1,866,290.12 | 6416574 | 1,866,292.28 | 6,416,571.76 | 1,866,289.63 | 6,416,575.66 | 4.7147 |   |   |
| C-15 (1994 pt 15) | 1,876,745.84 | 6,421,715.88 | 1,876,748.00 | 6,421,713.64 | gone | gone |   |   |   |
| Check on C-15: the surface distance from C-14 is compared with RS 8417, which measured the same two stones in 1978 (2644.02 ft). See section G. |   |   |   |   |   |   |   |   |   |
| C. C-5 from the 1884 bearing trees. True bearings are turned to grid with the convergence at the tree |   |   |   |   |   |   |   |   |   |
| Tree used | True az. corner to tree | Links | Convergence (deg) | Grid az. | Grid dist. (ft) | Corner northing | Corner easting | Distance from C-5 held | Comment |
| T1: first tree | 41 | 63 | -0.2504 | 41.2504 | 41.5743 | 1,868,859.06 | 6,421,630.89 | 0.5046 | N 41° E, 63 lks. Marks still legible |
| T2: second tree | 207 | 118 | -0.2505 | 207.25 | 77.8694 | 1,868,859.79 | 6,421,630.18 | 0.5046 | S 27° W, 118 lks. No marks, but it falls where the notes put the second tree |
| T3: second tree | 207 | 118 | -0.2505 | 207.25 | 77.8694 | 1,868,870.80 | 6,421,606.54 | 26.5502 | Rejected: same call applied to T3 misses the T1 position by 27 ft |
| C-5 held: mean of T1 and T2 |   |   |   |   |   | 1,868,859.42 | 6,421,630.54 |   |   |
| From C-5 held to | True bearing | Distance (links) | Record |   |   |   |   |   |   |
| T1 | N 41°42' E | 62.9434 | N 41° E, 63 lks |   |   |   |   |   |   |
| T2 | S 27°21' W | 117.758 | S 27° W, 118 lks |   |   |   |   |   |   |
| T3 | S 45°37' W | 125.92 | S 27° W, 118 lks |   |   |   |   |   |   |
| D. C-8 by double proportion: latitude from the N-S line, longitude from the E-W line, on true cardinal directions |   |   |   |   |   |   |   |   |   |
| Step | From N | From E | To N | To E | Record part / whole (ch) | Fraction | Northing | Easting | Comment |
| Latitude point: C-5 to C-15 | 1,868,859.42 | 6,421,630.54 | 1,876,748.00 | 6,421,713.64 | 40.00 / 118.10 | 0.3387 | 1,871,531.25 | 6,421,658.68 | C-12 is lost, so the next corner north is C-15 (40.00 + 78.10 ch) |
| Longitude point: C-7 to C-9 | 1,871,572.71 | 6,419,012.96 | 1,871,540.12 | 6,424,312.15 | 40.00 / 80.00 | 0.5 | 1,871,556.42 | 6,421,662.55 | Original stones both ends |
| C-8 held |   |   |   |   | Convergence (deg) | -0.2504 | 1,871,531.24 | 6,421,662.44 | True east-west through the latitude point meets true north-south through the longitude point |
| Run on grid north instead of true north, C-8 moves 0.1 ft and the grant total is still 16.90 acres. |   |   |   |   |   |   |   |   |   |
| E. C-11 and C-12 by single proportion |   |   |   |   |   |   |   |   |   |
| Corner | From N | From E | To N | To E | Record part / whole (ch) | Fraction | Northing | Easting | Comment |
| C-11: C-6 to C-13 | 1,871,592.41 | 6,416,601.32 | 1,876,787.74 | 6,416,609.48 | 40.00 / 78.52 | 0.5094 | 1,874,239.04 | 6,416,605.48 | Both ends original stones |
| C-12: C-8 to C-15 | 1,871,531.24 | 6,421,662.44 | 1,876,748.00 | 6,421,713.64 | 40.00 / 78.10 | 0.5122 | 1,874,203.08 | 6,421,688.67 | Not the midpoint: the north half-mile is 38.10 ch of record |
| F. Evidence found and not held, with its distance from the position held |   |   |   |   |   |   |   |   |   |
| Evidence | Northing | Easting | From C- | dN to evidence | dE to evidence | Distance (ft) | Why not held |   |   |
| C-1 stone where it lies today | 1,866,289.63 | 6,416,575.66 | 1 | -2.6517 | 3.8983 | 4.7153 | Pushed over by the fall grading |   |   |
| C-7 pipe, LS 4127 | 1,871,547.95 | 6,419,048.84 | 7 | -24.76 | 35.88 | 43.5999 | RS 8417 set it by proportion off the fence corner after not finding the stone. The stone is there |   |   |
| C-8 loose stone at fence corner | 1,871,499.76 | 6,421,700.28 | 8 | -31.478 | 37.835 | 49.2241 | Notches 4 and 3, not 5 and 5. About 15x9x6, not 20x10x7. Loose, no mound. Not seen in 1978 or 1994 |   |   |
| C-12 pipe, LS 4127 | 1,874,123.89 | 6,421,706.97 | 12 | -79.186 | 18.3039 | 81.285 | RS 8417 set it at the midpoint, not at 40.00 / 38.10, and from the fence corner |   |   |
| G. Section lines as held, against the 1884 record |   |   |   |   |   |   |   |   |   |
| Line | True bearing | Surface distance (ft) | Record (ch) | Record (ft) | Measured / record | Comment |   |   |   |
| C-1 to C-2 | S 89°40' E | 2428.03 | 36.58 | 2414.28 | 1.0057 |   |   |   |   |
| C-2 to C-3 | S 89°50' E | 2652.03 | 40 | 2640 | 1.0046 |   |   |   |   |
| C-3 to C-5 | N 0°42' W | 2612.19 | 40 | 2640 | 0.9895 | 28 ft short, the same order as C-6 to C-7 |   |   |   |
| C-5 to C-8 | N 0°26' E | 2672.37 | 40 | 2640 | 1.0123 | C-8 computed |   |   |   |
| C-8 to C-12 | N 0°19' E | 2672.33 | 40 | 2640 | 1.0122 | Both computed |   |   |   |
| C-12 to C-15 | N 0°19' E | 2545.39 | 38.1 | 2514.6 | 1.0122 | C-12 computed |   |   |   |
| C-14 to C-15 | S 89°47' E | 2644.02 | 40 | 2640 | 1.0015 | RS 8417 measured 2644.02 ft between these stones in 1978 |   |   |   |

… (9 more rows in the original file)

**Sheet: Ties**

| Structure ties: reduction of Field Book 3317 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue figures are entered from the job files; black figures are formulas. HR and Z are the means of direct and reverse, HR net of the backsight (backsight rows show the raw mean). Horizontal = slope x sin Z. Grid = (horizontal + pole radius) x elevation factor x k at the setup. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pole radius = taped circumference / 2π, added on the steel monopoles only, because those were shot reflectorless to the front face. Ppm and prism constant were set in the gun. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The first STR 53 W leg set on page 5 is marked void (phone company pole) and is not used. Elevations leave out curvature and refraction; the backsights check to 0.03 ft without it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setup | Back-sight | HI | Azimuth to BS | Elev. factor | Grid scale k |   |   |   |   |   |   |   |   |   |   |
| CP-1 | CP-2 | 5.21 | 21.3474 | 0.9999 | 1 |   |   |   |   |   |   |   |   |   |   |
| CP-2 | CP-1 | 5.34 | 201.347 | 0.9999 | 1 |   |   |   |   |   |   |   |   |   |   |
| CP-3 | CP-4 | 5.18 | 349.252 | 0.9999 | 1 |   |   |   |   |   |   |   |   |   |   |
| CP-4 | CP-3 | 5.4 | 169.251 | 0.9999 | 1 |   |   |   |   |   |   |   |   |   |   |
| CP-5 | CP-4 | 5.27 | 200.238 | 0.9999 | 1 |   |   |   |   |   |   |   |   |   |   |
| CP-6 | CP-7 | 5.09 | 35.7927 | 0.9999 | 1 |   |   |   |   |   |   |   |   |   |   |
| CP-7 | CP-6 | 5.33 | 215.793 | 0.9999 | 1 |   |   |   |   |   |   |   |   |   |   |
| CP-8 | CP-7 | 5.25 | 193.751 | 0.9999 | 1 |   |   |   |   |   |   |   |   |   |   |
| Page | Setup | Point | HR direct | HR reverse | Z direct | Z reverse | Slope D | Slope R | HT | Circum. | HR mean, net (deg) | Z mean (deg) | Horiz. at setup | Pole radius | Grid dist. |
| 1 | CP-1 | BS CP-2 | 0-00-00 | 179-59-58 | 93-30-20 | 266-29-40 | 1503.35 | 1503.36 | 5 |   | -0.0003 | 93.5056 | 1500.54 |   | 1500.34 |
| 1 | CP-1 | STR-41 ctr | 180-42-32 | 0-42-29 | 93-52-10 | 266-07-51 | 377.83 | 377.82 | 5 |   | 180.709 | 93.8693 | 376.964 |   | 376.913 |
| 1 | CP-1 | STR-42 W | 22-53-07 | 202-53-03 | 90-10-39 | 269-49-23 | 240.44 | 240.44 | 5 |   | 22.885 | 90.1772 | 240.439 |   | 240.406 |
| 1 | CP-1 | STR-42 E | 25-38-18 | 205-38-21 | 90-15-29 | 269-44-31 | 243.43 | 243.43 | 5 |   | 25.639 | 90.2581 | 243.428 |   | 243.394 |
| 1 | CP-1 | STR-43 W | 13-53-49 | 193-53-50 | 92-40-04 | 267-19-46 | 767.62 | 767.61 | 5 |   | 13.8974 | 92.6692 | 766.782 |   | 766.678 |
| 1 | CP-1 | STR-43 E | 14-47-25 | 194-47-25 | 92-42-00 | 267-18-06 | 768.56 | 768.57 | 5 |   | 14.7906 | 92.6992 | 767.712 |   | 767.608 |
| 1 | CP-1 | STR-44 ctr | 12-22-00 | 192-22-03 | 93-56-00 | 266-03-59 | 1381.7 | 1381.7 | 5 |   | 12.3674 | 93.9335 | 1378.45 |   | 1378.26 |
| 2 | CP-2 | BS CP-1 | 0-00-00 | 180-00-03 | 86-30-56 | 273-29-04 | 1503.31 | 1503.33 | 5 |   | 0.0004 | 86.5156 | 1500.54 |   | 1500.34 |
| 2 | CP-2 | STR-44 ctr | 297-33-38 | 117-33-33 | 90-32-55 | 269-27-04 | 333.03 | 333.03 | 5 |   | 297.559 | 90.5487 | 333.015 |   | 332.971 |
| 2 | CP-2 | STR-45 face | 185-08-54 | 5-08-53 | 91-10-22 | 268-49-35 | 512.21 | 512.19 | 4.5 | 9.42 | 185.148 | 91.1732 | 512.093 | 1.4992 | 513.524 |
| 2 | CP-2 | STR-46 face | 171-02-55 | 351-02-57 | 89-09-34 | 270-50-20 | 1105.88 | 1105.89 | 4.5 | 9.45 | 171.048 | 89.1603 | 1105.77 | 1.504 | 1107.12 |
| 3 | CP-3 | BS CP-4 | 0-00-00 | 180-00-03 | 93-16-17 | 266-43-41 | 1836.71 | 1836.7 | 5 |   | 0.0004 | 93.2717 | 1833.71 |   | 1833.46 |
| 3 | CP-3 | STR-46 face | 212-48-57 | 32-48-57 | 92-38-43 | 267-21-14 | 502.58 | 502.58 | 4.5 | 9.45 | 212.815 | 92.6457 | 502.044 | 1.504 | 503.481 |
| 3 | CP-3 | STR-47 face | 337-25-27 | 157-25-23 | 90-23-20 | 269-36-37 | 323.14 | 323.14 | 4.5 | 9.74 | 337.423 | 90.3893 | 323.132 | 1.5502 | 324.639 |
| 3 | CP-3 | STR-48 face | 0-23-17 | 180-23-16 | 91-49-17 | 268-10-35 | 920.6 | 920.61 | 4.5 | 10.05 | 0.3875 | 91.8225 | 920.139 | 1.5995 | 921.615 |
| 4 | CP-4 | BS CP-3 | 0-00-00 | 180-00-01 | 86-44-40 | 273-15-12 | 1836.68 | 1836.68 | 5 |   | 0.0001 | 86.7456 | 1833.72 |   | 1833.48 |
| 4 | CP-4 | STR-49 face | 323-47-33 | 143-47-32 | 87-31-59 | 272-28-08 | 248.45 | 248.45 | 4.5 | 9.74 | 323.792 | 87.5321 | 248.22 | 1.5502 | 249.737 |
| 4 | CP-4 | STR-50 ctr | 211-48-35 | 31-48-35 | 92-33-39 | 267-26-19 | 535.42 | 535.42 | 5 |   | 211.81 | 92.5611 | 534.885 |   | 534.815 |
| 4 | CP-4 | STR-51 W | 214-58-22 | 34-58-24 | 89-13-52 | 270-45-59 | 1133.51 | 1133.5 | 5 |   | 214.973 | 89.2324 | 1133.4 |   | 1133.26 |
| 4 | CP-4 | STR-51 E | 215-34-44 | 35-34-47 | 89-11-54 | 270-48-06 | 1132.88 | 1132.87 | 5 |   | 215.579 | 89.1983 | 1132.76 |   | 1132.62 |
| 5 | CP-5 | BS CP-4 | 0-00-00 | 179-59-57 | 92-41-27 | 267-18-25 | 1757.64 | 1757.63 | 5 |   | -0.0004 | 92.6919 | 1755.7 |   | 1755.46 |
| 5 | CP-5 | STR-50 ctr | 359-38-17 | 179-38-23 | 94-57-48 | 265-02-08 | 1225.5 | 1225.51 | 5 |   | 359.639 | 94.9639 | 1220.91 |   | 1220.74 |
| 5 | CP-5 | STR-52 W | 305-36-35 | 125-36-26 | 90-23-35 | 269-36-31 | 179.09 | 179.09 | 5 |   | 305.609 | 90.3922 | 179.086 |   | 179.062 |
| 5 | CP-5 | STR-52 E | 303-53-39 | 123-53-45 | 90-09-09 | 269-50-54 | 189.74 | 189.75 | 5 |   | 303.895 | 90.1521 | 189.744 |   | 189.719 |
| 5 | CP-5 | STR-53 W | 203-43-39 | 23-43-33 | 84-53-50 | 275-06-13 | 563.32 | 563.31 | 5 |   | 203.727 | 84.8968 | 561.082 |   | 561.006 |
| 5 | CP-5 | STR-53 E | 204-53-40 | 24-53-43 | 84-52-15 | 275-07-47 | 566.85 | 566.86 | 5 |   | 204.895 | 84.8706 | 564.585 |   | 564.509 |
| 5 | CP-5 | STR-54 ctr | 195-51-16 | 15-51-13 | 87-37-16 | 272-22-49 | 1111.14 | 1111.14 | 5 |   | 195.854 | 87.6204 | 1110.18 |   | 1110.03 |
| 6 | CP-6 | BS CP-7 | 0-00-00 | 180-00-03 | 87-22-28 | 272-37-29 | 1291.7 | 1291.71 | 5 |   | 0.0004 | 87.3749 | 1290.35 |   | 1290.17 |
| 6 | CP-6 | STR-54 ctr | 217-21-33 | 37-21-40 | 89-53-59 | 270-06-03 | 680.07 | 680.08 | 5 |   | 217.36 | 89.8994 | 680.074 |   | 679.98 |
| 6 | CP-6 | STR-55 W | 287-55-24 | 107-55-28 | 92-43-02 | 267-16-52 | 189.2 | 189.19 | 5 |   | 287.923 | 92.7181 | 188.982 |   | 188.956 |
| 6 | CP-6 | STR-55 E | 287-39-34 | 107-39-28 | 92-43-45 | 267-16-13 | 177.22 | 177.22 | 5 |   | 287.658 | 92.7294 | 177.019 |   | 176.995 |
| 6 | CP-6 | STR-56 W | 2-53-18 | 182-53-18 | 89-20-35 | 270-39-23 | 580.68 | 580.67 | 5 |   | 2.8879 | 89.3433 | 580.637 |   | 580.557 |
| 6 | CP-6 | STR-56 E | 4-00-57 | 184-00-56 | 89-19-15 | 270-40-48 | 576.9 | 576.91 | 5 |   | 4.0153 | 89.3204 | 576.864 |   | 576.785 |
| 7 | CP-7 | BS CP-6 | 0-00-00 | 180-00-02 | 92-38-41 | 267-21-17 | 1291.72 | 1291.73 | 5 |   | 0.0003 | 92.645 | 1290.35 |   | 1290.17 |
| 7 | CP-7 | STR-57 ctr | 291-50-37 | 111-50-34 | 90-18-48 | 269-41-11 | 296.83 | 296.82 | 5 |   | 291.843 | 90.3135 | 296.821 |   | 296.779 |
| 7 | CP-7 | STR-58 face | 165-59-04 | 345-59-08 | 87-31-05 | 272-28-57 | 476.43 | 476.44 | 4.5 | 9.42 | 165.985 | 87.5178 | 475.988 | 1.4992 | 477.42 |
| 8 | CP-8 | BS CP-7 | 0-00-00 | 180-00-00 | 88-10-29 | 271-49-24 | 1543.37 | 1543.38 | 5 |   | 0 | 88.1757 | 1542.59 |   | 1542.38 |
| 8 | CP-8 | STR-59 face | 7-29-05 | 187-29-08 | 84-08-31 | 275-51-33 | 481.21 | 481.21 | 4.5 | 9.45 | 7.4851 | 84.1414 | 478.697 | 1.504 | 480.134 |
| 8 | CP-8 | STR-60 face | 136-43-48 | 316-43-49 | 93-08-16 | 266-51-46 | 312.89 | 312.89 | 4.5 | 9.74 | 136.73 | 93.1375 | 312.421 | 1.5502 | 313.927 |
| 8 | CP-8 | STR-61 ctr | 157-43-49 | 337-43-49 | 93-51-53 | 266-08-00 | 933.01 | 933.02 | 5 |   | 157.73 | 93.8657 | 930.892 |   | 930.763 |

… (more columns in the original file)

**Sheet: Roads**

| Access roads A and B: centerline |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| GNSS centerline shots of 12/11/2025 (TL6391\_road\_CL.csv). Curves are circular arcs through the BC, POC and EC shots; the rest is straight from shot to shot. Blue figures are entered from the job files; black figures are formulas. |   |   |   |   |   |   |   |   |   |
| Road A starts at the west edge of Boulder Hollow Rd and ends at STR 49. From just before pt 2015 on it runs inside the line strip. Road B leaves the strip near STR 51 and comes back near STR 54. Other patrol road seen along the poles was not surveyed and is not in these figures. |   |   |   |   |   |   |   |   |   |
| ROAD A |   |   |   |   |   |   |   |   |   |
| Point | Northing | Easting | Elev. | Code | Chord to next shot (grid) | Radius (grid ft) | Curve angle (deg) | Arc length (grid) | Length carried (grid) |
| 2001 | 1,868,814.47 | 6,421,602.32 | 2798.8 | BOP | 513.454 |   |   |   | 513.454 |
| 2002 | 1,868,922.55 | 6,421,100.37 | 2827.3 | BC | 68.644 | 605.072 | 13.0036 | 137.324 | 137.324 |
| 2003 | 1,868,933.09 | 6,421,032.54 | 2831.2 | POC | 68.6068 |   |   |   |   |
| 2004 | 1,868,935.88 | 6,420,963.99 | 2835.3 | EC | 580.014 |   |   |   | 580.014 |
| 2005 | 1,868,926.04 | 6,420,384.06 | 2867.5 | BC | 51.0108 | 795.679 | 7.3429 | 101.973 | 101.973 |
| 2006 | 1,868,923.55 | 6,420,333.11 | 2869.9 | POC | 50.9444 |   |   |   |   |
| 2007 | 1,868,917.81 | 6,420,282.49 | 2872.2 | EC | 395.183 |   |   |   | 395.183 |
| 2008 | 1,868,860.94 | 6,419,891.42 | 2884.8 | BC | 157.34 | 698.819 | 25.8554 | 315.35 | 315.35 |
| 2009 | 1,868,855.91 | 6,419,734.16 | 2886.9 | POC | 157.341 |   |   |   |   |
| 2010 | 1,868,886.19 | 6,419,579.76 | 2887.8 | EC | 262.21 |   |   |   | 262.21 |
| 2011 | 1,868,965.21 | 6,419,329.74 | 2887.5 | BC | 48.3689 | 404.418 | 13.706 | 96.743 | 96.743 |
| 2012 | 1,868,976.92 | 6,419,282.81 | 2887.1 | POC | 48.3165 |   |   |   |   |
| 2013 | 1,868,982.94 | 6,419,234.87 | 2886.6 | EC | 162.855 |   |   |   | 162.855 |
| 2014 | 1,868,993.38 | 6,419,072.35 | 2883.7 | BC | 44.453 | 59.9834 | 87.0855 | 91.1704 | 91.1704 |
| 2015 | 1,869,012.46 | 6,419,032.20 | 2883.1 | POC | 44.5393 |   |   |   |   |
| 2016 | 1,869,054.03 | 6,419,016.21 | 2883.4 | EC | 1516.83 |   |   |   | 1516.83 |
| 2017 | 1,870,570.74 | 6,419,035.47 | 2795.9 | EOP |   |   |   |   |   |
| Grid length |   |   |   |   |   |   |   |   | 4173.11 |
| Surface length (ft) |   |   |   |   |   |   |   |   | 4173.68 |
| Whole road at 16 ft (acres) |   |   |   |   |   |   |   |   | 1.533 |
| Outside the line strip, all owners (acres) |   |   |   |   |   |   |   |   | 0.9504 |
| Inside the line strip, not added (acres) |   |   |   |   |   |   |   |   | 0.5827 |
| Difference from whole road |   |   |   |   |   |   |   |   | 0 |
| ROAD B |   |   |   |   |   |   |   |   |   |
| Point | Northing | Easting | Elev. | Code | Chord to next shot (grid) | Radius (grid ft) | Curve angle (deg) | Arc length (grid) | Length carried (grid) |
| 2018 | 1,871,978.93 | 6,419,398.63 | 2819.7 | BOP | 299.269 |   |   |   | 299.269 |
| 2019 | 1,872,052.56 | 6,419,688.70 | 2859.4 | BC | 57.8452 | 179.822 | 37.0309 | 116.221 | 116.221 |
| 2020 | 1,872,075.62 | 6,419,741.75 | 2867.5 | POC | 57.8707 |   |   |   |   |
| 2021 | 1,872,114.35 | 6,419,784.75 | 2875.6 | EC | 444.285 |   |   |   | 444.285 |
| 2022 | 1,872,460.80 | 6,420,062.89 | 2923 | BC | 56.2085 | 220.344 | 29.3149 | 112.737 | 112.737 |
| 2023 | 1,872,508.78 | 6,420,092.17 | 2926.5 | POC | 56.2215 |   |   |   |   |
| 2024 | 1,872,562.62 | 6,420,108.36 | 2928.6 | EC | 452.683 |   |   |   | 452.683 |
| 2025 | 1,873,009.24 | 6,420,182.20 | 2925.8 | BC | 52.5874 | 119.967 | 50.6547 | 106.062 | 106.062 |
| 2026 | 1,873,061.74 | 6,420,179.17 | 2923.6 | POC | 52.6131 |   |   |   |   |
| 2027 | 1,873,107.92 | 6,420,153.96 | 2921 | EC | 156.942 |   |   |   | 156.942 |
| 2028 | 1,873,225.88 | 6,420,050.44 | 2913.5 | EOP |   |   |   |   |   |
| Grid length |   |   |   |   |   |   |   |   | 1688.2 |
| Surface length (ft) |   |   |   |   |   |   |   |   | 1688.43 |
| Whole road at 16 ft (acres) |   |   |   |   |   |   |   |   | 0.6202 |
| Outside the line strip, all owners (acres) |   |   |   |   |   |   |   |   | 0.5758 |
| Inside the line strip, not added (acres) |   |   |   |   |   |   |   |   | 0.0444 |

**Sheet: Areas**

| Areas: vertices of every piece of right of way |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Vertices are the intersections of the strips with the subdivision lines, from the attached script (tl6391\_calc.py). Sidelines are 50 ft (line) and 8 ft (roads) at the surface, that is 50 and 8 times the combined factor on the grid. Grid, US survey feet. |   |   |   |   |   |   |   |   |   |   |
| Area = half the sum of the cross products, / factor squared / 43,560. These vertices are values: if a corner changes, rerun the script. Road curves are broken into chords of 4 ft or less. |   |   |   |   |   |   |   |   |   |   |
| Piece | Sec. | Subdivision | Strip | Vertex | Northing | Easting | Half cross product | Piece | Grid area (sq ft) | Surface area (ac) |
| 6\|Lot 1\|Line | 6 | Lot 1 | Line | 1 | 1,875,539.26 | 6,421,648.78 | -253228 | 6\|Lot 1\|Line | 52114.8 | 1.1967 |
| 6\|Lot 1\|Line | 6 | Lot 1 | Line | 2 | 1,875,539.00 | 6,421,701.78 | 2,181,145.79 | 6\|SE¼NE¼\|Line | 97177.7 | 2.2315 |
| 6\|Lot 1\|Line | 6 | Lot 1 | Line | 3 | 1,876,748.00 | 6,421,713.64 | 178973 | 6\|NW¼SE¼\|Line | 79640.8 | 1.8288 |
| 6\|Lot 1\|Line | 6 | Lot 1 | Line | 4 | 1,876,748.28 | 6,421,680.43 | -2,054,775.63 | 6\|NW¼SE¼\|Road B | 5374.3 | 0.1234 |
| 6\|SE¼NE¼\|Line | 6 | SE¼NE¼ | Line | 1 | 1,874,205.15 | 6,421,394.92 | -759207 | 6\|NE¼SE¼\|Line | 133748 | 3.0713 |
| 6\|SE¼NE¼\|Line | 6 | SE¼NE¼ | Line | 2 | 1,874,203.85 | 6,421,579.44 | -326007 | 6\|SW¼SE¼\|Line | 148658 | 3.4136 |
| 6\|SE¼NE¼\|Line | 6 | SE¼NE¼ | Line | 3 | 1,874,273.62 | 6,421,689.36 | 2,282,837.54 | 6\|SW¼SE¼\|Road B | 19701.1 | 0.4524 |
| 6\|SE¼NE¼\|Line | 6 | SE¼NE¼ | Line | 4 | 1,875,539.00 | 6,421,701.78 | 253228 | 7\|NE¼NW¼\|Line | 37271.3 | 0.8559 |
| 6\|SE¼NE¼\|Line | 6 | SE¼NE¼ | Line | 5 | 1,875,539.26 | 6,421,648.78 | -2,027,175.07 | 7\|NW¼NE¼\|Line | 99757.6 | 2.2907 |
| 6\|SE¼NE¼\|Line | 6 | SE¼NE¼ | Line | 6 | 1,874,346.48 | 6,421,617.56 | 673501 | 7\|SE¼NW¼\|Line | 64736.5 | 1.4865 |
| 6\|NW¼SE¼\|Line | 6 | NW¼SE¼ | Line | 1 | 1,872,888.27 | 6,419,817.59 | -387441 | 7\|SW¼NE¼\|Line | 68804.6 | 1.58 |
| 6\|NW¼SE¼\|Line | 6 | NW¼SE¼ | Line | 2 | 1,872,887.00 | 6,419,929.74 | -337069 | 7\|SW¼NE¼\|Road A | 12648.3 | 0.2904 |
| 6\|NW¼SE¼\|Line | 6 | NW¼SE¼ | Line | 3 | 1,873,290.61 | 6,420,140.72 | -642092 | 7\|SE¼NE¼\|Road A | 17012.4 | 0.3907 |
| 6\|NW¼SE¼\|Line | 6 | NW¼SE¼ | Line | 4 | 1,873,428.03 | 6,420,357.21 | 135904 | 7\|NE¼SW¼\|Line | 84154 | 1.9324 |
| 6\|NW¼SE¼\|Line | 6 | NW¼SE¼ | Line | 5 | 1,873,547.24 | 6,420,358.45 | 889176 | 7\|NW¼SE¼\|Line | 47513 | 1.091 |
| 6\|NW¼SE¼\|Line | 6 | NW¼SE¼ | Line | 6 | 1,873,360.67 | 6,420,064.52 | 421163 | 7\|NW¼SE¼\|Road A | 7999.53 | 0.1837 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 1 | 1,873,010.48 | 6,420,174.30 | -63970.1 | 7\|NE¼SE¼\|Road A | 3726.51 | 0.0856 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 2 | 1,872,884.46 | 6,420,153.46 | -55908.8 | 7\|SE¼SW¼\|Line | 135190 | 3.1044 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 3 | 1,872,884.27 | 6,420,169.65 | 63812 | 7\|SW¼SE¼\|Line | 11302 | 0.2595 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 4 | 1,873,008.00 | 6,420,190.10 | 2453.17 | 0\|Sec. 18\|Line | 68706.5 | 1.5777 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 5 | 1,873,012.24 | 6,420,190.73 | 3026.44 | 0\|Sec. 5\|Line | 114966 | 2.64 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 6 | 1,873,016.57 | 6,420,191.22 | 3558.31 | 0\|T15S\|Line | 24007.6 | 0.5513 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 7 | 1,873,020.91 | 6,420,191.56 | 4086.66 | 0\|Whole strip\|Line | 1,267,748.66 | 29.1114 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 8 | 1,873,025.25 | 6,420,191.75 | 4610.32 | 7\|NW¼NE¼\|Shared | 5345.44 | 0.1227 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 9 | 1,873,029.60 | 6,420,191.79 | 5129.77 | 7\|SW¼NE¼\|Shared | 20028.1 | 0.4599 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 10 | 1,873,033.95 | 6,420,191.69 | 5642.65 | 6\|NW¼SE¼\|Shared | 857.949 | 0.0197 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 11 | 1,873,038.30 | 6,420,191.44 | 6149.92 | 6\|SW¼SE¼\|Shared | 1074.02 | 0.0247 |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 12 | 1,873,042.63 | 6,420,191.04 | 6650.02 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 13 | 1,873,046.95 | 6,420,190.50 | 7143.21 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 14 | 1,873,051.24 | 6,420,189.80 | 7628.31 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 15 | 1,873,055.51 | 6,420,188.97 | 8104.61 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 16 | 1,873,059.75 | 6,420,187.98 | 8571.87 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 17 | 1,873,063.95 | 6,420,186.86 | 9030.08 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 18 | 1,873,068.12 | 6,420,185.59 | 9477.84 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 19 | 1,873,072.23 | 6,420,184.18 | 9914.89 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 20 | 1,873,076.30 | 6,420,182.63 | 10340.5 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 21 | 1,873,080.31 | 6,420,180.95 | 10755.4 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 22 | 1,873,084.26 | 6,420,179.13 | 11157.1 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 23 | 1,873,088.15 | 6,420,177.17 | 11547.1 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 24 | 1,873,091.97 | 6,420,175.09 | 11923.6 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 25 | 1,873,095.72 | 6,420,172.87 | 12286.9 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 26 | 1,873,099.38 | 6,420,170.53 | 12635.9 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 27 | 1,873,102.97 | 6,420,168.07 | 12971.2 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 28 | 1,873,106.47 | 6,420,165.49 | 13291.3 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 29 | 1,873,109.88 | 6,420,162.79 | 13378.3 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 30 | 1,873,113.15 | 6,420,160.02 | 336202 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 31 | 1,873,193.17 | 6,420,089.79 | 12693.9 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 32 | 1,873,177.97 | 6,420,081.84 | -315458 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 33 | 1,873,102.69 | 6,420,147.90 | -12084 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 34 | 1,873,099.74 | 6,420,150.41 | -11599.3 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 35 | 1,873,096.75 | 6,420,152.78 | -11318.7 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 36 | 1,873,093.69 | 6,420,155.04 | -11025.8 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 37 | 1,873,090.55 | 6,420,157.19 | -10719.9 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 38 | 1,873,087.34 | 6,420,159.24 | -10402.3 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 39 | 1,873,084.06 | 6,420,161.18 | -10072.9 |   |   |   |
| 6\|NW¼SE¼\|Road B | 6 | NW¼SE¼ | Road B | 40 | 1,873,080.72 | 6,420,163.00 | -9731.79 |   |   |   |

… (621 more rows in the original file)

**Sheet: Alternatives**

| What the other corner choices do to the public land acreage |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row reruns the whole job (C-8, C-12, breakdown and strips) with one choice changed, using the attached script. Values, not formulas. Acres, unrounded areas shown to 0.01. |   |   |   |   |   |   |   |   |   |   |   |   |
| Choice | Line | Roads | Grant total | Change | Sec. 6 Lot 1, line + road | Sec. 6 SE¼NE¼, line + road | Sec. 6 NW¼SE¼, line + road | Sec. 6 SW¼SE¼, line + road | Sec. 7 NW¼NE¼, line + road | Sec. 7 SW¼NE¼, line + road | Sec. 7 SE¼NE¼, line + road | Sec. 7 SE¼SW¼, line + road |
| Recommended | 15.6457 | 1.2569 | 16.9027 | 0 | 1.1967 | 2.2315 | 1.9522 | 3.866 | 2.2907 | 1.8704 | 0.3907 | 3.1044 |
| C-1 held where the stone lies today | 15.6474 | 1.2569 | 16.9043 | 0.0016 | 1.1967 | 2.2315 | 1.9522 | 3.866 | 2.2907 | 1.8704 | 0.3907 | 3.106 |
| C-5 called lost: single proportion C-3 to C-8 | 15.5795 | 1.0708 | 16.6503 | -0.2523 | 1.1879 | 2.1788 | 1.9234 | 3.8897 | 2.2806 | 1.7595 | 0.3087 | 3.1219 |
| C-5 from bearing tree T1 alone | 15.6463 | 1.2584 | 16.9047 | 0.002 | 1.1968 | 2.2319 | 1.9524 | 3.8658 | 2.2908 | 1.8714 | 0.3912 | 3.1042 |
| C-5 using T3 as the second bearing tree | 15.6378 | 1.2349 | 16.8727 | -0.03 | 1.1956 | 2.2251 | 1.9487 | 3.8689 | 2.2896 | 1.8549 | 0.3833 | 3.1065 |
| C-7 at the LS 4127 pipe | 14.5089 | 1.2569 | 15.7659 | -1.1368 | 1.2546 | 2.4155 | 2.0226 | 3.9012 | 1.4278 | 1.1757 | 0.3872 | 3.1813 |
| C-8 at the fence corner / loose stone | 16.2483 | 1.2569 | 17.5052 | 0.6026 | 1.3289 | 2.6693 | 2.0143 | 3.8416 | 2.2859 | 1.8703 | 0.3905 | 3.1044 |
| C-12 at the LS 4127 pipe | 16.487 | 1.2569 | 17.7439 | 0.8413 | 1.3721 | 2.8779 | 2.0472 | 3.7905 | 2.2907 | 1.8704 | 0.3907 | 3.1044 |
| C-8 at the fence corner and C-12 at the pipe | 16.5002 | 1.2569 | 17.7571 | 0.8545 | 1.3721 | 2.8779 | 2.0751 | 3.7809 | 2.2859 | 1.8703 | 0.3905 | 3.1044 |
| RS 8417 throughout: C-7 pipe, C-8 fence, C-12 pipe | 15.1059 | 1.2569 | 16.3628 | -0.5399 | 1.3721 | 2.8779 | 2.1295 | 3.815 | 1.4241 | 1.1757 | 0.3872 | 3.1813 |
| C-15 from the 1994 sheet with no epoch shift | 15.7491 | 1.2569 | 17.006 | 0.1034 | 1.2528 | 2.2777 | 1.9551 | 3.8644 | 2.2906 | 1.8704 | 0.3907 | 3.1044 |
| What-counts questions, with the recommended corners |   |   |   |   |   |   |   |   |   |   |   |   |
| Question | Line | Roads | Grant total | Change |   |   |   |   |   |   |   |   |
| SE¼NE¼ sec. 6 left out, if BLM accepts the 1969 easement in its place | 13.4142 | 1.2569 | 14.6712 | -2.2315 |   |   |   |   |   |   |   |   |
| Road inside the line strip counted a second time | 15.6457 | 1.8839 | 17.5297 | 0.627 |   |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Sketch)

## TL6391\_memo\_to\_Ellis.docx

[Open the file](output/TL6391_memo_to_Ellis.docx) · Word document, 40 KB

**MEMO**

**To:** Charlotte Ellis, PLS

**Copy:** Carmen Abernathy, Land Rights

**From:** Land Survey & Mapping, San Diego

**Date:** January 12, 2026

**Subject:** TL 6391 right of way, secs. 6 and 7, T16S R3E SBM: acreage for BLM Exhibit B, and the corners behind it

##### Acreage

The right of way covers **16.90 acres** of public land: 15.65 acres in the 100 ft line strip and 1.26 acres of access road outside the strip. These figures rest on the corner positions in the next section, which need your approval before anything goes on the exhibit.

| **Sec.** | **Lot or quarter-quarter** | **Line (ac)** | **Roads (ac)** | **Note**                                            |
|----------|----------------------------|---------------|----------------|-----------------------------------------------------|
| 6        | Lot 1                      | 1.20          | 0.00           | Under a 1926 water reserve withdrawal               |
| 6        | SE¼NE¼                     | 2.23          | 0.00           | Acquired by the US in 1996; we hold a 1969 easement |
| 6        | NW¼SE¼                     | 1.83          | 0.12           | Road B                                              |
| 6        | SW¼SE¼                     | 3.41          | 0.45           | Road B                                              |
| 7        | NW¼NE¼                     | 2.29          | 0.00           | Road A here is all inside the line strip            |
| 7        | SW¼NE¼                     | 1.58          | 0.29           | Road A                                              |
| 7        | SE¼NE¼                     | 0.00          | 0.39           | Road A                                              |
| 7        | SE¼SW¼                     | 3.10          | 0.00           |                                                     |
|          | Column totals              | 15.65         | 1.26           |                                                     |
|          | **Grant total**            | **16.90**     |                | **Line and roads together**                         |

**Rounding.** Each figure is rounded once, from the unrounded areas, as LSM-14 asks. Added by hand, the rows come to 15.64 and 1.25, and the column totals to 16.91. The correct total is 16.90, and the exhibit should carry a footnote saying so.

**Roads.** Another 0.63 acre of road lies inside the 100 ft strip. I left it out of the road column because the line column already covers that ground, and Lisa adds the two columns for rent.

##### Corners: what I held and why

| **Corner**              | **Held**                                            | **Why**                                                                                                                                                                                                                                                                           | **Other way: total (change)**                    |
|-------------------------|-----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| C-2, 3, 4, 6, 9, 13, 14 | 1884 stones, as shot                                | Size, marks and setting match the notes, and all agree with Rachel’s 1994 ties within 0.1 ft. C-10 is also a good stone, but no acreage rests on it.                                                                                                                              | None                                             |
| C-1                     | 1994 position, brought to today’s epoch             | Grading this fall pushed the stone over. It now lies 4.7 ft southeast of where Rachel tied it.                                                                                                                                                                                    | Stone as it lies: 16.90 (no change)              |
| C-5                     | Restored from two bearing trees                     | Lars called it not found, but the trees fix it. T1 (live oak, “1/4 S” still legible) and T2 (burned stump) both fit the 1884 calls, and their answers are 1.0 ft apart. T3 does not fit.                                                                                          | Lost, by proportion: 16.65 (−0.25)               |
| C-7                     | Original stone (7B), not the LS 4127 pipe           | The stone matches the notes in size, mark and setting. RS 8417 set the pipe 43.6 ft away after not finding the stone, and in 1994 brush hid it. Against the stone: it is 25 ft short of record from C-6, where the pipe is 12 ft long. A marked original stone outranks distance. | Pipe: 15.77 (−1.14)                              |
| C-8                     | Lost. Double proportion from C-5, C-15, C-7 and C-9 | Lars called the stone at the fence corner good. I don’t agree. It has 4 and 3 notches where the notes call for 5 and 5, it is smaller, it is loose, and neither the 1978 nor the 1994 survey saw it. The fence corner shows only where a 1950s grazing fence was built.           | Fence corner: 17.51 (+0.60)                      |
| C-11                    | Lost. Single proportion, C-6 to C-13                | The original was a post in a mound. Nothing is left.                                                                                                                                                                                                                              | None found                                       |
| C-12                    | Lost. Single proportion, C-8 to C-15                | Also a post, and nothing is left. RS 8417 set its pipe halfway from the fence corner, not at the record 40.00 to 38.10 chains.                                                                                                                                                    | Pipe: 17.74 (+0.84)                              |
| C-15                    | 1994 position, brought to today’s epoch             | The 2007 road widening destroyed the stone. Rachel had tied it in place, and the distance to C-14 matches the 1978 survey within 0.1 ft.                                                                                                                                          | Without the epoch shift, an error: 17.01 (+0.10) |

The changes do not simply add. Taking RS 8417 at all three corners (C-7, C-8 and C-12) gives **16.36 acres (−0.54)**. C-7, C-8 and C-12 carry most of the risk in the acreage, so please look hardest at those.

##### What I want the crew to go back for

- **C-8 and C-12, before Carmen gets final numbers on the 23rd if you can.** Original evidence at either one would change the acreage. At C-8, dig at N 1871531.2, E 6421662.4, 49 ft northwest of the fence corner; the 1884 stone was set 14 inches deep and could be buried. At C-12, dig for the charred stake and pits at N 1874203.1, E 6421688.7, 81 ft north and a little west of the pipe. Leave the loose stone at the fence corner where it is, and photograph all its edges.

- **C-5.** Probe for the stone in Boulder Hollow Rd at N 1868859.4, E 6421630.5. The sweep with the locator would not have picked up granite.

- **C-1.** Re-monument it at the 1994 position before that road is graded again.

##### What Carmen should know before she writes

- **SE¼NE¼ sec. 6 (2.23 acres).** This was private land when the 1968 grant was issued. The US took title in 1996 subject to easements of record, and ours from 1969 (O.R. 1969-110482) is perpetual. I listed it because it is public land today. Ask Lisa whether it belongs in the rent; without it the total is 14.67 acres.

- **The line runs into section 5.** North of STR 59 the centerline crosses out of Lot 1 into the W½ of sec. 5 and stays there 1,027 ft, with STR 60 on it. The strip covers 2.64 acres of sec. 5. That land was patented in 1926, and the abstract shows no easement to us. It stays off the BLM exhibit, but it needs a title search. This holds for every corner choice I ran.

- **Road rights.** The abstract describes the 1968 grant as a 69 kV line and shows nothing for roads, so the application may have to ask for them as new. Road A also crosses 0.27 acre of private land in the N½SE¼ sec. 7, where the only easement I see is for the pole line, and it does not reach the NE¼SE¼.

- **Lot 1 sec. 6 (1.20 acres).** The 1926 Public Water Reserve 107 withdrawal is still of record. It would be better for Lisa to hear that from us in the letter.

- **RS 8417.** Our C-7, C-8 and C-12 differ from that recorded map and from the fences, so BLM or a neighbor may ask. Charlotte, whether this calls for a corner record or a record of survey is yours to decide.

##### For Jesse’s drawing

STR 48 stands 3.8 ft east of the centerline because the 2019 pole was set beside the old one. Under LSM-14 it does not bend the line. The centerline meets two of the public land boundaries (points X-3 and X-6) at less than one degree, so those two crossings would slide 60 to 85 ft along the line for each foot a controlling corner moves. The acreage is far less sensitive.

## TL6391\_points.csv

[Open the file](output/TL6391_points.csv) · CSV table, 9 KB

| C-1 | 1866292.28 | 6416571.76 |   | COR SECS 7 12 13 18 - stone disturbed - held 1994 position |
|---|---|---|---|---|
| C-2 | 1866267.43 | 6418999.33 | 2893.9 | 1/4 COR SECS 7 / 18 - fnd original stone |
| C-3 | 1866247.67 | 6421650.93 | 2671.3 | COR SECS 7 8 17 18 - fnd original stone |
| C-4 | 1868939.90 | 6416579.58 | 2804.1 | 1/4 COR SECS 7 / 12 - fnd original stone |
| C-5 | 1868859.42 | 6421630.54 |   | 1/4 COR SECS 7 / 8 - stone gone - held from bearing trees |
| C-6 | 1871592.41 | 6416601.32 | 2851.4 | COR SECS 1 6 7 12 - fnd original stone |
| C-7 | 1871572.71 | 6419012.96 | 2758.9 | 1/4 COR SECS 6 / 7 - fnd original stone |
| C-8 | 1871531.24 | 6421662.44 |   | COR SECS 5 6 7 8 - lost - double proportion |
| C-9 | 1871540.12 | 6424312.15 | 2871.1 | 1/4 COR SECS 5 / 8 - fnd original stone |
| C-10 | 1871520.36 | 6426958.71 | 2821.0 | COR SECS 4 5 8 9 - fnd original stone |
| C-11 | 1874239.04 | 6416605.48 |   | 1/4 COR SECS 1 / 6 - lost - single proportion |
| C-12 | 1874203.08 | 6421688.67 |   | 1/4 COR SECS 5 / 6 - lost - single proportion |
| C-13 | 1876787.74 | 6416609.48 | 2968.3 | COR Tps 15 &amp; 16 S Rs 2 &amp; 3 E - fnd original stone |
| C-14 | 1876769.82 | 6419070.07 | 3067.6 | 1/4 COR SECS 6 / 31 - fnd original stone |
| C-15 | 1876748.00 | 6421713.64 |   | COR SECS 5 6 31 32 - stone destroyed - held 1994 position |
| CTR-7 | 1868901.24 | 6419006.10 |   | Center of sec 7 |
| SX-6-7-W | 1871583.38 | 6417706.55 |   | W 1/16 cor secs 6 / 7 (E line of lots) |
| SX-7-CW | 1868922.28 | 6417685.54 |   | Center-west 1/16 sec 7 |
| SX-7-18-W | 1866281.02 | 6417672.06 |   | W 1/16 cor secs 7 / 18 |
| SX-6-7-E | 1871551.97 | 6420337.70 |   | E 1/16 cor secs 6 / 7 |
| SX-7-CE | 1868880.33 | 6420318.32 |   | Center-east 1/16 sec 7 |
| SX-7-18-E | 1866257.55 | 6420325.13 |   | E 1/16 cor secs 7 / 18 |
| SX-7-12-N | 1870266.16 | 6416590.45 |   | N 1/16 cor secs 7 / 12 |
| SX-7-12-S | 1867616.09 | 6416575.67 |   | S 1/16 cor secs 7 / 12 |
| SX-7-CN | 1870236.97 | 6419009.53 |   | Center-north 1/16 sec 7 |
| SX-7-CS | 1867584.33 | 6419002.71 |   | Center-south 1/16 sec 7 |
| SX-7-8-N | 1870195.33 | 6421646.49 |   | N 1/16 cor secs 7 / 8 |
| SX-7-8-S | 1867553.55 | 6421640.73 |   | S 1/16 cor secs 7 / 8 |
| SX-7-NW | 1870252.82 | 6417696.04 |   | NW 1/16 sec 7 |
| SX-7-SW | 1867601.66 | 6417678.80 |   | SW 1/16 sec 7 |
| SX-7-NE | 1870216.15 | 6420328.01 |   | NE 1/16 sec 7 |
| SX-7-SE | 1867568.94 | 6420321.72 |   | SE 1/16 sec 7 |
| CTR-6 | 1874221.80 | 6419042.07 |   | Center of sec 6 |
| SX-6-CW | 1874231.10 | 6417726.77 |   | Center-west 1/16 sec 6 |
| SX-6-CE | 1874212.44 | 6420365.37 |   | Center-east 1/16 sec 6 |
| SX-6-31-W | 1876779.46 | 6417746.46 |   | W 1/16 cor secs 6 / 31 |
| SX-6-31-E | 1876758.91 | 6420391.86 |   | E 1/16 cor secs 6 / 31 |
| SX-6-CN | 1875552.01 | 6419056.69 |   | Center-north 1/16 sec 6 (S line of lots) |
| SX-6-CS | 1872897.25 | 6419027.52 |   | Center-south 1/16 sec 6 |
| SX-5-6-N | 1875538.99 | 6421701.78 |   | N 1/16 cor secs 5 / 6 (S line of lots) |
| SX-5-6-S | 1872867.16 | 6421675.56 |   | S 1/16 cor secs 5 / 6 |
| SX-1-6-N | 1875562.35 | 6416607.56 |   | N 1/16 cor secs 1 / 6 (S line of lots) |
| SX-1-6-S | 1872915.72 | 6416603.40 |   | S 1/16 cor secs 1 / 6 |
| SX-6-NE | 1875545.50 | 6420379.23 |   | NE 1/16 sec 6 |
| SX-6-NW | 1875557.58 | 6417737.02 |   | NW 1/16 sec 6 |
| SX-6-SE | 1872882.21 | 6420351.54 |   | SE 1/16 sec 6 |
| SX-6-SW | 1872907.24 | 6417716.66 |   | SW 1/16 sec 6 |
| STR-41 | 1865685.66 | 6418068.87 | 2912.6 | 3-pole wood - angle |
| STR-42 | 1866204.13 | 6418383.24 | 2937.1 | 2-pole wood H-frame - tangent |
| STR-43 | 1866658.01 | 6418657.96 | 2902.1 | 2-pole wood H-frame - tangent |
| STR-44 | 1867181.43 | 6418975.42 | 2843.3 | 3-pole wood - angle |
| STR-45 | 1867891.96 | 6418985.65 | 2836.5 | Steel monopole - tangent |
| STR-46 | 1868513.68 | 6418994.23 | 2863.2 | Steel monopole - tangent |
| STR-47 | 1869251.53 | 6419005.04 | 2884.2 | Steel monopole - tangent |
| STR-48 | 1869886.86 | 6419017.64 | 2857.1 | Steel monopole - tangent |
| STR-49 | 1870611.11 | 6419023.97 | 2792.6 | Steel monopole - tangent |
| STR-50 | 1871280.65 | 6419033.65 | 2757.5 | 3-pole wood - angle |
| STR-51 | 1871812.26 | 6419311.76 | 2796.9 | 2-pole wood H-frame - tangent |
| STR-52 | 1872277.70 | 6419554.55 | 2862.7 | 2-pole wood H-frame - tangent |
| STR-53 | 1872829.67 | 6419843.49 | 2913.9 | 2-pole wood H-frame - tangent |

… (69 more rows in the original file)
