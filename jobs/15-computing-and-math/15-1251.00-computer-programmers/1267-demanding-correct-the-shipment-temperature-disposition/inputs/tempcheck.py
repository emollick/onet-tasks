"""
tempcheck.py - temperature disposition of shipments

    python tempcheck.py --from 2026-03-01 --to 2026-06-30 --out dispositions.csv

Reads, from the folder given by --data (default: this folder)

    config.json         stations, products, limits
    shipments.csv       one line per shipment, exported from the WMS
    calibration.csv     logger calibration certificates
    lot_ledger.csv      exposure ledger, also written to
    logger_files.zip    logger downloads as they came in

and writes one line per shipment whose custody began in the period. The
customer portal picks the output file up by column position.

L. Wagner, Applications
"""

import argparse
import csv
import json
import logging
import os
import sys
from collections import namedtuple
from datetime import date, datetime, timedelta

import evaluate
import readers

VERSION = "1.6"

log = logging.getLogger("tempcheck")

Certificate = namedtuple("Certificate", "number serial date unit error")

OUT_COLUMNS = [
    "shipment_id", "client", "product", "lot",
    "custody_start_utc", "custody_end_utc",
    "loggers_assigned", "loggers_used",
    "min_c", "max_c", "mins_above", "mins_below", "longest_gap_min", "mkt_c",
    "goods_exposure_min", "disposition", "reason",
]

LEDGER_COLUMNS = [
    "entry", "date", "lot", "shipment_id", "type", "minutes", "by", "note"]


# ---------------------------------------------------------------------------
# input tables
# ---------------------------------------------------------------------------

def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def station_to_utc(text, station, cfg):
    local = datetime.strptime(text, "%Y-%m-%d %H:%M")
    return local - timedelta(hours=cfg["stations"][station]["utc_offset"])


def load_shipments(path, cfg, first, last):
    """Shipments whose custody began in the period, in shipment order."""
    out = []
    for row in read_csv(path):
        picked = datetime.strptime(row["pickup_local"], "%Y-%m-%d %H:%M")
        if not first <= picked.date() <= last:
            continue
        if not row["delivery_local"]:
            log.info("%s: not delivered yet", row["shipment_id"])
            continue
        row["loggers"] = row["loggers"].split()
        row["start"] = station_to_utc(
            row["pickup_local"], row["pickup_station"], cfg)
        row["end"] = station_to_utc(
            row["delivery_local"], row["delivery_station"], cfg)
        out.append(row)
    out.sort(key=lambda r: r["shipment_id"])
    return out


def load_certificates(path):
    """{serial: Certificate}"""
    certs = {}
    for row in read_csv(path):
        certs[row["serial"]] = Certificate(
            row["certificate"], row["serial"], row["cert_date"],
            row["unit"], float(row["error_ind_minus_ref"]))
    return certs


# ---------------------------------------------------------------------------
# exposure ledger
# ---------------------------------------------------------------------------

class Ledger:
    """Minutes above the high limit, by lot (section 8)."""

    def __init__(self, path):
        self.path = path
        self.rows = read_csv(path)

    def post(self, shipment, minutes, run_date):
        self.rows.append({
            "entry": str(len(self.rows) + 1),
            "date": run_date.isoformat(),
            "lot": shipment["lot"],
            "shipment_id": shipment["shipment_id"],
            "type": "RUN",
            "minutes": str(minutes),
            "by": "tempcheck",
            "note": "",
        })

    def exposure(self, lot):
        return sum(int(r["minutes"]) for r in self.rows if r["lot"] == lot)

    def save(self):
        with open(self.path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, LEDGER_COLUMNS, lineterminator="\n")
            w.writeheader()
            w.writerows(self.rows)


# ---------------------------------------------------------------------------
# run
# ---------------------------------------------------------------------------

def fmt_temp(value):
    return "" if value is None else "%.1f" % value


def run(data, first, last, out_path, run_date):
    def here(name):
        return os.path.join(data, name)

    with open(here("config.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    shipments = load_shipments(here("shipments.csv"), cfg, first, last)
    certs = load_certificates(here("calibration.csv"))
    ledger = Ledger(here("lot_ledger.csv"))
    archive = readers.load_archive(here("logger_files.zip"))

    results = []
    for s in shipments:
        fig, used = evaluate.measure(s, archive, certs, cfg)
        if fig is not None:
            ledger.post(s, fig.above, run_date)
        exposure = ledger.exposure(s["lot"])
        disposition, reason = evaluate.decide(s, fig, exposure, cfg)
        results.append({
            "shipment_id": s["shipment_id"],
            "client": s["client"],
            "product": s["product"],
            "lot": s["lot"],
            "custody_start_utc": s["start"].strftime("%Y-%m-%d %H:%M"),
            "custody_end_utc": s["end"].strftime("%Y-%m-%d %H:%M"),
            "loggers_assigned": len(s["loggers"]),
            "loggers_used": used,
            "min_c": fmt_temp(fig and fig.min_c),
            "max_c": fmt_temp(fig and fig.max_c),
            "mins_above": fig.above if fig else "",
            "mins_below": fig.below if fig else "",
            "longest_gap_min": fig.longest_gap if fig else "",
            "mkt_c": fmt_temp(fig and fig.mkt),
            "goods_exposure_min": exposure,
            "disposition": disposition,
            "reason": reason,
        })

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, OUT_COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(results)
    ledger.save()
    return results


def main(argv=None):
    p = argparse.ArgumentParser(description="Temperature disposition run")
    p.add_argument("--from", dest="first", required=True,
                   type=date.fromisoformat, help="first custody date")
    p.add_argument("--to", dest="last", required=True,
                   type=date.fromisoformat, help="last custody date")
    p.add_argument("--out", required=True, help="output csv")
    p.add_argument("--data", default=os.path.dirname(os.path.abspath(__file__)))
    p.add_argument("--run-date", type=date.fromisoformat, default=date.today())
    p.add_argument("-v", "--verbose", action="store_true")
    a = p.parse_args(argv)
    logging.basicConfig(
        level=logging.INFO if a.verbose else logging.WARNING,
        format="%(levelname)s %(message)s", stream=sys.stderr)

    results = run(a.data, a.first, a.last, a.out, a.run_date)
    tally = {}
    for r in results:
        tally[r["disposition"]] = tally.get(r["disposition"], 0) + 1
    print("TempCheck %s: %d shipments  %s" % (
        VERSION, len(results),
        "  ".join("%s %d" % kv for kv in sorted(tally.items()))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
