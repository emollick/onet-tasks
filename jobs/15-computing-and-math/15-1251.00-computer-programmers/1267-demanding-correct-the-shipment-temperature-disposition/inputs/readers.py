"""
readers.py - logger file readers for TempCheck

Three logger makes come back to us:
    Sentinel T2     .csv   comma separated, US layout (Miami and some field stations)
    Criotrack CT-5  .csv   semicolon separated, Spanish headings, decimal comma
    NordLog N1      .csv   comma separated, ISO timestamps

Each reader returns a LoggerFile. All reading times are naive UTC datetimes.

L. Wagner, Applications
"""

import csv
import io
import logging
import zipfile
from collections import namedtuple
from datetime import datetime, timedelta

log = logging.getLogger("tempcheck")

Reading = namedtuple("Reading", "time value unit interval")


class LoggerFile:
    def __init__(self, name, make, serial, unit, interval, readings):
        self.name = name
        self.make = make
        self.serial = serial
        self.unit = unit
        self.interval = interval
        self.readings = readings

    def __repr__(self):
        return "<LoggerFile %s %s %d readings>" % (
            self.name, self.serial, len(self.readings))


class ReaderError(Exception):
    pass


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------

def _to_utc(local, offset_hours):
    """Naive local time plus a UTC offset in hours -> naive UTC."""
    return local - timedelta(hours=offset_hours)


def _minutes(text):
    """'10 min' -> 10"""
    return int(text.strip().split()[0])


def _unit(text):
    """Anything that ends in C or F, with or without the degree sign."""
    u = text.strip().upper()[-1:]
    if u not in ("C", "F"):
        raise ReaderError("unknown temperature unit %r" % text)
    return u


def _split_header(lines, sep):
    """Read 'name<sep>value' lines up to the first blank line.

    Returns (dict of header values, index of the first line after the blank).
    """
    head = {}
    for i, line in enumerate(lines):
        if not line.strip():
            return head, i + 1
        row = next(csv.reader([line], delimiter=sep))
        if len(row) >= 2:
            head[row[0].strip()] = row[1].strip()
    raise ReaderError("no data section")


# ---------------------------------------------------------------------------
# Sentinel T2
# ---------------------------------------------------------------------------

SENTINEL_OFFSET = -5        # Sentinels are set up on the Miami PC


def read_sentinel(name, text):
    lines = text.splitlines()
    head, start = _split_header(lines, ",")
    serial = head["Serial Number"]
    unit = _unit(head["Temperature Unit"])
    interval = _minutes(head["Sampling Interval"])

    readings = []
    for row in csv.DictReader(lines[start:]):
        stamp = "%s %s" % (row["Date"], row["Time"])
        local = datetime.strptime(stamp, "%m/%d/%Y %I:%M %p")
        temp = [v for k, v in row.items() if k and k.startswith("Temp")][0]
        readings.append(Reading(_to_utc(local, SENTINEL_OFFSET),
                                float(temp), unit, interval))
    return LoggerFile(name, "Sentinel", serial, unit, interval, readings)


# ---------------------------------------------------------------------------
# Criotrack CT-5
# ---------------------------------------------------------------------------

CRIOTRACK_ZONES = {
    "America/Bogota": -5,
    "America/Guayaquil": -5,
    "America/Lima": -5,
    "America/Panama": -5,
    "America/Guatemala": -6,
    "America/Santiago": -3,
    "America/New_York": -5,
}


def _criotrack_time(text):
    """Miami office exports month first, field stations day first."""
    text = text.strip()
    for fmt in ("%m/%d/%Y %H:%M", "%d/%m/%Y %H:%M"):
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    raise ReaderError("bad date %r" % text)


def _decimal_comma(text):
    """'4,8' -> 4.8   '-1,2' -> -1.2"""
    whole, _, frac = text.strip().partition(",")
    value = int(whole)
    if frac:
        part = int(frac) / 10 ** len(frac)
        value = value - part if value < 0 else value + part
    return float(value)


def read_criotrack(name, text):
    lines = text.splitlines()
    head, start = _split_header(lines, ";")
    serial = head["Número de serie"]
    unit = _unit(head["Unidad"])
    interval = _minutes(head["Intervalo"])
    offset = CRIOTRACK_ZONES.get(head.get("Huso horario", ""), -5)

    readings = []
    for row in csv.reader(lines[start + 1:], delimiter=";"):
        if len(row) < 3:
            continue
        local = _criotrack_time(row[1])
        readings.append(Reading(_to_utc(local, offset),
                                _decimal_comma(row[2]), unit, interval))
    return LoggerFile(name, "Criotrack", serial, unit, interval, readings)


# ---------------------------------------------------------------------------
# NordLog N1
# ---------------------------------------------------------------------------

def read_nordlog(name, text):
    head = {}
    body = []
    for line in text.splitlines():
        if line.startswith("#"):
            key, _, value = line[1:].partition(":")
            head[key.strip()] = value.strip()
        elif line.strip():
            body.append(line)
    serial = head["serial"]
    unit = _unit(head["unit"])
    interval = int(head["interval_s"]) // 60

    readings = []
    for row in csv.DictReader(body):
        when = datetime.strptime(row["timestamp"], "%Y-%m-%dT%H:%M:%SZ")
        readings.append(Reading(when, float(row["temp"]), unit, interval))
    return LoggerFile(name, "NordLog", serial, unit, interval, readings)


# ---------------------------------------------------------------------------
# archive
# ---------------------------------------------------------------------------

def read_one(name, raw):
    text = raw.decode("utf-8-sig")
    first = text.split("\n", 1)[0]
    if first.startswith("Sentinel"):
        return read_sentinel(name, text)
    if first.startswith("Criotrack"):
        return read_criotrack(name, text)
    if first.startswith("# NordLog"):
        return read_nordlog(name, text)
    raise ReaderError("not a logger file we know")


def load_archive(path):
    """Read every logger file in the zip.

    Returns {serial: [Reading, ...]} with the readings in time order.
    """
    by_serial = {}
    count = 0
    with zipfile.ZipFile(path) as z:
        for name in sorted(z.namelist()):
            if not name.lower().endswith(".csv"):
                continue
            try:
                lf = read_one(name, z.read(name))
            except Exception as exc:
                # one bad file should not stop the whole run
                log.info("skipped %s (%s)", name, exc)
                continue
            by_serial.setdefault(lf.serial, []).extend(lf.readings)
            count += 1
    for serial in by_serial:
        # same file sent in twice: drop the repeated lines
        by_serial[serial] = sorted(set(by_serial[serial]))
    log.info("%d logger files read, %d loggers", count, len(by_serial))
    return by_serial
