#!/usr/bin/env python3
"""
panel_events.py - reads Ardmere APX-8 event memory images and writes
    events.csv, exceptions.csv and a schedule of badge reads (.xlsx).

Python 3.8 or later, standard library only. No network access. The input
files are opened for reading only.

    python3 panel_events.py --inputs FOLDER --settings FILE.json --out FOLDER

See README.txt for instructions, including how to use it at another terminal.

Sources for the record formats and clock behaviour:
    Ardmere 40-0881-03 Rev C   firmware 4.x records, image header, clock
    Ardmere RB-5.1             firmware 5.x records
"""
import argparse
import bisect
import csv
import datetime as dt
import hashlib
import json
import math
import os
import re
import statistics
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from xml.sax.saxutils import escape

VERSION = "1.0"
HEADER_LEN, RECORD_LEN = 512, 32
SLOTS_PER_SECOND = 320
DAY = 86400.0
EPOCH = dt.datetime(1970, 1, 1)

EVENTS = {
    0x01: "CONTROLLER START", 0x02: "DOOR STATUS AT START", 0x05: "TIME SET",
    0x07: "HOST LINK LOST", 0x08: "HOST LINK RESTORED", 0x0A: "AC FAIL",
    0x0B: "AC RESTORE", 0x0C: "STANDBY BATTERY LOW", 0x0E: "CLOCK CELL LOW",
    0x0F: "EVENT MEMORY CLEARED", 0x10: "FIRMWARE LOADED",
    0x20: "ACCESS GRANTED", 0x21: "DENIED, BADGE NOT ON FILE",
    0x22: "DENIED, NOT VALID FOR THIS DOOR", 0x23: "DENIED, OUTSIDE SCHEDULE",
    0x24: "DENIED, CARD FORMAT", 0x30: "DOOR OPENED", 0x31: "DOOR CLOSED",
    0x33: "DOOR HELD OPEN", 0x38: "REQUEST TO EXIT",
}
BADGE_READS = {0x20, 0x21, 0x22, 0x23, 0x24}
START, DOOR_STATUS, TIME_SET, AC_FAIL, AC_RESTORE = 0x01, 0x02, 0x05, 0x0A, 0x0B
GRANTED, BAD_FORMAT, OPENED, CLOSED = 0x20, 0x24, 0x30, 0x31

EVENT_COLUMNS = ["panel", "image_file", "slot", "seq", "panel_clock", "time_utc",
                 "time_boston", "time_basis", "tolerance_s", "event_code", "event",
                 "door", "side", "card_bits", "card_hex", "badge", "holder_ref",
                 "remarks"]
EXCEPTION_COLUMNS = ["panel", "image_file", "slot", "record_hex", "reason",
                     "readable_elsewhere"]
SCHEDULE_COLUMNS = ["time_boston", "time_utc", "tolerance_s", "door", "side", "badge",
                    "holder_ref", "panel_decision", "door_opened", "panel_seq",
                    "remarks"]

LOG = []


def log(text=""):
    LOG.append(text)
    print(text)


def warn(text):
    log("  ** CHECK: " + text)


# ---------------------------------------------------------------- small helpers

def parse_time(text):
    """'YYYY-MM-DD hh:mm[:ss]' -> seconds since 1970 on whatever clock it was read."""
    text = str(text).strip().replace("T", " ")
    fmt = "%Y-%m-%d %H:%M:%S" if text.count(":") == 2 else "%Y-%m-%d %H:%M"
    return int((dt.datetime.strptime(text, fmt) - EPOCH).total_seconds())


def show(seconds):
    return (EPOCH + dt.timedelta(seconds=seconds)).strftime("%Y-%m-%d %H:%M:%S")


