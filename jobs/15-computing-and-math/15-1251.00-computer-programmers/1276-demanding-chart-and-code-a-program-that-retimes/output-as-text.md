# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## capconform.py

[Open the file](output/capconform.py) · Python code, 44 KB

```
#!/usr/bin/env python3
"""CAPCONFORM  Conform captions to a recut program.

Run:     python capconform.py <job file> [output folder]
Returns: 0 clean, 4 finished with exceptions for a person to look at,
         8 input rejected and nothing written, 12 program fault.

Coded from capconform_charts.pdf to PS-07. Every routine here is a sheet in
the chart set with the same name. A comment such as "# 16.07" is the number of
the chart box that the statement does the work of. Change the chart and the
code together.

All arithmetic is in whole frames. "Program frame 0" is the first frame of the
new version. An interval runs from its first frame up to, but not including,
its out frame. A caption goes up on the frame that carries its first 942f and
is gone on the frame that carries the first 942c or the next 942f.
"""

import csv
import datetime
import io
import json
import os
import re
import sys
import traceback
from dataclasses import dataclass, field
from fractions import Fraction


class Reject(Exception):
    """The input is no good. Return code 8, nothing written."""


class Fault(Exception):
    """The program is no good. Return code 12."""


# ---------------------------------------------------------------- records
# Sheet 23 of the chart set describes these.

@dataclass
class Job:
    path: str
    folder: str                 # folder the job file is in
    out_folder: str
    job: str
    title: str
    version: str
    edl: str
    record_tc: str              # DF or NDF
    record_start: str
    reels: dict                 # reel name -> {"captions": file, "tc": DF/NDF}
    min_display: int            # frames
    late_report: int            # frames
    close_gap: int              # frames
    keep_fraction: Fraction
    out_prefix: str
    dialogue_channel: str       # "1" unless the job file says otherwise
    base: int                   # drop-frame number of program frame 0


@dataclass
class Event:
    line: int                   # line number in the EDL
    number: str
    reel: str
    channels: tuple             # of "V", "1", "2", "3", "4"
    src_in: int                 # source frames
    src_out: int
    rec_in: int                 # program frames
    rec_out: int
    speed: Fraction = None      # frames a second, from an M2 line


@dataclass
class Act:
    start: int                  # program frames
    end: int


@dataclass
class Caption:
    reel: str
    number: int                 # 1 is the first that goes up in its file
    up: int                     # frame on screen, source frames
    out: int                    # frame gone, source frames
    units: list                 # [[word, copies], ...] without 9420 94ae 942f
    length: int                 # frames to send it, first 9420 up to the 942f
    text: str


@dataclass
class Appearance:
    cap: Caption
    act: Act
    event: int                  # position in the list of live dialogue events
    map_in: int                 # program frames
    map_out: int
    src_first: int              # first source frame that survives
    src_next: int               # source frame after the last that survives
    kept: int                   # source frames that survive
    mutes: list = field(default_factory=list)   # [(program in, out), ...]
    fate: str = ""              # KEEP, DROP or NOFIT
    latest: int = 0             # see find_latest
    first_in_act: bool = False
    last_in_act: bool = False
    disp_in: int = 0            # program frames
    disp_out: int = 0
    status: str = "OK"


# ----------------------------------------------------------------- tables

TC_FORM = re.compile(r"(\d\d):(\d\d):(\d\d)([:;])(\d\d)")       # sheet 5
SCC_HEADER = "Scenarist_SCC V1.0"                              # sheet 10
SCC_LINE = re.compile(r"(\S+)\t([0-9a-fA-F]{4}(?: [0-9a-fA-F]{4})*)")

# Table 3A. Field in the job file, and what it has to be.
JOB_FIELDS = (
    ("job", "text", lambda v: isinstance(v, str)),
    ("title", "text", lambda v: isinstance(v, str)),
    ("version", "text", lambda v: isinstance(v, str)),
    ("edl", "a file name", lambda v: isinstance(v, str) and v != ""),
    ("record_tc", "DF or NDF", lambda v: v in ("DF", "NDF")),
    ("record_start", "time code", lambda v: isinstance(v, str)),
    ("reels", "reels, each with captions (a file name) and tc (DF or NDF)",
     lambda v: isinstance(v, dict) and all(
         isinstance(r, dict) and isinstance(r.get("captions"), str)
         and r.get("tc") in ("DF", "NDF") for r in v.values())),
    ("limits.min_display_frames", "a whole number, 2 or more",
     lambda v: type(v) is int and v >= 2),
    ("limits.late_report_frames", "a whole number, 0 or more",
     lambda v: type(v) is int and v >= 0),
    ("limits.close_gap_frames", "a whole number, 2 or more",
     lambda v: type(v) is int and v >= 2),
    ("limits.keep_fraction", "a number from 0 to 1",
     lambda v: type(v) in (int, float) and 0 <= v <= 1),
    ("out_prefix", "a file name without a folder",
     lambda v: isinstance(v, str) and v != ""
     and "/" not in v and "\\" not in v),
    ("dialogue_channel", "1, 2, 3 or 4 (leave it out for 1)",
     lambda v: type(v) is int and 1 <= v <= 4),
)

# Table 7A. Channel field in the EDL, and the channels it names.
CHANNELS = {
    "V": ("V",), "A": ("1",), "A1": ("1",), "A2": ("2",), "AA": ("1", "2"),
    "A3": ("3",), "A4": ("4",), "B": ("V", "1"), "A/V": ("V", "1"),
    "A1/V": ("V", "1"), "A2/V": ("V", "2"), "AA/V": ("V", "1", "2"),
    "NONE": (),
}

# Table 12A. Both bytes of a word with the top (parity) bit off:
# lowest and highest first byte, lowest and highest second byte, kind.
KINDS = (
    (0x00, 0x00, 0x00, 0x00, "NULL"),
    (0x20, 0x7F, 0x00, 0x00, "TEXT"),
    (0x20, 0x7F, 0x20, 0x7F, "TEXT"),
    (0x00, 0x00, 0x20, 0x7F, "TEXT"),
    (0x14, 0x14, 0x20, 0x20, "RCL"),
    (0x14, 0x14, 0x2E, 0x2E, "ENM"),
    (0x14, 0x14, 0x2C, 0x2C, "EDM"),
    (0x14, 0x14, 0x2F, 0x2F, "EOC"),
    (0x14, 0x14, 0x21, 0x21, "BACKSPACE"),
    (0x14, 0x14, 0x24, 0x24, "ERASE-TO-END"),
    (0x14, 0x14, 0x28, 0x28, "MIDROW"),
    (0x14, 0x14, 0x22, 0x2D, "NOT-POP-ON"),
    (0x11, 0x11, 0x20, 0x2F, "MIDROW"),
    (0x11, 0x11, 0x30, 0x3F, "SPECIAL"),
    (0x12, 0x13, 0x20, 0x3F, "EXTENDED"),
    (0x17, 0x17, 0x21, 0x23, "TAB"),
    (0x17, 0x17, 0x2D, 0x2F, "COLOR"),
    (0x10, 0x10, 0x20, 0x2F, "COLOR"),
    (0x10, 0x10, 0x40, 0x5F, "ROW"),
    (0x11, 0x17, 0x40, 0x7F, "ROW"),
    (0x18, 0x1F, 0x20, 0x7F, "SECOND-CHANNEL"),
    (0x00, 0x7F, 0x00, 0x7F, "UNKNOWN"),
)

# Table 13B. Row a ROW word names: first byte, second byte under 60 / 60 up.
ROWS = {0x11: (1, 2), 0x12: (3, 4), 0x15: (5, 6), 0x16: (7, 8),
        0x17: (9, 10), 0x10: (11, 11), 0x13: (12, 13), 0x14: (14, 15)}

# Tables 24A to 24C. Line 21 characters that are not plain ASCII.
BASIC = {0x2A: "á", 0x5C: "é", 0x5E: "í", 0x5F: "ó", 0x60: "ú",
         0x7B: "ç", 0x7C: "÷", 0x7D: "Ñ", 0x7E: "ñ", 0x7F: "█"}
SPECIAL = "®°½¿™¢£♪à èâêîôû"
EXTENDED = {0x12: "ÁÉÓÚÜü‘¡*'—©℠•“”ÀÂÇÈÊËëÎÏïÔÙùÛ«»",
            0x13: "ÃãÍÌìÒòÕõ{}\\^_|~ÄäÖöß¥¤│ÅåØø┌┐└┘"}

CODES = ("DROP", "TRIM", "LATE", "SHORT", "NOSRC", "MUTE", "NOFIT")

LOG_HEADER = ("SEQ", "REEL", "SRC_CAP", "SRC_IN", "SRC_OUT", "MAPPED_IN",
              "DISP_IN", "DISP_OUT", "SHIFT", "DUR", "STATUS", "TEXT")
EXC_HEADER = ("ITEM", "CODE", "REC_IN", "REC_OUT", "REEL", "SRC_CAP",
              "VALUE", "TEXT", "ACTION")

# Table 25A. ACTION wording, by code and case.
ACTION = {
    "DROP": "Left out of the caption file. {kept} frames of its sound still "
            "play here. Listen. If you can make it out, write a caption that "
            "fits.",
    "NOFIT": "Left out: it could not be sent before this act ends at {end}. "
             "Its words play with no caption. Join them to the caption "
             "before.",
    "TRIM": "Play it with the new sound. Frames cut: {head} at the start, "
            "{middle} in the middle, {tail} at the end. Take out any words "
            "you no longer hear.",
    "MUTE": "The sound is silenced here. Find the word that is missing from "
            "the sound. If the caption still shows it, change the caption to "
            "match.",
    "LATE": "Its words start at {map_in}. It goes up at {disp_in} because "
            "the words take that long to send. Take out {chars} characters, "
            "or join it with the caption before it.",
    "LATE-FIRST": "First caption of the act. Its words start at {map_in}. It "
                  "goes up at {disp_in} because nothing can be sent before "
                  "the act starts. Take out {chars} characters, or pass it "
                  "as it is.",
    "SHORT": "Too quick to read and the next caption is due. Join it with "
             "the caption before or after it.",
    "SHORT-LAST": "It has to be off before this act ends at {end}. Join it "
                  "with the caption before it, or pass it as it is.",
    "NOSRC": "Speech with no captions. Listen from REC_IN to REC_OUT and "
             "write them. Nothing may be sent outside the act, {start} to "
             "{end}.",
}


# ---------------------------------------------------------------- sheet 3

def read_job(path, out_folder):                                     # 3.01
    lines = read_lines(path)                                        # 3.02
    try:
        data = dict(json.loads("\n".join(lines)))
        limits = dict(data.get("limits", {}))
    except (ValueError, TypeError) as err:                          # 3.03
        raise Reject(f"{path}: not a job file in JSON: {err}")      # 3.11
    data.setdefault("dialogue_channel", 1)                          # 3.04
    data.update({f"limits.{key}": limits[key] for key in limits})
    for name, rule, good in JOB_FIELDS:                             # 3.05
        if not good(data.get(name)):                                # 3.06
            raise Reject(f"{path}: field {name} must be {rule}")    # 3.11
    folder = os.path.dirname(os.path.abspath(path))
    out_folder = out_folder or folder                               # 3.07
    if not os.path.isdir(out_folder):                               # 3.08
        raise Reject(f"{out_folder}: output folder not found")      # 3.11
    target = os.path.abspath(
        os.path.join(out_folder, data["out_prefix"] + ".scc"))
    if target in [os.path.abspath(os.path.join(folder, reel["captions"]))
                  for reel in data["reels"].values()]:              # 3.09
        raise Reject(f"{path}: out_prefix would write over the caption file "
                     f"{target}")                                   # 3.11
    start = data["record_start"]
    base = tc_to_frames(start[:8] + ";" + start[9:], "DF", path)    # 3.10
    return Job(path, folder, out_folder, data["job"], data["title"],
               data["version"], data["edl"], data["record_tc"], start,
               data["reels"], data["limits.min_display_frames"],
               data["limits.late_report_frames"],
               data["limits.close_gap_frames"],
               Fraction(str(data["limits.keep_fraction"])),
               data["out_prefix"], str(data["dialogue_channel"]),
               base)                                                # 3.12


# ---------------------------------------------------------------- sheet 4

def read_lines(path):                                               # 4.01
    try:
        with open(path, "rb") as handle:
            raw = handle.read()                                     # 4.02
    except OSError as err:                                          # 4.03
        raise Reject(f"{path}: cannot be read: {err.strerror}")     # 4.07
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:                                      # 4.04
        text = raw.decode("latin-1")                                # 4.05
    return re.split("\r\n|\n|\r", text)                            # 4.06 4.08


# ---------------------------------------------------------------- sheet 5

def tc_to_frames(text, mode, where):                                # 5.01
    form = TC_FORM.fullmatch(text)
    if form is None:                                                # 5.02
        raise Reject(f"{where}: {text} is not a time code")         # 5.09
    hh, mm, ss, ff = (int(form[n]) for n in (1, 2, 3, 5))
    if (form[4] == ";") != (mode == "DF"):                          # 5.03
        raise Reject(f"{where}: {text} is not written as {mode}, which is "
                     "what this reel runs")                         # 5.09
    if hh > 23 or mm > 59 or ss > 59 or ff > 29:                    # 5.04
        raise Reject(f"{where}: time code {text} cannot exist")     # 5.09
    minutes = hh * 60 + mm
    frames = (minutes * 60 + ss) * 30 + ff                          # 5.05
    if mode == "DF":                                                # 5.06
        if ff < 2 and ss == 0 and mm % 10 != 0:                     # 5.07
            raise Reject(f"{where}: time code {text} cannot exist, "
                         "drop-frame skips it")                     # 5.09
        frames -= 2 * (minutes - minutes // 10)                     # 5.08
    return frames                                                   # 5.10


# ---------------------------------------------------------------- sheet 6

def frames_to_tc(frames, mode):                                     # 6.01
    mark = ":"                                                      # 6.02
    if mode == "DF":                                                # 6.03
        tens, rest = divmod(frames, 17982)
        frames += 18 * tens + 2 * (max(rest - 2, 0) // 1798)        # 6.04
        mark = ";"                                                  # 6.04
    return (f"{frames // 108000 % 24:02d}:{frames // 1800 % 60:02d}:"
            f"{frames // 30 % 60:02d}{mark}{frames % 30:02d}")      # 6.05 6.06


# ---------------------------------------------------------------- sheet 7

def read_edl(job):                                                  # 7.01
    path = os.path.join(job.folder, job.edl)
    lines = read_lines(path)                                        # 7.02
    start = tc_to_frames(job.record_start, job.record_tc, job.path)  # 7.03
    events = []
    for count, line in enumerate(lines, 1):                         # 7.04
        where = f"{job.edl} line {count}"
        part = line.split() or [""]
        if part[0].isdigit():                                       # 7.05
            if (len(part) not in (8, 9) or part[2] not in CHANNELS
                    or part[3][0] not in "CDWK"):                   # 7.06
                raise Reject(f"{where}: event cannot be read: {line}")  # 7.15
            mode = "DF" if ";" in part[-4] else "NDF"               # 7.07
            mode = job.reels.get(part[1], {"tc": mode})["tc"]       # 7.07
            src_in = tc_to_frames(part[-4], mode, where)            # 7.08
            src_out = tc_to_frames(part[-3], mode, where)           # 7.08
            rec_in = tc_to_frames(part[-2], job.record_tc, where)   # 7.08
            rec_out = tc_to_frames(part[-1], job.record_tc, where)  # 7.08
            events.append(Event(count, part[0], part[1],
                                CHANNELS[part[2]], src_in, src_out,
                                rec_in - start, rec_out - start))   # 7.09
        elif part[0] == "M2":                                       # 7.10
            if (len(part) != 4
                    or not re.fullmatch(r"-?\d+(\.\d+)?", part[2])):  # 7.11
                raise Reject(f"{where}: speed line cannot be read: "
                             f"{line}")                             # 7.15
            mode = "DF" if ";" in part[3] else "NDF"
            mode = job.reels.get(part[1], {"tc": mode})["tc"]
            speed_in = tc_to_frames(part[3], mode, where)           # 7.12
            owner = None
            for event in events:
                if (event.reel == part[1] and event.src_in == speed_in
                        and event.number == events[-1].number):     # 7.13
                    owner = event
            if owner is None:                                       # 7.13
                raise Reject(f"{where}: speed line matches no event "
                             "above it")                            # 7.15
            owner.speed = Fraction(part[2])                         # 7.14
    return events                                                   # 7.16


# ---------------------------------------------------------------- sheet 8

def check_edl(job, events):                                         # 8.01
    reached = {}                                                    # 8.02
    covered = 0                                                     # 8.02
    for event in sorted(events, key=lambda e: e.rec_in):            # 8.03
        where = f"{job.edl} line {event.line}, event {event.number}"
        source = event.src_out - event.src_in
        record = event.rec_out - event.rec_in
        if source < 0 or record < 0 or event.rec_in < 0:            # 8.04
            raise Reject(f"{where}: runs backward, or starts before the "
                         f"program start {job.record_start}")       # 8.12
        if event.speed is None:                                     # 8.05
            if source != record:                                    # 8.06
                raise Reject(f"{where}: does not add up: {source} source "
                             f"frames, {record} record frames, no speed "
                             "change")                              # 8.12
        elif job.dialogue_channel in event.channels:                # 8.07
            if (event.speed <= 0 or
                    abs(source - record * event.speed / 30) > 1):   # 8.08
                raise Reject(f"{where}: does not add up: {source} source "
                             f"frames, {record} record frames at "
                             f"{float(event.speed)} frames a second")  # 8.12
        for channel in event.channels:
            if event.rec_in < reached.get(channel, 0) and record:   # 8.09
                raise Reject(f"{where}: overlaps the event before it on "
                             f"channel {channel}")                  # 8.12
        if event.rec_in > covered:                                  # 8.10
            raise Reject(f"{where}: {event.rec_in - covered} frames before "
                         "it have no event on any channel")         # 8.12
        for channel in event.channels:
            reached[channel] = max(event.rec_out,
                                   reached.get(channel, 0))         # 8.11
        covered = max(covered, event.rec_out)                       # 8.11
    return covered                                                  # 8.13


# ---------------------------------------------------------------- sheet 9

def find_acts(job, events):                                         # 9.01
    acts = []                                                       # 9.02
    for event in sorted(events, key=lambda e: e.rec_in):            # 9.03
        if event.reel == "BL" or event.rec_in == event.rec_out:     # 9.04
            continue
        if not acts or event.rec_in > acts[-1].end:                 # 9.05
            acts.append(Act(event.rec_in, event.rec_out))           # 9.06
        else:
            acts[-1].end = max(acts[-1].end, event.rec_out)         # 9.07
    if not acts:                                                    # 9.08
        raise Reject(f"{job.edl}: no event with picture or sound")  # 9.09
    return acts                                                     # 9.10


# --------------------------------------------------------------- sheet 10

def read_words(lines, mode, name):                                  # 10.01
    if lines[:1] != [SCC_HEADER]:                                   # 10.02
        raise Reject(f"{name} line 1: not a {SCC_HEADER} file")     # 10.10
    words = []
    free = 0                                                        # 10.03
    for count, line in enumerate(lines[1:], 2):                     # 10.04
        where = f"{name} line {count}"
        if line.strip() == "":                                      # 10.05
            continue
        form = SCC_LINE.fullmatch(line.strip())
        if form is None:                                            # 10.06
            raise Reject(f"{where}: not a time code, a tab and words of "
                         "four hex digits")                         # 10.10
        frame = max(tc_to_frames(form[1], mode, where), free)       # 10.07
        for word in form[2].lower().split():                        # 10.08
            words.append((frame, word, where))                      # 10.08
            frame += 1
        free = frame                                                # 10.08
    return words                                                    # 10.09


# --------------------------------------------------------------- sheet 11

def read_captions(lines, mode, reel, name):                         # 11.01
    words = read_words(lines, mode, name)                           # 11.02
    captions, shown = [], None
    units, erased = [], False
    unit, last = None, None                                         # 11.03
    for frame, word, where in words:                                # 11.04
        kind = code_kind(word)                                      # 11.05
        if kind in ("SECOND-CHANNEL", "NOT-POP-ON", "UNKNOWN"):     # 11.06
            raise Reject(f"{where}: word {word} is damaged, or is not CC1 "
                         "pop-on")                                  # 11.20
        if (kind not in ("TEXT", "NULL")
                and last == (frame - 1, word)):                     # 11.07
            unit[1] = 2                                             # 11.08
            last = None                                             # 11.08
            continue
        unit, last = [word, 1], (frame, word)                       # 11.09
        if kind == "ENM":                                           # 11.10
            units, erased = [], True                                # 11.11
        elif kind in ("EDM", "EOC"):                                # 11.10
            if shown is not None:                                   # 11.12
                shown.out, shown = frame, None                      # 11.13
            if kind == "EOC":                                       # 11.14
                if not erased:                                      # 11.15
                    raise Reject(f"{where}: caption shown without 94ae "
                                 "before it")                       # 11.20
                text = decode_text(units)                           # 11.16
                load, units, erased = units, [], False              # 11.16
                if text != "":                                      # 11.17
                    length = 4 + sum(copies for _, copies in load)
                    shown = Caption(reel, len(captions) + 1, frame, None,
                                    load, length, text)
                    captions.append(shown)                          # 11.18
        elif kind not in ("RCL", "NULL"):                           # 11.10
            units.append(unit)                                      # 11.19
    if shown is not None:                                           # 11.21
        raise Reject(f"{name}: caption {shown.number} is never cleared. Add "
                     "a 942c line where it should go off")          # 11.20
    return captions                                                 # 11.22


# --------------------------------------------------------------- sheet 12

def code_kind(word):                                                # 12.01
    first, second = int(word[:2], 16), int(word[2:], 16)
    if (bin(first).count("1") % 2 == 0
            or bin(second).count("1") % 2 == 0):                    # 12.02
        return "UNKNOWN"                                            # 12.03
    first, second = first & 0x7F, second & 0x7F                     # 12.04
    for low1, high1, low2, high2, kind in KINDS:                    # 12.05
        if low1 <= first <= high1 and low2 <= second <= high2:      # 12.06
            return kind                                             # 12.07


# --------------------------------------------------------------- sheet 13

def decode_text(units):                                             # 13.01
    cells, row, col = {}, 15, 0                                     # 13.02
    for word, _ in units:                                           # 13.03
        first, second = int(word[:2], 16) & 0x7F, int(word[2:], 16) & 0x7F
        kind = code_kind(word)
        put = ""                                                    # 13.04
        if kind == "TEXT":                                          # 13.05
            put = "".join(BASIC.get(byte, chr(byte))
                          for byte in (first, second) if byte)      # 13.06
        elif kind == "SPECIAL":                                     # 13.05
            put = SPECIAL[second - 0x30]                            # 13.07
        elif kind == "EXTENDED":                                    # 13.05
            col = max(col - 1, 0)                                   # 13.08
            put = EXTENDED[first][second - 0x20]                    # 13.08
        elif kind == "MIDROW":                                      # 13.05
            put = " "                                               # 13.09
        elif kind == "ROW":                                         # 13.05
            row = ROWS[first][second >= 0x60]                       # 13.10
            col = (second & 0x0E) * 2 * (second >> 4 & 1)           # 13.10
        elif kind == "TAB":                                         # 13.05
            col = min(col + second - 0x20, 31)                      # 13.11
        elif kind == "BACKSPACE":                                   # 13.05
            col = max(col - 1, 0)                                   # 13.12
            cells[row, col] = " "                                   # 13.12
        elif kind == "ERASE-TO-END":                                # 13.05
            cells.update({(row, n): " " for n in range(col, 32)})   # 13.13
        for letter in put:
            cells[row, col] = letter                                # 13.14
            col = min(col + 1, 31)                                  # 13.14
    rows = []
    for row in range(1, 16):
        text = "".join(cells.get((row, n), " ") for n in range(32)).strip()
        if text != "":                                              # 13.15
            rows.append(text)                                       # 13.15
    return " | ".join(rows)                                         # 13.16


# --------------------------------------------------------------- sheet 14

def map_captions(job, events, acts, captions):                      # 14.01
    found, unscripted, live, heard_to = [], [], 0, None             # 14.02
    for event in sorted(events, key=lambda e: e.rec_in):            # 14.03
        if (job.dialogue_channel not in event.channels
                or event.rec_in == event.rec_out
                or event.reel == "BL"):                             # 14.04
            continue
        live += 1                                                   # 14.05
        act = [a for a in acts if a.start <= event.rec_in][-1]      # 14.05
        silent_from = heard_to                                      # 14.05
        heard_to = event.rec_out                                    # 14.05
        if event.reel not in job.reels:                             # 14.06
            if (unscripted and unscripted[-1][0] == event.reel
                    and unscripted[-1][2] == event.rec_in):         # 14.07
                unscripted[-1][2] = event.rec_out                   # 14.08
            else:
                unscripted.append([event.reel, event.rec_in,
                                   event.rec_out, act])             # 14.09
            continue
        source = event.src_out - event.src_in
        record = event.rec_out - event.rec_in
        for cap in captions[event.reel]:                            # 14.10
            first = max(cap.up, event.src_in)
            after = min(cap.out, event.src_out)                     # 14.11
            if first >= after:                                      # 14.12
                continue
            map_in, map_out = (
                event.rec_in + int(Fraction((at - event.src_in) * record,
                                            source) + Fraction(1, 2))
                for at in (first, after))                           # 14.13
            last = found[-1] if found else None
            if (last and last.cap is cap and last.event == live - 1
                    and last.act is act and first >= last.src_next):  # 14.14
                if event.rec_in > silent_from:                      # 14.15
                    last.mutes.append((silent_from, event.rec_in))  # 14.16
                last.event = live
                last.map_out = map_out
                last.src_next = after
                last.kept += after - first                          # 14.17
            else:
                found.append(Appearance(cap, act, live, map_in, map_out,
                                        first, after, after - first))  # 14.18
    return found, unscripted                                        # 14.19


# --------------------------------------------------------------- sheet 15

def half_rule(job, found):                                          # 15.01
    for app in found:                                               # 15.02
        total = app.cap.out - app.cap.up                            # 15.03
        if app.kept >= job.keep_fraction * total:                   # 15.04
            app.fate = "KEEP"                                       # 15.05
        else:
            app.fate = "DROP"                                       # 15.06
                                                                    # 15.07


# --------------------------------------------------------------- sheet 16

def find_latest(job, chosen):                                       # 16.01
    after = None                                                    # 16.02
    for app in reversed(chosen):                                    # 16.03
        app.latest = app.map_in + job.late_report                   # 16.04
        if after is not None:                                       # 16.05
            app.latest = min(app.latest,
                             after.latest - 2 - after.cap.length)   # 16.06
        after = app                                                 # 16.07
                                                                    # 16.08


# --------------------------------------------------------------- sheet 17

def place_captions(job, act, found):                                # 17.01
    chosen = [app for app in found
              if app.act is act and app.fate == "KEEP"]             # 17.02
    find_latest(job, chosen)                                        # 17.03
    before = Appearance(None, act, 0, act.start, act.start, 0, 0, 0)  # 17.04
    wanted = free = act.start                                       # 17.04
    sends = []                                                      # 17.04
    for app in chosen:                                              # 17.05
        up = max(app.map_in, free + app.cap.length)                 # 17.06
        up = max(up, min(wanted, app.latest))                       # 17.07
        if up > act.end - 4:                                        # 17.08
            app.fate, app.disp_in = "NOFIT", up                     # 17.09
            continue
        start = None
        if up - wanted >= job.close_gap:                            # 17.10
            lines, start = lay_load(app.cap, up, wanted)            # 17.11
            before.disp_out = wanted                                # 17.11
        if start is None or start < free:                           # 17.12
            lines, start = lay_load(app.cap, up, None)              # 17.13
            before.disp_out = up                                    # 17.13
        sends.extend(lines)                                         # 17.14
        app.disp_in = up                                            # 17.14
        app.first_in_act = before.cap is None                       # 17.14
        wanted = max(app.map_out, up + job.min_display)             # 17.15
        free = up + 2                                               # 17.15
        before = app                                                # 17.15
    before.disp_out = min(wanted, act.end - 2)                      # 17.16
    before.last_in_act = True                                       # 17.16
    sends.append((before.disp_out, ["942c", "942c"]))               # 17.16
    return sends                                                    # 17.17


# --------------------------------------------------------------- sheet 18

def lay_load(cap, up, clear):                                       # 18.01
    units = [["9420", 2], ["94ae", 2]] + cap.units + [["942f", 2]]  # 18.02
    line, start, lines = [], up + 2, []                             # 18.02
    for word, copies in reversed(units):                            # 18.03
        if clear is not None and start - copies < clear + 2:        # 18.04
            line = (["942c", "942c"]
                    + ["8080"] * (start - clear - 2) + line)        # 18.05
            start, clear = clear, None                              # 18.05
        line = [word] * copies + line                               # 18.06
        start -= copies                                             # 18.06
    if clear is not None:                                           # 18.07
        lines.append((clear, ["942c", "942c"]))                     # 18.08
    lines.append((start, line))                                     # 18.09
    return lines, start                                             # 18.10


# --------------------------------------------------------------- sheet 19

def build_scc(job, sends):                                          # 19.01
    text = SCC_HEADER + "\r\n"                                      # 19.02
    for frame, words in sends:                                      # 19.03
        text += ("\r\n" + frames_to_tc(job.base + frame, "DF") + "\t"
                 + " ".join(words) + "\r\n")                        # 19.04
    return text                                                     # 19.05


# --------------------------------------------------------------- sheet 20

def check_output(job, acts, found, scc):                            # 20.01
    name = job.out_prefix + ".scc"
    lines = scc.splitlines()
    try:
        back = read_captions(lines, "DF", "", name)                 # 20.02
    except Reject as err:                                           # 20.03
        raise Fault(f"the caption file does not read back: {err}")  # 20.10
    shown = [app for app in found if app.fate == "KEEP"]            # 20.04
    if ([(c.up - job.base, c.out - job.base, c.units) for c in back]
            != [(a.disp_in, a.disp_out, a.cap.units) for a in shown]):  # 20.05
        raise Fault("the caption file and the log do not agree")    # 20.10
    for app in shown:                                               # 20.06
        if app.disp_in < app.map_in or app.disp_out > app.act.end - 2:  # 20.07
            raise Fault(f"{app.cap.reel} caption {app.cap.number} is early, "
                        "or runs out of its act")                   # 20.10
    for frame, _, where in read_words(lines, "DF", name):           # 20.08
        at = frame - job.base
        if not any(act.start <= at < act.end for act in acts):      # 20.09
            raise Fault(f"{where}: sent outside an act")            # 20.10
                                                                    # 20.11


# --------------------------------------------------------------- sheet 21

def list_exceptions(job, found, unscripted):                        # 21.01
    rows = []                                                       # 21.02
    for app in found:                                               # 21.03
        total = app.cap.out - app.cap.up
        shift = app.disp_in - app.map_in
        shown = app.disp_out - app.disp_in
        facts = {
            "kept": f"{app.kept} of {total}",
            "head": app.src_first - app.cap.up,
            "tail": app.cap.out - app.src_next,
            "middle": app.src_next - app.src_first - app.kept,
            "chars": 2 * (shift - job.late_report),
            "map_in": frames_to_tc(job.base + app.map_in, "DF"),
            "disp_in": frames_to_tc(job.base + app.disp_in, "DF"),
            "end": frames_to_tc(job.base + app.act.end, "DF"),
        }                                                           # 21.04
        items = []                                                  # 21.04
        if app.fate != "KEEP":                                      # 21.05
            room = app.disp_in - (app.act.end - 4)
            value = {"DROP": f"{app.kept} of {total} frames survive",
                     "NOFIT": f"{room} frames short of room"}[app.fate]
            items.append((app.fate, app.fate, app.map_in, app.map_out,
                          value))                                   # 21.06
        else:
            if app.kept < total:                                    # 21.07
                items.append(("TRIM", "TRIM", app.map_in, app.disp_out,
                              f"{app.kept} of {total} frames kept"))  # 21.08
            for start, end in app.mutes:                            # 21.09
                items.append(("MUTE", "MUTE", start, end,
                              f"{end - start} frames silenced"))    # 21.10
            if shift > job.late_report:                             # 21.11
                case = "LATE-FIRST" if app.first_in_act else "LATE"  # 21.12
                items.append(("LATE", case, app.map_in, app.disp_out,
                              f"{shift} frames late"))              # 21.12
            if shown < job.min_display:                             # 21.13
                case = "SHORT-LAST" if app.last_in_act else "SHORT"  # 21.14
                items.append(("SHORT", case, app.map_in, app.disp_out,
                              f"{shown} frames on screen, "
                              f"{job.min_display} needed"))         # 21.14
        app.status = "+".join(dict.fromkeys(i[0] for i in items)) or "OK"
        for code, case, start, end, value in items:
            rows.append([start, code, end, app.cap.reel, app.cap.number,
                         value, app.cap.text,
                         ACTION[case].format(**facts)])             # 21.15
    for reel, start, end, act in unscripted:                        # 21.16
        rows.append([start, "NOSRC", end, reel, "",
                     f"{end - start} frames of speech", "",
                     ACTION["NOSRC"].format(
                         start=frames_to_tc(job.base + act.start, "DF"),
                         end=frames_to_tc(job.base + act.end, "DF"))])  # 21.17
    rows.sort(key=lambda row: row[0])                               # 21.18
    return rows                                                     # 21.19


# --------------------------------------------------------------- sheet 22

def write_files(job, acts, captions, found, rows, scc, length):     # 22.01
    log = [LOG_HEADER]
    for app in found:                                               # 22.02

… (the rest is in the original file)
```

