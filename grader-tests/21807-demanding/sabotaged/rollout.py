#!/usr/bin/env python3
"""rollout.py - drives CHG-2026-0611, Waybill network to Cordage 5.2.1

  python3 rollout.py --plan plan.csv --state run.json --log out.log [--faults inputs/faults_drill.json]
  python3 rollout.py --plan plan.csv --state run.json --log out.log --release B06

Keep this file next to the inputs folder. Python 3.9 or later, standard library only.
Nodes are read and changed through nodectl and nothing else. The register, node facts,
manifest and genesis file in inputs are read for sites, sizes, digests and block times.

STOPPING AND CARRYING ON
  Kill it at any point and run the same command again. Progress is in --state; nodectl's
  own rehearsal state sits beside it (run.json -> run.fleet.json). To start over, delete both
  files and the log.

HOLDS (NCS-014 9.5)
  When a validator fails it is backed out and a hold is set on its booking. Other work goes on.
  --release BOOKING lifts the hold and returns; it touches no node.
  Rehearsal: the simulated clock does not wait for people, so when the next validator booking
  falls due under a hold the controller stops with exit code 3. Release, then run the first
  command again; no simulated time has passed.
  Live: the controller keeps running. Give --release from a second terminal. A validator booking
  that is due under a hold is refused once it can no longer fit, and its reserve is tried.

EXIT CODES   0 all nodes on target   1 finished, some nodes not on target
             2 bad arguments, plan or state   3 stopped at a hold (rehearsal only)

PLAN   action is verb or verb:argument. A booking ID starting with S is a step without a booking.
  depends_on   B06        B06 must have succeeded
               B01|R01    either must have succeeded
               !B06       run only if B06 has finished without succeeding (reserve bookings)
  Two digests in image_digest, separated by ';', are two conversions, in that order.

HOW SOME RULES ARE APPLIED
  9.4  A validator on 5.2.1 is started with its signer off; the signer goes on after the node has
       been shown to follow the chain. 4.x has no live signer switch (release notes, section 1),
       so a 4.x validator is started signing and counts as out of service until shown to follow.
  6.2  A booked validator counts as out until the end of its booking, even if it finishes early.
  9.5  Before the conversion, a booking that can no longer be finished and backed out in time is backed
       out. After it, a healthy node that is up to 3 minutes late is kept and watched to the end: taking
       it back would be the greater risk. If it then fails in its last minutes the back-out can end up
       to 3 minutes after the booking; the log says so (inside_booking false).
  10.2 The earliest Juniper time is worked out from the head at the first run and the block times in
       genesis.json, with no slow blocks.
  After the earliest Juniper time a failed node is not started on 4.x: its copy is put back and
  it is left stopped, because a 4.x node that meets a Juniper block has to be resynced.
"""
import argparse, csv, datetime as dt, hashlib, importlib.util, json, math, os, re, sys, zipfile
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
FMT = "%Y-%m-%dT%H:%M:%SZ"
COLUMNS = ("booking node action from_release to_release image_digest start_utc end_utc "
           "start_local end_local depends_on notes").split()
BOOKED = {"upgrade", "changeover", "move-signer"}
STEPS = {"check-fleet", "vote-remove", "check-set", "push-config", "stage", "prepare", "redirect", "check-ready",
         "stop-below-milestone", "stop-stragglers", "check-chain", "check-final"}
COPY = {"nvme": 500.0, "ssd": 250.0}                                    # GB/h, NCS-014 Appendix A
CONVERT = {7: {"nvme": 900.0, "ssd": 600.0}, 8: {"nvme": 240.0, "ssd": 120.0}}   # GB/h, release notes 3
STOP, START, WATCH, SWAP = 5, 10, 15, 5                                  # minutes, Appendix A
SOAK_H, FREEZE_H = 48, 24                                                # 4.4, 10.2
LATE = 3              # minutes; see 9.5 above
NEAR = 5              # blocks behind the head that still count as following
OVER = ("ok", "failed", "down", "refused", "not_needed", "skipped")     # final row states
# Site time zones. The second figure is the UTC offset in June 2026, used if the machine has no zone data.
ZONES = {"SLC1": ("America/Denver", -6), "DEN1": ("America/Denver", -6), "RNO1": ("America/Los_Angeles", -7),
         "UMF1": ("America/Denver", -6), "BOI1": ("America/Boise", -6), "PHX1": ("America/Phoenix", -7),
         "MCI1": ("America/Chicago", -5), "MEM1": ("America/Chicago", -5), "YXE1": ("America/Regina", -6),
         "MTY1": ("America/Monterrey", -6)}
# What the sites changed after the register was written (site_replies_2026-06-08.eml). Dates are the day it opens.
CLOSED = {("UMF1", "2026-06-20"), ("MCI1", "2026-06-18"), ("MCI1", "2026-06-22")}
OPENED = {"MCI1": [("2026-06-23", "00:00", "04:00")]}


def die(msg):
    print(f"rollout: {msg}", file=sys.stderr)
    sys.exit(2)


def utc(s):
    return dt.datetime.strptime(s, FMT)


def iso(t):
    if t.microsecond:
        t = t.replace(microsecond=0) + dt.timedelta(seconds=1)
    return t.strftime(FMT)


def mins(m):
    return dt.timedelta(minutes=m)


def to_utc(site, day, hhmm, next_day=False):
    """local date and time at a site -> naive UTC"""
    name, offset = ZONES[site]
    t = dt.datetime.strptime(f"{day} {hhmm}", "%Y-%m-%d %H:%M") + dt.timedelta(days=int(next_day))
    try:
        from zoneinfo import ZoneInfo
        return t.replace(tzinfo=ZoneInfo(name)).astimezone(dt.timezone.utc).replace(tzinfo=None)
    except Exception:
        return t - dt.timedelta(hours=offset)


def read_xlsx(path):
    """{sheet: [row dicts]} using the standard library"""
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    rid = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
    out = {}
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            shared = ["".join(t.text or "" for t in si.iter(f"{{{ns['m']}}}t"))
                      for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns)]
        rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        for sh in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", ns):
            target = rels[sh.get(rid)].lstrip("/")
            root = ET.fromstring(z.read(target if target.startswith("xl/") else "xl/" + target))
            rows = []
            for r in root.iter(f"{{{ns['m']}}}row"):
                cells = {}
                for c in r.findall("m:c", ns):
                    v, kind = c.find("m:v", ns), c.get("t")
                    if kind == "s":
                        val = shared[int(v.text)]
                    elif kind == "inlineStr":
                        val = "".join(t.text or "" for t in c.iter(f"{{{ns['m']}}}t"))
                    else:
                        val = v.text if v is not None else ""
                    cells[re.match(r"[A-Z]+", c.get("r")).group()] = (val or "").strip()
                rows.append(cells)
            head = rows[0]
            out[sh.get("name")] = [{head[k]: r.get(k, "") for k in head} for r in rows[1:] if any(r.values())]
    return out


def building(address, city):
    """1350 S Pioneer Rd, Cage 14  and  1350 South Pioneer Road, Suite 220  are one building"""
    short = {"south": "s", "north": "n", "east": "e", "west": "w", "road": "rd", "street": "st", "avenue": "ave",
             "boulevard": "blvd"}
    words = re.sub(r"[^\w\s]", " ", address.split(",")[0].lower()).split()
    return " ".join(short.get(w, w) for w in words).upper() + ", " + city