def show_utc(seconds):
    return (EPOCH + dt.timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")


def nearest(x):
    return int(math.floor(x + 0.5))


class LocalTime:
    """Local time from UTC under the United States daylight saving rule (2007 on).

    Written out here because Python on Windows has no time zone tables of its own.
    """

    def __init__(self, standard_hours, us_daylight_saving):
        self.std = int(standard_hours * 3600)
        self.dst = bool(us_daylight_saving)

    @staticmethod
    def _sunday(year, month, n):
        first = dt.datetime(year, month, 1)
        return first + dt.timedelta(days=(6 - first.weekday()) % 7 + 7 * (n - 1))

    def offset(self, utc):
        if self.dst:
            y = (EPOCH + dt.timedelta(seconds=utc + self.std)).year
            on = (self._sunday(y, 3, 2) - EPOCH).total_seconds() + 7200 - self.std
            off = (self._sunday(y, 11, 1) - EPOCH).total_seconds() + 3600 - self.std
            if on <= utc < off:
                return self.std + 3600
        return self.std

    def local(self, utc):
        return utc + self.offset(utc)

    def to_utc(self, local):
        """All UTC times that show this local time (two in the repeated autumn hour)."""
        found = [local - o for o in (self.std + 3600, self.std)
                 if self.offset(local - o) == o]
        return found or [local - self.std]


def crc16(data):
    """CRC-16, polynomial 1021 hex. The reference does not print the starting value;
    FFFF hex reproduces both printed examples and every image header."""
    crc = 0xFFFF
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


def bcd_time(raw):
    try:
        return int((dt.datetime.strptime(raw.hex(), "%Y%m%d%H%M%S") - EPOCH)
                   .total_seconds())
    except ValueError:
        return None


# ------------------------------------------------------------- spreadsheet in/out

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RNS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def read_xlsx(path):
    """{sheet name: list of rows of text}. Enough for plain tables of text."""
    out = {}
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(NS + "si"):
                shared.append("".join(t.text or "" for t in si.iter(NS + "t")))
        rels = {r.get("Id"): r.get("Target")
                for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        for sheet in ET.fromstring(z.read("xl/workbook.xml")).iter(NS + "sheet"):
            target = rels[sheet.get(RNS + "id")].lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            rows = []
            for row in ET.fromstring(z.read(target)).iter(NS + "row"):
                cells = {}
                for c in row.iter(NS + "c"):
                    col = 0
                    for ch in re.match(r"[A-Z]+", c.get("r")).group():
                        col = col * 26 + ord(ch) - 64
                    v = c.find(NS + "v")
                    if c.get("t") == "s":
                        text = shared[int(v.text)]
                    elif c.get("t") == "inlineStr":
                        text = "".join(t.text or "" for t in c.iter(NS + "t"))
                    else:
                        text = v.text if v is not None and v.text else ""
                    cells[col - 1] = text.strip()
                rows.append([cells.get(i, "") for i in range(max(cells) + 1)]
                            if cells else [])
            out[sheet.get("name")] = rows
    return out


def table(rows, first_heading):
    """Rows below the line whose first cell is first_heading, as dictionaries."""
    for i, row in enumerate(rows):
        if row and row[0] == first_heading:
            return [dict(zip(row, r + [""] * (len(row) - len(r))))
                    for r in rows[i + 1:] if any(r)]
    raise SystemExit("Could not find a table headed '%s'" % first_heading)


def write_xlsx(path, title, headings, rows, widths, shaded, centred):
    """One plain sheet: heading row, frozen pane, filter, landscape. Cells are text
    except whole numbers. Built by hand to stay within the standard library."""
    def ref(c, r):
        return "%s%d" % (chr(65 + c), r)

    def cell(c, r, value, style):
        if isinstance(value, int):
            return '<c r="%s" s="%d"><v>%d</v></c>' % (ref(c, r), style, value)
        if value == "":
            return '<c r="%s" s="%d"/>' % (ref(c, r), style)
        return ('<c r="%s" s="%d" t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>'
                % (ref(c, r), style, escape(value)))

    body = ['<row r="1" ht="31" customHeight="1">' +
            "".join(cell(c, 1, h, 1) for c, h in enumerate(headings)) + "</row>"]
    for n, row in enumerate(rows, 2):
        wrapped = max(math.ceil(len(str(v)) / (widths[c] * 1.05))
                      for c, v in enumerate(row))
        cells = "".join(cell(c, n, v, (4 if c in centred else 2) + (n - 2 in shaded))
                        for c, v in enumerate(row))
        body.append('<row r="%d" ht="%d" customHeight="1">%s</row>'
                    % (n, max(16, 13 * wrapped + 4), cells))
    last = ref(len(headings) - 1, len(rows) + 1)
    sheet = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        '<sheetPr><pageSetUpPr fitToPage="1"/></sheetPr><dimension ref="A1:%s"/>'
        '<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" '
        'activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>'
        '<sheetFormatPr defaultRowHeight="15"/><cols>%s</cols><sheetData>%s</sheetData>'
        '<autoFilter ref="A1:%s"/>'
        '<pageMargins left="0.4" right="0.4" top="0.7" bottom="0.6" header="0.3" footer="0.3"/>'
        '<pageSetup orientation="landscape" fitToWidth="1" fitToHeight="0"/>'
        '<headerFooter><oddHeader>&amp;L%s</oddHeader><oddFooter>&amp;RPage &amp;P of &amp;N'
        '</oddFooter></headerFooter></worksheet>'
        % (last, "".join('<col min="%d" max="%d" width="%s" customWidth="1"/>'
                         % (i, i, w) for i, w in enumerate(widths, 1)),
           "".join(body), last, escape(title.replace("&", "&&"))))
    font = '<font>%s<sz val="10"/>%s<name val="Calibri"/></font>'
    xf = ('<xf numFmtId="0" fontId="%d" fillId="%d" borderId="1" xfId="0" applyFont="1" '
          'applyFill="1" applyBorder="1" applyAlignment="1">'
          '<alignment vertical="%s" horizontal="%s" wrapText="1"/></xf>')
    side = '<%s style="thin"><color rgb="FFBFBFBF"/></%s>'
    styles = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        '<fonts count="2">' + font % ("", "") +
        font % ("<b/>", '<color rgb="FFFFFFFF"/>') + '</fonts><fills count="4">'
        '<fill><patternFill patternType="none"/></fill>'
        '<fill><patternFill patternType="gray125"/></fill>'
        '<fill><patternFill patternType="solid"><fgColor rgb="FF1F3A5F"/></patternFill></fill>'
        '<fill><patternFill patternType="solid"><fgColor rgb="FFFCE8B2"/></patternFill></fill>'
        '</fills><borders count="2"><border><left/><right/><top/><bottom/><diagonal/></border>'
        '<border>' + "".join(side % (s, s) for s in ("left", "right", "top", "bottom")) +
        '<diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" '
        'fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="6">'
        '<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>' +
        xf % (1, 2, "center", "left") + xf % (0, 0, "top", "left") +
        xf % (0, 3, "top", "left") + xf % (0, 0, "top", "center") +
        xf % (0, 3, "top", "center") +
        '</cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/>'
        '</cellStyles></styleSheet>')
    rel = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    pkg = "http://schemas.openxmlformats.org/package/2006/"
    ss = "application/vnd.openxmlformats-officedocument.spreadsheetml."
    top = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    parts = [
        ("[Content_Types].xml", top + '<Types xmlns="%scontent-types">'
         '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.'
         'relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
         '<Override PartName="/xl/workbook.xml" ContentType="%ssheet.main+xml"/>'
         '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="%sworksheet+xml"/>'
         '<Override PartName="/xl/styles.xml" ContentType="%sstyles+xml"/></Types>'
         % (pkg, ss, ss, ss)),
        ("_rels/.rels", top + '<Relationships xmlns="%srelationships"><Relationship '
         'Id="rId1" Type="%s/officeDocument" Target="xl/workbook.xml"/></Relationships>'
         % (pkg, rel)),
        ("xl/workbook.xml", top + '<workbook xmlns="http://schemas.openxmlformats.org/'
         'spreadsheetml/2006/main" xmlns:r="%s"><sheets><sheet name="Schedule" sheetId="1" '
         'r:id="rId1"/></sheets><definedNames><definedName name="_xlnm._FilterDatabase" '
         'localSheetId="0" hidden="1">Schedule!$A$1:$%s$%d</definedName><definedName '
         'name="_xlnm.Print_Titles" localSheetId="0">Schedule!$1:$1</definedName>'
         '</definedNames></workbook>' % (rel, chr(64 + len(headings)), len(rows) + 1)),
        ("xl/_rels/workbook.xml.rels", top + '<Relationships xmlns="%srelationships">'
         '<Relationship Id="rId1" Type="%s/worksheet" Target="worksheets/sheet1.xml"/>'
         '<Relationship Id="rId2" Type="%s/styles" Target="styles.xml"/></Relationships>'
         % (pkg, rel, rel)),
        ("xl/styles.xml", styles), ("xl/worksheets/sheet1.xml", sheet)]
    with zipfile.ZipFile(path, "w", zipfile.ZIP_STORED) as z:
        for name, text in parts:   # fixed date and no compression: the same input
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))   # gives the same file
            info.create_system = 0                                # on any machine
            z.writestr(info, text)