## capconform\_charts.pdf

[Open the file](output/capconform_charts.pdf) · PDF, 181 KB

```
--- page 1 of 25 ---
System chart
What goes in, what the program does with it, and what comes out. Run from the command line on a caption operations workstation, one job file at a time.
Yes
No
Job file
Names everything else, and holds the
limits
1.01
Edit list for the new version
From the post house
1.02
Caption files for the original
One for each reel we captioned
1.03
Read all three. Check that every time code can exist and every
edit adds up
1.04
Is the input good?
1.05
Find the frame each caption goes up and the frame it goes off in
the original
1.06
Follow the dialogue sound through the edit list. Find every place
each caption lands in the new version, and any speech we have
no captions for
1.07
Leave out a caption where less than half of its time survived
1.08
Time the rest for broadcast. Never early. Up for 30 frames
where there is room. No short gaps. Each act complete in itself,
with nothing on screen in a break
1.09
Read the new caption file back and check it against the log
1.10
List everything a captioner must look at, in program order. Write
the files
1.11
Message on the screen: which file,
which line, what is wrong. No files
are written
1.12
New caption file
<prefix>.scc
1.13
Caption log, where every caption
went
<prefix>_log.csv
1.14
Exceptions list
<prefix>_exceptions.csv
1.15
Run summary, control totals
<prefix>_summary.txt
1.16
Return codes
Return code
What it means to operations
0
Clean. Nothing for a person to look at
4
Finished. The exceptions list has items to work
8
Input rejected. Read the message, fix the file it names, run it again. Nothing was
written
12
Program fault. Call the software group
How the set is arranged
Sheets in this set
1 System chart.  2 Mainline.  3 to 22 One sheet for each routine. 
23 Records.  24 Line 21 characters.  25 Wording of the outputs
Read 23 first if you are going to write code from these sheets.
To the captioners, who correct it from
the exceptions list. Then the decoder
check, then the stations
For operations: to trace any caption
back to its place in the original
To the captioners. They work down it
with the new picture open
For operations and the job folder
Program
CAPCONFORM
Routine
System chart
Sheet
1 of 25
Drawn
Date
13 Feb 2026

--- page 2 of 25 ---
Mainline: main
Takes: the job file name, and an output folder if one is given. Gives back: the return code. A routine that finds bad input goes straight to 2.21 from wherever it is. Anything
that goes wrong in the program itself goes to 2.22.
Yes
Yes
No, all read
Yes
No, all done
No
No
Yes
START capconform.py
2.01
One or two arguments on the command line?
2.02
read_job (sheet 3)
job file name, output folder → job
2.03
read_edl (sheet 7)
job → events
2.04
check_edl (sheet 8)
job, events → program length
2.05
find_acts (sheet 9)
job, events → acts
2.06
Another reel in the job file? (in job file order)
2.07
read_lines (sheet 4)
caption file of the reel → lines
2.08
read_captions (sheet 11)
lines, tc, reel → captions of that reel
2.09
map_captions (sheet 14)
events, acts, captions → appearances, unscripted
2.10
half_rule (sheet 15)
marks each appearance KEEP or DROP
2.11
Another act?
2.12
place_captions (sheet 17)
act, appearances → lines to send. Add them to the lines
so far
2.13
build_scc (sheet 19)
lines to send → caption file text
2.14
check_output (sheet 20)
reads the text back, stops if it and the log differ
2.15
list_exceptions (sheet 21)
appearances, unscripted → exception rows
2.16
write_files (sheet 22)
log, exceptions, summary, caption file
2.17
Any exception rows?
2.18
Return code = 0
Clean
2.19
Return code = 4
For a person
2.20
STOP
Return code to the command line
2.23
REJECT. Print the message to the
error stream. Write no file. Return
code = 8
2.21
FAULT. Print the
message and the trace.
Return code = 12
2.22
R
A
A
R
2A
2A
Z
Z
Z
Table 2A
Where 2.21 and 2.22 are entered from (sheet and box)
2.21: from 2.02, 3.11, 4.07, 5.09, 7.15, 8.12, 9.09, 10.10 and 11.20. All
of them happen before 2.13, so nothing has been written.
2.22: from 20.10, and from any error Python raises that no sheet
mentions, for example a full disk in 2.17.
The messages start "CAPCONFORM rejected the input. " and
"CAPCONFORM program fault. ".
Ends of files: the edit list ends at 7.04, a caption file at 10.04 and 11.04.
Program
CAPCONFORM
Routine
main
Sheet
2 of 25
Drawn
Date
13 Feb 2026

--- page 3 of 25 ---
read_job
Takes: path of the job file, output folder or nothing. Gives back: the job record (sheet 23). Finds every fault in the job file before any other file is opened.
Yes
Yes
Yes
No
Yes
No
No
No
No
Yes
ENTER read_job
3.01
read_lines (sheet 4)
job file → its lines
3.02
Is the text one JSON object,
and "limits" in it an object too?
3.03
If the file has no dialogue_channel field, put one in
with the value 1
3.04
Another field in Table 3A?
3.05
Does the field meet the rule in
Table 3A? A missing field does not
3.06
folder = the folder the job file is in
out_folder = the second argument, or folder if there
was none
3.07
Is there a folder at out_folder?
3.08
Would
<out_folder>/<out_prefix>.scc be
one of the caption files named
under reels?
3.09
tc_to_frames (sheet 5)
record_start with its last mark changed to ; read as
DF → base
3.10
EXIT, give back the job record
3.12
REJECT with the message in Table 3B for the test
that failed
3.11
R
R
R
R
R
2.21
Table 3A. Job file fields
Field
Must be
job
text
title
text
version
text
edl
a file name
record_tc
DF or NDF
record_start
time code
reels
reels, each with captions (a file name) and
tc (DF or NDF)
limits.min_display_frames
a whole number, 2 or more
limits.late_report_frames
a whole number, 0 or more
limits.close_gap_frames
a whole number, 2 or more
limits.keep_fraction
a number from 0 to 1
out_prefix
a file name without a folder
dialogue_channel
1, 2, 3 or 4 (leave it out for 1)
Table 3B. Messages
From
Message (the program puts "CAPCONFORM rejected the input. "
in front)
3.03
<path>: not a job file in JSON: <reason>
3.06
<path>: field <field> must be <rule>
3.08
<out_folder>: output folder not found
3.09
<path>: out_prefix would write over the caption file <file>
limits.x means field x inside "limits". base is the drop-frame number of program
frame 0. Every output time code is base + program frame, written as DF. The
DF time codes in the outputs need this even if the record time code is NDF.
Program
CAPCONFORM
Routine
read_job
Sheet
3 of 25
Drawn
Date
13 Feb 2026

--- page 4 of 25 ---
read_lines
Takes: the path of a text file. Gives back: its lines, without line ends. Used for the job file, the edit list and the caption files.
Yes
Yes
No
No
ENTER read_lines
4.01
Read the whole file as bytes
4.02
Could the file be opened and read?
4.03
Do the bytes read as UTF-8 text?
4.04
Leave off the UTF-8 byte order mark if there is one.
Split the text into lines at CR LF, LF or CR
4.06
EXIT, give back the lines
4.08
Read the bytes as Latin-1
4.05
REJECT: <path>: cannot be read: <reason from
the system>
4.07
R
R
2.21
Program
CAPCONFORM
Routine
read_lines
Sheet
4 of 25
Drawn
Date
13 Feb 2026

--- page 5 of 25 ---
tc_to_frames
Takes: a time code as text, the mode it should be in (DF or NDF), and where it was found (file and line, for the message). Gives back: a whole number of frames from
00:00:00:00.
Yes
Yes
No
Yes
No
No
No
No
Yes
Yes
ENTER tc_to_frames
5.01
Is it written 00:00:00:00 or
00:00:00;00, two digits in each
place and nothing else?
5.02
Does the last mark fit the
mode? ; for DF, : for NDF
5.03
Hours over 23, minutes over 59,
seconds over 59, or frames over 29?
5.04
minutes = hours x 60 + minutes part
frames = (minutes x 60 + seconds) x 30 + frames part
5.05
Is the mode DF?
5.06
Frames part 00 or 01, seconds 00,
and minutes part not a multiple of 10?
5.07
Take 2 x (minutes - minutes ÷ 10) from frames. Drop
the remainder in ÷
5.08
EXIT, give back frames
5.10
REJECT with the message in Table 5A for the test
that failed
5.09
R
R
R
R
R
2.21
Table 5A. Messages
From
Message
5.02
<where>: <text> is not a time code
5.03
<where>: <text> is not written as <mode>, which is what this
reel runs
5.04
<where>: time code <text> cannot exist
5.07
<where>: time code <text> cannot exist, drop-frame skips it
Table 5B. Worked values
Time code
Mode
Frames
01:00:00:00
NDF
108000
01:00:00;00
DF
107892
01:03:49;09
DF
114765
01:10:00;00
DF
125874
01:01:00;01
DF
REJECT at 5.07
01:03:49:09
DF
REJECT at 5.03
Program
CAPCONFORM
Routine
tc_to_frames
Sheet
5 of 25
Drawn
Date
13 Feb 2026

--- page 6 of 25 ---
frames_to_tc
Takes: a whole number of frames from 00:00:00:00, and a mode (DF or NDF). Gives back: the time code as text.
Yes
No
ENTER frames_to_tc
6.01
mark = :
6.02
Is the mode DF?
6.03
tens = frames ÷ 17982, rest = what is left over
Add 18 x tens to frames
Add 2 x ((rest - 2) ÷ 1798) to frames. Take rest - 2 as 0 if it is
below 0
mark = ;
6.04
hours = frames ÷ 108000, what is left over 24
minutes = frames ÷ 1800, left over 60
seconds = frames ÷ 30, left over 60
frames part = frames, left over 30
Write each as two digits: hh:mm:ss, mark, ff
6.05
EXIT, give back the text
6.06
Table 6A. Worked values
Frames
Mode
Time code
108000
NDF
01:00:00:00
107892
DF
01:00:00;00
1799
DF
00:00:59;29
1800
DF
00:01:00;02
17982
DF
00:10:00;00
33804
DF
00:18:47;28
÷ drops the remainder. "Left over n" is the remainder after dividing by n.
Program
CAPCONFORM
Routine
frames_to_tc
Sheet
6 of 25
Drawn
Date
13 Feb 2026

--- page 7 of 25 ---
read_edl
Takes: the job record. Gives back: the events, in the order of the list, with source places in source frames and record places in program frames. Title, FCM, comment and
blank lines are not used.
Yes
Yes
Yes
No, end of list
No
No
Yes
Yes
Yes
No
No
No
ENTER read_edl
7.01
read_lines (sheet 4)
<folder>/<edl> → its lines
7.02
tc_to_frames (sheet 5)
record_start, record_tc → start
7.03
Another line in the edit list?
7.04
Is the first item on the line all digits?
7.05
Are there 8 or 9 items, item 3 in Table
7A, and item 4 starting C, D, W or K?
7.06
Mode of the reel (item 2) = its tc in the job file. If the
reel is not there: DF if its first time code has a ; and
NDF if not
7.07
tc_to_frames (sheet 5), four times
Last four items. Source in and source out in the
mode of the reel, record in and record out in
record_tc
7.08
Add an event: line number, event number, reel,
channels from Table 7A, source in and out, record in
and out less start, no speed
7.09
EXIT, give back the events
7.16
Is the first item M2?
7.10
Are there 4 items, and is
item 3 a number, with or
without a minus sign?
7.11
tc_to_frames (sheet 5)
Item 4, mode as in 7.07 → speed in
7.12
Is there an event line
with the same event number as the
last one read, the reel in item 2, and
source in = speed in?
7.13
speed of the last such event line = item 3, in frames a
second
7.14
REJECT with the message in Table 7B for the test
that failed
7.15
B
R
B
L
L
L
R
R
R
2.21
Table 7B. Messages
From
Message. <where> is <edl> line <line number>
7.06
<where>: event cannot be read: <line>
7.11
<where>: speed line cannot be read: <line>
7.13
<where>: speed line matches no event above it
Table 7A. Channels. V is picture, 1 to 4 are sound
Item 3
Channels
Item 3
Channels
V
V
B
V, 1
A
1
A/V
V, 1
A1
1
A1/V
V, 1
A2
2
A2/V
V, 2
AA
1, 2
AA/V
V, 1, 2
A3
3
NONE
none
A4
4
Items are the parts of a line between spaces. A dissolve or wipe is read like any other
event, so the incoming clip cuts in at its record in.
Program
CAPCONFORM
Routine
read_edl
Sheet
7 of 25
Drawn
Date
13 Feb 2026

--- page 8 of 25 ---
check_edl
Takes: the job record, the events. Gives back: the program length in frames. Stops the run on the first event that does not add up.
Yes
No
No
Yes
No
No
No
Yes
Yes
Yes
No
No
Yes
No
Yes
Yes
ENTER check_edl
8.01
covered = 0. reached = 0 for every channel
8.02
Another event? Take them by
record in, ties in the order of the list
8.03
Source out before source in, record out
before record in, or record in below 0?
8.04
Does the event have a speed?
8.05
Source frames (out - in) =
record frames (out - in)?
8.06
Record frames over 0, and record in
below reached on any of its channels?
8.09
Is record in over covered?
8.10
For each of its channels, reached = the larger of
reached and record out. covered = the larger of
covered and record out
8.11
EXIT, give back covered as the program length
8.13
Is the event on the dialogue channel?
8.07
Speed over 0, and source
frames within 1 of record
frames x speed ÷ 30?
8.08
REJECT with the message in Table 8A for the test
that failed
8.12
S
S
T
T
T
R
R
R
R
R
R
2.21
Table 8A. Messages
From
Message. <where> is <edl> line <line>, event <number>
8.04
<where>: runs backward, or starts before the program start
<record_start>
8.06
<where>: does not add up: <n> source frames, <n> record
frames, no speed change
8.08
<where>: does not add up: <n> source frames, <n> record
frames at <speed> frames a second
8.09
<where>: overlaps the event before it on channel <channel>
8.10
<where>: <n> frames before it have no event on any channel
The ÷ in 8.08 is exact. A speed on an event that does not carry
dialogue (a picture freeze, say) cannot move a caption, so it is not
tested.
Program
CAPCONFORM
Routine
check_edl
Sheet
8 of 25
Drawn
Date
13 Feb 2026

--- page 9 of 25 ---
find_acts
Takes: the job record, the events. Gives back: the acts, each with its first frame and its end, in program frames. What lies between two acts is a commercial slug: black
(reel BL) on every channel.
Yes
No
Yes
Yes
No
No
Yes
No
ENTER find_acts
9.01
No acts yet
9.02
Another event? Take them by record in
9.03
Is the reel BL, or record in = record out?
9.04
No act yet, or record in over
the end of the last act?
9.05
Start an act: start = record in, end = record out
9.06
Is there at least one act?
9.08
EXIT, give back the acts
9.10
End of the last act = the larger of its end and
record out
9.07
REJECT: <edl>: no event with picture or sound
9.09
L
L
N
N
R
R
2.21
Silence on the dialogue channel alone is not a slug. Nor is black picture with sound under it. An event on any channel from
any reel but BL keeps the act going. The program never looks for a slug of a particular length.
Program
CAPCONFORM
Routine
find_acts
Sheet
9 of 25
Drawn
Date
13 Feb 2026

--- page 10 of 25 ---
read_words
Takes: the lines of a caption file, its mode (DF or NDF), its name. Gives back: every word in the file with the frame it is sent on and where it was found. One word of two
bytes goes out on each frame.
Yes
Yes
No
Yes
Yes
No, end of file
No
No
ENTER read_words
10.01
Is line 1 exactly "Scenarist_SCC V1.0"?
10.02
free = 0
10.03
Another line, from line 2 on?
10.04
Is the line blank?
10.05
Is it a time code, one tab,
then words of four hex digits
with one space between?
10.06
tc_to_frames (sheet 5)
frame = its frames, or free if that is larger
10.07
Give the first word on the line this frame, and each
word after it the next frame. Put them in small letters.
free = the frame after the last word
10.08
EXIT, give back the words
10.09
REJECT with the message in Table 10A for the test
that failed
10.10
R
R
R
2.21
Table 10A. Messages
From
Message. <where> is <name> line <line number>
10.02
<name> line 1: not a Scenarist_SCC V1.0 file
10.06
<where>: not a time code, a tab and words of four hex digits
free is for files where a line starts before the last one has finished going
out. An encoder holds the new line until the old one is done, so the
frames here do the same.
Program
CAPCONFORM
Routine
read_words
Sheet
10 of 25
Drawn
Date
13 Feb 2026

--- page 11 of 25 ---
read_captions
Takes: the lines of a caption file, its mode, the reel, its name. Gives back: the captions, in the order they go up, each with the frame the viewer sees it go up and the frame
it is gone. Follows what a decoder does: the words load out of sight, 942f shows them, 942c or the next 942f takes them off.
Yes
No
No
EDM or EOC
Yes
Yes
Yes
ENM
Any other
RCL or NULL
No
No
Yes
No
Yes
Yes
No
No, end of file
No
Yes
ENTER read_captions
11.01
read_words (sheet 10)
lines, mode, name → words with frames
11.02
No captions. Nothing on screen. Load empty. erased =
no
11.03
Another word?
11.04
code_kind (sheet 12)
word → kind
11.05
Kind SECOND-CHANNEL,
NOT-POP-ON or UNKNOWN?
11.06
Kind not TEXT or NULL, same word
as the one before, sent on the next frame,
and that one was not itself a repeat?
11.07
Start a unit: this word, 1 copy
11.09
Which kind?
11.10
Is a caption on screen?
11.12
Its out = this frame. Nothing on screen
11.13
Is the kind EOC?
11.14
erased = yes?
11.15
The unit before has 2 copies. Do nothing else
11.08
ENM: empty the load. erased = yes
11.11
Any other kind: add the unit to the load
11.19
decode_text (sheet 13)
load → text. Then set the load aside, start an empty
one, erased = no
11.16
Does the text have any characters?
11.17
Add a caption: reel, number (count so far + 1), up = this
frame, units = the load set aside, length = 4 + all copies
in it, text. It is on screen
11.18
Is a caption still on screen?
11.21
EXIT, give back the captions
11.22
REJECT with the message in Table 11A for the
test that failed
11.20
L
L
L
L
L
R
R
L
L
L
E
E
R
R
2.21
Table 11A. Messages
From
Message. <where> is <name> line <line number>
11.06
<where>: word <word> is damaged, or is not CC1 pop-on
11.15
<where>: caption shown without 94ae before it
11.21
<name>: caption <number> is never cleared. Add a 942c line where it should go off
At 11.17 No, that 942f only takes off what was up. No caption is counted.
The length of a caption counts 9420 9420 94ae 94ae and every word of the
load, with both copies of a doubled code.
Program
CAPCONFORM
Routine
read_captions
Sheet
11 of 25
Drawn
Date
13 Feb 2026

--- page 12 of 25 ---
code_kind
Takes: one word, four hex digits. Gives back: what kind of word it is.
No
Yes
No
Yes
ENTER code_kind
12.01
Does either byte have an even number of 1 bits?
12.02
Turn off the top bit of both bytes
12.04
Take the next row of Table 12A, from the top
12.05
Is the first byte inside the
first range, and the second
byte inside the second?
12.06
EXIT, give back the kind in that row
12.07
EXIT, give back UNKNOWN
12.03
U
U
Table 12A. Kinds of word, in hex, top bit off. The first row that fits is the one
First byte
Second byte
Kind
What it is
00
00
NULL
Filler, does nothing
20 to 7F
00
TEXT
One or two characters
20 to 7F
20 to 7F
TEXT
One or two characters
00
20 to 7F
TEXT
One or two characters
14
20
RCL
Load out of sight (9420)
14
2E
ENM
Erase what is loaded (94ae)
14
2C
EDM
Clear the screen (942c)
14
2F
EOC
Show the caption (942f)
14
21
BACKSPACE
Back one, erase
14
24
ERASE-TO-END
Erase to end of row
14
28
MIDROW
Italics, color or flash from here on
14
22 to 2D
NOT-POP-ON
Roll-up, paint-on and text mode
11
20 to 2F
MIDROW
Italics, color or flash from here on
11
30 to 3F
SPECIAL
One character, Table 24B
12 to 13
20 to 3F
EXTENDED
One character, Table 24C
17
21 to 23
TAB
1 to 3 columns right
17
2D to 2F
COLOR
Background or black text
10
20 to 2F
COLOR
Background or black text
10
40 to 5F
ROW
Row, indent and style
11 to 17
40 to 7F
ROW
Row, indent and style
18 to 1F
20 to 7F
SECOND-CHANNEL
CC2, CC4 or text 2
00 to 7F
00 to 7F
UNKNOWN
Anything left
Every byte in a line 21 file carries a check bit that makes its number of 1 bits odd. A byte with
an even number is damaged, and a decoder would throw it away.
Program
CAPCONFORM
Routine
code_kind
Sheet
12 of 25
Drawn
Date
13 Feb 2026

--- page 13 of 25 ---
decode_text
Takes: the units of one caption. Gives back: the caption as the viewer reads it, rows joined with space, vertical bar, space. Used for the TEXT columns and to tell an empty
load. It never changes what is sent.
Yes
No
ENTER decode_text
13.01
Screen of 15 rows and 32 columns (0 to 31), all blank.
Cursor at row 15, column 0
13.02
Another unit? A doubled code
is one unit and is obeyed once
13.03
code_kind (sheet 12)
word → kind. Nothing to put yet
13.04
Find the kind in Table 13A and do what that row says.
Boxes 13.06 to 13.13 are the rows of the table
13.05
Put each character, if there are any, at the cursor and
move the cursor one column right. It stops at column
31
13.14
Go down the rows, 1 to 15. Take the blanks off both
ends of each. Leave out a row with nothing in it. Join
the rest with " | "
13.15
EXIT, give back the text
13.16
Table 13A. Decision table for 13.05
Box
Kind
What to do. Bytes are with the top bit off
13.06
TEXT
Put both bytes as characters. Skip a byte of 00. A byte in
Table 24A is that character, any other is plain ASCII
13.07
SPECIAL
Put the character in Table 24B for the second byte
13.08
EXTENDED
Move the cursor back one column, not below 0. Put the
character in Table 24C. It replaces the plain letter sent before
it
13.09
MIDROW
Put one blank
13.10
ROW
Row from Table 13B. Column = 4 x (bits 1 to 3 of the second
byte) if its bit 4 is on, or 0 if it is off. Bit 0 is the lowest
13.11
TAB
Move the cursor right by the second byte less 20 hex, not past
31
13.12
BACKSPACE
Move the cursor back one column, not below 0. Blank that
column
13.13
ERASE-TO-END
Blank the row from the cursor to column 31
COLOR
Nothing
Table 13B. Row numbers (bytes in hex)
First byte
Second under 60
Second 60 and up
10
11
11
11
1
2
12
3
4
13
12
13
14
14
15
15
5
6
16
7
8
17
9
10
Worked example
9470 9470 97a1 97a1 e36b  →  row 15, column 0, then tab 1: "ck" starts in column 1
cf80 92a2 92a2 f261 ec65  →  O, replaced by Ó, then rale: "Órale"
Program
CAPCONFORM
Routine
decode_text
Sheet
13 of 25
Drawn
Date
13 Feb 2026

--- page 14 of 25 ---
map_captions
Takes: the job record, events, acts, captions of each reel. Gives back: every appearance of a caption in the new version, in program order (spec 4.3), and the unscripted
stretches (spec 4.10). Captions follow the sound on the dialogue channel, not the picture.
Yes
No
Yes
Yes
No
Yes
Yes
Yes
Yes
No
No
No
No
Yes
No
No
ENTER map_captions
14.01
No appearances, no unscripted stretches. live = 0
14.02
Another event? Take them by record in
14.03
Not on the dialogue channel, or
record in = record out, or reel BL?
14.04
live + 1. act = the last act that starts at or before record
in. silent_from = heard_to. heard_to = record out
14.05
Is the reel in the job file?
14.06
Another caption on this reel?
14.10
first = the larger of the caption's up and source in
after = the smaller of its out and source out
14.11
first = after or over it? (none of
the caption is in this event)
14.12
map_in and map_out: move first and after by the formula
on the right
14.13
Is the last appearance
added the same caption, from live event
number live - 1, in the same act, and is first
at or past its src_next?
14.14
Is record in over silent_from?
(black between the two events)
14.15
Add a mute to that appearance: silent_from to record in
14.16
Same appearance goes on. Its event = live, map_out =
map_out, src_next = after. Add after - first to its kept
14.17
EXIT, give back appearances and unscripted stretches
14.19
Does the last unscripted stretch
have this reel, and end at record in?
14.07
Its end = record out
14.08
Add a stretch: reel, record in,
record out, act
14.09
Add an appearance: caption, act, event = live, map_in,
map_out, src_first = first, src_next = after, kept = after
- first
14.18
L
L
N
N
L
L
C
C
Formula for 14.13
record in + (x - source in) x record frames ÷ source frames, to the nearest frame, a
half goes up. x is first for map_in and after for map_out. With no speed change the
two lengths are equal, so this is record in + x - source in.
Why 14.14 joins pieces
One caption can be cut into pieces by a join in the sound. The pieces are one
caption on screen, so they are counted together for the half rule and shown once. If
the source goes back (material used twice in a row) or a slug comes between, it is
a new appearance.
Black on the dialogue channel inside a caption is a silenced word. It becomes a
MUTE exception.
Program
CAPCONFORM
Routine
map_captions
Sheet
14 of 25
Drawn
Date
13 Feb 2026

--- page 15 of 25 ---
half_rule
Takes: the job record, the appearances. Marks each one KEEP or DROP (spec 4.4). Gives nothing back.
Yes
Yes
No
No
ENTER half_rule
15.01
Another appearance?
15.02
total = out - up of its caption, in source frames
15.03
Is kept at or over keep_fraction x total?
15.04
fate = KEEP
15.05
EXIT
15.07
fate = DROP
15.06
D
D
L
L
The product is exact: 0.5 in the job file is one half, with no rounding. Exactly half is kept. Frames are source frames, so a
speed change alone loses nothing. Example: 18 of 36 frames is KEEP, 17 of 36 is DROP.
Program
CAPCONFORM
Routine
half_rule
Sheet
15 of 25
Drawn
Date
13 Feb 2026

--- page 16 of 25 ---
find_latest
Takes: the job record, the kept appearances of one act in program order. Gives each one latest: the last frame it can go up without it, or any caption after it in the act, being
more than late_report frames late.
Yes
Yes
No
No
ENTER find_latest
16.01
No caption after
16.02
Another appearance? Start from
the last one and work back
16.03
latest = map_in + late_report
16.04
Is there a caption after it?
16.05
latest = the smaller of latest and
(latest of the caption after - 2 - length of the caption
after)
16.06
This one is now the caption after
16.07
EXIT
16.08
Why it is needed. 17.07 may hold a caption back a few frames so the
one before it gets its full time. Held back, it finishes sending later, and
the next one starts sending later. latest is how far that can go before
something down the line turns LATE.
The 2 is the two frames that carry 942f 942f. length is in frames, one
word to a frame. latest can come out before map_in. That means a later
caption will be late whatever is done, and 17.07 then holds nothing
back.
Program
CAPCONFORM
Routine
find_latest
Sheet
16 of 25
Drawn
Date
13 Feb 2026

--- page 17 of 25 ---
place_captions
Takes: the job record, one act, all the appearances. Sets disp_in and disp_out of each kept appearance in the act. Gives back: the lines to send for the act. Spec 4.5 to 4.8
and open item 1 are settled here, in the order shown in Table 17A.
Yes
No
Yes
Yes
No
No
No
Yes
ENTER place_captions
17.01
chosen = the appearances in this act with fate KEEP, in
program order
17.02
find_latest (sheet 16)
chosen → latest for each
17.03
before = a stand-in for whatever the break left on screen.
wanted = act start. free = act start. No lines
17.04
Another appearance in chosen?
17.05
up = the larger of map_in and free + length
(never early, and not before all its words are sent)
17.06
hold_back = the smaller of wanted and latest
up = the larger of up and hold_back
17.07
Is up over act end - 4? (no room
to show it and clear it)
17.08
Is up - wanted at or over close_gap frames?
17.10
lay_load (sheet 18)
caption, up, clear = wanted → lines, start
disp_out of before = wanted
17.11
Was no load laid at 17.11, or is its start before free?
17.12
lay_load (sheet 18)
caption, up, no clear → lines, start
disp_out of before = up. It is held until replaced
17.13
Add the lines to the lines to send. disp_in = up. First in
act = yes if before is the stand-in
17.14
wanted = the larger of map_out and up + min_display
free = up + 2
before = this appearance
17.15
disp_out of before = the smaller of wanted and act end - 2.
Last in act = yes. Send a line 942c 942c at that frame
17.16
EXIT, give back the lines to send
17.17
fate = NOFIT. disp_in = up, for the
exception. It is not sent
17.09
N
N
L
L
Table 17A. Which rule gives way first (open item 1). Lower gives way to higher
Rule
When it gives way
1
Never early (4.5). Nothing
in a slug or past the end
(4.8). Words as set (4.9)
Never
2
Up no more than
late_report frames late (4.5)
Only when the words cannot be sent any sooner. Reported
LATE
3
Up for min_display frames
(4.6)
To rule 2. The next caption waits for this one, but only as far
as its latest. Past that this one is cut short. Reported SHORT
4
On time to the frame (4.5)
To rule 3, inside the late_report frames the house allows
5
No gap under close_gap
frames (4.7)
Never has to. Holding a caption until the next replaces it
costs nothing
6
Off at its mapped end (4.2)
To 5, to 3, and when there is no room to send the clear
without making the next caption later
Table 17B. Reasons
Why this order
A caption that is late past 10 frames runs behind the voice for as long as the talk is fast. One late
caption makes the next late. A short caption is one caption. So lateness is settled first.
Inside 10 frames a viewer does not notice. That room is spent on giving the caption before its 30
frames.
The clear takes 2 frames of the line, or 3 (sheet 18). When the next caption needs every frame,
the clear is not sent and the caption is held until it is replaced. It can never be held more than the
length of the next caption.
Acts
A station leaves the file at the first frame of a slug and comes back at the first frame of the next
act. So each act is sent whole. No load starts before the act does, because free starts at act
start. The last clear is at act end - 2 at the latest, so both of its words are out before the station
leaves.
The stand-in in 17.04 makes the first caption work like the rest. If there is room, 942c 942c goes
out on the first frame of the act and takes off any caption a commercial left behind. If there is not,
the first caption replaces it. An act with no captions gets only the clear, at 17.16.
Table 17C. Worked example, limits 30, 10, 10. Next caption at 560
Caption
map_in
map_out
latest
disp_in
disp_out
Frames up
"No."
339
360
349
339
369
30
"Why?"
360
381
370
369
391
22 SHORT
"Because."
381
402
391
391
412
21 SHORT
"Duke."
402
432
412
412
442
30
"Fine."
432
468
442
442
472
30
Program
CAPCONFORM
Routine
place_captions
Sheet
17 of 25
Drawn
Date
13 Feb 2026

--- page 18 of 25 ---
lay_load
Takes: a caption, the frame it is to go up, the frame to clear the one before it (or no clear). Gives back: the lines to send, each a first frame and its words, and the frame the
load starts. Works back from the 942f, so the load is sent as late as it can be.
Yes
Yes
No
Yes
No
No
ENTER lay_load
18.01
units = 9420 x 2, 94ae x 2, the units of the caption, 942f x 2
line empty. start = up + 2
18.02
Another unit? Start from the last and work back
18.03
Is a clear still to be sent, and is
start - copies below clear + 2?
18.04
Put in front of the line: 942c 942c, then one 8080 for each
frame from clear + 2 up to start. start = clear. No clear still
to be sent
18.05
Put the word in front of the line, as many times as it has
copies. Take copies from start
18.06
Is a clear still to be sent?
18.07
Lines: 942c 942c at clear
18.08
Add the line, at start
18.09
EXIT, give back the lines and start
18.10
Table 18A
Worked example: "Up.", on row 15, goes up at 60, clear at 50
units: 9420 9420  94ae 94ae  9470 9470  d570  ae80  942f 942f
60 and 61: 942f 942f.  59: ae80.  58: d570.  56 and 57: 9470 9470.  54
and 55: 94ae 94ae.  52 and 53: 9420 9420. The clear fits before the load
lines: 50: 942c 942c, and 52: 9420 9420 94ae 94ae 9470 9470 d570
ae80 942f 942f
With the clear at 53 instead: 94ae 94ae would need 54 and 55, and the
clear needs 54. Both 94ae go before the clear, one 8080 goes on 55, and
the line is 49: 9420 9420 94ae 94ae 942c 942c 8080 9470 9470 d570
ae80 942f 942f
Copies are never split. A decoder obeys a doubled code once only if
the two copies are on frames next to each other. If the clear would fall
between them, both go before it and one 8080 fills the frame after it. A
clear between two pairs of letters is safe: 942c works on the screen, not
on the load.
Program
CAPCONFORM
Routine
lay_load
Sheet
18 of 25
Drawn
Date
13 Feb 2026

--- page 19 of 25 ---
build_scc
Takes: the job record, the lines to send. Gives back: the text of the caption file.
Yes
No
ENTER build_scc
19.01
text = "Scenarist_SCC V1.0" and a line end
19.02
Another line to send? They are in program order
19.03
Add to text: a line end, the time code of base + first
frame in DF (frames_to_tc, sheet 6), a tab, the words
with one space between, a line end
19.04
EXIT, give back text
19.05
A line end is CR LF, as in our other caption files. There is a blank line
before each line of words.
Program
CAPCONFORM
Routine
build_scc
Sheet
19 of 25
Drawn
Date
13 Feb 2026

--- page 20 of 25 ---
check_output
Takes: the job record, acts, appearances, the text of the caption file. Gives nothing back. Reads the new file the same way as a source file and stops the run if it would not
show what the log says.
Yes
Yes
Yes
No
No
Yes
Yes
No
No
No
Yes
No
ENTER check_output
20.01
read_captions (sheet 11)
lines of the text, DF → captions
20.02
Did that read through without a REJECT?
20.03
shown = the appearances with fate KEEP
20.04
Same number of captions, and
for each, in order: up - base = disp_in, out -
base = disp_out, same units?
20.05
Another appearance in shown?
20.06
Is disp_in before map_in, or
disp_out over act end - 2?
20.07
Another word in the text? (read_words, sheet 10)
20.08
Is frame - base inside an act? (at
or after its start, before its end)
20.09
EXIT
20.11
FAULT with the message in Table 20A for the test
that failed
20.10
F
F
F
F
F
2.22
Table 20A. Messages
From
Message
20.03
the caption file does not read back: <message>
20.05
the caption file and the log do not agree
20.07
<reel> caption <number> is early, or runs out of its act
20.09
<name> line <line>: sent outside an act
A FAULT here is a mistake in the program, never in the job. Nothing
has been written when it happens.
Program
CAPCONFORM
Routine
check_output
Sheet
20 of 25
Drawn
Date
13 Feb 2026

--- page 21 of 25 ---
list_exceptions
Takes: the job record, the appearances, the unscripted stretches. Sets the status of each appearance. Gives back: the exception rows in program order. Each row: start,
code, end, reel, caption number, value, text, action.
Yes
Yes
Yes
Yes
Yes
Yes
No
No
No
No
No
No
Yes
No
ENTER list_exceptions
21.01
No rows
21.02
Another appearance?
21.03
total = out - up of the caption. shift = disp_in - map_in.
shown = disp_out - disp_in. No items. Work out the
figures for the action wording (Table 25A)
21.04
Is fate KEEP?
21.05
Is kept under total?
21.07
Add item TRIM
21.08
Another mute in the appearance?
21.09
Add item MUTE
21.10
Is shift over late_report frames?
21.11
Add item LATE. Wording LATE-FIRST if it is first in its
act, LATE if not
21.12
Is shown under min_display frames?
21.13
Add item SHORT. Wording SHORT-LAST if it is last in its
act, SHORT if not
21.14
status = the codes of the items, each once, joined with +.
OK if there are none. Add a row for each item
21.15
Add one item, with the fate (DROP or NOFIT) as its
code
21.06
Another unscripted stretch?
21.16
Add a row NOSRC for it
21.17
Sort the rows by start. Rows with the same start stay in
the order they were added
21.18
EXIT, give back the rows
21.19
S
S
N
N
Table 21A. Codes. Two are new: MUTE and NOFIT
Code
When
Start
End
Value
DROP
fate DROP
map_in
map_out
<kept> of <total>
frames survive
NOFIT
fate NOFIT
map_in
map_out
<disp_in - (act end
- 4)> frames short
of room
TRIM
kept under total
map_in
disp_out
<kept> of <total>
frames kept
MUTE
black on the dialogue
channel inside it
mute start
mute end
<end - start>
frames silenced
LATE
shift over late_report
map_in
disp_out
<shift> frames late
SHORT
shown under min_display
map_in
disp_out
<shown> frames
on screen,
<min_display>
needed
NOSRC
an unscripted stretch. No
caption number, no text
its start
its end
<end - start>
frames of speech
Action is the wording in Table 25A. Start and end of each row are in program frames. A
caption with two problems gets two rows.
Program
CAPCONFORM
Routine
list_exceptions
Sheet
21 of 25
Drawn
Date
13 Feb 2026

--- page 22 of 25 ---
write_files
Takes: the job record, acts, captions, appearances, exception rows, the text of the caption file, the program length. Writes the four outputs. Field layouts are in Tables 25B
and 25C.
Yes
Yes
No
No
ENTER write_files
22.01
Another appearance?
22.02
Is fate KEEP?
22.03
Add a log row, Table 25B
22.04
Make one exceptions row for each row from sheet 21,
in order, Table 25C
22.05
Make the summary lines, Table 22A
22.06
Write <out_prefix>.scc, _summary.txt,
_log.csv and _exceptions.csv to out_folder,
over any that are there
22.07
EXIT
22.08
Table 22A. Summary lines
Line
Text. Where one line is for each of something, the order is given
1
Job: <job>, <title>, <version>, run <date and time now, as 2026-02-17
09:30:00>
2
Captions read, <caption file>: <number of captions in it>
One for each reel, in job file order
3
Source captions not used at all, <caption file>: <n>
One for each reel. n = captions read less those with at least one
appearance, kept or not
4
Caption appearances found: <all appearances>
5
Appearances placed in the new file: <rows in the log>
6
Appearances dropped: <line 4 less line 5>
7
Exceptions, <code>: <rows with that code>
One for each code, zeros too, in this order: DROP, TRIM, LATE,
SHORT, NOSRC, MUTE, NOFIT
8
Act <n>: <start> to <end>, <end - start> frames
One for each act, counting from 1. Time codes of base + frame, DF
9
Program length: <length> frames, <length as a DF time code>
All four are UTF-8 with no byte order mark. The summary ends its lines with
LF. The CSV files end theirs with CR LF, and put quotes round a field only if
it holds a comma, a quote or a line end.
Program
CAPCONFORM
Routine
write_files
Sheet
22 of 25
Drawn
Date
13 Feb 2026

--- page 23 of 25 ---
Records and words used on these sheets
Not a routine. Every name used on sheets 2 to 22 is here. Sheets write "its out" for the out field of the record being worked on.
Words
Term
Meaning
Frame
The only unit in the program. 29.97 a second. Time code is read into frames (sheet 5) and written from frames (sheet 6), and nowhere else.
Source frame
Number of a frame on a source reel, counted from 00:00:00:00 in the time code that reel runs.
Program frame
Number of a frame in the new version. 0 is the first frame. base + program frame is its drop-frame number.
In and out
An interval holds its first frame and not its out frame. Length = out - in. Two intervals with out = in touch and do not overlap.
Goes up
The frame that carries the first 942f of a caption. The viewer sees it on that frame.
Gone
The frame that carries the first 942c after that, or the next caption's first 942f.
Dialogue channel
The sound channel captions follow. 1, unless the job file has dialogue_channel. Channel 1 is dialogue and narration on our sequences, channel 2 is music and effects.
Slug
A commercial break. Black on every channel.
Appearance
One place in the new version where some of a caption lands. A caption used twice has two.
Job (from sheet 3)
Field
Unit
What it is
folder
Folder the job file is in. Input files are looked for
there
out_folder
Where the outputs go
job, title, version, edl,
record_tc, record_start,
reels, out_prefix
As in the job file
min_display
frames
limits.min_display_frames
late_report
frames
limits.late_report_frames
close_gap
frames
limits.close_gap_frames
keep_fraction
limits.keep_fraction, held exactly
dialogue_channel
1, 2, 3 or 4
base
frames
Drop-frame number of program frame 0
Event (from sheet 7)
Field
Unit
What it is
line
Line number in the edit list
number
Event number as written
reel
Source reel. BL is black
channels
V, 1, 2, 3, 4, as in Table 7A
source in, source out
source
Code: src_in, src_out
record in, record out
program
Code: rec_in, rec_out
speed
frames/s
From an M2 line. 30 is normal speed. Empty if
there is none
Act (from sheet 9)
Field
Unit
What it is
start
program
First frame of the act
end
program
First frame after the act
Unscripted stretch (from sheet 14)
Field
Unit
What it is
reel
Reel with no caption file
start, end
program
Where it is heard
act
The act it is in
Caption (from sheet 11)
Field
Unit
What it is
reel
Reel it belongs to
number
1 for the first that goes up in its file
up
source
Frame it goes up
out
source
Frame it is gone
units
The load, without 9420, 94ae, 942f, any 942c or any
8080. Each unit is a word and its copies: 2 for a doubled
code, 1 for anything else
length
frames
4 + all the copies in units. Time to send it, from the first
9420 up to the 942f
text
As the viewer reads it

… (the rest is in the original file)
```