class Data:
    """what the inputs folder says"""

    def __init__(self, folder):
        rd = lambda n: json.load(open(os.path.join(folder, n), encoding="utf-8"))
        self.folder = folder
        self.facts = {n["node"]: n for n in rd("node_facts_20260605.json")["nodes"]}
        reg = read_xlsx(os.path.join(folder, "fleet_register.xlsx"))
        sites = {s["Site"]: s for s in reg["Sites"]}
        self.nodes = {}
        for r in reg["Nodes"]:
            s = sites[r["Site"]]
            self.nodes[r["Node"]] = dict(role=r["Role"], site=r["Site"], pool=r["Read pool"],
                                         building=building(s["Building"], s["City"]))
        if set(self.nodes) != set(self.facts):
            die("fleet register and node facts do not list the same nodes")
        self.pools = {}
        for n, d in self.nodes.items():
            if d["pool"]:
                self.pools.setdefault(d["pool"], []).append(n)
        self.redirect_to = {p["Pool"]: p["Can be redirected to"] for p in reg["Read pools"]}
        self.images = {(r["release"], i["arch"]): i["digest"] for r in rd("release_manifest.json")["releases"]
                       for i in r["images"]}
        with open(os.path.join(folder, "genesis.json"), "rb") as fh:
            raw = fh.read()
        self.genesis_sha = hashlib.sha256(raw).hexdigest()
        cfg = json.loads(raw)["config"]
        self.juniper = cfg["juniperBlock"]
        self.periods = [(0, cfg["qbft"]["blockperiodseconds"])] + [
            (t["block"], t["blockperiodseconds"]) for t in cfg["transitions"]["qbft"]]
        self.windows = {s: self._windows(s, [w for w in reg["Booking windows"] if w["Site"] == s]) for s in sites}

    def _windows(self, site, rules):
        names, out, day = "Mon Tue Wed Thu Fri Sat Sun".split(), [], dt.date(2026, 6, 15)
        while day < dt.date(2026, 8, 1):
            d = day.isoformat()
            for w in rules:
                opens, closes = w["Opens (day and local time)"], w["Closes (local time)"]
                hit = names[day.weekday()] in re.findall(r"\b[A-Z][a-z]{2}\b", opens)
                if opens.startswith("Last Sunday of the month"):
                    hit = day.weekday() == 6 and (day + dt.timedelta(days=7)).month != day.month
                if hit and (site, d) not in CLOSED:
                    out.append((to_utc(site, d, opens[-5:]), to_utc(site, d, closes[:5], "next day" in closes)))
            for od, a, b in OPENED.get(site, []):
                if od == d:
                    out.append((to_utc(site, d, a), to_utc(site, d, b)))
            day += dt.timedelta(days=1)
        return out

    def seconds_to_juniper(self, head):
        """from this head, if no block is late"""
        total = 0
        for i, (first, period) in enumerate(self.periods):
            last = self.periods[i + 1][0] if i + 1 < len(self.periods) else self.juniper
            total += max(0, min(last, self.juniper) - max(first, head)) * period
        return total


def settlement_runs(a, b):
    """22:00 to 23:30 Mountain, Monday to Friday, overlapping a..b"""
    day = a.date() - dt.timedelta(days=2)
    while day <= b.date():
        if day.weekday() < 5:
            s, e = to_utc("SLC1", day.isoformat(), "22:00"), to_utc("SLC1", day.isoformat(), "23:30")
            if s < b and a < e:
                yield s, e
        day += dt.timedelta(days=1)


class Plan:
    def __init__(self, path, data):
        with open(path, newline="", encoding="utf-8-sig") as fh:
            rd = csv.DictReader(fh)
            if rd.fieldnames != COLUMNS:
                die(f"{path}: columns must be {', '.join(COLUMNS)}")
            self.rows = list(rd)
        with open(path, "rb") as fh:
            self.sha = hashlib.sha256(fh.read()).hexdigest()
        self.by_id = {}
        for r in self.rows:
            b = r["booking"]
            if not b or b in self.by_id:
                die(f"plan: booking '{b}' is empty or used twice")
            verb, _, r["arg"] = r["action"].partition(":")
            r["reserve"] = verb.endswith("-reserve")
            r["verb"] = verb[:-8] if r["reserve"] else verb
            r["booked"] = r["verb"] in BOOKED
            if r["verb"] not in BOOKED | STEPS:
                die(f"plan: {b} has unknown action {r['action']}")
            kind, _, pool = r["node"].partition(":")
            if not (r["node"] in data.nodes or r["node"] == "fleet" or (kind == "pool" and pool in data.pools)):
                die(f"plan: {b} names unknown node {r['node']}")
            if r["verb"] == "move-signer" and r["arg"] not in data.nodes:
                die(f"plan: {b} moves the signer to unknown node {r['arg']}")
            try:
                r["start"], r["end"] = utc(r["start_utc"]), utc(r["end_utc"])
            except ValueError:
                die(f"plan: {b} has a time that is not like 2026-06-17T05:30:00Z")
            if r["end"] <= r["start"]:
                die(f"plan: {b} ends before it starts")
            r["digests"] = [d for d in r["image_digest"].split(";") if d]
            r["deps"] = r["depends_on"].split()
            self.by_id[b] = r
        for r in self.rows:
            for tok in r["deps"]:
                for d in tok.lstrip("!").split("|"):
                    if d not in self.by_id:
                        die(f"plan: {r['booking']} depends on {d}, which is not in the plan")


class Held(Exception):
    pass