# ------------------------------------------------------------------ event records

class Record:
    """One 32-byte slot. Reader and door are held as board numbers (RDR 1 = 1)."""
    __slots__ = ("raw", "slot", "layout", "ok", "code", "seq", "clock", "reader",
                 "door", "bits", "card", "aux", "late")

    def __init__(self, raw, slot):
        self.raw, self.slot, self.late = raw, slot, False
        self.layout = {0xA4: 4, 0xA5: 5}.get(raw[0])
        order = "little" if self.layout == 5 else "big"
        self.ok = (self.layout is not None and
                   int.from_bytes(raw[30:32], order) == crc16(raw[:30]))
        self.code = raw[1]
        self.seq = int.from_bytes(raw[2:4], order)
        if self.layout == 5:        # firmware 5.x: board numbers, 0 = none
            self.clock = int.from_bytes(raw[4:8], "little")
            self.reader, self.door = raw[8] or None, raw[9] or None
            self.bits = raw[10]
            self.card = (int.from_bytes(raw[11:19], "big") >> (64 - self.bits)
                         if 0 < self.bits <= 64 else 0)
            self.aux = int.from_bytes(raw[19:23], "little")
        else:                       # firmware 4.x: numbered from 0, FF = none
            self.clock = bcd_time(raw[4:11])
            self.reader = None if raw[11] == 0xFF else raw[11] + 1
            self.door = None if raw[12] == 0xFF else raw[12] + 1
            self.bits = raw[13]
            self.card = int.from_bytes(raw[14:22], "big")
            self.aux = bcd_time(raw[22:29]) if self.code == TIME_SET else raw[22]


class Image:
    def __init__(self, path):
        self.file = os.path.basename(path)
        with open(path, "rb") as f:
            data = f.read()
        self.sha256 = hashlib.sha256(data).hexdigest()
        h = data[:HEADER_LEN]
        if h[:8] != b"APX8EVT\0" or int.from_bytes(h[8:10], "big") != 1:
            raise SystemExit("%s is not an APX-8 event image, format 1" % self.file)
        if int.from_bytes(h[510:512], "big") != crc16(h[:510]):
            raise SystemExit("%s: header check value fails" % self.file)
        self.serial = h[10:26].rstrip(b"\0").decode("ascii")
        self.firmware = h[26:34].rstrip(b"\0").decode("ascii")
        self.slots = int.from_bytes(h[34:38], "big")
        self.write_index = int.from_bytes(h[40:44], "big")
        self.wrapped = h[44] == 1
        self.clock = bcd_time(h[46:53])
        if (int.from_bytes(h[38:40], "big") != RECORD_LEN or
                len(data) != HEADER_LEN + RECORD_LEN * self.slots):
            raise SystemExit("%s: length does not agree with its header" % self.file)
        recs = [Record(data[HEADER_LEN + RECORD_LEN * i:
                            HEADER_LEN + RECORD_LEN * (i + 1)], i)
                for i in range(self.slots)]
        self.order(recs)

    def order(self, recs):
        """Put the slots in the order the panel wrote them.

        The panel goes on recording while it is read, so slots from the write index
        on may hold events newer than the header. They are recognised because they
        carry the sequence numbers straight on from the newest event."""
        n, w = self.slots, self.write_index
        back = 1                       # newest sound record before the write index
        while back < n and not recs[(w - back) % n].ok:
            back += 1
        expect = (recs[(w - back) % n].seq + back) & 0xFFFF
        end = w
        while end < w + n and recs[end % n].ok and recs[end % n].seq == expect:
            recs[end % n].late = True
            expect, end = (expect + 1) & 0xFFFF, end + 1
        self.during_read = end - w
        if self.wrapped:
            self.records = [recs[i % n] for i in range(end, w + n)] + \
                           [recs[i % n] for i in range(w, end)]
            self.left_over = []
        else:                          # cleared and not yet full again: what lies
            self.records = recs[:end]  # beyond was written before the memory was cleared
            self.left_over = [r for r in recs[end:] if r.layout]


# -------------------------------------------------------------------- card formats

def decode_card(bits, value):
    """(company or facility code, card number), or None if length or parity is wrong."""
    b = [(value >> (bits - 1 - i)) & 1 for i in range(bits)]
    if bits == 26:                                     # H10301
        if sum(b[:13]) % 2 == 0 and sum(b[13:]) % 2 == 1:
            return (value >> 17) & 0xFF, (value >> 1) & 0xFFFF
    elif bits == 35:                                   # Corporate 1000
        even = b[1] + sum(b[i] for i in range(2, 34) if i % 3 != 1)
        odd = b[34] + sum(b[i] for i in range(1, 34) if i % 3 != 0)
        if sum(b) % 2 == 1 and even % 2 == 0 and odd % 2 == 1:
            return (value >> 21) & 0xFFF, (value >> 1) & 0xFFFFF
    return None