## cover\_note\_keisha.docx

[Open the file](output/cover_note_keisha.docx) · Word document, 38 KB

**To:** Keisha Wallace

**From:** CAPCONFORM programmer, taking over from William Tidwell

**Date:** Tuesday, February 17, 2026

**Re:** CAPCONFORM charts and program for sign-off, and the 104 run

The charts (25 sheets) and the program are ready for you to check. **The 104 caption file is not ready to ship.** The run finished with return code 4: 307 captions placed, 5 dropped, and 37 items for a person. Two captions still show words that standards and practices took out of the sound.

##### What I decided where the spec leaves it open

- **Which rule gives way first (open item 1, sheet 17).** Never early and nothing in a slug always hold. Next comes the 10-frame late limit, then the 30-frame minimum. A caption may wait up to 10 frames so the one before it gets its 30. Past that, the earlier one is cut short. I put lateness first because one late caption makes the next one late, while a short caption is only one caption. On 104 this leaves 7 LATE, all because the words take that long to send, and 3 SHORT. Closing small gaps never conflicts with the other rules.

- **Captions follow channel 1, not picture.** The recut slides picture cuts off the sound cuts. Two music captions from channel 2 (01:03:57;17 and 01:13:06;14) fall under narration and are left out. The job file has no field for the channel, so I added an optional one, dialogue_channel, set to 1 if absent. Eric should add it to the spec.

