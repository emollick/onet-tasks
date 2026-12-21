#!/usr/bin/env python3
"""Is mon1 seeing everything it should? Run on mon1 after any change:  python3 check_mon1.py

Only reads. Rings nobody. Prints ok or FAIL for each thing, then what is wrong right now.
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

PROM, AM, BLACKBOX = "http://127.0.0.1:9090", "http://127.0.0.1:9093", "http://127.0.0.1:9115"
if len(sys.argv) > 1:                       # for trying the script out somewhere else
    PROM = AM = BLACKBOX = sys.argv[1]
failures = 0


def get(url):
    with urllib.request.urlopen(url, timeout=15) as r:
        return r.read().decode()


def ask(expr):
    d = json.loads(get(PROM + "/api/v1/query?" + urllib.parse.urlencode({"query": expr})))
    return [(x["metric"], float(x["value"][1])) for x in d["data"]["result"]]


def check(what, test):
    global failures
    try:
        good, detail = test()
    except Exception as e:                  # anything unexpected is a failed check, not a crash
        good, detail = False, f"{type(e).__name__}: {e}"
    failures += not good
    print(f"{'ok  ' if good else 'FAIL'}  {what}{'' if good else '   <-- ' + str(detail)}")


def count(expr, want):
    def test():
        got = ask(f"count({expr})")
        n = int(got[0][1]) if got else 0
        return n == want, f"expected {want}, got {n}"
    return test


def all_up():
    down = [m.get("instance") for m, v in ask("up") if v != 1]
    n = len(ask("up"))
    return not down and n == 44, f"{n} of 44 targets known, not answering: {down or 'none'}"


def page_test(site, module, want):
    def test():
        q = urllib.parse.urlencode({"target": site, "module": module})
        got = [l for l in get(f"{BLACKBOX}/probe?{q}").splitlines() if l.startswith("probe_success")]
        return got == [f"probe_success {want}"], got
    return test


def receivers():
    got = sorted(r["name"] for r in json.loads(get(AM + "/api/v2/receivers")))
    return got == ["duty_phone", "email", "everyone_phones", "healthchecks"], got


def heartbeat():
    sent = ask('sum(increase(alertmanager_notifications_total{integration="webhook"}[5m]))')
    bad = ask('sum(increase(alertmanager_notifications_failed_total{integration="webhook"}[5m]))')
    s, b = (sent[0][1] if sent else 0), (bad[0][1] if bad else 0)
    return s >= 5 and b == 0, f"{s:.0f} sent and {b:.0f} failed in five minutes (wait five minutes after a restart and try again)"


def next_sale():
    now = time.time()
    later = sorted((v, m["barn"]) for m, v in ask("srss_sale_watch_from_seconds") if v > now)
    if not later:
        return False, "no sales ahead of us in the calendar"
    when = datetime.fromtimestamp(later[0][0], ZoneInfo("America/Chicago"))
    print(f"      next barn to be watched: {later[0][1]}, from {when:%a %b %d %I:%M %p} Central")
    return True, ""


check("every target is answering (44)", all_up)
check("12 websites up, each showing its own page", count('probe_success{job="website"} == 1', 12))
check("12 bidding checks good", count('probe_success{job="bidding"} == 1', 12))
check("Ringman tells us about 12 barns", count("ringman_sale_open", 12))
check("video times for 11 barns", count("hls_last_segment_timestamp_seconds", 11))
check("certificate files for 12 websites", count("cert_file_not_after_seconds", 12))
check("recordings disk is visible", count('node_filesystem_avail_bytes{mountpoint="/srv/recordings"}', 1))
check("sale calendar is loaded", next_sale)
check("sale calendar has no mistakes", count("srss_calendar_problem == 0", 1))
check("Aspinwall's page passes as Aspinwall", page_test("https://www.aspinwalllivestock.com/", "site_aspinwall", 1))
check("Aspinwall's page FAILS as Three Rivers (August 20)", page_test("https://www.aspinwalllivestock.com/", "site_threerivers", 0))
check("Alertmanager has the new settings", receivers)
check("the heartbeat alert is on", count('ALERTS{alertname="Watchdog",alertstate="firing"}', 1))
check("heartbeats are leaving the building", heartbeat)

try:
    print("\nAlarms on right now (Watchdog left out):")
    now_on = [m for m, v in ask('ALERTS{alertstate="firing",alertname!="Watchdog"}')]
    for m in sorted(now_on, key=lambda m: (m["tier"], m["alertname"])):
        where = m.get("barn") or m.get("name") or m.get("host") or m.get("what") or ""
        print(f"  {m['tier']:9}{m['alertname']:22}{where}")
    if not now_on:
        print("  none")
except Exception as e:
    print(f"  could not ask: {e}")
print(f"\n{'ALL GOOD' if not failures else str(failures) + ' FAILED'}")
sys.exit(1 if failures else 0)