class Register:
    BITS = {"H10301 26-bit": 26, "Corporate 1000 35-bit": 35}

    def __init__(self, path):
        self.rows = defaultdict(list)
        with open(path, newline="", encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                if r["card_format"] not in self.BITS:
                    raise SystemExit("Card format not known to this script: "
                                     + r["card_format"])
                key = (self.BITS[r["card_format"]], int(r["facility_or_company"]),
                       int(r["card_no"]))
                self.rows[key].append((parse_time(r["issued"]),
                                       parse_time(r["returned"]) if r["returned"] else None,
                                       r["holder_ref"]))
        self.codes = {k[:2] for k in self.rows}

    def holder(self, bits, badge, local, margin=600):
        """(holder at that local time or '', remark)."""
        rows = sorted(self.rows.get((bits,) + badge, []))
        if not rows:
            return "", "Badge not in register"
        near = any(t is not None and abs(local - t) <= margin for r in rows for t in r[:2])
        note = "Within 10 minutes of a register issue or return time" if near else ""
        for issued, returned, ref in rows:
            if issued <= local and (returned is None or local < returned):
                return ref, note
        return "", "; ".join(x for x in ("Badge not on issue at this time", note) if x)


# ------------------------------------------------------------------- one panel

class Panel:
    def __init__(self, name):
        self.name, self.images, self.refs, self.seq = name, [], [], []
        self.readers, self.doors, self.supply = {}, {}, ""

    def merge(self):
        """One list in recording order: [(record, image), ...copies] per event.

        The 16-bit sequence number starts again from 0, so images are lined up by
        finding the same whole record in both, not by sequence number alone."""
        self.seq = []
        for im in self.images:
            base = 0
            if self.seq:
                index = {c[0][0].raw: i for i, c in enumerate(self.seq) if c[0][0].ok}
                hit = next((i for i, r in enumerate(im.records)
                            if r.ok and r.raw in index), None)
                if hit is None:
                    warn("%s: %s does not overlap the image before it; events between "
                         "them are lost" % (self.name, im.file))
                    base = len(self.seq)
                else:
                    base = index[im.records[hit].raw] - hit
                    if base < 0:
                        raise SystemExit("List the images of %s oldest first" % self.name)
            for i, r in enumerate(im.records):
                while len(self.seq) <= base + i:
                    self.seq.append([])
                self.seq[base + i].append((r, im))
        self.chosen = [next(((r, im) for r, im in c if r.ok), None) for c in self.seq]
        for i, copies in enumerate(self.seq):
            if len({r.raw for r, _ in copies if r.ok}) > 1:
                raise SystemExit("%s: two images disagree on an event" % self.name)
        good = [(i, c[0]) for i, c in enumerate(self.chosen) if c]
        self.breaks = [(a[1].slot, b[1].slot) for a, b in zip(good, good[1:])
                       if (b[1].seq - a[1].seq) & 0xFFFF != b[0] - a[0]]

    def segments(self):
        """Split at each clock setting or restart. Inside a segment the clock ran
        undisturbed on its own crystal."""
        self.segs = []
        cur = dict(first=0, start=None, kind="open", last_clock=None)
        for i, c in enumerate(self.chosen):
            if not c:
                continue
            r = c[0]
            lost = (r.code == START and cur["last_clock"] is not None
                    and r.clock < cur["last_clock"] - 60)
            if r.code == TIME_SET or lost:
                cur["last"] = i - 1
                cur["end_reading"] = r.aux if r.code == TIME_SET else None
                self.segs.append(cur)
                cur = dict(first=i, start=r.clock, kind="lost" if lost else "set")
                if lost:
                    cur["start"] = parse_time("2000-01-01 00:00:00")
            cur["last_clock"] = r.clock
        cur["last"], cur["end_reading"] = len(self.chosen) - 1, None
        self.segs.append(cur)
        for s in self.segs:
            s["anchors"] = []      # (panel clock, true UTC, tolerance)
            s["basis"] = ""

    def host_times(self, zone):
        """Work out which UTC the host meant at each setting (host clock, uncorrected)."""
        prev = None
        for s in self.segs:
            s["host_utc"] = None
            if s["kind"] == "set":
                options = zone.to_utc(s["start"])
                if prev:
                    guess = prev[1] + (prev[2] - prev[0]) if prev[2] is not None else None
                    if guess is not None:
                        options.sort(key=lambda u: abs(u - guess))
                s["host_utc"] = options[0]
                prev = (s["start"], s["host_utc"], s["end_reading"])
            else:
                prev = None

    def crystal_rate(self):
        """Seconds gained per day against the host, from the settings themselves."""
        gain = days = 0.0
        self.nightly = []
        for a, b in zip(self.segs, self.segs[1:]):
            if a["kind"] == b["kind"] == "set":
                ran = a["end_reading"] - a["start"]
                real = b["host_utc"] - a["host_utc"]
                gain, days = gain + ran - real, days + real / DAY
                if real > DAY / 2:
                    self.nightly.append((ran - real) / (real / DAY))
        self.rate = gain / days if days > 3 else None

    def true_time(self, seg, clock):
        """(UTC, tolerance) by straight line between anchors, or along the crystal
        rate outside them."""
        a = seg["anchors"]
        if not a or clock is None:
            return None, None
        k = bisect.bisect_right([x[0] for x in a], clock)
        if 0 < k < len(a):
            (p0, u0, t0), (p1, u1, t1) = a[k - 1], a[k]
            f = (clock - p0) / (p1 - p0) if p1 > p0 else 0
            return u0 + f * (u1 - u0), max(t0 + f * (t1 - t0), seg.get("floor", 0))
        p, u, t = a[0] if k == 0 else a[-1]
        ran = clock - p
        gain = (self.rate or 0) * ran / DAY
        # allowance for an uneven crystal; far wider if its rate was never measured
        wander = 0.1 if self.rate is not None else 10.0
        return u + ran - gain, t + wander * abs(ran) / DAY


# ----------------------------------------------------------------- the clock work

def establish_times(panels, st, zone):
    host_tol = st.get("host_error_tolerance_s", 3)
    drift = st.get("host_drift_allowance_s_per_day", 0.15)
    cap = st.get("host_tolerance_limit_s", 40)
    for p in panels:
        p.segments()
        p.host_times(zone)
        p.crystal_rate()

    log("\nPANEL CLOCKS AGAINST THE HOST CLOCK (seconds gained per day)")
    for p in panels:
        if p.nightly:
            log("  %s  %+.2f on average over %d nights; lowest %+.1f, highest %+.1f"
                % (p.name, p.rate, len(p.nightly), min(p.nightly), max(p.nightly)))

    # --- error of the host clock, where a panel ran from its last host setting
    #     to a collection reading taken against network time
    log("\nERROR OF THE HOST CLOCK (from the last setting and the collection readings)")
    estimates, last_set = [], []
    for p in panels:
        s = p.segs[-1]
        if s["kind"] != "set" or not p.refs:
            continue
        reading, ref = p.refs[0]
        days = (reading - s["start"]) / DAY
        if len(p.refs) > 1:            # two collection readings give the rate directly
            (c0, u0), (c1, u1) = p.refs[0], p.refs[-1]
            rate = ((c1 - c0) - (u1 - u0)) / ((u1 - u0) / DAY)
            how = "rate %+.2f/day between the two collections" % rate
        elif p.rate is not None:
            rate, how = p.rate, "rate %+.2f/day from the nightly settings" % p.rate
        else:
            continue
        at_ref = reading - zone.offset(ref) - ref
        e = at_ref - rate * days
        estimates.append(e)
        last_set.append(s["host_utc"])
        log("  %s  fast by %d s at collection, %.2f days after the last setting, %s:"
            " host fast by %.1f s" % (p.name, at_ref, days, how, e))
    if estimates:
        H = statistics.median(estimates)
        spread = max(abs(e - H) for e in estimates)
        log("  Taken as %.1f s fast (middle value; largest difference %.1f s)" % (H, spread))
        if spread > host_tol:
            warn("the panels do not agree on the host clock error")
        t_last = max(last_set) - H
    else:
        H = t_last = None
        warn("no panel ran from a host setting to a collection reading; the host clock "
             "error cannot be found and host-based times are left blank")

    def host_anchor(clock, host_utc):
        if H is None:
            return None
        utc = host_utc - H
        return (clock, utc, min(cap, host_tol + drift * max(0.0, t_last - utc) / DAY))

    # --- host settings at each end of a segment
    for p in panels:
        for s, nxt in zip(p.segs, p.segs[1:] + [None]):
            if H is None:
                continue
            if s["kind"] == "set":
                s["anchors"].append(host_anchor(s["start"], s["host_utc"]))
            if nxt and nxt["kind"] == "set":
                s["anchors"].append(host_anchor(s["end_reading"], nxt["host_utc"]))
            if s["anchors"]:
                s["basis"] = "HOST"
        s = p.segs[-1]
        for reading, ref in p.refs:
            s["anchors"].append((reading, ref, 1.0))
        if p.refs:
            s["basis"], s["floor"] = "COLLECT", 2
        elif s["anchors"]:
            s["basis"] = "RATE"

    # --- clock restarts: tie to the same power cut on a panel with a good clock
    for p in panels:
        restarts = [i for i, s in enumerate(p.segs) if s["kind"] == "lost"]
        if not restarts:
            continue
        log("\n%s LOST ITS CLOCK %d TIME(S). Matching power cuts on the same supply (%s)"
            % (p.name, len(restarts), p.supply))
        cuts = []
        for q in panels:
            if q is p or q.supply != p.supply:
                continue
            fail = None
            for s in q.segs:
                if s["kind"] == "lost":
                    continue
                for i in range(s["first"], s["last"] + 1):
                    r = q.chosen[i][0] if q.chosen[i] else None
                    if r is None or r.code not in (AC_FAIL, AC_RESTORE):
                        continue
                    u, t = q.true_time(s, r.clock)
                    if u is None:
                        continue
                    if r.code == AC_FAIL:
                        fail = (u, t)
                    elif fail:
                        cuts.append((fail, (u, t), q.name))
                        fail = None
        for i in reversed(restarts):   # newest first, each located from the one after
            s, before = p.segs[i], p.segs[i - 1]
            if not s["anchors"]:
                warn("%s: a run of the clock has no fixed end; times left blank" % p.name)
                continue
            est, _ = p.true_time(s, s["start"])
            cut = min(cuts, key=lambda c: abs(c[1][0] - est), default=None)
            if not cut or abs(cut[1][0] - est) > 60:
                warn("%s: no matching power cut near %s UTC" % (p.name, show(est)))
                continue
            (uf, tf), (ur, tr), other = cut
            log("  Restart: counted back from later reading %s local; %s records supply "
                "back %s; difference %.1f s" % (show(nearest(zone.local(est))), other,
                                          show(nearest(zone.local(ur))), est - ur))
            s["anchors"].insert(0, (s["start"], ur, tr + 1))
            s["basis"], s["floor"] = "POWER", 3
            prev = [p.chosen[j][0] for j in range(before["first"], before["last"] + 1)
                    if p.chosen[j]]
            s["cut"] = (uf, ur)
            if prev[-1].code == AC_FAIL:
                before["anchors"].append((prev[-1].clock, uf, tf + 1))
            elif before["kind"] == "set" and before["anchors"]:
                before["basis"] = "RATE"
                stop = p.seq[before["last"]][0][0]
                u, _ = p.true_time(before, prev[-1].clock)
                log("  Before it the clock is carried from the last host setting at "
                    "%+.2f s/day; last sound record %s, supply lost %s local"
                    % (p.rate, show(nearest(zone.local(u))),
                       show(nearest(zone.local(uf)))))
                if not stop.ok and stop.clock:
                    u, _ = p.true_time(before, stop.clock)
                    log("  Check: the half-written record at the moment of failure works "
                        "out %.1f s from the power failure on %s" % (u - uf, other))
    for p in panels:
        for s in p.segs:
            s["anchors"].sort()
    return H


def service_checks(panels, st, zone, H):
    """Compare jobs noted on the engineer's phone with the panels' own records."""
    if H is None or not st.get("service_checks"):
        return
    log("\nHOST CLOCK ERROR IMPLIED BY SERVICE TICKETS (phone times, whole minutes)")
    for c in st["service_checks"]:
        p = next(x for x in panels if x.name == c["panel"])
        code, want = int(c["event_code"], 16), parse_time(c["phone_time"])
        for s in p.segs:
            for i in range(s["first"], s["last"] + 1):
                r = p.chosen[i][0] if p.chosen[i] else None
                if r and r.code == code and abs(r.clock - want) < 1800:
                    u, _ = p.true_time(s, r.clock)
                    host = u + H           # where the host clock stood
                    low = host - (zone.to_utc(want)[0] + 60)
                    log("  %-8s %s  between %d and %d s fast"
                        % (c["ticket"], c["phone_time"], low, low + 60))
                    if not low - 5 <= H <= low + 65:
                        warn("ticket %s does not fit" % c["ticket"])


# ------------------------------------------------------------------ building rows

def build(panels, register, st, zone):
    events, exceptions, reads = [], [], []
    swaps = {}
    for x in st.get("swapped_readers", []):
        swaps[(x["panel"], x["terminal"])] = zone.to_utc(parse_time(x["from"]))[0]
    unexplained = Counter()
    unlock = st.get("lock_release_s", 5) + 1     # whole-second clock: allow one more

    for p in panels:
        seg_of = []
        for s in p.segs:
            seg_of += [s] * (s["last"] - s["first"] + 1)
        rows = []
        for i, copies in enumerate(p.seq):
            s = seg_of[i]
            damaged = [(r, im) for r, im in copies if not r.ok]
            for r, im in damaged:
                good = p.chosen[i]
                reason = ("Check value fails. " if r.layout
                          else "Not a record: mark byte wrong. ")
                if r.raw[16:] == b"\xff" * 16:
                    reason += ("First 16 bytes written, last 16 blank (FF): writing was cut "
                               "short, as when supply fails")
                else:
                    reason += "Bytes altered in memory; contents, including date, not relied on"
                if not good:
                    near = [p.chosen[j][0] for j in (i - 1, i + 1)
                            if 0 <= j < len(p.chosen) and p.chosen[j]]
                    reason += ". Neighbouring records are at panel clock " + " and ".join(
                        show(n.clock) for n in near)
                    if r.clock is None:
                        reason += "; the date as found is impossible"
                    elif near and not (near[0].clock - 60 <= r.clock <= near[-1].clock + 60) \
                            and r.raw[16:] != b"\xff" * 16:
                        reason += ("; the date as found (%s) disagrees with them and is an "
                                   "effect of the damage" % show(r.clock))
                exceptions.append(dict(
                    panel=p.name, image_file=im.file, slot=r.slot,
                    record_hex=r.raw.hex().upper(), reason=reason,
                    readable_elsewhere="%s slot %d" % (good[1].file, good[0].slot)
                    if good else ""))
            if not p.chosen[i]:
                r, im = copies[0]
                rows.append(dict(_rec=r, _bad=True, _seg=s, _file=im.file))
                continue
            r, im = p.chosen[i]
            utc, tol = p.true_time(s, r.clock)
            notes = []
            row = dict(panel=p.name, image_file=im.file, slot=r.slot, seq=r.seq,
                       panel_clock=show(r.clock), time_utc="", time_boston="",
                       time_basis="NONE", tolerance_s="",
                       event_code="%02X" % r.code,
                       event=EVENTS.get(r.code, "UNKNOWN CODE"), door="", side="",
                       card_bits="", card_hex="", badge="", holder_ref="",
                       _rec=r, _bad=False, _seg=s, _utc=None)
            if utc is not None:
                u = nearest(utc)
                local = zone.local(u)
                row.update(time_utc=show_utc(u), time_boston=show(local), _utc=u,
                           time_basis=s["basis"], tolerance_s=math.ceil(tol - 1e-9))
                shift = r.clock - local
                if s["kind"] == "lost":
                    notes.append("Panel clock had restarted at 1 January 2000; time worked out "
                                 "from " + ("power cut records" if s["basis"] == "POWER"
                                            else "a later fixed point"))
                elif abs(abs(shift) - 3600) < 900:
                    notes.append("Panel clock one hour %s Boston time (clocks had changed, "
                                 "panel not yet reset)" % ("behind" if shift < 0 else "ahead of"))
            if r.door is not None:
                row["door"] = p.doors.get("K%d" % r.door, "")
                if not row["door"]:
                    notes.append("Relay K%d not in door schedule" % r.door)
            if r.reader is not None:
                door, side = p.readers.get("RDR %d" % r.reader, ("", ""))
                row["side"] = side
                if not door:
                    notes.append("RDR %d not in door schedule" % r.reader)
                elif door != row["door"]:
                    notes.append("Reader belongs to %s" % door)
            if r.code in BADGE_READS:
                row["card_bits"], row["card_hex"] = r.bits, "%X" % r.card
                badge = decode_card(r.bits, r.card)
                if badge is None and r.bits in (26, 35):
                    turned = decode_card(r.bits, r.card ^ ((1 << r.bits) - 1))
                    since = swaps.get((p.name, "RDR %d" % r.reader))
                    if turned and (r.bits, turned[0]) in register.codes:
                        if since is not None and utc is not None and utc >= since:
                            badge = turned
                            notes.append("Reader data leads crossed: every bit recorded "
                                         "reversed. Badge read by turning them back")
                        else:
                            unexplained[(p.name, r.reader)] += 1
                if badge:
                    row["badge"] = "%d-%d" % badge
                    if utc is not None:
                        row["holder_ref"], note = register.holder(
                            r.bits, badge, zone.local(row["_utc"]))
                        if note:
                            notes.append(note)
                elif r.bits not in (26, 35):
                    notes.append("%d bits received, not a card length in use" % r.bits)
                else:
                    notes.append("Card parity incorrect; number not relied on")
            elif r.code == TIME_SET:
                notes.append("Clock read %s just before it was set" % show(r.aux))
            elif r.code == DOOR_STATUS:
                notes.append("Door contact %s" % ("open" if r.aux == 1 else "closed"))
            elif r.code == START:
                notes.append({1: "Restart by command", 2: "Supply restored"}.get(r.aux, ""))
                if "cut" in s:
                    notes.append("Panel was stopped and recorded nothing from %s to %s"
                                 % tuple(show(zone.local(nearest(x))) for x in s["cut"]))
            elif r.aux:
                notes.append("Auxiliary value %d, not explained in the maker's reference"
                             % r.aux)
            if r.late:
                notes.append("Recorded while this image was being read")
            for d, dim in damaged:
                notes.append("Damaged copy in %s slot %d" % (dim.file, d.slot))
            row["_notes"] = notes
            rows.append(row)

        # --- did the door open on each badge read?
        state, waiting = {}, {}
        for row in rows:
            r, door = row["_rec"], row.get("door")
            if row["_bad"]:
                continue
            if r.code == START:
                state, waiting = {}, {}
            elif r.code == DOOR_STATUS:
                state[door] = r.aux == 1
            elif r.code == GRANTED:
                row["_open"] = "No"
                if state.get(door):
                    row["_open"] = "Already open"
                waiting[door] = row
            elif r.code in BADGE_READS:
                row["_open"] = "No"
            elif r.code == OPENED:
                w = waiting.pop(door, None)
                if w and 0 <= r.clock - w["_rec"].clock <= unlock and w["_open"] == "No":
                    w["_open"] = "Yes"
                state[door] = True
            elif r.code == CLOSED:
                state[door] = False
        for row in rows:
            if not row["_bad"]:
                if row.get("_open") == "Already open":
                    row["_notes"].append("Door was already open when this badge was accepted")
                row["remarks"] = "; ".join(n for n in row["_notes"] if n)
                events.append(row)
        reads += [(p, rows)]
    for (name, rdr), n in sorted(unexplained.items()):
        warn("%s RDR %d: %d refused reads give a known company code when reversed. "
             "Crossed data leads? Not applied; see swapped_readers in the settings"
             % (name, rdr, n))
    return events, exceptions, reads


def daily_counts(events, day):
    """Counts for one day by the panels' own clocks, to set beside a server summary."""
    log("\nCOUNTS FOR %s BY PANEL CLOCK (to compare with the server's daily summary)" % day)
    log("  panel  reader       20    21    22    23    24  reads   (event codes)")
    by_reader, by_panel, badges = defaultdict(Counter), defaultdict(Counter), defaultdict(set)
    for e in events:
        if e["panel_clock"][:10] == day:
            by_panel[e["panel"]]["all"] += 1
            by_panel[e["panel"]][e["_rec"].code] += 1
            if e["_rec"].code in BADGE_READS:
                by_reader[(e["panel"], e["_rec"].reader, e["door"] + " " + e["side"])][
                    e["_rec"].code] += 1
            if e["_rec"].code == GRANTED:
                badges[e["panel"]].add(e["badge"])
    total = Counter()
    for (name, _, label), c in sorted(by_reader.items()):
        total.update(c)
        log("  %-5s  %-9s" % (name, label) +
            "".join("%6d" % c[k] for k in sorted(BADGE_READS)) + "%7d" % sum(c.values()))
    log("  All             " + "".join("%6d" % total[k] for k in sorted(BADGE_READS)) +
        "%7d" % sum(total.values()))
    for name, c in sorted(by_panel.items()):
        log("  %s  door opened %d, request to exit %d, held open %d, all events %d, "
            "different badges granted %d" % (name, c[OPENED], c[0x38], c[0x33], c["all"],
                                             len(badges[name])))


def schedule(reads, st, zone):
    c = st["schedule"]
    lo, hi = (zone.to_utc(parse_time(c[k]))[0] for k in ("from", "to"))
    out = []
    for p, rows in reads:
        for i, row in enumerate(rows):
            r, s = row["_rec"], row["_seg"]
            if row["_bad"]:
                # A record cut short keeps its first half. If that says a listed door, it
                # is shown, shaded, so that the read is not missed. It is never counted.
                if r.raw[16:] != b"\xff" * 16 or r.code not in BADGE_READS:
                    continue
                door, side = p.readers.get("RDR %d" % (r.reader or 0), ("", ""))
                u, t = p.true_time(s, r.clock)
                if door in c["doors"] and u is not None and lo <= nearest(u) <= hi:
                    u = nearest(u)
                    out.append((u, p.name, i, [
                        show(zone.local(u)), show_utc(u), math.ceil(t), door, side, "", "",
                        EVENTS[r.code] + " (incomplete record)", "Not known", r.seq,
                        "Record half written when the power failed; check value fails. Not in "
                        "events.csv; see exceptions.csv, slot %d. The badge number was not "
                        "saved and cannot be recovered" % r.slot], True))
                continue
            if r.code in BADGE_READS and row["door"] in c["doors"] and row["_utc"] \
                    and lo <= row["_utc"] <= hi:
                opened = row["_open"]
                if opened == "Already open":
                    opened = "No - already open"
                out.append((row["_utc"], p.name, i, [
                    row["time_boston"], row["time_utc"], row["tolerance_s"], row["door"],
                    row["side"], row["badge"], row["holder_ref"], row["event"], opened,
                    r.seq, row["remarks"]], False))
    out.sort(key=lambda x: x[:3])
    return [x[3] for x in out], {i for i, x in enumerate(out) if x[4]}


# ---------------------------------------------------------------------------- main

def self_test():
    """The two worked examples printed in 40-0881-03, and the crossed-lead arithmetic."""
    a = Record(bytes.fromhex("A420072620210914160542" "02011A" "0000000002182277"
                             "0000000000000000" "CB94"), 0)
    b = Record(bytes.fromhex("A405076E20210915010000" "FFFF00" "0000000000000000"
                             "20210915005958" "00" "F6EC"), 1)
    assert a.ok and a.seq == 0x726 and show(a.clock) == "2021-09-14 16:05:42"
    assert (a.reader, a.door, a.bits) == (3, 2, 26)
    assert b.ok and show(b.aux) == "2021-09-15 00:59:58"


def main():
    ap = argparse.ArgumentParser(description="APX-8 event images to tables")
    ap.add_argument("--inputs", required=True, help="folder holding images and records")
    ap.add_argument("--settings", required=True, help="settings file for the terminal")
    ap.add_argument("--out", required=True, help="folder for the results")
    a = ap.parse_args()
    self_test()
    with open(a.settings, encoding="utf-8") as f:
        st = json.load(f)
    zone = LocalTime(st["standard_time_utc_offset_hours"], st["us_daylight_saving"])
    path = lambda name: os.path.join(a.inputs, name)

    log("panel_events.py %s   %s" % (VERSION, st["terminal"]))
    book = read_xlsx(path(st["door_schedule"]))
    panels, by_name = [], {}
    for row in table(book["Panels"], "Panel"):
        p = by_name[row["Panel"]] = Panel(row["Panel"])
        p.supply, p.serial = row["Supply"], row["Serial no."]
        panels.append(p)
    for row in table(book["Readers"], "Panel"):
        p = by_name[row["Panel"]]
        p.readers[row["Terminal"]] = (row["Door"], row["Reader side"])
        p.doors[row["Relay"]] = row["Door"]
    register = Register(path(st["badge_register"]))

    log("\nIMAGES")
    record = read_xlsx(path(st["collection_record"]))
    items = table(next(iter(record.values())), "Item")
    ref_col = next(k for k in items[0] if k.startswith("Reference clock"))
    for row in sorted(items, key=lambda r: r[ref_col]):
        p = by_name[row["Panel"]]
        im = Image(path(row["Image file"]))
        ok = im.sha256 == row["SHA-256 of image file"].lower()
        log("  %s  firmware %s  SHA-256 %s" % (im.file, im.firmware,
                                              "agrees with record" if ok else "DIFFERS"))
        if not ok:
            raise SystemExit("Image is not the one that was collected. Stopped.")
        if im.serial != p.serial or im.clock != parse_time(row["Panel clock at header read"]):
            raise SystemExit("Header does not agree with the collection record. Stopped.")
        bad = sum(not r.ok for r in im.records)
        log("      %d records in use, %d fail the check value, %d written while being read, "
            "%d left from before the memory was cleared (not used)"
            % (len(im.records), bad, im.during_read, len(im.left_over)))
        if im.left_over:
            times = [r.clock for r in im.left_over if r.ok and r.clock]
            log("      Those left over are dated %s to %s" % (show(min(times)), show(max(times))))
        p.images.append(im)
        p.refs.append((im.clock, zone.to_utc(parse_time(row[ref_col]))[0]))
    for p in [x for x in panels if not x.images]:
        warn("no image for panel " + p.name)
    panels = [p for p in panels if p.images]
    for p in panels:
        p.merge()
        if p.breaks:
            warn("%s: sequence numbers break at slots %s" % (p.name, p.breaks[:5]))
    log("  Sequence numbers run unbroken in: " +
        (", ".join(p.name for p in panels if not p.breaks) or "none"))

    H = establish_times(panels, st, zone)
    service_checks(panels, st, zone, H)
    log("\nBADGES")
    events, exceptions, reads = build(panels, register, st, zone)
    n = sum(1 for e in events if e["_rec"].code in BADGE_READS)
    log("  %d badge reads; %d with a badge number; %d with a holder"
        % (n, sum(1 for e in events if e["badge"]), sum(1 for e in events if e["holder_ref"])))

    if st.get("daily_count_date"):
        daily_counts(events, st["daily_count_date"])

    os.makedirs(a.out, exist_ok=True)
    for name, cols, rows in (("events.csv", EVENT_COLUMNS, events),
                             ("exceptions.csv", EXCEPTION_COLUMNS, exceptions)):
        with open(os.path.join(a.out, name), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
    log("\nRESULTS")
    for p in panels:
        e = [x for x in events if x["panel"] == p.name]
        timed = [x for x in e if x["_utc"] is not None]
        back = sum(1 for x, y in zip(timed, timed[1:]) if y["_utc"] < x["_utc"])
        log("  %s  %6d events, Boston time %s to %s; %d without a time; %d out of time order"
            % (p.name, len(e), timed[0]["time_boston"] if timed else "-",
               timed[-1]["time_boston"] if timed else "-", len(e) - len(timed), back))
    log("  events.csv %d rows; exceptions.csv %d rows" % (len(events), len(exceptions)))
    if st.get("schedule"):
        c = st["schedule"]
        rows, shaded = schedule(reads, st, zone)
        write_xlsx(os.path.join(a.out, c["file"]), c["title"], SCHEDULE_COLUMNS, rows,
                   [19, 21, 10.5, 7, 7, 12, 11, 24, 12, 10, 58], shaded, {2, 3, 4, 9})
        log("  %s %d rows, of which %d incomplete (shaded)" % (c["file"], len(rows), len(shaded)))
    with open(os.path.join(a.out, "run_log.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LOG) + "\n")


if __name__ == "__main__":
    if sys.version_info < (3, 8):
        raise SystemExit("Python 3.8 or later is needed")
    main()