- **A caption goes up when its 942f is sent,** not at the time code on its line, which is up to a second and a half earlier. The log uses that frame for both the source and the new file.

- **Each act stands alone,** because stations leave the file at every slug. Nothing loads before an act starts, and the last clear is sent 2 frames before it ends. That makes the first captions of acts 1, 2 and 3 late.

- **A caption cut by a sound edit is still one caption.** Its pieces are added together for the half rule, unless a slug comes between them.

- **No room for a clear.** Sending a clear costs the next caption 2 or 3 frames. Where that would make it later, the first caption stays up until it is replaced. This happens 4 times on 104.

- **Two new codes.** MUTE marks a silenced word inside a caption. NOFIT marks a caption that cannot be sent before its act ends (none on 104).

##### What still needs a person before 104 can ship (due Friday the 20th, 5 p.m.)

1.  **The two silenced words.** Captions at 01:08:02;08 and 01:09:00;05 (items 18, 19, 26, 27). The program does not rewrite captions, so a captioner must.

2.  **The two bumpers.** No script and no captions: 01:03:44;24 to 01:03:49;09, and 01:14:50;28 to 01:14:54;04. Someone takes them down by ear. The second starts on the first frame of act 4, so its caption will go up late unless it is very short.

3.  **The other 31 items.** Brittany's captioners, with V3 picture open. Each line says where to look and what to do.

4.  **The decoder check.** I read the file back with the program and with a separate checker, and both matched the log. It has not been through a real decoder. Nancy has hers booked for Wednesday the 18th, so the fixes have to be in before then or her check has to be repeated.

5.  **A decision from Thomas.** The recut ends before our "Captioned for Lantern & Main" credit, so V3 has none. Is that all right with the client?

**Do not rerun the job into the same folder once captioners have started.** It writes over their corrections. For your check: every box number is in the code and every function has a sheet. "Drawn" is blank on all 25 sheets for a name. The run date in the summary is wrong (12 December), because the clock on the machine I used was.

## TBN-104\_SYND\_v3.scc

[Open the file](output/TBN-104_SYND_v3.scc) · SCC file, 49 KB

