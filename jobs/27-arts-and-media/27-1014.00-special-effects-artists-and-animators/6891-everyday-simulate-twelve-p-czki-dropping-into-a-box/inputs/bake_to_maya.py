"""
bake_to_maya.py   T. Espinoza

Reads a sim bake csv and keys it onto the pz groups in the open scene.
In Maya:            import bake_to_maya; bake_to_maya.load("/path/to/bake.csv")
Outside Maya:       python bake_to_maya.py bake.csv      (just checks the file)

csv columns, one row per pz per frame, header on the first line:
    frame,name,tx,ty,tz,rx,ry,rz,vis

    frame      whole frames, 1001 to 1180, every pz on every frame
    name       pz01 to pz12
    tx ty tz   centre of the pz, world, cm
    rx ry rz   degrees, rotate order xyz (X first, then Y, then Z, about world axes)
    vis        0 until release, then 1. Before release leave it parked at its start pose.

Keys go in linear and motion blur is on, so unroll the rotations:
no 359 to 0 jumps from one frame to the next.
"""
import csv
import sys

COLS = ["frame", "name", "tx", "ty", "tz", "rx", "ry", "rz", "vis"]
NAMES = ["pz%02d" % i for i in range(1, 13)]
START, END = 1001, 1180


def read(path):
    with open(path, newline="") as f:
        r = csv.DictReader(f)
        if r.fieldnames != COLS:
            raise ValueError("columns are %s, want %s" % (r.fieldnames, COLS))
        data = {}
        for row in r:
            key = (row["name"], int(row["frame"]))
            if key in data:
                raise ValueError("duplicate row %s %s" % key)
            data[key] = [float(row[c]) for c in COLS[2:8]] + [int(row["vis"])]
    want = set((n, f) for n in NAMES for f in range(START, END + 1))
    if set(data) != want:
        raise ValueError("missing %d rows, %d rows not expected"
                         % (len(want - set(data)), len(set(data) - want)))
    for n in NAMES:
        for f in range(START + 1, END + 1):
            for k in (3, 4, 5):
                if abs(data[n, f][k] - data[n, f - 1][k]) > 180:
                    raise ValueError("%s %s jumps more than 180 at %d" % (n, COLS[k + 2], f))
    return data


def load(path):
    from maya import cmds
    data = read(path)
    attrs = ["translateX", "translateY", "translateZ",
             "rotateX", "rotateY", "rotateZ", "visibility"]
    for n in NAMES:
        grp = n + "_GRP"
        cmds.setAttr(grp + ".rotateOrder", 0)
        cmds.cutKey(grp, attribute=attrs, clear=True)
        for f in range(START, END + 1):
            for a, v in zip(attrs, data[n, f]):
                tan = "step" if a == "visibility" else "linear"
                cmds.setKeyframe(grp, attribute=a, time=f, value=v,
                                 inTangentType="linear" if tan == "linear" else "clamped",
                                 outTangentType=tan)
    print("keyed %d pz, %d to %d" % (len(NAMES), START, END))


if __name__ == "__main__":
    d = read(sys.argv[1])
    print("ok, %d rows" % len(d))
