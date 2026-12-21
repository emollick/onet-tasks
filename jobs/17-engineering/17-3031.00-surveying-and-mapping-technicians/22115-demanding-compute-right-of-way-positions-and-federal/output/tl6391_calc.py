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