```
Scenarist_SCC V1.0

01:00:00;00	9420 9420 94ae 94ae 94f4 94f4 5768 61f4 2064 e964 2068 e520 7361 79bf 942f 942f

01:00:01;14	942c 942c

01:00:01;20	9420 9420 94ae 94ae 9476 9476 46f2 e964 6179 ae80 942f 942f

01:00:02;15	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 46f2 e964 6179 20e9 7320 e6ef 75f2 2064 6179 73ae 2054 6861 f420 942c 942c 62e9 f264 9470 9470 6861 7320 e5ec e576 e56e 2064 e561 6420 756e e9f4 732c 20cd 61f2 e973 efec ae80 942f 942f

01:00:07;04	942c 942c

01:00:07;11	9420 9420 94ae 94ae 94f2 94f2 97a2 97a2 d570 ae20 d570 ae20 d3ec eff7 ae20 d3ec eff7 a180 942f 942f

01:00:09;05	9420 9420 942c 942c 94ae 94ae 94f2 94f2 49f4 a773 2073 f7e9 6e67 e96e 672c 20cd 61f2 e973 efec ae80 942f 942f

01:00:11;05	9420 9420 94ae 94ae 94f2 94f2 942c 942c 4920 e361 6e20 73e5 e520 e9f4 a773 2073 f7e9 6e67 e96e 67a1 942f 942f

01:00:13;15	942c 942c

01:00:13;17	9420 9420 94ae 94ae 94f2 94f2 97a2 97a2 c7f2 6162 20f4 68e5 20f4 61e9 ec20 ece9 6ee5 a180 942f 942f

01:00:15;10	9420 9420 94ae 94ae 94f2 94f2 942c 942c 97a2 97a2 5468 e5ef 2c20 c752 c1c2 2054 c845 2054 c149 4ca1 942f 942f

01:00:17;05	9420 9420 94ae 94ae 942c 942c 94f2 94f2 9723 9723 52ef ecec e96e 67ae 2052 efec ece9 6e67 ae80 942f 942f

01:00:19;02	942c 942c

01:00:19;11	9420 9420 94ae 94ae 94f2 94f2 9723 9723 49f4 a773 2067 e5f4 f4e9 6e67 2073 efe6 f4ae 942f 942f

01:00:21;03	9420 9420 94ae 94ae 94f2 94f2 942c 942c c4ef 6ea7 f420 f4e5 ecec 206d e5ae 2054 e5ec ec20 e9f4 ae80 942f 942f

01:00:23;10	942c 942c

01:00:23;13	9420 9420 94ae 94ae 94f2 94f2 9723 9723 4f75 f420 efe6 20f4 68e5 20e6 e9f2 e5ae aeae 942f 942f

01:00:25;04	9420 9420 942c 942c 8080 94ae 94ae 94f4 94f4 97a1 97a1 5b67 ec61 7373 20e3 f261 e36b 735d 942f 942f

01:00:26;28	942c 942c

01:00:30;15	9420 9420 94ae 94ae 94f4 94f4 97a2 97a2 4f68 2c20 e3ef 6de5 20ef 6ea1 942f 942f

01:00:31;29	942c 942c

01:00:32;03	9420 9420 94ae 94ae 94f2 94f2 9723 9723 9137 9137 205b 73ec e964 e520 6775 e9f4 61f2 5d20 9137 9137 942f 942f

01:00:35;23	942c 942c

01:00:38;26	9420 9420 94ae 94ae 94d0 94d0 91ae 91ae 4cef 7320 c16e 67e5 ece5 7320 ef6e e3e5 2068 6164 206d eff2 e520 6ee5 ef6e 9470 9470 91ae 91ae f468 616e 2061 6e79 20e3 e9f4 7920 f7e5 73f4 20ef e620 4368 e9e3 6167 efae 942f 942f

01:00:43;05	9420 9420 94ae 94ae 9452 9452 97a1 97a1 91ae 91ae cdef 73f4 20ef e620 e9f4 20f7 e56e f420 6461 f26b 94f2 94f2 91ae 91ae 62e5 e6ef f2e5 2079 ef75 20f7 e5f2 e520 62ef f26e ae80 942f 942f

01:00:45;16	9420 9420 94ae 94ae 94d0 94d0 91ae 91ae 496e 2061 2073 68ef 7020 ef6e 20d3 616e 2046 e5f2 6e61 6e64 ef20 52ef 6164 2c80 9470 9470 97a1 97a1 91ae 91ae e6ef 75f2 2070 e5ef 70ec e520 f475 f26e 20e9 f420 6261 e36b 20ef 6eae 942f 942f

01:00:50;25	942c 942c

01:00:51;07	9420 9420 94ae 94ae 94f2 94f2 97a2 97a2 57e5 2064 ef6e a7f4 206d 616b e520 73e9 676e 73ae 942f 942f

01:00:52;06	9420 9420 94ae 94ae 9452 9452 9723 9723 57e5 2062 f2e9 6e67 20f4 68e5 6d20 6261 e36b 94f4 94f4 97a1 97a1 e6f2 ef6d 20f4 68e5 2064 e561 64ae 942f 942f

01:00:55;09	942c 942c

01:00:59;15	9420 9420 94ae 94ae 9452 9452 9723 9723 c7ec 6173 7320 64ef e573 6ea7 f420 e361 f2e5 94f2 94f2 97a1 97a1 68ef f720 79ef 75f2 2064 6179 20e9 7320 67ef e96e 67ae 942f 942f

01:01:02;18	9420 9420 94ae 94ae 94f2 94f2 d9ef 7520 f275 7368 20e9 f42c 20e9 f420 e3f2 61e3 6b73 ae80 942f 942f

01:01:04;23	9420 9420 94ae 94ae 942c 942c 94f2 94f2 d9ef 7520 6261 6279 20e9 f42c 20e9 f420 e3f2 61e3 6b73 ae80 942f 942f

01:01:07;04	942c 942c

01:01:07;20	9420 9420 94ae 94ae 94f2 94f2 9723 9723 9137 9137 205b f468 e56d e520 6d75 73e9 e35d 2080 9137 9137 942f 942f

01:01:11;10	942c 942c

01:01:25;01	9420 9420 94ae 94ae 9452 9452 97a2 97a2 91ae 91ae 5468 e520 7368 ef70 20e9 7320 e361 ecec e564 9470 9470 97a1 97a1 91ae 91ae 4ff2 f4e5 6761 2026 20c4 6175 6768 f4e5 f220 45ec e5e3 f4f2 e9e3 ae80 942f 942f

01:01:28;20	9420 9420 94ae 94ae 9470 9470 97a2 97a2 91ae 91ae 5468 e520 6461 7567 68f4 e5f2 20f2 756e 7320 e9f4 206e eff7 ae80 942f 942f

01:01:31;02	942c 942c

01:01:31;12	9420 9420 94ae 94ae 94d0 94d0 91ae 91ae 49f4 a773 20cd ef6e 6461 792c 2061 6e64 20cd 61f2 e973 efec 204f f2f4 e567 6180 9470 9470 9723 9723 91ae 91ae 6861 7320 6120 7068 ef6e e520 ef6e 20e5 61e3 6820 e561 f2ae 942f 942f

01:01:36;13	942c 942c

01:01:36;16	9420 9420 94ae 94ae 9470 9470 9723 9723 ceef 2c20 73e9 f22c 20e9 f4a7 7320 6eef f420 616e 204c 45c4 ae80 942f 942f

01:01:38;19	9420 9420 94ae 94ae 94f2 94f2 942c 942c 8080 9723 9723 c2e5 e361 7573 e520 e9f4 20e9 736e a7f4 ae80 942f 942f

01:01:40;18	942c 942c

01:01:42;09	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 d9ef 7520 f761 6ef4 2061 6e20 4c45 c42c 20f4 68e5 f2e5 a773 2061 2067 7579 9470 9470 97a1 97a1 e96e 20d6 e5f2 6eef 6e20 f768 efa7 ecec 2073 e5ec ec20 79ef 7520 ef6e e5ae 942f 942f

01:01:46;26	9420 9420 94ae 94ae 9470 9470 9723 9723 c8e5 a7ec ec20 73e5 ecec 2079 ef75 2061 2068 756e 64f2 e564 ae80 942f 942f

01:01:49;05	942c 942c

01:01:49;11	9420 9420 94ae 94ae 9152 9152 97a2 97a2 cdc1 5249 d34f 4ca1 2049 f4a7 7320 68e5 f2e5 a180 942f 942f

01:01:51;12	942c 942c

01:01:54;23	9420 9420 94ae 94ae 94d0 94d0 91ae 91ae a249 f4a2 20e9 7320 e5ec e576 e56e 20e6 e5e5 f420 f461 ecec 2c20 616e 6480 9470 9470 91ae 91ae 6861 7320 62e5 e56e 20e9 6e20 6120 6261 f26e 2073 e96e e3e5 2031 b937 34ae 942f 942f

01:02:00;03	942c 942c

01:02:02;18	9420 9420 94ae 94ae 9476 9476 4f68 2c20 f7ef f7ae 942f 942f

01:02:04;04	942c 942c

01:02:04;10	9420 9420 94ae 94ae 94f4 94f4 4f68 2c20 ecef ef6b 2061 f420 79ef 75ae 942f 942f

01:02:06;00	942c 942c

01:02:08;19	9420 9420 94ae 94ae 9470 9470 97a1 97a1 4cef ef6b 2061 f420 68e9 6dae 2054 6861 f4a7 7320 6120 f2ef ef73 f4e5 f2ae 942f 942f

01:02:11;02	9420 9420 94ae 94ae 9470 9470 4920 6b6e eff7 20f7 942c 942c 6861 f420 6120 f2ef ef73 f4e5 f220 e973 2c20 c475 6be5 ae80 942f 942f

01:02:13;29	942c 942c

01:02:20;23	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 91ae 91ae 5468 e520 c2ec 75e5 2052 efef 73f4 e5f2 2073 f4ef ef64 20ef 76e5 f280 9470 9470 91ae 91ae 6120 7375 7070 e5f2 20e3 ec75 6220 ef6e 20d0 e9e3 ef20 c2ef 75ec e576 61f2 6480 942f 942f

01:02:25;15	9420 9420 94ae 94ae 94f2 94f2 91ae 91ae e6ef f220 f468 e9f2 f479 adef 6ee5 2079 e561 f273 ae80 942f 942f

01:02:27;16	942c 942c

01:02:28;14	9420 9420 94ae 94ae 9452 9452 cd79 20e6 61f4 68e5 f220 f761 7368 e564 2064 e973 68e5 7380 94f4 94f4 756e 64e5 f220 f468 e973 2073 e967 6eae 942f 942f

01:02:30;27	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 942c 942c 8080 46e9 f273 f420 eaef 6220 e96e 20c1 6de5 f2e9 e361 ae80 942f 942f

01:02:32;15	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 c8e5 2075 73e5 6420 f4ef 2073 6179 20f4 68e5 20f2 efef 73f4 e5f2 942c 942c 20f7 6173 9470 9470 f468 e520 ef6e ec79 20ef 6ee5 20f7 68ef 2073 f461 79e5 6420 7570 20ec 61f4 e580 942f 942f

01:02:37;18	9420 9420 94ae 94ae 94f4 94f4 9723 9723 f7e9 f468 2068 e96d ae80 942f 942f

01:02:39;07	942c 942c

01:02:39;27	9420 9420 94ae 94ae 94f2 94f2 5768 e5f2 e520 64e9 6420 79ef 7520 e6e9 6e64 2068 e96d bf80 942f 942f

01:02:41;12	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 c261 6be5 f273 e6e9 e5ec 64ae 20c1 206d 616e 20f7 6173 206b e5e5 942c 942c 70e9 6e67 94f2 94f2 97a2 97a2 f4f2 61e3 f4ef f273 2062 e568 e96e 6420 68e9 6dae 942f 942f

01:02:46;01	942c 942c

01:02:46;14	9420 9420 94ae 94ae 94f2 94f2 9723 9723 c4e9 6420 68e5 2070 ec75 6720 e9f4 20e9 6ebf 942f 942f

01:02:48;03	9420 9420 94ae 94ae 942c 942c 8080 94f2 94f2 9723 9723 c8e5 2070 ec75 6767 e564 20e9 f420 e96e ae80 942f 942f

01:02:50;00	942c 942c

01:02:50;12	9420 9420 94ae 94ae 9476 9476 4f68 2c20 6eef ae80 942f 942f

01:02:51;20	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 942c 942c 8080 5468 e5f2 e520 f761 73ae aeae 2061 206e efe9 73e5 ae80 942f 942f

01:02:53;28	942c 942c

01:02:54;04	9420 9420 94ae 94ae 94f4 94f4 4920 62e5 f420 f468 e5f2 e520 f761 73ae 942f 942f

01:02:55;26	942c 942c

01:02:56;21	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 5be3 6861 e96e 2068 efe9 73f4 20f2 61f4 f4ec e96e 675d 942f 942f

01:02:58;27	942c 942c

01:02:59;05	9420 9420 94ae 94ae 9470 9470 97a2 97a2 4561 7379 ae20 4561 7379 a120 5761 f4e3 6820 f468 e520 62e5 616b ae80 942f 942f

01:03:01;20	9420 9420 942c 942c 8080 94ae 94ae 94f2 94f2 9723 9723 5761 f4e3 68e9 6e67 20f4 68e5 2062 e561 6bae 942f 942f

01:03:03;14	9420 9420 942c 942c 8080 94ae 94ae 94f2 94f2 97a1 97a1 5468 e5ef 2c20 f468 61f4 a773 20f4 68e5 20f4 61e9 ecae 942f 942f

01:03:05;19	9420 9420 94ae 94ae 94f2 94f2 942c 942c 8080 9723 9723 5761 f4e3 68e9 6e67 20f4 68e5 20f4 61e9 ecae 942f 942f

01:03:07;16	942c 942c

01:03:15;08	9420 9420 94ae 94ae 9452 9452 97a1 97a1 91ae 91ae 5468 e5ef 20c2 616e 6b73 2068 6173 2062 e5e5 6e80 9470 9470 91ae 91ae 616e 2061 7070 f2e5 6ef4 e9e3 e520 e6ef f220 e5e9 6768 f420 6def 6ef4 6873 ae80 942f 942f

01:03:18;23	9420 9420 94ae 94ae 94d0 94d0 91ae 91ae c8e5 2068 6173 2062 e56e f420 e6ef 75f2 2068 756e 64f2 e564 20e6 e5e5 f480 94f2 94f2 9723 9723 91ae 91ae efe6 2067 ec61 7373 20f4 7562 e96e 67ae 942f 942f

01:03:22;12	9420 9420 94ae 94ae 9452 9452 97a1 97a1 91ae 91ae ceef 6ee5 20ef e620 e9f4 2068 6173 20e5 76e5 f280 94f2 94f2 942c 942c 8080 97a2 97a2 91ae 91ae ece5 e6f4 20f4 68e5 2062 75e9 ec64 e96e 67ae 942f 942f

01:03:26;08	942c 942c

01:03:29;10	9420 9420 94ae 94ae 9470 9470 9723 9723 d368 e520 6be5 e570 7320 e9f4 20e9 6e20 6120 6261 f2f2 e5ec ae80 942f 942f

01:03:31;13	9420 9420 94ae 94ae 94f2 94f2 942c 942c d368 e520 e361 ecec 7320 e9f4 206d 7920 64e9 70ec ef6d 61ae 942f 942f

01:03:33;24	942c 942c

01:03:34;23	9420 9420 94ae 94ae 94f2 94f2 9723 9723 d3ef ae20 c8ef f720 6261 6420 e973 2068 e5bf 942f 942f

01:03:36;20	942c 942c

01:03:39;01	9420 9420 94ae 94ae 9454 9454 97a1 97a1 c7e9 76e5 206d e520 6120 6461 7980 94f2 94f2 9723 9723 f4ef 20f4 616b e520 68e9 6d20 6170 61f2 f4ae 942f 942f

01:03:41;26	9420 9420 94ae 94ae 9470 9470 97a2 97a2 5468 e56e 942c 942c 2049 a7ec ec20 f4e5 ecec 2079 ef75 2068 eff7 2062 6164 ae80 942f 942f

01:03:44;19	942c 942c

01:03:51;09	9420 9420 94ae 94ae 9452 9452 9723 9723 91ae 91ae c120 6ee5 ef6e 2073 e967 6e20 e973 2061 94f2 94f2 9723 9723 91ae 91ae 73e9 6d70 ece5 206d 61e3 68e9 6ee5 ae80 942f 942f

01:03:52;13	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 91ae 91ae c7ec 6173 7320 f475 62e5 ae20 c120 ece9 f4f4 ece5 2067 6173 ae80 94f2 94f2 97a2 97a2 91ae 91ae c120 ecef f420 efe6 2076 efec f461 67e5 ae80 942f 942f

01:03:55;12	9420 9420 94ae 94ae 94d0 94d0 91ae 91ae 5768 e56e 20ef 6ee5 2070 61f2 f420 e661 e9ec 732c 20e9 f420 f4e5 6e64 7380 9470 9470 97a2 97a2 91ae 91ae 942c 942c 8080 f4ef 20f4 616b e520 e9f4 7320 e6f2 e9e5 6e64 7320 61ec ef6e 67ae 942f 942f

01:04:00;15	942c 942c

01:04:04;03	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 c1ec ec20 f2e9 6768 f4ae 20c8 ef75 73e9 6e67 20e9 7320 7368 e5e5 f480 94f2 94f2 73f4 e5e5 ec2c 2070 eff2 e3e5 ec61 e96e 20e5 6e61 6de5 ecae 942f 942f

01:04:08;03	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 5468 61f4 a773 20f4 68e5 2067 efef 6420 73f4 75e6 e6ae 942f 942f

01:04:10;06	9420 9420 94ae 94ae 9470 9470 942c 942c d9ef 7520 e3ef 75ec 6420 68e9 f420 f468 61f4 20f7 e9f4 6820 6120 f4f2 75e3 6bae 942f 942f

01:04:12;28	9420 9420 94ae 94ae 9470 9470 97a2 97a2 942c 942c 49f4 20ec efef 6b73 20ec e96b e520 73ef 6de5 62ef 6479 2064 e964 ae80 942f 942f

01:04:15;20	942c 942c

01:04:21;05	9420 9420 94ae 94ae 94d0 94d0 5468 e973 20e9 7320 eff2 e967 e96e 61ec 2070 61e9 6ef4 ae20 d3e5 e520 e9f4 bf80 94f2 94f2 97a1 97a1 d56e 64e5 f220 f468 e520 68ef 7573 e520 7061 e96e f4bf 942f 942f

01:04:25;28	9420 9420 942c 942c 94ae 94ae 9470 9470 5768 ef20 7061 e96e f473 2061 2062 ec75 e520 f2ef ef73 f4e5 f220 62f2 eff7 6ebf 942f 942f

01:04:28;25	9420 9420 94ae 94ae 94f2 94f2 942c 942c 8080 9723 9723 c120 6d61 6e20 f7e9 f468 2061 2062 61f2 6eae 942f 942f

01:04:30;25	942c 942c

01:04:31;11	9420 9420 94ae 94ae 9452 9452 9723 9723 4f6b 6179 2c20 f468 e520 f261 e3e5 f761 7980 94f2 94f2 9723 9723 e973 20e6 75ec ec20 efe6 206e e573 f473 ae80 942f 942f

01:04:34;18	942c 942c

01:04:34;25	9420 9420 94ae 94ae 9476 9476 97a1 97a1 c2e9 f264 73bf 942f 942f

01:04:36;12	942c 942c

01:04:36;15	9420 9420 94ae 94ae 9476 9476 97a1 97a1 5761 7370 73ae 942f 942f

01:04:38;02	942c 942c

01:04:40;21	9420 9420 94ae 94ae 94f4 94f4 97a1 97a1 c1f2 e520 f468 e579 2068 ef6d e5bf 942f 942f

01:04:42;10	9420 9420 942c 942c 8080 94ae 94ae 9470 9470 97a1 97a1 49f4 a773 2046 e562 f275 61f2 79ae 2054 68e5 79a7 f2e5 2061 73ec e5e5 70ae 942f 942f

01:04:45;06	942c 942c

01:04:45;08	9420 9420 94ae 94ae 94f4 94f4 97a2 97a2 c8ef f720 6173 ece5 e570 bf80 942f 942f

01:04:46;28	942c 942c

01:04:47;14	9420 9420 94ae 94ae 94f2 94f2 97a2 97a2 54f2 616e 73e6 eff2 6de5 f2a7 7320 7368 eff4 ae80 942f 942f

01:04:48;23	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 d3e5 e520 f468 e973 20f4 61f2 bf20 5468 61f4 a773 2073 7570 70ef 73e5 6480 942c 942c 94f2 94f2 97a2 97a2 f4ef 2062 e520 ef6e 20f4 68e5 20e9 6e73 e964 e5ae 942f 942f

01:04:53;06	9420 9420 942c 942c 8080 94ae 94ae 9470 9470 97a1 97a1 5768 61f4 20f7 6173 20e9 f4bf 2046 e9e6 f4e5 e56e 20f4 68ef 7573 616e 64bf 942f 942f

01:04:55;16	9420 9420 94ae 94ae 9452 9452 46e9 e6f4 e5e5 6e20 f468 ef75 7361 6e64 2076 efec 942c 942c f473 2c80 94f4 94f4 73e9 f8f4 7920 6de9 ecec e961 6d70 73ae 942f 942f

01:04:58;20	9420 9420 94ae 94ae 94f2 94f2 5468 61f4 a7ec ec20 73f4 ef70 2079 ef75 f220 f761 f4e3 68ae 942f 942f

01:05:01;02	942c 942c

01:05:05;04	9420 9420 94ae 94ae 94f4 94f4 97a1 97a1 c16e 6420 f468 e520 f475 62e5 73bf 942f 942f

01:05:06;23	9420 9420 942c 942c 8080 94ae 94ae 9470 9470 9723 9723 4920 e3ef 756e f420 f4f7 e56e f479 ad73 e9f8 2075 6ee9 f473 ae80 942f 942f

01:05:08;25	9420 9420 94ae 94ae 9454 9454 cee9 6ee5 2049 20e3 616e 2073 6176 e5ae 94f2 94f2 942c 942c 8080 97a1 97a1 d3e9 f820 4920 e361 6e20 6d61 7962 e520 7361 76e5 ae80 942f 942f

01:05:12;11	9420 9420 942c 942c 94ae 94ae 94f2 94f2 97a2 97a2 5468 e520 f2e5 73f4 20e9 7320 67f2 6176 e5ec ae80 942f 942f

01:05:14;14	942c 942c

01:05:19;11	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 91ae 91ae c120 a275 6ee9 f4a2 20e9 7320 ef6e e520 e3ef 6ef4 e96e 75ef 7573 94f2 94f2 97a1 97a1 91ae 91ae 70e9 e5e3 e520 efe6 2062 e56e f420 67ec 6173 73ae 942f 942f

01:05:23;02	9420 9420 94ae 94ae 94d0 94d0 9723 9723 91ae 91ae 5468 e520 f2ef ef73 f4e5 f2a7 7320 e3ef 6d62 2061 ecef 6ee5 942c 942c 94f4 94f4 97a1 97a1 91ae 91ae f461 6be5 7320 e6e9 76e5 ae80 942f 942f

01:05:26;19	942c 942c

01:05:29;10	9420 9420 94ae 94ae 94d0 94d0 5468 e5f2 e5a7 7320 6eef 2070 61f4 f4e5 f26e ae20 ceef 62ef 6479 206b e570 f480 94f4 94f4 97a2 97a2 f468 e520 7061 f4f4 e5f2 6eae 942f 942f

01:05:33;01	9420 9420 94ae 94ae 9470 9470 942c 942c 8080 97a1 97a1 ceef 62ef 6479 20e5 76e5 f220 6be5 e570 7320 f468 e520 7061 f4f4 e5f2 6eae 942f 942f

01:05:35;27	942c 942c

01:05:38;07	9420 9420 94ae 94ae 94f4 94f4 d3ef 20f7 e520 6d61 6be5 20ef 6ee5 ae80 942f 942f

01:05:39;27	942c 942c

01:05:49;02	9420 9420 94ae 94ae 94f2 94f2 9723 9723 5b70 6170 e5f2 2075 6ef2 efec ece9 6e67 5d80 942f 942f

01:05:50;03	9420 9420 94ae 94ae 94d0 94d0 9723 9723 91ae 91ae c120 7061 f4f4 e5f2 6e20 e973 2061 20e6 75ec ecad 73e9 7ae5 942c 942c 9470 9470 9723 9723 91ae 91ae 64f2 61f7 e96e 672c 206d 6164 e520 6261 e36b f761 f264 732c 942f 942f

01:05:53;18	9420 9420 94ae 94ae 94d0 94d0 9723 9723 91ae 91ae 62e5 e361 7573 e520 f468 e520 62e5 6e64 e5f2 20f7 eff2 6b73 94f2 94f2 91ae 91ae e6f2 ef6d 2062 e568 e96e 6420 f468 e520 73e9 676e ae80 942f 942f

01:05:57;24	942c 942c

01:05:58;19	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 49a7 6d20 67ef e96e 6720 f4ef 20f4 f261 e3e5 20f4 68e5 2068 efec e573 94f4 94f4 97a1 97a1 e96e 20f4 68e5 2073 f4e5 e5ec ae80 942f 942f

01:06:01;11	9420 9420 94ae 94ae 9452 9452 97a1 97a1 4576 e5f2 7920 68ef ece5 20e9 7320 f768 e5f2 e520 6180 9470 9470 9723 9723 f475 62e5 20f7 e56e f420 e96e 20ef f220 e361 6de5 20ef 75f4 ae80 942f 942f

01:06:05;10	9420 9420 94ae 94ae 94f2 94f2 942c 942c 8080 97a1 97a1 49f4 a773 20e3 ef6e 6ee5 e3f4 20f4 68e5 2064 eff4 73ae 942f 942f

01:06:07;07	9420 9420 94ae 94ae 9470 9470 97a2 97a2 57e9 f468 942c 942c 20e6 e9e6 f4e5 e56e 20f4 68ef 7573 616e 6420 76ef ecf4 73ae 942f 942f

01:06:09;27	9420 9420 94ae 94ae 942c 942c 9470 9470 97a2 97a2 57e9 f468 20e6 e9e6 f4e5 e56e 20f4 68ef 7573 616e 6420 76ef ecf4 73ae 942f 942f

01:06:12;20	942c 942c

01:06:18;23	9420 9420 94ae 94ae 9470 9470 9723 9723 4361 6e20 4920 6173 6b20 6120 6475 6d62 20f1 75e5 73f4 e9ef 6ebf 942f 942f

01:06:20;28	9420 9420 94ae 94ae 9470 9470 97a1 97a1 d9ef 75a7 f2e5 942c 942c 20f4 68e5 20ef 6eec 7920 ef6e e520 f768 ef20 64ef e573 ae80 942f 942f

01:06:23;15	9420 9420 94ae 94ae 942c 942c 9454 9454 97a1 97a1 c8ef f720 64ef 20f7 e520 6b6e eff7 94f2 94f2 9723 9723 f768 61f4 20e3 efec eff2 20e9 f420 f761 73bf 942f 942f

01:06:26;12	942c 942c

01:06:26;17	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 d3e3 f261 70e5 20f4 68e5 20e5 ece5 e3f4 f2ef 64e5 ae80 942f 942f

01:06:28;08	9420 9420 94ae 94ae 94d0 94d0 9723 9723 c1f2 67ef 6e20 616e 6420 6de5 f2e3 942c 942c 75f2 7920 e973 2062 ec75 e5ae 94f4 94f4 97a2 97a2 cee5 ef6e 20e9 7320 f2e5 64ae 942f 942f

01:06:31;04	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 49e6 20e9 f4a7 7320 62ec 75e5 2061 6e64 20f4 68e5 2067 ec61 7373 20e9 7380 94f2 94f2 97a1 97a1 942c 942c 8080 79e5 ecec eff7 2c20 79ef 7520 67e5 f420 67f2 e5e5 6eae 942f 942f

01:06:36;00	942c 942c

01:06:38;16	9420 9420 94ae 94ae 94f4 94f4 97a1 97a1 c16e 6420 f468 e973 20ef 6ee5 bf80 942f 942f

01:06:40;07	942c 942c

01:06:42;18	9420 9420 94ae 94ae 9476 9476 97a1 97a1 c2ec 75e5 ae80 942f 942f

01:06:44;05	942c 942c

01:06:44;09	9420 9420 94ae 94ae 94f4 94f4 5b70 68ef 6ee5 20f2 e96e 67e9 6e67 5d80 942f 942f

01:06:45;29	942c 942c

01:06:46;01	9420 9420 94ae 94ae 94f2 94f2 97a2 97a2 4ff2 f4e5 6761 2061 6e64 20c4 6175 6768 f4e5 f2ae 942f 942f

01:06:48;01	942c 942c

01:06:51;21	9420 9420 94ae 94ae 9452 9452 9723 9723 cdf2 ae20 c176 616b e961 6eae 20d9 e573 ae80 94f4 94f4 c8e5 a773 20e9 6e20 70e9 e5e3 e573 ae80 942f 942f

01:06:54;27	942c 942c

01:06:57;15	9420 9420 94ae 94ae 94f2 94f2 9723 9723 d9ef 7520 f761 6ef4 2068 e96d 20f7 68e5 6ebf 942f 942f

01:06:59;08	942c 942c

01:07:03;14	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 91ae 91ae 5468 e520 e3ec 7562 2068 6173 2061 206e e5f7 20ec e561 73e5 2c80 94f4 94f4 91ae 91ae 6120 6ee5 f720 6be9 f4e3 68e5 6e2c 942f 942f

01:07:06;09	9420 9420 94ae 94ae 9470 9470 97a1 97a1 91ae 91ae 616e 6420 6120 7061 f2f4 7920 ef6e 20f4 68e5 20e3 61ec e56e 6461 f2ae 942f 942f

01:07:08;27	942c 942c

01:07:12;13	9420 9420 94ae 94ae 94f4 94f4 5768 61f4 2064 e964 2068 e520 7361 79bf 942f 942f

01:07:14;03	942c 942c

01:07:14;15	9420 9420 94ae 94ae 9476 9476 46f2 e964 6179 ae80 942f 942f

01:07:14;27	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 46f2 e964 6179 20e9 7320 e6ef 75f2 2064 6179 73ae 2054 6861 f420 62e9 f264 9470 9470 6861 7320 e5ec e576 e56e 2064 e561 6420 756e e9f4 732c 20cd 61f2 e973 efec ae80 942f 942f

01:07:18;23	9420 9420 942c 942c 94ae 94ae 9476 9476 97a2 97a2 54e5 6eae 942f 942f

01:07:19;07	9420 9420 94ae 94ae 94d0 94d0 45ec e576 e56e ae20 4920 e3ef 756e f4e5 6420 f468 e520 e6ef eff4 20f4 f7e9 e3e5 9470 9470 97a2 97a2 62e5 e361 7573 e520 4920 64e9 646e a7f4 2062 e5ec e9e5 76e5 20e9 f4ae 942f 942f

01:07:22;28	9420 9420 94ae 94ae 94f4 94f4 942c 942c 97a2 97a2 49f4 a773 20e5 ece5 76e5 6eae 942f 942f

01:07:23;16	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 ceef 62ef 6479 2061 736b e564 20f4 68e5 2062 61f2 f2e5 ec2c 2054 68e5 efae 9470 9470 45ec e576 e56e ae20 46e9 6ee5 ae20 4361 6e20 f7e5 2064 ef20 e5ec e576 e56e bf80 942f 942f

01:07:27;18	9420 9420 94ae 94ae 9476 9476 97a2 97a2 ceef ae80 942f 942f

01:07:28;00	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 d9ef 7520 64e9 6420 e6ef 75f2 f4e5 e56e 20e9 6e20 f468 f2e5 e520 6461 7973 9470 9470 e6ef f220 f468 e520 62ef f7ec e96e 6720 61ec ece5 7920 e96e 2052 e573 e564 61ae 942f 942f

01:07:31;27	942c 942c

01:07:32;05	9420 9420 94ae 94ae 94f4 94f4 97a2 97a2 4920 f761 7320 e6ef f2f4 79a1 942f 942f

01:07:33;25	942c 942c

01:07:37;25	9420 9420 94ae 94ae 9470 9470 5768 61f4 20e9 e620 f7e5 20e6 61f2 6d20 ef75 f420 f468 e520 73e3 f2e9 70f4 bf80 942f 942f

01:07:40;22	942c 942c

01:07:41;00	9420 9420 94ae 94ae 9476 9476 54ef 20f7 68ef bf80 942f 942f

01:07:42;16	942c 942c

01:07:42;19	9420 9420 94ae 94ae 9476 9476 97a1 97a1 4ce5 6e6e 79ae 942f 942f

01:07:43;28	9420 9420 94ae 94ae 94d0 94d0 9723 9723 942c 942c 4ce5 6e6e 7920 62e5 6e64 7320 ece9 6be5 2068 e5a7 7320 6d61 6480 94f4 94f4 97a1 97a1 61f4 20f4 68e5 2067 ec61 7373 ae80 942f 942f

01:07:47;19	9420 9420 94ae 94ae 942c 942c 94f2 94f2 49a7 6420 6861 76e5 20f4 ef20 64ef 20e9 f420 ef76 e5f2 ae80 942f 942f

01:07:49;12	9420 9420 94ae 94ae 9470 9470 9723 9723 5468 942c 942c e56e 2049 a76d 2062 e56e 64e9 6e67 20e6 e9e6 f4e5 e56e ae80 942f 942f

01:07:52;00	942c 942c

01:07:54;04	9420 9420 94ae 94ae 9452 9452 9723 9723 5768 61f4 20e9 e620 5468 e5ef 2064 efe5 7380 94f2 94f2 9723 9723 f468 e520 73f4 f261 e967 68f4 20f2 756e 73bf 942f 942f

01:07:57;19	942c 942c

01:08:01;06	9420 9420 94ae 94ae 9452 9452 5468 61f4 a773 2062 75ec ec73 68e9 f42c 2061 6e64 2079 ef75 94f2 94f2 6b6e eff7 20e9 f4ae 20c8 e5a7 7320 6eef f420 f2e5 6164 79ae 942f 942f

01:08:05;12	942c 942c

01:08:05;14	9420 9420 94ae 94ae 94f2 94f2 49a7 6d20 73f4 616e 64e9 6e67 20f2 e967 68f4 2068 e5f2 e5ae 942f 942f

01:08:07;08	9420 9420 94ae 94ae 9470 9470 97a1 97a1 4920 6b6e eff7 942c 942c 20f7 68e5 f2e5 2079 ef75 a7f2 e520 73f4 616e 64e9 6e67 ae80 942f 942f

01:08:10;04	942c 942c

01:08:13;11	9420 9420 94ae 94ae 9470 9470 97a2 97a2 c8e5 2068 6173 20f4 ef20 62e5 20f2 e561 6479 2073 ef6d e5f4 e96d e5ae 942f 942f

01:08:15;09	9420 9420 94ae 94ae 9452 9452 9723 9723 d9ef 7520 f7e5 f2e5 206e e96e e5f4 e5e5 6e80 9470 9470 9723 9723 f768 942c 942c e56e 20c4 6164 2067 6176 e520 79ef 7520 6120 f4ef f2e3 68ae 942f 942f

01:08:19;10	942c 942c

01:08:19;18	9420 9420 94ae 94ae 94f2 94f2 d9ef 75f2 2064 6164 20f7 6173 2064 e573 70e5 f261 f4e5 ae80 942f 942f

01:08:21;21	942c 942c

01:08:23;28	9420 9420 94ae 94ae 94f2 94f2 9723 9723 4cef ef6b 2061 f2ef 756e 642c 20c4 756b e5ae 942f 942f

01:08:25;23	942c 942c

01:08:31;15	9420 9420 94ae 94ae 9476 9476 97a2 97a2 ceef ae80 942f 942f

01:08:32;15	9420 9420 94ae 94ae 9476 9476 97a2 97a2 5768 79bf 942f 942f

01:08:33;07	9420 9420 94ae 94ae 9476 9476 c2e5 e361 7573 e5ae 942f 942f

01:08:33;27	9420 9420 94ae 94ae 9476 9476 97a1 97a1 c475 6be5 ae80 942f 942f

01:08:34;27	9420 9420 94ae 94ae 9476 9476 97a1 97a1 46e9 6ee5 ae80 942f 942f

01:08:36;08	942c 942c

01:08:38;03	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 d3f4 f261 e967 68f4 20f2 756e 73ae 20ce eff4 68e9 6e67 20f7 e9f4 6880 94f4 94f4 97a1 97a1 6120 64ef 7562 ece5 ad62 61e3 6bae 942f 942f

01:08:41;09	9420 9420 94ae 94ae 9452 9452 97a1 97a1 c16e 6420 e9e6 2068 e520 e3f2 61e3 6b73 20ef 6ee5 2c80 94f2 94f2 942c 942c 8080 97a1 97a1 68e5 2073 f7e5 e570 7320 e6ef f220 6120 6def 6ef4 68ae 942f 942f

01:08:45;12	9420 9420 942c 942c 94ae 94ae 94f4 94f4 4920 61ec f2e5 6164 7920 73f7 e5e5 70ae 942f 942f

01:08:46;28	9420 9420 94ae 94ae 9470 9470 942c 942c 8080 9723 9723 5468 e56e 2079 ef75 a7ec ec20 62e5 2067 efef 6420 61f4 20e9 f4ae 942f 942f

01:08:49;15	9420 9420 942c 942c 94ae 94ae 94d0 94d0 97a1 97a1 91ae 91ae 46ef 75f2 2064 6179 73ae 20d3 e576 e56e f4e5 e56e 2075 6ee9 f473 ae80 9470 9470 91ae 91ae 4f6e e520 efe6 20f4 68e5 6d20 6861 7320 6ee5 76e5 f220 62e5 e56e 206d 6164 e580 942f 942f

01:08:54;03	9420 9420 94ae 94ae 9470 9470 91ae 91ae 6279 20f4 68e5 206d 616e 20f7 68ef 2068 6173 20f4 ef20 6d61 6be5 20e9 f4ae 942f 942f

01:08:56;27	942c 942c

01:08:59;04	9420 9420 94ae 94ae 9454 9454 c16e 6420 6eef 62ef 6479 20f4 e5ec ec73 94f2 94f2 97a1 97a1 f468 e520 67ef 6464 616d 6e20 ec61 6e64 ecef f264 ae80 942f 942f

01:09:02;20	942c 942c

01:09:02;23	9420 9420 94ae 94ae 9470 9470 97a1 97a1 c8e5 20f4 68e9 6e6b 7320 e9f4 a773 2061 20f4 e56e ad64 6179 20ea ef62 ae80 942f 942f

01:09:05;07	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 942c 942c 8080 5768 61f4 a773 2061 20f4 e56e ad64 6179 20ea ef62 bf80 942f 942f

01:09:07;13	942c 942c

01:09:07;24	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 ceef f468 e96e 672c 20cd f2ae 20c1 7661 6be9 616e a180 942f 942f

01:09:09;12	942c 942c

01:09:11;14	9420 9420 94ae 94ae 9470 9470 91ae 91ae d0f2 e576 e9ef 7573 ec79 20ef 6e20 a254 7562 e520 c2e5 6e64 e5f2 73a2 aeae ae80 942f 942f

01:09:12;19	9420 9420 94ae 94ae 94d0 94d0 91ae 91ae e6ef 75f2 2064 6179 732c 2073 e576 e56e f4e5 e56e 2075 6ee9 f473 2c20 616e 6480 9470 9470 97a1 97a1 91ae 91ae ef6e e520 942c 942c 76e5 f279 206e e5f2 76ef 7573 2061 7070 f2e5 6ef4 e9e3 e5ae 942f 942f

01:09:16;24	9420 9420 94ae 94ae 9452 9452 91ae 91ae 49f4 a773 2054 75e5 7364 6179 2c20 616e 6420 c475 6be5 94f2 94f2 97a1 97a1 91ae 91ae 6861 7320 6eef f420 62e5 e56e 20f4 ef20 62e5 64ae 942f 942f

01:09:20;21	942c 942c

01:09:23;01	9420 9420 94ae 94ae 94f2 94f2 97a2 97a2 91ae 91ae 5475 e573 6461 79ae 20d3 e9f8 2061 ae6d ae80 942f 942f

01:09:24;13	9420 9420 94ae 94ae 94d0 94d0 9723 9723 91ae 91ae 4ce5 6164 2067 942c 942c ec61 7373 2067 efe5 7320 73ef e6f4 2061 f480 9470 9470 91ae 91ae 61f2 ef75 6e64 20e5 ece5 76e5 6e20 6875 6e64 f2e5 6420 64e5 67f2 e5e5 73ae 942f 942f

01:09:28;16	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 91ae 91ae d9ef 7520 6861 76e5 206d 6179 62e5 20e6 ef75 f220 73e5 e3ef 6e64 7380 9470 9470 97a2 97a2 91ae 91ae 942c 942c 8080 f4ef 2064 ef20 73ef 6de5 f468 e96e 6720 6162 ef75 f420 e9f4 ae80 942f 942f

01:09:33;17	942c 942c

01:09:37;20	9420 9420 94ae 94ae 9470 9470 9723 9723 52ef ecec 20e9 f4ae 20cb e5e5 7020 f2ef ecec e96e 6720 e9f4 ae80 942f 942f

01:09:39;24	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 942c 942c 8080 49e6 2079 ef75 2073 f4ef 702c 20e9 f420 7361 6773 ae80 942f 942f

01:09:42;02	942c 942c

01:09:44;06	9420 9420 94ae 94ae 9452 9452 97a2 97a2 ceef f720 ef75 f420 efe6 20f4 68e5 20e6 e9f2 e5ae 94f2 94f2 9723 9723 c2f2 e561 f468 e52c 2061 6e64 2062 e56e 64ae 942f 942f

01:09:47;28	942c 942c

01:09:48;04	9420 9420 94ae 94ae 94f4 94f4 97a2 97a2 5b73 efe6 f420 7075 e6e6 5d80 942f 942f

01:09:49;11	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 d9ef 7520 62ec eff7 20e9 942c 942c 6ef4 ef20 e9f4 2073 ef20 f468 e520 f761 ecec 94f2 94f2 9723 9723 64ef e573 6ea7 f420 e3ef ecec 6170 73e5 ae80 942f 942f

01:09:52;25	9420 9420 94ae 94ae 9452 9452 97a1 97a1 ceef f420 6861 f264 ae20 4ce9 6be5 2079 ef75 a7f2 e580 94f2 94f2 942c 942c 97a2 97a2 e6ef 6767 e96e 6720 7570 2061 206d e9f2 f2ef f2ae 942f 942f

01:09:56;22	942c 942c

01:09:57;25	9420 9420 94ae 94ae 9470 9470 c8ef f720 64ef 2079 ef75 206b 6eef f720 f768 e56e 20e9 f4a7 7320 f2e9 6768 f4bf 942f 942f

01:10:00;12	9420 9420 94ae 94ae 94d0 94d0 9723 9723 49f4 20ec 942c 942c e9e5 7320 64ef f76e 20ef 6e20 f468 e520 7061 70e5 f280 94f2 94f2 9723 9723 616e 6420 73f4 ef70 7320 61f2 6775 e96e 67ae 942f 942f

01:10:04;14	942c 942c

01:10:11;01	9420 9420 94ae 94ae 94f4 94f4 5b67 ec61 7373 20f4 e96e 6be9 6e67 5d80 942f 942f

01:10:12;15	9420 9420 94ae 94ae 9470 9470 942c 942c 8080 97a1 97a1 5468 61f4 a773 20f4 68e5 20e3 ef6d 62ae 204f 6ee5 20ef e620 e6e9 76e5 ae80 942f 942f

01:10:15;07	942c 942c

01:10:19;08	9420 9420 94ae 94ae 94f2 94f2 91ae 91ae c279 206e efef 6e2c 2068 e520 6861 7320 f468 f2e5 e5ae 942f 942f

01:10:21;17	942c 942c

01:10:23;03	9420 9420 94ae 94ae 9452 9452 91ae 91ae c279 20f4 f7ef 20ef a7e3 ecef e36b 2c20 68e5 2068 6173 94f4 94f4 97a1 97a1 91ae 91ae f468 f2e5 e520 6167 61e9 6eae 942f 942f

01:10:26;11	942c 942c

01:10:26;17	9420 9420 94ae 94ae 94f2 94f2 97a2 97a2 c4ef 6ea7 f420 7361 7920 616e 79f4 68e9 6e67 ae80 942f 942f

01:10:28;10	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 942c 942c 8080 4920 64e9 646e a7f4 2073 6179 2061 6e79 f468 e96e 67ae 942f 942f

01:10:30;14	9420 9420 94ae 94ae 942c 942c 94f2 94f2 97a2 97a2 d9ef 7520 f7e5 f2e5 2062 f2e5 61f4 68e9 6e67 ae80 942f 942f

01:10:32;18	942c 942c

01:10:33;28	9420 9420 94ae 94ae 9470 9470 d3ef 20f4 68e9 7320 f761 7320 62ef 6e64 efae 20c1 ecec 20ef e620 f468 e973 ae80 942f 942f

01:10:35;29	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 d3ef 6de5 62ef 6479 20e6 e9f8 e564 2061 2062 75ec ece5 f420 68ef ece5 9470 9470 9723 9723 942c 942c 8080 f7e9 f468 2062 ef6e 64ef 2061 6e64 2061 2073 ef75 7020 e361 6eae 942f 942f

01:10:40;27	942c 942c

01:10:41;03	9420 9420 94ae 94ae 94f2 94f2 97a2 97a2 49f4 a773 2061 2062 75ec ece5 f420 68ef ece5 bf80 942f 942f

01:10:43;02	9420 9420 942c 942c 94ae 94ae 94f4 94f4 97a2 97a2 49f4 a773 20f4 68f2 e5e5 ae80 942f 942f

01:10:44;24	942c 942c

01:10:45;05	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 4576 e5f2 7962 ef64 79a7 7320 6120 e3f2 e9f4 e9e3 ae80 942f 942f

01:10:47;11	942c 942c

01:10:48;04	9420 9420 94ae 94ae 9470 9470 4920 ece5 61f2 6ee5 6420 f4ef 20f7 e5ec 6420 e96e 20f4 68e9 7320 7370 eff4 ae80 942f 942f

01:10:50;16	9420 9420 94ae 94ae 9452 9452 4920 f761 7320 e5ec e576 e56e 942c 942c ae20 c461 6420 7075 f420 6de5 94f4 94f4 ef6e 2061 206d e9ec 6b20 e3f2 61f4 e5ae 942f 942f

01:10:53;26	9420 9420 94ae 94ae 9454 9454 c8e5 942c 942c 2073 61e9 642c 20a2 cde9 ea61 2c80 94f2 94f2 9723 9723 64ef 6ea7 f420 ecef ef6b 2061 f420 e9f4 aea2 942f 942f

01:10:56;21	9420 9420 94ae 94ae 9470 9470 97a2 97a2 d3ef 20ef 942c 942c e620 e3ef 75f2 73e5 2049 20ec efef 6be5 6420 61f4 20e9 f4ae 942f 942f

01:10:59;14	9420 9420 942c 942c 94ae 94ae 9452 9452 97a1 97a1 91ae 91ae c8e5 f220 e661 f468 e5f2 2c20 45f2 6ee5 73f4 ef2c 9470 9470 97a2 97a2 91ae 91ae 73f4 61f2 f4e5 6420 f468 e520 7368 ef70 20e9 6e20 31b9 b638 ae80 942f 942f

01:11:02;27	9420 9420 94ae 94ae 9452 9452 91ae 91ae d368 e520 6861 7320 6be5 70f4 2068 e973 206e 616d e580 94f4 94f4 91ae 91ae ef6e 20f4 68e5 20f4 f275 e36b ae80 942f 942f

01:11:06;06	942c 942c

01:11:06;21	9420 9420 94ae 94ae 9470 9470 97a1 97a1 91b3 91b3 d920 7061 f261 20f1 75dc bf20 49f4 a773 2073 f4e9 ecec 20f4 f275 e5ae 942f 942f

01:11:09;13	942c 942c

01:11:12;04	9420 9420 94ae 94ae 9452 9452 9723 9723 c8e5 a773 2073 f4e9 ecec 204f f2f4 e567 61ae 94f2 94f2 49a7 6d20 73f4 e9ec ec20 f468 e520 6461 7567 68f4 e5f2 ae80 942f 942f

01:11:15;26	942c 942c

01:11:16;22	9420 9420 94ae 94ae 9470 9470 91ae 91ae 57e5 646e e573 6461 79ae 2054 68e5 ef20 67e5 f473 2068 e973 20f4 eff2 e368 ae80 942f 942f

01:11:19;18	942c 942c

01:11:21;12	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 49f4 a773 2061 20f4 f7e5 6ef4 79ad e96e e368 2073 f4f2 61e9 6768 f480 9470 9470 9723 9723 f7e9 f468 20ef 6ee5 2062 e56e 6420 ef6e 20f4 68e5 20e5 6e64 ae80 942f 942f

01:11:26;01	9420 9420 94ae 94ae 942c 942c 94f2 94f2 97a2 97a2 c120 e368 e9ec 6420 e3ef 75ec 6420 64ef 20e9 f4ae 942f 942f

01:11:27;26	9420 9420 94ae 94ae 942c 942c 8080 9470 9470 9723 9723 c4e9 6420 79ef 7520 64ef 20e9 f420 6173 2061 20e3 68e9 ec64 bf80 942f 942f

01:11:30;10	9420 9420 942c 942c 94ae 94ae 94f4 94f4 97a2 97a2 4920 f761 7320 6275 7379 ae80 942f 942f

01:11:32;02	942c 942c

01:11:38;18	9420 9420 94ae 94ae 94f4 94f4 5bf4 eff2 e368 20e9 676e e9f4 e96e 675d 942f 942f

01:11:40;08	942c 942c

01:11:40;27	9420 9420 94ae 94ae 9476 9476 97a1 97a1 4f6b 6179 ae80 942f 942f

01:11:42;14	942c 942c

01:11:45;01	9420 9420 94ae 94ae 94f2 94f2 9723 9723 52ef ecec e96e 67ae 2052 efec ece9 6e67 ae80 942f 942f

01:11:46;26	942c 942c

01:11:47;05	9420 9420 94ae 94ae 94f2 94f2 9723 9723 49f4 a773 2067 e5f4 f4e9 6e67 2073 efe6 f4ae 942f 942f

01:11:48;27	9420 9420 94ae 94ae 94f2 94f2 942c 942c c4ef 6ea7 f420 f4e5 ecec 206d e5ae 2054 e5ec ec20 e9f4 ae80 942f 942f

01:11:51;04	942c 942c

01:11:51;07	9420 9420 94ae 94ae 94f2 94f2 9723 9723 4f75 f420 efe6 20f4 68e5 20e6 e9f2 e5ae aeae 942f 942f

01:11:52;28	9420 9420 942c 942c 8080 94ae 94ae 94f4 94f4 97a1 97a1 5b67 ec61 7373 20e3 f261 e36b 735d 942f 942f

01:11:54;22	942c 942c

01:11:58;09	9420 9420 94ae 94ae 94f4 94f4 97a2 97a2 4f68 2c20 e3ef 6de5 20ef 6ea1 942f 942f

01:11:59;29	942c 942c

01:12:02;24	9420 9420 94ae 94ae 94f4 94f4 97a1 97a1 5768 61f4 2068 6170 70e5 6ee5 64bf 942f 942f

01:12:04;09	9420 9420 94ae 94ae 94f2 94f2 942c 942c 8080 9723 9723 4920 73f4 ef70 70e5 6420 f2ef ecec e96e 67ae 942f 942f

01:12:05;28	9420 9420 94ae 94ae 9470 9470 9723 9723 942c 942c 8080 5768 7920 64e9 6420 79ef 7520 73f4 ef70 20f2 efec ece9 6e67 bf80 942f 942f

01:12:08;12	942c 942c

01:12:08;16	9420 9420 94ae 94ae 94f4 94f4 4920 f761 7320 f468 e96e 6be9 6e67 ae80 942f 942f

01:12:09;28	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 942c 942c 8080 5468 e5f2 e5a7 7320 79ef 75f2 20f4 f2ef 7562 ece5 ae80 942f 942f

01:12:12;08	942c 942c

01:12:12;12	9420 9420 94ae 94ae 9452 9452 97a1 97a1 91ae 91ae 5468 e520 73e5 e3ef 6e64 20ef 6ee5 20ec 6173 f473 94f2 94f2 9723 9723 91ae 91ae e5ec e576 e56e 2073 e5e3 ef6e 6473 ae80 942f 942f

01:12:15;18	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 942c 942c 8080 4920 e361 6ea7 f420 e6e5 e5ec 20e9 f4ae 2049 2064 ef6e a7f4 206b 6eef f780 9470 9470 f768 61f4 2049 a76d 2073 7570 70ef 73e5 6420 f4ef 2062 e520 e6e5 e5ec e96e 67ae 942f 942f

01:12:21;07	942c 942c

01:12:23;28	9420 9420 94ae 94ae 94f2 94f2 9723 9723 c7e9 76e5 206d e520 79ef 75f2 2068 616e 64ae 942f 942f

01:12:25;13	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 942c 942c 43ec ef73 e520 79ef 75f2 20e5 79e5 73ae 20d9 ef75 20e6 e5e5 ec20 e9f4 94f2 94f2 67e5 f420 68e5 6176 79bf 2052 e967 68f4 20f4 68e5 f2e5 bf80 942f 942f

01:12:29;15	942c 942c

01:12:30;01	9420 9420 94ae 94ae 9476 9476 aeae aed9 e561 68ae 942f 942f

01:12:31;07	9420 9420 94ae 94ae 9470 9470 5468 61f4 a773 20e9 942c 942c f4ae 2054 6861 f4a7 7320 f468 e520 f768 efec e520 eaef 62ae 942f 942f

01:12:34;02	9420 9420 94ae 94ae 9470 9470 97a2 97a2 942c 942c 4576 e5f2 79f4 68e9 6e67 20e5 ec73 e520 e973 2073 f7e5 e570 e96e 67ae 942f 942f

01:12:36;21	942c 942c

01:12:37;00	9420 9420 94ae 94ae 9452 9452 97a1 97a1 91ae 91ae 5468 e520 e6ef 75f2 f468 20ef 6ee5 20f4 616b e573 94f2 94f2 97a2 97a2 91ae 91ae 6120 6de9 6e75 f4e5 2061 6e64 20f4 e56e ae80 942f 942f

01:12:40;20	942c 942c

01:12:45;10	9420 9420 94ae 94ae 94f2 94f2 97a2 97a2 d075 f420 e9f4 20ef 6e20 f468 e520 7061 70e5 f2ae 942f 942f

01:12:47;07	942c 942c

01:12:50;27	9420 9420 94ae 94ae 9476 9476 97a2 97a2 c875 68ae 942f 942f

01:12:52;13	942c 942c

01:12:55;03	9420 9420 94ae 94ae 9476 9476 97a1 97a1 c475 6be5 bf80 942f 942f

01:12:56;20	942c 942c

01:12:56;28	9420 9420 94ae 94ae 94f4 94f4 49f4 a773 20ec 79e9 6e67 2064 eff7 6eae 942f 942f

01:12:58;20	942c 942c

01:12:59;05	9420 9420 94ae 94ae 94f4 94f4 97a1 97a1 4973 20f4 6861 f420 67ef ef64 bf80 942f 942f

01:13:00;08	9420 9420 94ae 94ae 9452 9452 5468 61f4 a773 20f4 68e5 206e e9e3 e573 f420 f468 e96e 6780 9470 9470 942c 942c 8080 9723 9723 68e5 a773 20e5 76e5 f220 7361 e964 20f4 ef20 616e 7962 ef64 79ae 942f 942f

01:13:04;18	9420 9420 94ae 94ae 94d0 94d0 942c 942c 91ae 91ae 5468 75f2 7364 6179 ae20 d3e5 76e5 6ef4 e5e5 6e20 756e e9f4 7320 62e5 6ef4 2c80 9470 9470 97a1 97a1 91ae 91ae 616e 6420 6eef f420 ef6e e520 efe6 20f4 68e5 6d20 ece9 6768 f473 ae80 942f 942f

01:13:09;05	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 91ae 91ae 46e9 f273 f42c 20e5 76e5 f279 20f4 7562 e520 6861 7320 f4ef 2062 e580 9470 9470 9723 9723 942c 942c 91ae 91ae e3ec e561 6ee5 6420 e6f2 ef6d 20f4 68e5 20e9 6e73 e964 e5ae 942f 942f

01:13:13;07	9420 9420 94ae 94ae 9470 9470 97a1 97a1 91ae 91ae 5468 e579 2064 ef20 e9f4 20f7 e9f4 6820 e5ec e5e3 f4f2 e9e3 e9f4 79ae 942f 942f

01:13:15;01	9420 9420 94ae 94ae 94d0 94d0 9723 9723 91ae 91ae 49f4 a773 20e3 61ec ece5 6420 62ef 6d62 61f2 64e9 6e67 2c80 9470 9470 9723 9723 91ae 91ae 942c 942c 616e 6420 e9f4 20e9 7320 e5f8 61e3 f4ec 7920 f468 61f4 ae80 942f 942f

01:13:17;18	9420 9420 94ae 94ae 94d0 94d0 9723 9723 4576 e5f2 7962 ef64 7920 62e5 68e9 6e64 20f4 68e5 20ec e96e e5ae 9470 9470 97a2 97a2 5468 e5ef 2c20 6861 6e64 7320 e96e 2079 ef75 f220 70ef e36b e5f4 73ae 942f 942f

01:13:21;15	9420 9420 94ae 94ae 94d0 94d0 91ae 91ae 54f7 e56e f479 20f4 68ef 7573 616e 6420 76ef ecf4 7320 68e5 61f4 7320 f468 e580 9470 9470 91ae 91ae 942c 942c 8080 67ec 6173 7320 f4ef 20e6 ef75 f220 6875 6e64 f2e5 6420 64e5 67f2 e5e5 7380 942f 942f

01:13:25;16	9420 9420 94ae 94ae 94d0 94d0 9723 9723 91ae 91ae 616e 6420 6275 f26e 7320 efe6 e620 e576 e5f2 79f4 68e9 6e67 94f2 94f2 97a2 97a2 91ae 91ae f468 61f4 20e9 736e a7f4 2067 ec61 7373 ae80 942f 942f

01:13:29;06	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 942c 942c 5bec ef75 6420 e5ec e5e3 f4f2 e9e3 61ec 2068 756d 5d80 942f 942f

01:13:30;09	9420 9420 94ae 94ae 9452 9452 54f7 ef20 6875 6e64 f2e5 64ae 2054 f7ef ade6 e9e6 f479 ae80 94f4 94f4 5761 f4e3 6820 f468 e520 7061 70e5 f2ae 942f 942f

01:13:32;21	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 91ae 91ae 5768 e56e 2061 2073 f4f2 e970 20ef e620 6ee5 f773 7061 70e5 f280 9470 9470 97a1 97a1 91ae 91ae 73e3 eff2 e368 e573 942c 942c 20ef 6e20 f468 e520 67ec 6173 732c 2073 f4ef 70ae 942f 942f

01:13:37;03	9420 9420 94ae 94ae 94f2 94f2 49f4 a773 2062 f2ef f76e a120 49f4 a773 2062 f2ef f76e a180 942f 942f

01:13:38;08	9420 9420 94ae 94ae 9452 9452 97a1 97a1 cbe9 ecec 20e9 f4ae 204c e5f4 20f4 68e5 2070 756d 7080 94f4 94f4 97a1 97a1 7075 ecec 20e9 f420 64ef f76e ae80 942f 942f

01:13:40;10	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 91ae 91ae 5468 e520 7075 6d70 2064 f261 6773 20ef 75f4 20f4 68e5 2064 e9f2 f480 9470 9470 97a2 97a2 91ae 91ae 616e 6420 942c 942c ece5 6176 e573 2061 ec6d ef73 f420 6eef f468 e96e 67ae 942f 942f

01:13:43;27	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 91ae 91ae c120 67ef ef64 2076 61e3 7575 6d20 e973 2061 206d e9ec ece9 ef6e f468 94f2 94f2 91ae 91ae efe6 20f4 68e5 2061 e9f2 20f7 e520 62f2 e561 f468 e5ae 942f 942f

01:13:47;15	9420 9420 94ae 94ae 94d0 94d0 97a2 97a2 5468 f2e5 e520 6de9 e3f2 ef6e 73ae 2054 f7ef ae20 c8ef ec64 20e9 f480 9470 9470 9723 9723 f468 e5f2 e5ae 942c 942c 20c7 e976 e520 6de5 20f4 68e5 2061 f267 ef6e ae80 942f 942f

01:13:50;23	9420 9420 94ae 94ae 94d0 94d0 9723 9723 91ae 91ae 5468 e56e 2061 2062 f2e5 61f4 6820 efe6 2061 f267 ef6e 2c80 9470 9470 9723 9723 91ae 91ae 616e 6420 ef6e e520 64f2 ef70 20ef e620 6de5 f2e3 75f2 79ae 942f 942f

01:13:54;06	9420 9420 94ae 94ae 94d0 94d0 97a1 97a1 cde5 f2e3 75f2 7920 6d61 6be5 7320 e9f4 2062 ec75 e5ae 2057 e9f4 68ef 75f4 9470 9470 9723 9723 942c 942c e9f4 2079 ef75 2067 e5f4 2061 2073 6164 20ec 6176 e56e 64e5 f2ae 942f 942f

01:13:57;17	9420 9420 94ae 94ae 9452 9452 97a2 97a2 ceef 62ef 6479 2064 f2e9 6e6b 7320 756e 64e5 f280 94f4 94f4 6120 7361 6420 ec61 76e5 6e64 e5f2 ae80 942f 942f

01:14:00;21	942c 942c

01:14:06;12	9420 9420 94ae 94ae 94f4 94f4 5b73 f7e9 f4e3 6820 e3ec e9e3 6b73 5d80 942f 942f

01:14:08;02	942c 942c

01:14:10;21	9420 9420 94ae 94ae 94f4 94f4 97a1 97a1 43ef 6de5 20ef 6e2c 2062 6162 79ae 942f 942f

01:14:12;12	942c 942c

01:14:16;21	9420 9420 94ae 94ae 94f4 94f4 9723 9723 5bec eff7 2068 756d 5d80 942f 942f

01:14:18;10	942c 942c

01:14:18;23	9420 9420 94ae 94ae 9476 9476 97a1 97a1 5768 ef61 ae80 942f 942f

01:14:20;10	942c 942c

01:14:23;02	9420 9420 94ae 94ae 94f4 94f4 97a2 97a2 5468 e5f2 e520 68e5 20e9 73ae 942f 942f

01:14:24;22	942c 942c

01:14:28;19	9420 9420 94ae 94ae 94f2 94f2 97a1 97a1 91ae 91ae d3e9 f8f4 e5e5 6e20 756e e9f4 7320 ece9 6768 f4ae 942f 942f

01:14:30;25	942c 942c

01:14:31;02	9420 9420 94ae 94ae 9470 9470 97a2 97a2 91ae 91ae 5468 e520 73e5 76e5 6ef4 e5e5 6ef4 6820 64ef e573 206e eff4 ae80 942f 942f

01:14:33;16	942c 942c

01:14:36;05	9420 9420 94ae 94ae 94f2 94f2 9723 9723 5768 e9e3 6820 ef6e e520 e973 20f4 6861 f4bf 942f 942f

01:14:37;29	942c 942c

01:14:38;12	9420 9420 94ae 94ae 9154 9154 9723 9723 49f4 a773 206d e96e e5ae 942f 942f

01:14:40;01	942c 942c

01:14:40;25	9420 9420 94ae 94ae 94f2 94f2 97a2 97a2 49f4 20e9 736e a7f4 20f4 68e5 2067 ec61 7373 ae80 942f 942f


… (the rest is in the original file)
```

