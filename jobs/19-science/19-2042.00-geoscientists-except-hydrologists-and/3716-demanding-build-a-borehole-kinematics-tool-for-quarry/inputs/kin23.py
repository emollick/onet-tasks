# kin23.py  -  kinematic check for DM-23 televiewer holes
# F. Sullivan  2023-07   last edit 2023-08-11
# run from the folder with DM23_televiewer_delivery.xlsx
#   python kin23.py            -> prints table, writes kin23_out.csv
import math, csv
import openpyxl

WB    = "DM23_televiewer_delivery.xlsx"
DECL  = -6.3          # Pickens Co, 2023
RMAX  = 4             # rank 5 = driller
LAT_P = 20.
LAT_T = 30.

DOM = {"DM-23-01": "I", "DM-23-02": "I", "DM-23-03": "II",
       "DM-23-04": "III", "DM-23-05": "III"}

# sector: domain, face dip direction, face angle, phi
SEC = {
    "N1": ("I",   168, 80, 32),
    "N2": ("I",   207, 80, 32),
    "W1": ("I",    84, 80, 32),
    "E1": ("II",  262, 80, 33),
    "E2": ("II",  228, 80, 33),
    "S1": ("III",   5, 80, 32),
    "S2": ("III", 328, 75, 32),
}


def dang(a, b):
    d = (a - b) % 360.
    return d - 360. if d > 180. else d


def read():
    ws = openpyxl.load_workbook(WB, data_only=True)["Structure"]
    out = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[0] is None or r[5] > RMAX:
            continue
        az = (r[3] + DECL) % 360.       # to true
        out.append((DOM[r[0]], r[4], az))
    return out


def planar(p, fdd, f, phi):
    n = 0
    for dip, dd in p:
        if abs(dang(dd, fdd)) <= LAT_P and phi < dip < f:
            n += 1
    return 100. * n / len(p)


def topple(p, fdd, f, phi):
    n = 0
    for dip, dd in p:
        if abs(dang(dd, fdd + 180.)) <= LAT_T and (90. - dip) + phi <= f:
            n += 1
    return 100. * n / len(p)


def npole(dip, dd):
    d, a = math.radians(dip), math.radians(dd)
    return (math.sin(d) * math.sin(a), math.sin(d) * math.cos(a), math.cos(d))


def wedge(p, fdd, f, phi):
    v = [npole(*q) for q in p]
    n = k = 0
    for i in range(len(v)):
        for j in range(i + 1, len(v)):
            a, b = v[i], v[j]
            x = a[1] * b[2] - a[2] * b[1]
            y = a[2] * b[0] - a[0] * b[2]
            z = a[0] * b[1] - a[1] * b[0]
            m = math.sqrt(x * x + y * y + z * z)
            if m < 1e-9:
                continue
            if z > 0:
                x, y, z = -x, -y, -z
            n += 1
            pl = math.degrees(math.asin(min(1., -z / m)))
            if pl <= phi:
                continue
            c = math.cos(math.radians(dang(math.degrees(math.atan2(x, y)), fdd)))
            if c <= 0:
                continue
            if math.tan(math.radians(pl)) < math.tan(math.radians(f)) * c:
                k += 1
    return 100. * k / n


def main():
    d = read()
    rows = []
    print("sector  n    planar  wedge  topple")
    for s, (dom, fdd, f, phi) in SEC.items():
        p = [(q[1], q[2]) for q in d if q[0] == dom]
        r = (planar(p, fdd, f, phi), wedge(p, fdd, f, phi), topple(p, fdd, f, phi))
        print("%-6s %4d  %6.1f %6.1f %6.1f" % ((s, len(p)) + r))
        rows.append((s, len(p)) + tuple(round(x, 1) for x in r))
    with open("kin23_out.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["sector", "n", "planar_pct", "wedge_pct", "topple_pct"])
        w.writerows(rows)


if __name__ == "__main__":
    main()
