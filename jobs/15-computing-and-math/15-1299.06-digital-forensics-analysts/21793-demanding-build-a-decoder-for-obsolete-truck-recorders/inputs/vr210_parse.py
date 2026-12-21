# VR-210 journal parser - O. Crawford - 3.x works, 4.x in progress
# usage: python vr210_parse.py image.bin > out.csv
import struct, sys
from datetime import datetime, timedelta

EPOCH = datetime(1980, 1, 6)
SECTOR = 4096

def crc16(data):
    c = 0xFFFF
    for b in data:
        c ^= b << 8
        for _ in range(8):
            c = ((c << 1) ^ 0x1021) & 0xFFFF if c & 0x8000 else (c << 1) & 0xFFFF
    return c

img = open(sys.argv[1], "rb").read()
secs = []
for off in range(SECTOR, len(img), SECTOR):
    s = img[off:off + SECTOR]
    if s[:3] == b"VRJ":
        secs.append((struct.unpack_from("<I", s, 4)[0], off, s))
secs.sort()

base = None     # (tick, datetime)
print("offset,seq,tick,local,speed,rpm,throttle,brake,coolant,odo")
for gen, off, s in secs:
    v4 = s[3:4] == b"4"
    p = 16 if v4 else 8
    while p < SECTOR - 11:
        if s[p] != 0xA5:
            p += 1
            continue
        t, seq, tick, n = struct.unpack_from("<BHIB", s, p + 1)
        pay = s[p + 9:p + 9 + n]
        if len(pay) < n:
            break
        if not v4:
            want = struct.unpack_from("<H", s, p + 9 + n)[0]
            if crc16(s[p + 1:p + 9 + n]) != want:
                p += 1
                continue
        if t == 0x02:
            wk, ms = struct.unpack_from("<HI", pay)
            base = (tick, EPOCH + timedelta(weeks=wk + 2048, milliseconds=ms))
        if t == 0x10 and base:
            when = base[1] + timedelta(milliseconds=tick - base[0]) - timedelta(hours=4)
            if v4:
                sp, rpm, th, bp, st, ct, odo, x = struct.unpack("<HHBBBBIB", pay)
                sp = 0 if sp == 0xFFFF else sp * 0.00243
                rpm, th, brk, ct, odo = rpm / 8, th * 0.4, st & 1, (ct - 40) * 1.8 + 32, odo * 5 / 1609.344
            else:
                sp, rpm, th, st, ct, odo, x = struct.unpack("<HHBBBIB", pay)
                sp = 0 if sp == 0xFFFF else sp / 10
                rpm, brk, odo = rpm / 4, st & 1, odo / 10
            print("%06X,%d,%d,%s,%.1f,%.0f,%.0f,%d,%.0f,%.1f" % (off + p, seq, tick, when.strftime("%m/%d/%Y %H:%M:%S"), sp, rpm, th, brk, ct, odo))
        p += 11 + n