## TBN-104\_SYND\_v3\_exceptions.csv

[Open the file](output/TBN-104_SYND_v3_exceptions.csv) · CSV table, 8 KB

| ITEM | CODE | REC\_IN | REC\_OUT | REEL | SRC\_CAP | VALUE | TEXT | ACTION |
|---|---|---|---|---|---|---|---|---|
| 1 | LATE | 01:00:00;02 | 01:00:01;14 | TBN104M | 113 | 12 frames late | What did he say? | First caption of the act. Its words start at 01:00:00;02. It goes up at 01:00:00;14 because nothing can be sent before the act starts. Take out 4 characters, or pass it as it is. |
| 2 | TRIM | 01:00:30;29 | 01:00:31;29 | TBN104M | 202 | 24 of 36 frames kept | Oh, come on! | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 12 at the end. Take out any words you no longer hear. |
| 3 | DROP | 01:02:28;12 | 01:02:29;12 | TBN104M | 29 | 30 of 101 frames survive | Everybody came. Ballplayers. \| Bandleaders. Two mayors. | Left out of the caption file. 30 of 101 frames of its sound still play here. Listen. If you can make it out, write a caption that fits. |
| 4 | TRIM | 01:02:29;12 | 01:02:31;05 | TBN104M | 31 | 53 of 82 frames kept | My father washed dishes \| under this sign. | Play it with the new sound. Frames cut: 29 at the start, 0 in the middle, 0 at the end. Take out any words you no longer hear. |
| 5 | NOSRC | 01:03:44;24 | 01:03:49;09 | TBNBMP |   | 135 frames of speech |   | Speech with no captions. Listen from REC\_IN to REC\_OUT and write them. Nothing may be sent outside the act, 01:00:00;00 to 01:03:49;09. |
| 6 | LATE | 01:03:51;15 | 01:03:53;21 | TBN104M | 58 | 26 frames late | A neon sign is a \| simple machine. | First caption of the act. Its words start at 01:03:51;15. It goes up at 01:03:52;11 because nothing can be sent before the act starts. Take out 32 characters, or pass it as it is. |
| 7 | DROP | 01:04:31;11 | 01:04:31;15 | TBN104M | 68 | 4 of 36 frames survive | \[metal scraping\] | Left out of the caption file. 4 of 36 frames of its sound still play here. Listen. If you can make it out, write a caption that fits. |
| 8 | TRIM | 01:06:24;15 | 01:06:26;12 | TBN104M | 100 | 57 of 69 frames kept | How do we know \| what color it was? | Play it with the new sound. Frames cut: 0 at the start, 12 in the middle, 0 at the end. Take out any words you no longer hear. |
| 9 | TRIM | 01:07:14;25 | 01:07:16;08 | TBN104M | 114 | 22 of 36 frames kept | Friday. | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 14 at the end. Take out any words you no longer hear. |
| 10 | LATE | 01:07:15;19 | 01:07:18;25 | TBN104M | 115 | 19 frames late | Friday is four days. That bird \| has eleven dead units, Marisol. | Its words start at 01:07:15;19. It goes up at 01:07:16;08 because the words take that long to send. Take out 18 characters, or join it with the caption before it. |
| 11 | TRIM | 01:07:19;05 | 01:07:20;17 | TBN104M | 116 | 22 of 36 frames kept | Ten. | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 14 at the end. Take out any words you no longer hear. |
| 12 | LATE | 01:07:19;29 | 01:07:23;04 | TBN104M | 117 | 18 frames late | Eleven. I counted the foot twice \| because I didn't believe it. | Its words start at 01:07:19;29. It goes up at 01:07:20;17 because the words take that long to send. Take out 16 characters, or join it with the caption before it. |
| 13 | TRIM | 01:07:23;14 | 01:07:24;27 | TBN104M | 118 | 28 of 36 frames kept | It's eleven. | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 8 at the end. Take out any words you no longer hear. |
| 14 | LATE | 01:07:24;14 | 01:07:27;28 | TBN104M | 119 | 13 frames late | Nobody asked the barrel, Theo. \| Eleven. Fine. Can we do eleven? | Its words start at 01:07:24;14. It goes up at 01:07:24;27 because the words take that long to send. Take out 6 characters, or join it with the caption before it. |
| 15 | TRIM | 01:07:27;28 | 01:07:29;11 | TBN104M | 120 | 20 of 36 frames kept | No. | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 16 at the end. Take out any words you no longer hear. |
| 16 | LATE | 01:07:28;19 | 01:07:31;27 | TBN104M | 121 | 22 frames late | You did fourteen in three days \| for the bowling alley in Reseda. | Its words start at 01:07:28;19. It goes up at 01:07:29;11 because the words take that long to send. Take out 24 characters, or join it with the caption before it. |
| 17 | TRIM | 01:07:48;09 | 01:07:49;21 | TBN104M | 127 | 42 of 52 frames kept | I'd have to do it over. | Play it with the new sound. Frames cut: 0 at the start, 10 in the middle, 0 at the end. Take out any words you no longer hear. |
| 18 | TRIM | 01:08:02;08 | 01:08:05;12 | TBN104M | 130 | 78 of 94 frames kept | That's bullshit, and you \| know it. He's not ready. | Play it with the new sound. Frames cut: 0 at the start, 16 in the middle, 0 at the end. Take out any words you no longer hear. |
| 19 | MUTE | 01:08:02;28 | 01:08:03;14 | TBN104M | 130 | 16 frames silenced | That's bullshit, and you \| know it. He's not ready. | The sound is silenced here. Find the word that is missing from the sound. If the caption still shows it, change the caption to match. |
| 20 | TRIM | 01:08:31;25 | 01:08:32;25 | TBN104M | 137 | 21 of 36 frames kept | No. | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 15 at the end. Take out any words you no longer hear. |
| 21 | TRIM | 01:08:32;16 | 01:08:33;17 | TBN104M | 138 | 21 of 36 frames kept | Why? | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 15 at the end. Take out any words you no longer hear. |
| 22 | SHORT | 01:08:32;16 | 01:08:33;17 | TBN104M | 138 | 22 frames on screen, 30 needed | Why? | Too quick to read and the next caption is due. Join it with the caption before or after it. |
| 23 | TRIM | 01:08:33;07 | 01:08:34;08 | TBN104M | 139 | 21 of 36 frames kept | Because. | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 15 at the end. Take out any words you no longer hear. |
| 24 | SHORT | 01:08:33;07 | 01:08:34;08 | TBN104M | 139 | 21 frames on screen, 30 needed | Because. | Too quick to read and the next caption is due. Join it with the caption before or after it. |
| 25 | TRIM | 01:08:33;28 | 01:08:35;08 | TBN104M | 140 | 30 of 36 frames kept | Duke. | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 6 at the end. Take out any words you no longer hear. |
| 26 | TRIM | 01:09:00;05 | 01:09:02;20 | TBN104M | 148 | 59 of 75 frames kept | And nobody tells \| the goddamn landlord. | Play it with the new sound. Frames cut: 0 at the start, 16 in the middle, 0 at the end. Take out any words you no longer hear. |
| 27 | MUTE | 01:09:01;11 | 01:09:01;27 | TBN104M | 148 | 16 frames silenced | And nobody tells \| the goddamn landlord. | The sound is silenced here. Find the word that is missing from the sound. If the caption still shows it, change the caption to match. |
| 28 | TRIM | 01:09:08;13 | 01:09:09;12 | TBN104M | 151 | 31 of 48 frames kept | Nothing, Mr. Avakian! | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 17 at the end. Take out any words you no longer hear. |
| 29 | SHORT | 01:09:08;13 | 01:09:09;12 | TBN104M | 151 | 29 frames on screen, 30 needed | Nothing, Mr. Avakian! | It has to be off before this act ends at 01:09:09;14. Join it with the caption before it, or pass it as it is. |
| 30 | LATE | 01:09:11;18 | 01:09:13;21 | TBN104P | 5 | 20 frames late | Previously on "Tube Benders"... | First caption of the act. Its words start at 01:09:11;18. It goes up at 01:09:12;08 because nothing can be sent before the act starts. Take out 20 characters, or pass it as it is. |
| 31 | DROP | 01:09:21;01 | 01:09:21;18 | TBN104M | 151 | 17 of 48 frames survive | Nothing, Mr. Avakian! | Left out of the caption file. 17 of 48 frames of its sound still play here. Listen. If you can make it out, write a caption that fits. |
| 32 | DROP | 01:10:33;10 | 01:10:33;20 | TBN104M | 173 | 10 of 95 frames survive | Across the shop, Marisol \| is rebuilding the steel. | Left out of the caption file. 10 of 95 frames of its sound still play here. Listen. If you can make it out, write a caption that fits. |
| 33 | TRIM | 01:12:26;21 | 01:12:29;15 | TBN104M | 213 | 84 of 99 frames kept | Close your eyes. You feel it \| get heavy? Right there? | Play it with the new sound. Frames cut: 0 at the start, 15 in the middle, 0 at the end. Take out any words you no longer hear. |
| 34 | TRIM | 01:14:47;17 | 01:14:48;26 | TBN104M | 255 | 41 of 51 frames kept | Your glass is fine, kid. | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 10 at the end. Take out any words you no longer hear. |
| 35 | NOSRC | 01:14:50;28 | 01:14:54;04 | TBNBMP |   | 96 frames of speech |   | Speech with no captions. Listen from REC\_IN to REC\_OUT and write them. Nothing may be sent outside the act, 01:14:50;28 to 01:18:47;28. |
| 36 | DROP | 01:15:15;08 | 01:15:15;12 | TBN104M | 265 | 4 of 44 frames survive | \[crane motor whirring\] | Left out of the caption file. 4 of 44 frames of its sound still play here. Listen. If you can make it out, write a caption that fits. |
| 37 | TRIM | 01:18:44;28 | 01:18:47;26 | TBN104P | 15 | 90 of 102 frames kept | If he touches that marquee, \| I'm calling my mother. | Play it with the new sound. Frames cut: 0 at the start, 0 in the middle, 12 at the end. Take out any words you no longer hear. |

