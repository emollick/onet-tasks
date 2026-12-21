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
        if app.fate == "KEEP":                                      # 22.03
            mode = job.reels[app.cap.reel]["tc"]
            log.append((len(log), app.cap.reel, app.cap.number,
                        frames_to_tc(app.cap.up, mode),
                        frames_to_tc(app.cap.out, mode),
                        frames_to_tc(job.base + app.map_in, "DF"),
                        frames_to_tc(job.base + app.disp_in, "DF"),
                        frames_to_tc(job.base + app.disp_out, "DF"),
                        app.disp_in - app.map_in,
                        app.disp_out - app.disp_in,
                        app.status, app.cap.text))                  # 22.04
    placed = len(log) - 1
    items = [EXC_HEADER]
    for start, code, end, *rest in rows:
        items.append((len(items), code,
                      frames_to_tc(job.base + start, "DF"),
                      frames_to_tc(job.base + end, "DF"), *rest))   # 22.05
    total = [f"Job: {job.job}, {job.title}, {job.version}, run "
             f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S}"]        # 22.06-1
    for reel in job.reels:
        total.append(f"Captions read, {job.reels[reel]['captions']}: "
                     f"{len(captions[reel])}")                      # 22.06-2
    for reel in job.reels:
        used = {a.cap.number for a in found if a.cap.reel == reel}
        total.append("Source captions not used at all, "
                     f"{job.reels[reel]['captions']}: "
                     f"{len(captions[reel]) - len(used)}")          # 22.06-3
    total.append(f"Caption appearances found: {len(found)}")        # 22.06-4
    total.append(f"Appearances placed in the new file: {placed}")   # 22.06-5
    total.append(f"Appearances dropped: {len(found) - placed}")     # 22.06-6
    for code in CODES:
        total.append(f"Exceptions, {code}: "
                     f"{sum(row[1] == code for row in rows)}")      # 22.06-7
    for number, act in enumerate(acts, 1):
        total.append(f"Act {number}: "
                     f"{frames_to_tc(job.base + act.start, 'DF')} to "
                     f"{frames_to_tc(job.base + act.end, 'DF')}, "
                     f"{act.end - act.start} frames")               # 22.06-8
    total.append(f"Program length: {length} frames, "
                 f"{frames_to_tc(length, 'DF')}")                   # 22.06-9
    texts = {".scc": scc, "_summary.txt": "\n".join(total) + "\n"}
    for ending, table in (("_log.csv", log), ("_exceptions.csv", items)):
        page = io.StringIO()
        csv.writer(page).writerows(table)
        texts[ending] = page.getvalue()
    for ending, text in texts.items():
        path = os.path.join(job.out_folder, job.out_prefix + ending)
        with open(path, "wb") as handle:
            handle.write(text.encode("utf-8"))                      # 22.07
                                                                    # 22.08


# ---------------------------------------------------------------- sheet 2

def main(arguments):                                                # 2.01
    try:
        if len(arguments) not in (1, 2):                            # 2.02
            raise Reject("usage: python capconform.py <job file> "
                         "[output folder]")                         # 2.21
        job = read_job(arguments[0], (arguments + [None])[1])       # 2.03
        events = read_edl(job)                                      # 2.04
        length = check_edl(job, events)                             # 2.05
        acts = find_acts(job, events)                               # 2.06
        captions = {}
        for reel in job.reels:                                      # 2.07
            name = job.reels[reel]["captions"]
            lines = read_lines(os.path.join(job.folder, name))      # 2.08
            captions[reel] = read_captions(
                lines, job.reels[reel]["tc"], reel, name)           # 2.09
        found, unscripted = map_captions(job, events, acts, captions)  # 2.10
        half_rule(job, found)                                       # 2.11
        sends = []
        for act in acts:                                            # 2.12
            sends += place_captions(job, act, found)                # 2.13
        scc = build_scc(job, sends)                                 # 2.14
        check_output(job, acts, found, scc)                         # 2.15
        rows = list_exceptions(job, found, unscripted)              # 2.16
        write_files(job, acts, captions, found, rows, scc, length)  # 2.17
        code = 0                                                    # 2.19
        if rows:                                                    # 2.18
            code = 4                                                # 2.20
    except Reject as err:
        print(f"CAPCONFORM rejected the input. {err}", file=sys.stderr)  # 2.21
        code = 8                                                    # 2.21
    except Exception as err:
        traceback.print_exc()
        print(f"CAPCONFORM program fault. {err}", file=sys.stderr)  # 2.22
        code = 12                                                   # 2.22
    return code                                                     # 2.23


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
