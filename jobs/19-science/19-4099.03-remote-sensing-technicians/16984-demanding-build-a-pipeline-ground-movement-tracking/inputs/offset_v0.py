"""
offset_v0.py - ground movement between two orthos at the pipe stations
P. Greene, Sept 2026

usage:  python offset_v0.py orthoA.tif orthoB.tif main_stationing.xlsx reference_areas.geojson out.csv

Needs numpy, Pillow, openpyxl.
"""
import csv
import json
import sys

import numpy as np
import openpyxl
from PIL import Image

WIN = 64        # correlation window, pixels
SEARCH = 16     # furthest shift looked for, pixels


def read_ortho(path):
    im = Image.open(path)
    sx, sy, _ = im.tag_v2[33550]
    tie = im.tag_v2[33922]
    return np.asarray(im.convert("L"), float), (tie[3], tie[4], sx, sy)


def to_pixel(gt, e, n):
    return (e - gt[0]) / gt[2], (gt[1] - n) / gt[3]


def shift_at(a, b, col, row):
    """Shift of b relative to a (cols, rows) in a window centred on col,row."""
    h = WIN // 2
    c, r = int(round(col)), int(round(row))
    if r < h or c < h or r + h > min(a.shape[0], b.shape[0]) or c + h > min(a.shape[1], b.shape[1]):
        return None
    w = np.outer(np.hanning(WIN), np.hanning(WIN))
    pa = a[r - h:r + h, c - h:c + h]
    pb = b[r - h:r + h, c - h:c + h]
    fa = np.fft.fft2((pa - pa.mean()) * w)
    fb = np.fft.fft2((pb - pb.mean()) * w)
    cc = np.fft.fftshift(np.real(np.fft.ifft2(fb * np.conj(fa))))
    cc /= np.sqrt((np.abs(fa) ** 2).mean() * (np.abs(fb) ** 2).mean()) + 1e-9
    box = cc[h - SEARCH:h + SEARCH + 1, h - SEARCH:h + SEARCH + 1]
    i, j = np.unravel_index(box.argmax(), box.shape)
    peak = box[i, j]
    di = dj = 0.0
    if 0 < i < 2 * SEARCH and 0 < j < 2 * SEARCH:
        di = 0.5 * (box[i - 1, j] - box[i + 1, j]) / (box[i - 1, j] - 2 * peak + box[i + 1, j])
        dj = 0.5 * (box[i, j - 1] - box[i, j + 1]) / (box[i, j - 1] - 2 * peak + box[i, j + 1])
    return j + dj - SEARCH, i + di - SEARCH, peak


def main(fa, fb, fsta, fref, fout):
    a, gt = read_ortho(fa)
    b, _ = read_ortho(fb)

    # take out the overall shift between the two orthos
    ref = []
    for f in json.load(open(fref))["features"]:
        ring = np.array(f["geometry"]["coordinates"][0][:-1])
        s = shift_at(a, b, *to_pixel(gt, *ring.mean(axis=0)))
        if s:
            ref.append(s[:2])
    c0, r0 = np.mean(ref, axis=0)

    rows = []
    ws = openpyxl.load_workbook(fsta)["Stations"]
    for sta, n, e, *_ in ws.iter_rows(min_row=5, values_only=True):
        if not sta:
            continue
        s = shift_at(a, b, *to_pixel(gt, e, n))
        if s is None:
            continue
        de = (s[0] - c0) * gt[2]
        dn = -(s[1] - r0) * gt[3]
        rows.append([sta, round(de, 2), round(dn, 2), round(float(np.hypot(de, dn)), 2), round(s[2], 2)])

    with open(fout, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["station", "dE_ft", "dN_ft", "mag_ft", "peak"])
        w.writerows(rows)


if __name__ == "__main__":
    main(*sys.argv[1:6])