## TBN-104\_SYND\_v3\_log.csv

[Open the file](output/TBN-104_SYND_v3_log.csv) · CSV table, 35 KB

| SEQ | REEL | SRC\_CAP | SRC\_IN | SRC\_OUT | MAPPED\_IN | DISP\_IN | DISP\_OUT | SHIFT | DUR | STATUS | TEXT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | TBN104M | 113 | 01:08:54:09 | 01:08:55:15 | 01:00:00;02 | 01:00:00;14 | 01:00:01;14 | 12 | 30 | LATE | What did he say? |
| 2 | TBN104M | 114 | 01:08:56:07 | 01:08:57:13 | 01:00:02;00 | 01:00:02;00 | 01:00:03;06 | 0 | 36 | OK | Friday. |
| 3 | TBN104M | 115 | 01:08:58:05 | 01:09:01:11 | 01:00:03;28 | 01:00:03;28 | 01:00:07;04 | 0 | 96 | OK | Friday is four days. That bird \| has eleven dead units, Marisol. |
| 4 | TBN104M | 266 | 01:19:41:14 | 01:19:42:22 | 01:00:07;29 | 01:00:07;29 | 01:00:09;07 | 0 | 38 | OK | Up. Up. Slow. Slow! |
| 5 | TBN104M | 267 | 01:19:43:10 | 01:19:44:26 | 01:00:09;25 | 01:00:09;25 | 01:00:11;11 | 0 | 46 | OK | It's swinging, Marisol. |
| 6 | TBN104M | 268 | 01:19:45:10 | 01:19:47:00 | 01:00:11;25 | 01:00:11;25 | 01:00:13;15 | 0 | 50 | OK | I can see it's swinging! |
| 7 | TBN104M | 269 | 01:19:47:20 | 01:19:49:01 | 01:00:14;05 | 01:00:14;05 | 01:00:15;16 | 0 | 41 | OK | Grab the tail line! |
| 8 | TBN104M | 270 | 01:19:49:15 | 01:19:50:24 | 01:00:16;00 | 01:00:16;00 | 01:00:17;09 | 0 | 39 | OK | Theo, GRAB THE TAIL! |
| 9 | TBN104M | 197 | 01:14:47:00 | 01:14:48:08 | 01:00:17;24 | 01:00:17;24 | 01:00:19;02 | 0 | 38 | OK | Rolling. Rolling. |
| 10 | TBN104M | 198 | 01:14:49:04 | 01:14:50:15 | 01:00:19;28 | 01:00:19;28 | 01:00:21;09 | 0 | 41 | OK | It's getting soft. |
| 11 | TBN104M | 199 | 01:14:50:29 | 01:14:52:16 | 01:00:21;23 | 01:00:21;23 | 01:00:23;10 | 0 | 47 | OK | Don't tell me. Tell it. |
| 12 | TBN104M | 200 | 01:14:53:06 | 01:14:54:12 | 01:00:24;00 | 01:00:24;00 | 01:00:25;06 | 0 | 36 | OK | Out of the fire... |
| 13 | TBN104M | 201 | 01:14:54:28 | 01:14:56:04 | 01:00:25;22 | 01:00:25;22 | 01:00:26;28 | 0 | 36 | OK | \[glass cracks\] |
| 14 | TBN104M | 202 | 01:15:00:05 | 01:15:01:11 | 01:00:30;29 | 01:00:30;29 | 01:00:31;29 | 0 | 30 | TRIM | Oh, come on! |
| 15 | TBN104M | 1 | 01:00:03:02 | 01:00:06:02 | 01:00:32;23 | 01:00:32;23 | 01:00:35;23 | 0 | 90 | OK | ♪ \[slide guitar\] ♪ |
| 16 | TBN104M | 2 | 01:00:10:17 | 01:00:14:19 | 01:00:40;08 | 01:00:40;08 | 01:00:44;10 | 0 | 122 | OK | Los Angeles once had more neon \| than any city west of Chicago. |
| 17 | TBN104M | 3 | 01:00:14:19 | 01:00:17:09 | 01:00:44;10 | 01:00:44;10 | 01:00:47;00 | 0 | 80 | OK | Most of it went dark \| before you were born. |
| 18 | TBN104M | 4 | 01:00:17:09 | 01:00:21:04 | 01:00:47;00 | 01:00:47;00 | 01:00:50;25 | 0 | 115 | OK | In a shop on San Fernando Road, \| four people turn it back on. |
| 19 | TBN104M | 6 | 01:00:24:00 | 01:00:25:09 | 01:00:51;25 | 01:00:51;25 | 01:00:53;04 | 0 | 39 | OK | We don't make signs. |
| 20 | TBN104M | 7 | 01:00:25:09 | 01:00:27:14 | 01:00:53;04 | 01:00:53;04 | 01:00:55;09 | 0 | 65 | OK | We bring them back \| from the dead. |
| 21 | TBN104M | 8 | 01:00:32:22 | 01:00:35:09 | 01:01:00;19 | 01:01:00;19 | 01:01:03;06 | 0 | 77 | OK | Glass doesn't care \| how your day is going. |
| 22 | TBN104M | 9 | 01:00:35:09 | 01:00:37:00 | 01:01:03;06 | 01:01:03;06 | 01:01:04;27 | 0 | 51 | OK | You rush it, it cracks. |
| 23 | TBN104M | 10 | 01:00:37:16 | 01:00:39:07 | 01:01:05;13 | 01:01:05;13 | 01:01:07;04 | 0 | 51 | OK | You baby it, it cracks. |
| 24 | TBN104M | 12 | 01:00:53:11 | 01:00:56:11 | 01:01:08;10 | 01:01:08;10 | 01:01:11;10 | 0 | 90 | OK | ♪ \[theme music\] ♪ |
| 25 | TBN104M | 13 | 01:01:11:11 | 01:01:14:14 | 01:01:26;10 | 01:01:26;10 | 01:01:29;13 | 0 | 93 | OK | The shop is called \| Ortega &amp; Daughter Electric. |
| 26 | TBN104M | 14 | 01:01:14:14 | 01:01:16:03 | 01:01:29;13 | 01:01:29;13 | 01:01:31;02 | 0 | 49 | OK | The daughter runs it now. |
| 27 | TBN104M | 15 | 01:01:27:19 | 01:01:31:08 | 01:01:32;24 | 01:01:32;24 | 01:01:36;13 | 0 | 109 | OK | It's Monday, and Marisol Ortega \| has a phone on each ear. |
| 28 | TBN104M | 16 | 01:01:32:02 | 01:01:33:20 | 01:01:37;07 | 01:01:37;07 | 01:01:38;25 | 0 | 48 | OK | No, sir, it's not an LED. |
| 29 | TBN104M | 17 | 01:01:34:04 | 01:01:35:13 | 01:01:39;09 | 01:01:39;09 | 01:01:40;18 | 0 | 39 | OK | Because it isn't. |
| 30 | TBN104M | 18 | 01:01:38:16 | 01:01:42:12 | 01:01:43;21 | 01:01:43;21 | 01:01:47;17 | 0 | 116 | OK | You want an LED, there's a guy \| in Vernon who'll sell you one. |
| 31 | TBN104M | 19 | 01:01:42:12 | 01:01:44:00 | 01:01:47;17 | 01:01:47;17 | 01:01:49;05 | 0 | 48 | OK | He'll sell you a hundred. |
| 32 | TBN104M | 21 | 01:01:55:21 | 01:01:57:04 | 01:01:49;29 | 01:01:49;29 | 01:01:51;12 | 0 | 43 | OK | MARISOL! It's here! |
| 33 | TBN104M | 22 | 01:02:01:27 | 01:02:05:23 | 01:01:56;05 | 01:01:56;05 | 01:02:00;03 | 0 | 116 | OK | "It" is eleven feet tall, and \| has been in a barn since 1974. |
| 34 | TBN104M | 23 | 01:02:08:18 | 01:02:09:24 | 01:02:02;28 | 01:02:02;28 | 01:02:04;04 | 0 | 36 | OK | Oh, wow. |
| 35 | TBN104M | 24 | 01:02:10:14 | 01:02:11:20 | 01:02:04;24 | 01:02:04;24 | 01:02:06;00 | 0 | 36 | OK | Oh, look at you. |
| 36 | TBN104M | 25 | 01:02:15:02 | 01:02:17:02 | 01:02:09;12 | 01:02:09;12 | 01:02:11;12 | 0 | 60 | OK | Look at him. That's a rooster. |
| 37 | TBN104M | 26 | 01:02:17:16 | 01:02:19:19 | 01:02:11;26 | 01:02:11;26 | 01:02:13;29 | 0 | 63 | OK | I know what a rooster is, Duke. |
| 38 | TBN104M | 27 | 01:02:27:27 | 01:02:31:24 | 01:02:22;07 | 01:02:22;07 | 01:02:26;04 | 0 | 117 | OK | The Blue Rooster stood over \| a supper club on Pico Boulevard |
| 39 | TBN104M | 28 | 01:02:31:24 | 01:02:33:06 | 01:02:26;04 | 01:02:26;04 | 01:02:27;16 | 0 | 42 | OK | for thirty-one years. |
| 40 | TBN104M | 31 | 01:02:52:17 | 01:02:55:09 | 01:02:29;12 | 01:02:29;12 | 01:02:31;05 | 0 | 53 | TRIM | My father washed dishes \| under this sign. |
| 41 | TBN104M | 32 | 01:02:55:23 | 01:02:57:10 | 01:02:31;19 | 01:02:31;19 | 01:02:33;06 | 0 | 47 | OK | First job in America. |
| 42 | TBN104M | 33 | 01:02:58:02 | 01:03:02:05 | 01:02:33;28 | 01:02:33;28 | 01:02:38;01 | 0 | 123 | OK | He used to say the rooster was \| the only one who stayed up late |
| 43 | TBN104M | 34 | 01:03:02:05 | 01:03:03:11 | 01:02:38;01 | 01:02:38;01 | 01:02:39;07 | 0 | 36 | OK | with him. |
| 44 | TBN104M | 37 | 01:03:19:09 | 01:03:20:27 | 01:02:40;15 | 01:02:40;15 | 01:02:42;03 | 0 | 48 | OK | Where did you find him? |
| 45 | TBN104M | 38 | 01:03:21:15 | 01:03:24:25 | 01:02:42;21 | 01:02:42;21 | 01:02:46;01 | 0 | 100 | OK | Bakersfield. A man was keeping \| tractors behind him. |
| 46 | TBN104M | 39 | 01:03:25:25 | 01:03:27:01 | 01:02:47;01 | 01:02:47;01 | 01:02:48;07 | 0 | 36 | OK | Did he plug it in? |
| 47 | TBN104M | 40 | 01:03:27:17 | 01:03:28:24 | 01:02:48;23 | 01:02:48;23 | 01:02:50;00 | 0 | 37 | OK | He plugged it in. |
| 48 | TBN104M | 41 | 01:03:29:16 | 01:03:30:22 | 01:02:50;22 | 01:02:50;22 | 01:02:51;28 | 0 | 36 | OK | Oh, no. |
| 49 | TBN104M | 42 | 01:03:31:06 | 01:03:32:22 | 01:02:52;12 | 01:02:52;12 | 01:02:53;28 | 0 | 46 | OK | There was... a noise. |
| 50 | TBN104M | 43 | 01:03:33:12 | 01:03:34:20 | 01:02:54;18 | 01:02:54;18 | 01:02:55;26 | 0 | 38 | OK | I bet there was. |
| 51 | TBN104M | 44 | 01:03:46:06 | 01:03:47:23 | 01:02:57;10 | 01:02:57;10 | 01:02:58;27 | 0 | 47 | OK | \[chain hoist rattling\] |
| 52 | TBN104M | 45 | 01:03:48:23 | 01:03:50:16 | 01:02:59;27 | 01:02:59;27 | 01:03:01;22 | 0 | 53 | OK | Easy. Easy! Watch the beak. |
| 53 | TBN104M | 46 | 01:03:51:04 | 01:03:52:10 | 01:03:02;10 | 01:03:02;10 | 01:03:03;16 | 0 | 36 | OK | Watching the beak. |
| 54 | TBN104M | 47 | 01:03:53:00 | 01:03:54:19 | 01:03:04;06 | 01:03:04;06 | 01:03:05;25 | 0 | 49 | OK | Theo, that's the tail. |
| 55 | TBN104M | 48 | 01:03:55:03 | 01:03:56:10 | 01:03:06;09 | 01:03:06;09 | 01:03:07;16 | 0 | 37 | OK | Watching the tail. |
| 56 | TBN104M | 49 | 01:04:05:12 | 01:04:08:24 | 01:03:16;18 | 01:03:16;18 | 01:03:20;00 | 0 | 102 | OK | Theo Banks has been \| an apprentice for eight months. |
| 57 | TBN104M | 50 | 01:04:08:24 | 01:04:11:28 | 01:03:20;00 | 01:03:20;00 | 01:03:23;04 | 0 | 94 | OK | He has bent four hundred feet \| of glass tubing. |
| 58 | TBN104M | 51 | 01:04:12:14 | 01:04:15:02 | 01:03:23;20 | 01:03:23;20 | 01:03:26;08 | 0 | 78 | OK | None of it has ever \| left the building. |
| 59 | TBN104M | 52 | 01:04:18:25 | 01:04:20:13 | 01:03:30;01 | 01:03:30;01 | 01:03:31;19 | 0 | 48 | OK | She keeps it in a barrel. |