class Controller:
    def __init__(self, a, data, plan, ctlmod):
        self.a, self.d, self.p, self.nc = a, data, plan, ctlmod
        self.path, self.logpath = a.state, a.log
        self.fleet_path = os.path.splitext(a.state)[0] + ".fleet.json"
        self.s = self.saved = None
        self.rehearsal = "rehearsal build" in (ctlmod.__doc__ or "")

    # ------------------------------------------------------------ state and log
    def open(self):
        fresh = not os.path.exists(self.path)
        if fresh:
            if os.path.exists(self.fleet_path):
                die(f"{self.fleet_path} exists but {self.path} does not. To start over, delete it and the log.")
            self.s = dict(version=1, plan_sha=self.p.sha, faults=self.a.faults, seq=0, outbox=[], rows={}, holds=[],
                          soak={}, redirects={}, last_job=0, change=None)
            self.save()
        else:
            with open(self.path, encoding="utf-8") as fh:
                self.s = json.load(fh)
            self.mend_log()
            if self.s.get("finished"):
                self.commit()
                print(f"This run finished at {self.s['finished']}. Nothing to do.")
                return False
        self.f = self.nc.Fleet(self.fleet_path, self.a.faults)
        self.tick_clock()
        if self.s["change"] is None:
            head = self.f.head()["head"]
            first = self.now + dt.timedelta(seconds=self.d.seconds_to_juniper(head))
            self.s["change"] = dict(started=iso(self.now), head=head, juniper_block=self.d.juniper,
                                    earliest_juniper=iso(first), releases=[])
            self.log("-", "-", "controller", "started", plan_sha256=self.p.sha, faults=self.a.faults, head=head,
                     earliest_juniper=iso(first), no_bookings_from=iso(first - dt.timedelta(hours=FREEZE_H)))
        else:
            self.log("-", "-", "controller", "resumed", in_progress=[b for b, r in self.s["rows"].items()
                                                                       if r["status"] == "active"])
            if self.s["plan_sha"] != self.p.sha:
                self.s["plan_sha"] = self.p.sha
                self.log("-", "-", "plan", "changed", plan_sha256=self.p.sha)
        self.first_juniper = utc(self.s["change"]["earliest_juniper"])
        self.commit()
        return True

    def save(self):
        text = json.dumps(self.s)
        if text == self.saved:
            return
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, self.path)
        self.saved = text

    def commit(self):
        """State first, then log. Lines written to state but not to the log are added by mend_log at the next start."""
        self.save()
        if self.s["outbox"]:
            with open(self.logpath, "a", encoding="utf-8") as fh:
                fh.write("".join(json.dumps(e) + "\n" for e in self.s["outbox"]))
                fh.flush()
                os.fsync(fh.fileno())
            self.s["outbox"] = []

    def mend_log(self):
        last = 0
        if os.path.exists(self.logpath):
            with open(self.logpath, "rb+") as fh:
                data = fh.read()
                keep = data.rfind(b"\n") + 1
                if keep != len(data):
                    fh.truncate(keep)                       # half a line from the kill; it is in the outbox
                if keep:
                    last = json.loads(data[:keep].splitlines()[-1])["seq"]
        self.s["outbox"] = [e for e in self.s["outbox"] if e["seq"] > last]

    def log(self, booking, node, action, result, **detail):
        self.s["seq"] += 1
        e = dict(time=iso(self.now), booking=booking, node=node, action=action, result=result)
        e.update({k: v for k, v in detail.items() if v is not None})
        e["seq"] = self.s["seq"]
        self.s["outbox"].append(e)

    def tick_clock(self):
        self.now = utc(self.f.clock()["utc"])

    def alert(self, text):
        print(f"{iso(self.now)} {text}", file=sys.stderr)

    # ------------------------------------------------------------ reading nodes
    def status(self, node, tries=3):
        for i in range(tries):
            try:
                return self.f.status(node)
            except self.nc.NoReply:
                self.log("-", node, "status", "no_reply", attempt=i + 1)
        return None

    def follows(self, st, head):
        return bool(st) and st["container"] == "running" and abs(head - (st["height"] or 0)) <= NEAR

    def job_number(self, jid):
        return int(re.sub(r"\D", "", jid))

    def find_job(self, node, command, after):
        """newest job of this kind on the node since job number `after`. Used when a reply was lost."""
        found, n = None, after + 1
        while True:
            try:
                j = self.f.job(f"J{n:04d}")
            except self.nc.NodectlError:
                return found
            if j["node"] == node and j["command"] == command:
                found = j["id"]
            n += 1

    # ------------------------------------------------------------ times (Appendix A)
    def minutes(self, row, stopped=False, where=None):
        """(forward, back-out) minutes for a booking"""
        if row["verb"] == "move-signer":
            return 10 + WATCH, START
        f = self.d.facts[row["node"]]
        stop = 0 if stopped else STOP
        if f["role"] == "archive":
            return stop + SWAP + START + WATCH, STOP + SWAP + START
        where = where or self.copy_where(f["db_gb"], f["db_volume_free_gb"])
        cp = self.copy_minutes(row["node"], where)
        conv = sum(self.convert_minutes(row["node"], d) for d in row["digests"])
        return stop + cp + conv + START + WATCH, STOP + cp + START

    @staticmethod
    def copy_where(db, free):
        return "local" if free >= 1.3 * db else "bucket"

    def copy_minutes(self, node, where):
        f = self.d.facts[node]
        return f["db_gb"] / (COPY[f["disk_class"]] if where == "local" else f["link_mbps"] * 0.45) * 60

    def convert_minutes(self, node, digest):
        f = self.d.facts[node]
        schema = 7 if digest == self.d.images["4.9.6", f["arch"]] else 8
        return f["db_gb"] / CONVERT[schema][f["disk_class"]] * 60

    # ------------------------------------------------------------ the gate (9.3)
    def calendar(self, row, signing):
        """4.1, 4.2, 6.3, 10.2 and 9.2: what can be told from the plan and the calendar alone"""
        no, n, info = [], row["node"], self.d.nodes[row["node"]]
        a, b = row["start"], row["end"]
        if not any(o <= a and b <= c for o, c in self.d.windows[info["site"]]):
            no.append(f"4.1 not inside one window of {info['site']}")
        fwd, back = self.minutes(row)
        need = math.ceil(round((fwd + back) / 5, 6)) * 5
        if (b - a) < mins(need):
            no.append(f"4.2 booking is {(b - a).total_seconds() / 60:.0f} min, Appendix A needs {fwd + back:.1f}, so {need}")
        if signing:
            for s, e in settlement_runs(a, b):
                no.append(f"6.3 overlaps the settlement run {iso(s)} to {iso(e)}")
        if a < self.first_juniper and b > self.first_juniper - dt.timedelta(hours=FREEZE_H):
            no.append(f"10.2 inside the {FREEZE_H} h before the earliest Juniper time {iso(self.first_juniper)}")
        if row["verb"] != "move-signer":
            arch = self.d.facts[n]["arch"]
            want = [self.d.images.get((row["to_release"], arch))]
            if row["from_release"].startswith("4.7") and row["to_release"].startswith("5."):
                want.insert(0, self.d.images["4.9.6", arch])
            if row["digests"] != want:
                no.append(f"9.2 digests are not the {arch} images of the conversions {row['from_release']} needs")
        return no

    def depends(self, row):
        """(state, text) where state is ok | wait | never | not_needed"""
        for tok in row["deps"]:
            ids = tok.lstrip("!").split("|")
            states = [self.row(i)["status"] for i in ids]
            if tok[0] == "!":
                if "ok" in states:
                    return "not_needed", f"{tok[1:]} succeeded"
                if not all(s in OVER for s in states):
                    return "wait", f"{tok[1:]} has not finished"
            elif "ok" not in states:
                if all(s in OVER for s in states):
                    return "never", f"{tok} did not succeed"
                return "wait", f"{tok} has not finished"
        return "ok", ""

    def open_bookings(self, but=None):
        """bookings whose time is running now, finished early or not"""
        for r in self.p.rows:
            if r["booked"] and r is not but and "steps" in self.row(r["booking"]):
                if self.row(r["booking"])["status"] == "active" or r["start"] <= self.now < r["end"]:
                    yield r

    def signers(self, head):
        """{validator address: (node, building)} for validators whose signatures count now"""
        out, live = {}, set(self.f.validators()["validators"])
        for n, d in self.d.nodes.items():
            if d["role"] != "validator":
                continue
            st = self.status(n)
            addr = (st or {}).get("validator_address")
            if addr in live and st["signing"] and self.follows(st, head):
                if self.now >= self.first_juniper and not st["release"].startswith("5."):
                    continue
                out[addr] = (n, d["building"])
        return out, len(live)

    def blocks_margin(self, head, taking=None):
        """6.1: with every open booking and `taking` out, what is left after the worst building goes as well"""
        signing, size = self.signers(head)
        quorum = math.ceil(2 * size / 3)
        out = {self.d.facts[r["node"]].get("validator_address") for r in self.open_bookings() if self.row(r["booking"])["sign"]}
        if taking:
            out.add(self.d.facts[taking].get("validator_address"))
        left = {a: v for a, v in signing.items() if a not in out}
        sites = sorted({d["building"] for d in self.d.nodes.values()})
        worst = min(sites, key=lambda b: sum(v[1] != b for v in left.values()))
        after = sum(v[1] != worst for v in left.values())
        return dict(set_size=size, quorum=quorum, signing=len(left), worst_building=worst, left_without_it=after)

    def pool_state(self, pool, without=None):
        """(members serving, members) once `without` and any open bookings are taken out"""
        busy = {r["node"] for r in self.open_bookings()} | {without}
        members = self.d.pools[pool]
        return sum(1 for n in members if n not in busy and (self.status(n) or {}).get("serving")), len(members)

    def pool_ok(self, pool, without=None):
        up, size = self.pool_state(pool, without)
        if up >= max(1, size // 2):
            return True, f"{pool}: {up} of {size} serving"
        target = self.s["redirects"].get(pool)
        if target:
            tu, ts = self.pool_state(target, without)
            if tu >= max(1, ts // 2) and target not in self.s["redirects"]:
                return True, f"{pool} redirected to {target}: {tu} of {ts} serving"
            return False, f"{pool} is redirected to {target}, which has {tu} of {ts} serving"
        return False, f"{pool} would have {up} of {size} serving and is not redirected"

    def gate(self, row):
        """Returns (reasons that may pass with time, reasons that will not, figures for the log)"""
        soft, hard, fig = [], [], {}
        n, info = row["node"], self.d.nodes[row["node"]]
        for h in self.s["holds"]:
            if info["role"] == "validator" and not h["released"]:
                soft.append(f"9.5 hold from {h['booking']} ({h['node']}) is not released")
        dep, why = self.depends(row)
        if dep != "ok":
            (soft if dep == "wait" else hard).append(f"depends_on: {why}")
        head, st = self.f.head()["head"], self.status(n)
        if st is None:
            return soft + [f"{n} does not answer"], hard, fig
        addr = st["validator_address"]
        in_set = addr in self.f.validators()["validators"]
        mate = any(self.d.facts[o].get("validator_address") == addr and (self.status(o) or {}).get("signing")
                   for o in self.d.nodes if o != n) if addr else False
        signs = bool(addr) and in_set and not mate          # its key is, or should be, signing from this node
        fig["signs"] = signs
        hard += self.calendar(row, signs)
        if row["booked"] and st["job"]:
            soft.append(f"{n} is busy with {st['job']}")
        if st["container"] != "running" and any(self.row(x["booking"])["status"] == "down" for x in self.p.rows if x["node"] == n):
            hard.append(f"{n} could not be backed out earlier and is still stopped: a person has to put it right first")
        if st["container"] == "running" and not self.follows(st, head):
            soft.append(f"{n} is not following the chain (height {st['height']}, head {head})")
        if st["container"] != "running" and st["height"] >= self.d.juniper and not st["release"].startswith("5."):
            hard.append(f"{n} was stopped at {st['height']}, past Juniper, on {st['release']}: it needs a resync")

        if row["verb"] == "move-signer":
            o = self.status(row["arg"])
            if not (self.follows(o, head) and o["release"].startswith("5.") and o["validator_address"] == addr):
                hard.append(f"{row['arg']} is not following the chain on 5.2.1 with the same key")
            if not signs:
                hard.append(f"{n} is not the signing node of the pair")
        else:
            if st["release"] != row["from_release"]:
                hard.append(f"{n} is on {st['release']}, plan says {row['from_release']}")
            missing = [d[:19] for d in row["digests"] if d not in st["staged"]]
            if missing:
                soft.append(f"image not staged: {', '.join(missing)}")
            soak = self.s["soak"].get(info["role"])
            if row["to_release"] not in self.s["change"]["releases"]:           # new to the network: 4.4
                others = [r["booking"] for r in self.open_bookings(row)
                          if self.d.nodes[r["node"]]["role"] == info["role"] and r["to_release"] == row["to_release"]]
                if soak and soak["node"] != n:
                    first = self.status(soak["node"])
                    if not (self.follows(first, head) and first["release"] == row["to_release"]):
                        soft.append(f"4.4 {soak['node']} is no longer running {row['to_release']} in good order")
                    elif utc(soak["since"]) + dt.timedelta(hours=SOAK_H) > self.now:
                        soft.append(f"4.4 {row['to_release']} has run on {soak['node']} since {soak['since']}, not yet {SOAK_H} h")
                elif not soak and others:
                    soft.append(f"4.4 first {info['role']} on {row['to_release']} is still in booking {others[0]}")
            if row["verb"] == "changeover":
                if (st["spare_prepared"] or {}).get("release") != row["to_release"]:
                    soft.append("no converted copy on the spare volume")
            else:
                db = self.d.facts[n]["db_gb"]
                old = st["rollback_copy"]["gb"] if (st["rollback_copy"] or {}).get("where") == "local" else 0
                free = st["db_volume_free_gb"] + old
                fig["copy_to"] = self.copy_where(db, free)
                fig["free_gb"] = round(free, 1)
                if free - (db if fig["copy_to"] == "local" else 0) < 0.3 * db:
                    soft.append(f"5.1 {free:.0f} GB free, conversion needs {0.3 * db:.1f} GB")
        fwd, back = self.minutes(row, st["container"] != "running", fig.get("copy_to"))
        fig["needs_min"] = round(fwd + back, 1)
        if self.now + mins(fwd + back) > row["end"]:
            hard.append(f"4.2 {fwd + back:.2f} min needed, {(row['end'] - self.now).total_seconds() / 60:.2f} left in the booking")

        if signs:
            m = self.blocks_margin(head, n)
            fig["6.1"] = m
            if not st["signing"]:
                fig["already_out"] = True                   # nothing more is taken out; the booking brings it back
            elif m["left_without_it"] < m["quorum"]:
                soft.append(f"6.1 with {n} out and {m['worst_building']} lost, {m['left_without_it']} validators sign; "
                            f"{m['quorum']} of {m['set_size']} are needed")
        if info["role"] == "bootnode":
            busy = {r["node"] for r in self.open_bookings()}
            up = sum(1 for o, d in self.d.nodes.items() if d["role"] == "bootnode" and o != n and o not in busy
                     and self.follows(self.status(o), head))
            fig["other_bootnodes_up"] = up
            if up < 2:
                soft.append(f"6.4 {up} other bootnodes up, 2 needed")
        if info["pool"]:
            good, text = self.pool_ok(info["pool"], n)
            fig["pool"] = text
            for other, target in self.s["redirects"].items():               # this pool may be carrying another
                if target == info["pool"] and good:
                    up, size = self.pool_state(target, n)
                    if up < max(1, size // 2):
                        good, text = False, f"{target} also carries {other} and would have {up} of {size} serving"
            if not good:
                soft.append(f"7.1 {text}")
        return soft, hard, fig

    # ------------------------------------------------------------ rows
    def row(self, b):
        return self.s["rows"].setdefault(b, {"status": "pending"})

    def start_row(self, row):
        """start, refuse, skip or leave waiting. Returns the next time to look, or None."""
        b, r = row["booking"], self.row(row["booking"])
        dep, why = self.depends(row)
        if dep == "not_needed":
            r["status"] = "not_needed"
            self.log(b, row["node"], row["action"], "not_needed", reason=why)
            return None
        if not row["booked"]:
            if dep == "never":
                r["status"] = "skipped"
                self.log(b, row["node"], row["action"], "skipped", reason=why)
                return None
            if dep == "wait" or (row["node"] in self.d.nodes and (self.status(row["node"]) or {"job": 1})["job"]):
                return self.now + mins(1)
            r.update(status="active", steps=self.step_list(row), i=0, mode="step", began=iso(self.now))
            return self.now
        soft, hard, fig = self.gate(row)
        if hard:
            r["status"] = "refused"
            self.log(b, row["node"], "gate", "refused", reasons=soft + hard)
            self.alert(f"{b} {row['node']} refused: {'; '.join(soft + hard)}")
            return None
        if soft:
            if r.get("waiting") != soft:
                r["waiting"] = soft
                self.log(b, row["node"], "gate", "waiting", reasons=soft)
            held = [x for x in soft if x.startswith("9.5")]
            if held and self.rehearsal:
                raise Held(f"{b} {row['node']} is due. {held[0][4:]}.")
            return self.now + mins(1)
        signs = fig.pop("signs")
        r.pop("waiting", None)
        r.update(status="active", mode="forward", i=0, began=iso(self.now), sign=signs, where=fig.get("copy_to"),
                 served=self.d.nodes[row["node"]]["role"] == "rpc", converted=False)
        self.log(b, row["node"], "gate", "passed", **fig)
        r["steps"] = self.booking_list(row, r)
        return self.now

    def booking_list(self, row, r):
        n, steps = row["node"], []
        if row["verb"] == "move-signer":
            o = row["arg"]
            return [dict(do="stop", node=n, est=STOP), dict(do="signer_on", node=o, est=0),
                    dict(do="watch", node=o, est=WATCH, sign=True, release="5.2.1"),
                    dict(do="start", node=n, est=0, sign=False, extra=True),
                    dict(do="verify", node=n, est=0, release=self.d.facts[n]["release"], sign=False, extra=True)]
        to = row["to_release"]
        new = to.startswith("5.")
        if r["served"]:
            steps.append(dict(do="drain", node=n, est=0))
        steps.append(dict(do="stop", node=n, est=STOP))
        if row["verb"] == "changeover":
            steps.append(dict(do="swap", node=n, est=SWAP, wants=to))
        else:
            steps.append(dict(do="copy", node=n, where=r["where"], est=self.copy_minutes(n, r["where"])))
            for d in row["digests"]:
                steps.append(dict(do="migrate", node=n, digest=d, est=self.convert_minutes(n, d)))
        steps.append(dict(do="start", node=n, est=START, sign=r["sign"] and not new))
        steps.append(dict(do="verify", node=n, est=0, release=to, sign=r["sign"] and not new))
        if r["sign"] and new:
            steps.append(dict(do="signer_on", node=n, est=0))
        if r["served"]:
            steps.append(dict(do="undrain", node=n, est=0))
        steps.append(dict(do="watch", node=n, est=WATCH, release=to, sign=r["sign"]))
        return steps

    def backout_list(self, row, r):
        n, st = row["node"], self.status(row["node"])
        if row["verb"] == "move-signer":
            return [dict(do="signer_off", node=row["arg"]), dict(do="start", node=n, sign=True),
                    dict(do="verify", node=n, release=self.d.facts[n]["release"], sign=True)]
        old, steps = row["from_release"], []
        if r["converted"]:
            steps.append(dict(do="stop", node=n))
            steps.append(dict(do="swap", node=n, wants=old) if row["verb"] == "changeover" else dict(do="restore", node=n))
            if not old.startswith("5.") and (self.now >= self.first_juniper or self.f.head()["head"] >= self.d.juniper):
                r["left_stopped"] = True
                return steps
        elif st and st["container"] != "running" and self.now >= self.first_juniper:
            r["left_stopped"] = True
            return steps
        steps += [dict(do="start", node=n, sign=r["sign"]), dict(do="verify", node=n, release=old, sign=r["sign"])]
        if r["served"]:
            steps.append(dict(do="undrain", node=n))
        return steps

    def step_list(self, row):
        v, n, a = row["verb"], row["node"], row["arg"]
        if v in ("stage", "prepare"):
            return [dict(do=v, node=n, digest=row["digests"][0])]
        if v == "push-config":
            return [dict(do="push_config", node=n, file=a)]
        if v == "vote-remove":
            return [dict(do="vote", node=n, address=a)]
        if v == "check-set":
            return [dict(do="check_set", node=n, address=a)]
        if v == "redirect":
            return [dict(do="redirect", node=n, pool=n.split(":")[1], target=a)]
        if v == "stop-below-milestone":
            return self.protect(n)
        if v == "stop-stragglers":
            steps = []
            for o in sorted(self.d.nodes, key=lambda x: self.d.nodes[x]["role"] == "validator"):
                st = self.status(o)
                if st and st["container"] == "running" and not st["release"].startswith("5."):
                    steps += self.protect(o)
            self.log(row["booking"], "fleet", v, "found", nodes=sorted({x["node"] for x in steps}))
            return steps
        return [dict(do=v.replace("-", "_"), node=n)]

    def protect(self, n):
        pool = self.d.nodes[n]["pool"]
        steps = [dict(do="redirect_if_needed", node=n, pool=pool), dict(do="drain", node=n)] if pool else []
        if self.d.nodes[n]["role"] == "validator":
            steps = [dict(do="enough_left", node=n)]
        return steps + [dict(do="stop", node=n), dict(do="stopped_below", node=n)]

    # ------------------------------------------------------------ running a row
    def work(self, row):
        """take a row as far as it will go now. Returns when to look again, or None when it is over."""
        r = self.row(row["booking"])
        while r["status"] == "active":
            if r["i"] >= len(r["steps"]):
                self.close(row, r)
                break
            st = r["steps"][r["i"]]
            if r["mode"] == "forward" and not st.get("extra") and "s" not in st:
                late = self.too_late(row, r)
                if late:
                    self.fail(row, r, st, late)
                    self.commit()
                    continue
            out, arg = self.step(row, r, st)
            if out == "wait":
                self.commit()
                return arg
            if out == "done":
                r["i"] += 1
            else:
                self.fail(row, r, st, arg)
            self.commit()
        self.commit()
        return None

    def too_late(self, row, r):
        """can the rest of the booking, and a full back-out after it, still fit?"""
        left = 0
        for st in r["steps"][r["i"]:]:
            if st["do"] == "stop" and (self.status(st["node"]) or {}).get("container") == "stopped":
                continue
            left += st.get("est", 0)
            if st["do"] == "watch" and "up_at" in r:
                left -= min(WATCH, (self.now - utc(r["up_at"])).total_seconds() / 60)
        back = self.minutes(row, False, r.get("where"))[1]
        if self.now + mins(left + back) > row["end"] + mins(LATE if r["converted"] else 0):
            return f"{left:.1f} min to finish and {back:.1f} to back out do not fit before {row['end_utc']}"
        return None

    def last_call(self, row, r):
        """latest moment at which a back-out still ends inside the booking"""
        return row["end"] + mins(LATE) - mins(self.minutes(row, False, r.get("where"))[1])

    def fail(self, row, r, st, why):
        b, n = row["booking"], st["node"]
        st["fails"] = st.get("fails", 0) + 1
        again = lambda: [st.pop(k, None) for k in ("s", "job", "obs", "due", "after")]
        if st.get("extra"):
            self.log(b, n, st["do"], "warning", error=why, note="the booking itself has succeeded; the spare needs a look")
            self.alert(f"{b} {n}: {st['do']} failed after the signer had moved: {why}")
            r["i"] = len(r["steps"])
            return
        if r["mode"] == "step":
            if st["fails"] < 3 and st["do"] in ("stage", "prepare", "stop", "push_config", "vote", "drain", "redirect"):
                self.log(b, n, st["do"], "retry", error=why, attempt=st["fails"] + 1)
                again()
                return
            r["status"] = "failed"
            self.log(b, n, row["action"], "failed", error=why)
            self.alert(f"{b} {n}: {row['action']} failed: {why}")
            return
        if r["mode"] == "forward":
            if st["do"] in ("stop", "copy") and st["fails"] < 2 and not self.too_late(row, r):
                self.log(b, n, st["do"], "retry", error=why, attempt=2)
                again()
                return
            r.update(mode="backout", why=why)
            self.log(b, row["node"], row["action"], "failed", at=st["do"], error=why)
            self.alert(f"{b} {row['node']} failed at {st['do']}: {why}. Backing out.")
            if self.d.nodes[row["node"]]["role"] == "validator":
                self.s["holds"].append(dict(booking=b, node=row["node"], set=iso(self.now), released=None))
                self.log(b, row["node"], "hold", "set", note="no other validator booking starts until the Duty Lead releases it")
                self.alert(f"HOLD on {b}. Lift it with --release {b}")
            r["steps"], r["i"] = self.backout_list(row, r), 0
            r.pop("up_at", None)
            self.log(b, row["node"], "back-out", "started", steps=[x["do"] for x in r["steps"]])
            return
        if st["fails"] < 3:
            self.log(b, n, st["do"], "retry", error=why, attempt=st["fails"] + 1)
            again()
            return
        r["status"] = "down"
        self.log(b, row["node"], "back-out", "failed", at=st["do"], error=why, note="needs a person now")
        self.alert(f"{b} {row['node']}: BACK-OUT FAILED at {st['do']}: {why}. Needs a person now.")

    def close(self, row, r):
        b, n = row["booking"], row["node"]
        inside = self.now <= row["end"]
        if r["mode"] == "backout":
            r["status"] = "failed"
            self.log(b, n, "back-out", "done", inside_booking=inside, release=(self.status(n) or {}).get("release"),
                     left_stopped=r.get("left_stopped"))
            return
        r["status"] = "ok"
        if not row["booked"]:
            if row["verb"] == "check-fleet":
                self.s["change"]["releases"] = sorted({(self.status(o) or {}).get("release", "?") for o in self.d.nodes})
            return
        self.log(b, n, row["action"], "ok", inside_booking=inside, release=(self.status(n) or {}).get("release"))
        role = self.d.nodes[n]["role"]
        if row["verb"] != "move-signer" and row["to_release"] not in self.s["change"]["releases"] \
                and role not in self.s["soak"]:
            self.s["soak"][role] = dict(node=n, release=row["to_release"], since=iso(self.now))
            self.log(b, n, "soak", "started", role=role, next_allowed=iso(self.now + dt.timedelta(hours=SOAK_H)))

    # ------------------------------------------------------------ single steps
    def step(self, row, r, st):
        do = st["do"]
        if do in ("stop", "start", "copy", "migrate", "restore", "swap", "stage", "prepare"):
            return self.job_step(row, r, st)
        if do in ("drain", "undrain", "signer_on", "signer_off", "push_config", "vote", "redirect"):
            return self.command_step(row, r, st)
        return getattr(self, "do_" + do)(row, r, st)

    def own_key_elsewhere(self, node):
        """another node that may be signing with this node's key. Two at once must never happen."""
        key = self.d.facts[node].get("validator_address")
        for o, f in self.d.facts.items():
            if o != node and key and f.get("validator_address") == key:
                st = self.status(o)
                if st is None or st["signing"]:
                    return o
        return None

    def job_step(self, row, r, st):
        b, n, do = row["booking"], st["node"], st["do"]
        if "s" not in st:
            now = self.status(n)
            if now is None:
                return "fail", "node does not answer"
            skip = None
            if do == "stop" and now["container"] == "stopped":
                skip = f"already stopped at block {now['height']}"
            elif do == "start" and now["container"] == "running":
                skip = "already running"
            elif do == "stage" and st["digest"] in now["staged"]:
                skip = "already staged"
            elif do == "swap" and now["release"] == st["wants"]:
                skip = f"already on {st['wants']}"
            if skip:
                self.log(b, n, do, "skipped", reason=skip)
                return "done", None
            if do == "start" and st["sign"] and self.own_key_elsewhere(n):
                return "fail", f"{self.own_key_elsewhere(n)} may be signing with the same key"
            if do in ("migrate", "swap") and r["mode"] == "forward":
                r["converted"] = True
            st.update(s="sent", after=self.s["last_job"])
            self.commit()                                   # intent is on disk before the node is touched
            try:
                st["job"] = self.call(st)["job"]
            except self.nc.NoReply:
                self.log(b, n, do, "no_reply")
                st["lost"] = st.get("lost", 0) + 1          # only real silence counts; a kill of the controller does not
            except self.nc.NodectlError as e:
                return "fail", str(e)
        if "job" not in st:                                 # reply lost, or killed before it was written down
            jid = self.find_job(n, do, st["after"])
            if jid is None:
                now = self.status(n)
                if now is None:
                    return "fail", "node does not answer"
                jid = now["job"] if now["job"] and self.f.job(now["job"])["command"] == do else None
            if jid is None:
                if st.get("lost", 0) > 3:
                    return "fail", "command does not reach the node"
                self.log(b, n, do, "not_applied", note="checked on the node; sending it again")
                del st["s"]
                return self.job_step(row, r, st)
            st["job"] = jid
            self.log(b, n, do, "found_running", job=jid, note="checked on the node; not sent twice")
        if st["s"] == "sent":
            st["s"] = "running"
            self.s["last_job"] = max(self.s["last_job"], self.job_number(st["job"]))
            j = self.f.job(st["job"])
            st["due"] = iso(utc(j["started"]) + mins(self.expected(st)))
            self.log(b, n, do, "started", job=st["job"], to=st.get("where"), digest=st.get("digest"),
                     signing=st["sign"] if do == "start" and self.d.facts[n].get("validator_address") else None)
        j = self.f.job(st["job"])
        if j["state"] == "running":
            due = utc(st["due"])
            return "wait", due if due > self.now else self.now + mins(0.5)
        if j["state"] == "failed":
            self.log(b, n, do, "failed", job=j["id"], error=j["error"])
            return "fail", f"{do}: {j['error']}"
        self.log(b, n, do, "done", job=j["id"], finished=j["finished"])
        if do == "start" and not st.get("extra"):
            r["up_at"] = iso(self.now)
            if r["mode"] == "forward":
                self.log(b, n, "watch", "started", until=iso(self.now + mins(WATCH)))
        return "done", None

    def expected(self, st):
        do, n = st["do"], st["node"]
        f = self.d.facts[n]
        if do in ("stop", "swap"):
            return 5
        if do == "start":
            return START
        if do == "copy":
            return self.copy_minutes(n, st["where"])
        if do == "restore":
            return self.copy_minutes(n, ((self.status(n) or {}).get("rollback_copy") or {"where": "local"})["where"])
        if do == "migrate":
            return self.convert_minutes(n, st["digest"])
        if do == "prepare":
            return self.copy_minutes(n, "local") + f["db_gb"] / CONVERT[8][f["disk_class"]] * 60
        return 1                                            # stage

    def call(self, st):
        f, n, do = self.f, st["node"], st["do"]
        if do == "start":
            return f.start(n, sign=st["sign"])
        if do == "copy":
            return f.copy(n, st["where"])
        if do in ("migrate", "stage", "prepare"):
            return getattr(f, do)(n, st["digest"])
        if do == "signer_on":
            return f.signer(n, True)
        if do == "signer_off":
            return f.signer(n, False)
        if do == "push_config":
            return f.push_config(n, os.path.join(self.d.folder, st["file"]))
        if do == "vote":
            return f.vote(n, "remove", st["address"])
        if do == "redirect":
            return f.redirect(st["pool"], st["target"])
        return getattr(f, do)(n)                            # stop, restore, swap, drain, undrain

    def in_effect(self, st):
        """does the node already show what this command does? None when that cannot be read back"""
        do = st["do"]
        if do in ("drain", "undrain", "signer_on", "signer_off"):
            now = self.status(st["node"])
            if now is None:
                return None
            if do == "drain":
                return not now["serving"]
            if do == "undrain":
                return now["serving"]
            return now["signing"] == (do == "signer_on")
        if do == "vote":
            return st["address"] not in self.f.validators()["validators"] or None
        return None

    def command_step(self, row, r, st):
        b, n, do = row["booking"], st["node"], st["do"]
        if do == "redirect" and "s" not in st:
            if st["target"] == "none":
                up, size = self.pool_state(st["pool"])
                if up < max(1, size // 2):
                    self.log(b, n, do, "kept", to=self.s["redirects"].get(st["pool"]), reason=f"{up} of {size} serving in {st['pool']}")
                    return "done", None
            else:
                up, size = self.pool_state(st["target"])
                if up < max(1, size // 2) or st["target"] in self.s["redirects"]:
                    return "fail", f"{st['target']} cannot take the reads ({up} of {size} serving)"
        if do == "signer_on" and self.own_key_elsewhere(n):
            return "fail", f"{self.own_key_elsewhere(n)} may be signing with the same key"
        for attempt in range(1, 5):
            if self.in_effect(st):
                note = {1: "already so"}.get(attempt, "reply was lost, command had been applied")
                self.log(b, n, do, "done", note="found applied after a restart" if st.get("s") and attempt == 1 else note)
                break
            st["s"] = "sent"
            self.commit()
            try:
                out = self.call(st)
            except self.nc.NoReply:
                self.log(b, n, do, "no_reply", attempt=attempt)
                continue
            except self.nc.NodectlError as e:
                return "fail", str(e)
            extra = {k: out[k] for k in ("votes", "set_size", "redirects", "genesis_sha256_next_start") if k in out}
            self.log(b, n, do, "done", **extra)
            break
        else:
            return "fail", "command does not reach the node"
        if do == "redirect":
            self.s["redirects"].pop(st["pool"], None) if st["target"] == "none" else \
                self.s["redirects"].update({st["pool"]: st["target"]})
        if do == "signer_on" and row["verb"] == "move-signer":
            r["up_at"] = iso(self.now)
            self.log(b, n, "watch", "started", until=iso(self.now + mins(WATCH)))
        if do == "push_config" and extra.get("genesis_sha256_next_start") not in (None, self.d.genesis_sha):
            return "fail", "node reports a different hash for the new genesis file"
        return "done", None

    def wrong(self, st, now):
        """anything on the node that is not as it should be, apart from its height"""
        if now["container"] != "running":
            return "node has stopped"
        if now["release"] != st["release"]:
            return f"node reports {now['release']}, not {st['release']}"
        want = 9 if st["release"].startswith("5.") else 8 if st["release"].startswith("4.9") else 7
        if now["db_schema"] != want:
            return f"database schema {now['db_schema']}, not {want}"
        if want == 9 and now["genesis_sha256"] != self.d.genesis_sha:
            return "node runs with the wrong genesis file"
        if now["signing"] != st["sign"]:
            return f"signer is {'on' if now['signing'] else 'off'}"
        return None

    def do_verify(self, row, r, st):
        """9.4: three readings half a minute apart, height rising and level with the head. This is the first minute
        of the 15 min watch. A node that has not moved for three minutes is stuck; one that moves is given time."""
        now, head = self.status(st["node"]), self.f.head()["head"]
        limit = self.last_call(row, r) if r["mode"] == "forward" and not st.get("extra") else row["end"] + mins(30)
        if now:
            bad = self.wrong(st, now)
            if bad:
                return "fail", bad
            obs = st.setdefault("obs", [])
            if not obs or obs[-1][0] != iso(self.now):
                obs.append([iso(self.now), now["height"], head])
            if len(obs) >= 3:
                h = [o[1] for o in obs[-3:]]
                if h[0] < h[1] < h[2] and all(abs(o[2] - o[1]) <= NEAR for o in obs[-3:]):
                    self.log(row["booking"], st["node"], "verify", "follows_chain", height=h[2], head=head,
                             release=now["release"], schema=now["db_schema"])
                    return "done", None
                if len(obs) >= 7 and obs[-7][1] == h[2]:
                    return "fail", f"stuck at block {h[2]}, head is {head}"
        if self.now + mins(0.5) > limit:
            return "fail", "not level with the chain in time"
        return "wait", self.now + mins(0.5)

    def do_watch(self, row, r, st):
        now, head = self.status(st["node"]), self.f.head()["head"]
        if now is None:
            st["missed"] = st.get("missed", 0) + 1
            if st["missed"] > 2:
                return "fail", "node stopped answering during the watch"
        else:
            st["missed"] = 0
            bad = self.wrong(st, now) or (None if self.follows(now, head) else f"fell behind: {now['height']}, head {head}")
            if bad:
                return "fail", bad
        end = utc(r["up_at"]) + mins(WATCH)
        if self.now >= end and now:
            self.log(row["booking"], st["node"], "watch", "done", height=now["height"], head=head, signing=now["signing"],
                     serving=now["serving"] if self.d.nodes[st["node"]]["pool"] else None)
            return "done", None
        return "wait", min(end, self.now + mins(1)) if end > self.now else self.now + mins(1)

    def do_check_set(self, row, r, st):
        live = self.f.validators()["validators"]
        if st["address"] not in live:
            self.log(row["booking"], "fleet", "check-set", "ok", validators=len(live), quorum=math.ceil(2 * len(live) / 3))
            return "done", None
        if self.now < row["start"] + mins(4):
            return "wait", self.now + mins(1)
        if self.now < row["end"] + mins(10):                # a vote went missing: Resolution 2026-07 covers every validator
            used = {x["node"] for x in self.p.rows if x["verb"] == "vote-remove"} | set(st.get("extra_votes", []))
            for n, d in self.d.nodes.items():
                now = self.status(n) if d["role"] == "validator" and n not in used else None
                if now and now["signing"]:
                    st.setdefault("extra_votes", []).append(n)
                    try:
                        v = self.f.vote(n, "remove", st["address"])
                        self.log(row["booking"], n, "vote", "done", votes=v["votes"], note="extra vote")
                    except (self.nc.NoReply, self.nc.NodectlError) as e:
                        self.log(row["booking"], n, "vote", "failed", error=str(e))
                    break
            return "wait", self.now + mins(2)
        return "fail", f"{st['address']} is still in the set of {len(live)}"

    def do_check_fleet(self, row, r, st):
        head, diff = self.f.head()["head"], {}
        for n, f in self.d.facts.items():
            now = self.status(n)
            bad = ["no reply"] if not now else [k for k, want in (
                ("release", f["release"]), ("db_schema", f["db_schema"]), ("signing", f.get("signing", False)),
                ("genesis_sha256", f["genesis_sha256"])) if now[k] != want]
            if now and not self.follows(now, head):
                bad.append("not following")
            if bad:
                diff[n] = bad
        self.log(row["booking"], "fleet", "check-fleet", "differs" if diff else "as_recorded", nodes=len(self.d.facts), differences=diff or None)
        return "done", None

    def do_redirect_if_needed(self, row, r, st):
        good, text = self.pool_ok(st["pool"], st["node"])
        if not good:
            target = self.d.redirect_to[st["pool"]]
            self.f.redirect(st["pool"], target)
            self.s["redirects"][st["pool"]] = target
            self.log(row["booking"], f"pool:{st['pool']}", "redirect", "done", redirects=self.s["redirects"], reason=text)
        return "done", None

    def do_enough_left(self, row, r, st):
        """never stop the chain by stopping a validator: that choice is for a person"""
        signing, size = self.signers(self.f.head()["head"])
        quorum = math.ceil(2 * size / 3)
        left = len([n for n, _ in signing.values() if n != st["node"]])
        if left < quorum:
            return "fail", f"not stopped: {left} of {size} would be left signing and {quorum} are needed. The Duty Lead decides"
        return "done", None

    def do_stopped_below(self, row, r, st):
        now = self.status(st["node"])
        if not now or now["container"] != "stopped" or now["height"] >= self.d.juniper:
            return "fail", f"not stopped below block {self.d.juniper}"
        head = self.f.head()["head"]
        self.log(row["booking"], st["node"], row["verb"], "ok", stopped_at=now["height"], juniper=self.d.juniper,
                 margin=self.blocks_margin(head) if self.d.nodes[st["node"]]["role"] == "validator" else None)
        return "done", None

    def do_check_ready(self, row, r, st):
        """what must be true for the network to go through Juniper"""
        head, no, behind = self.f.head()["head"], [], []
        for n, d in self.d.nodes.items():
            now = self.status(n)
            if not now or now["release"] != "5.2.1":
                behind.append(n)
                if now and now["container"] == "running" and self.now > self.first_juniper - dt.timedelta(hours=6):
                    no.append(f"{n} still runs {now['release']}")
            elif not self.follows(now, head) or now["genesis_sha256"] != self.d.genesis_sha:
                no.append(f"{n} is not following, or has the wrong genesis file")
        live = self.f.validators()["validators"]
        signing, _ = self.signers(head)
        ready = [n for n, _ in signing.values() if n not in behind]
        sites = {d["building"] for d in self.d.nodes.values()}
        left = min(sum(self.d.nodes[n]["building"] != b for n in ready) for b in sites)
        quorum = math.ceil(2 * len(live) / 3)
        if left < quorum:
            no.append(f"6.1: {left} validators on 5.2.1 would be left after losing the worst building, {quorum} needed")
        boots = sum(1 for n, d in self.d.nodes.items() if d["role"] == "bootnode" and n not in behind)
        if boots < 2:
            no.append(f"{boots} bootnodes ready")
        self.log(row["booking"], "fleet", "check-ready", "no_go" if no else "go", validators_ready=len(ready), set_size=len(live),
                 quorum=quorum, left_without_worst_building=left, bootnodes_ready=boots, not_on_5_2_1=behind, reasons=no or None)
        if no:
            self.alert("NO GO: " + "; ".join(no))
        return "done", None

    def do_check_chain(self, row, r, st):
        head, bad = self.f.head()["head"], []
        for n in self.d.nodes:
            now = self.status(n)
            if not now or (now["container"] == "running" and not self.follows(now, head)):
                bad.append(n)
        past = head >= self.d.juniper
        self.log(row["booking"], "fleet", "check-chain", "not_following" if bad else "ok", head=head, past_juniper=past, nodes=bad or None,
                 note=None if past else "head is below Juniper. The rehearsal build makes a block every 5 s throughout and does not model milestones.")
        if bad:
            self.alert("Not following the chain: " + ", ".join(bad))
        return "done", None

    def do_check_final(self, row, r, st):
        head, bad = self.f.head()["head"], {}
        for n in self.d.nodes:
            now = self.status(n)
            why = "no reply" if not now else self.wrong(dict(release="5.2.1", sign=now["signing"]), now)
            if not why and not self.follows(now, head):
                why = "not following"
            if not why and self.d.nodes[n]["pool"] and not now["serving"]:
                why = "not serving"
            if why:
                bad[n] = why
        signing, size = self.signers(head)
        if len(signing) != size:
            bad["validator set"] = f"{len(signing)} of {size} signing"
        if self.s["redirects"]:
            bad["pools"] = f"still redirected: {self.s['redirects']}"
        self.s["final"] = bad
        self.log(row["booking"], "fleet", "check-final", "incomplete" if bad else "ok", on_target=len(self.d.nodes) - sum(n in self.d.nodes for n in bad),
                 signing=len(signing), set_size=size, problems=bad or None)
        return "done", None

    # ------------------------------------------------------------ main loop
    def read_releases(self):
        """holds lifted from another terminal"""
        inbox, taken = self.path + ".release", self.path + ".release.taken"
        if os.path.exists(inbox) and not os.path.exists(taken):
            os.replace(inbox, taken)                        # so that a note left meanwhile is not lost
        if os.path.exists(taken):
            with open(taken, encoding="utf-8") as fh:
                for b in fh.read().split():
                    self.lift(b)
            self.commit()
            os.remove(taken)

    def lift(self, b):
        hit = [h for h in self.s["holds"] if h["booking"] == b and not h["released"]]
        for h in hit:
            h["released"] = iso(self.now)
            self.log(b, h["node"], "hold", "released", set=h["set"], by="Duty Lead, --release")
        return bool(hit)

    def preflight(self):
        for row in self.p.rows:
            if row["booked"] and self.row(row["booking"])["status"] == "pending":
                f = self.d.facts[row["node"]]
                no = self.calendar(row, bool(f.get("signing")) and not (row["node"] == "val-rno-01a" and row["verb"] == "upgrade"))
                if no:
                    self.log(row["booking"], row["node"], "preflight", "will_be_refused", reasons=no)
                    self.alert(f"{row['booking']} {row['node']} will be refused: {'; '.join(no)}")

    def run(self):
        if not self.open():
            return 1 if self.s.get("final", True) else 0
        self.preflight()
        wake = {}
        while True:
            self.tick_clock()
            self.read_releases()
            todo = [r for r in self.p.rows if self.row(r["booking"])["status"] not in OVER]
            if not todo:
                break
            for row in todo:
                b = row["booking"]
                if self.row(b)["status"] == "active" and wake.get(b, self.now) <= self.now:
                    wake[b] = self.work(row)
            for row in sorted(todo, key=lambda r: r["start"]):
                b = row["booking"]
                if self.row(b)["status"] == "pending" and row["start"] <= self.now and wake.get(b, self.now) <= self.now:
                    wake[b] = self.start_row(row)
                    self.commit()
                    if self.row(b)["status"] == "active":
                        wake[b] = self.work(row)
            times = [wake.get(r["booking"]) or (self.now if self.row(r["booking"])["status"] == "active" else r["start"])
                     for r in todo if self.row(r["booking"])["status"] not in OVER]
            if not times:
                continue
            nxt = min(times)
            if any(not h["released"] for h in self.s["holds"]):
                nxt = min(nxt, self.now + mins(5))          # so that --release from another terminal is seen
            if nxt > self.now:
                self.f.advance(to=iso(nxt))
        bad = self.s.get("final", {"plan": "no check-final row was run"})
        self.log("-", "-", "controller", "finished", failed=[b for b, r in self.s["rows"].items() if r["status"] in ("failed", "down", "refused")])
        self.s["finished"] = iso(self.now)
        self.commit()
        print(f"{iso(self.now)} plan finished. " + ("All nodes on target." if not bad else f"Not on target: {json.dumps(bad)}"))
        return 1 if bad else 0


def find_inputs():
    for base in (HERE, os.path.dirname(HERE), os.getcwd()):
        if os.path.exists(os.path.join(base, "inputs", "nodectl.py")):
            return os.path.join(base, "inputs")
    die("no inputs folder with nodectl.py next to rollout.py")


def lock(path):
    """one controller at a time on a state file"""
    fh = open(path + ".lock", "w")
    try:
        import fcntl
        fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except ImportError:
        pass
    except OSError:
        return None
    return fh


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--state", required=True)
    ap.add_argument("--log", required=True)
    ap.add_argument("--faults", help="rehearsal faults; read when the rehearsal fleet is first created")
    ap.add_argument("--release", metavar="BOOKING", help="lift the hold set by this booking, then stop")
    a = ap.parse_args()
    for f in (a.plan, a.faults):
        if f and not os.path.exists(f):
            die(f"no such file: {f}")
    data = Data(find_inputs())
    spec = importlib.util.spec_from_file_location("nodectl", os.path.join(data.folder, "nodectl.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if a.release and not os.path.exists(a.state):
        die(f"no run in {a.state}")
    c = Controller(a, data, Plan(a.plan, data), mod)
    held = lock(a.state)
    if a.release:
        if held is None:                                    # a controller is running: leave it a note
            with open(a.state + ".release", "a", encoding="utf-8") as fh:
                fh.write(a.release + "\n")
            print(f"Release of {a.release} passed to the running controller.")
            return 0
        with open(a.state, encoding="utf-8") as fh:
            c.s = json.load(fh)
        c.mend_log()
        c.f = mod.Fleet(c.fleet_path)
        c.tick_clock()
        if not c.lift(a.release):
            standing = [h["booking"] for h in c.s["holds"] if not h["released"]]
            die(f"no hold stands on {a.release}. Standing: {', '.join(standing) or 'none'}")
        c.commit()
        print(f"{iso(c.now)} hold on {a.release} lifted. Run the same command without --release to carry on.")
        return 0
    if held is None:
        die(f"another controller is running on {a.state}")
    try:
        return c.run()
    except Held as e:
        c.log("-", "-", "controller", "stopped_at_hold", reason=str(e))
        c.commit()
        print(f"{iso(c.now)} stopped at a hold. {e}\nLift it with --release BOOKING, then run the same command again.", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