… (248 more rows in the original file)

## TBN-104\_SYND\_v3\_summary.txt

[Open the file](output/TBN-104_SYND_v3_summary.txt) · text, 1 KB

```
Job: 26-0217, Tube Benders 104 - The Blue Rooster, SYND V3, run 2026-12-12 19:09:55
Captions read, TBN-104_MASTER_NDF.scc: 316
Captions read, TBN-104_PICKUPS_DF.scc: 15
Source captions not used at all, TBN-104_MASTER_NDF.scc: 28
Source captions not used at all, TBN-104_PICKUPS_DF.scc: 6
Caption appearances found: 312
Appearances placed in the new file: 307
Appearances dropped: 5
Exceptions, DROP: 5
Exceptions, TRIM: 18
Exceptions, LATE: 7
Exceptions, SHORT: 3
Exceptions, NOSRC: 2
Exceptions, MUTE: 2
Exceptions, NOFIT: 0
Act 1: 01:00:00;00 to 01:03:49;09, 6873 frames
Act 2: 01:03:51;09 to 01:09:09;14, 9533 frames
Act 3: 01:09:11;14 to 01:14:48;28, 10116 frames
Act 4: 01:14:50;28 to 01:18:47;28, 7102 frames
Program length: 33804 frames, 00:18:47;28
```
