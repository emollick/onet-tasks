#!/usr/bin/env python3
"""peersim - peer network test harness for the CommonLedger network

Discrete-event model of the node client's peer layer: discovery and dialing,
inbound slot limits, keepalive timeouts, block push / announce / fetch, and
catch-up sync. Node list, region round-trip times and access-link classes are
read from CSV, so the run uses the real network layout.

    python peersim.py RUNFILE.json [--out DIR] [--data DIR]

Standard library only, Python 3.8 or later. The same run file and seed always
give the same output. See README_peersim.md for the run file and output files.

Walden Ridge Utility Services, Ledger Platform.  Maintainer: R. Kaplan
v2.3  2026-11-19  sync announces new head; stale slots count against max_peers
v2.2  2026-09-03  churn event, link class filter
v2.0  2026-06-11  rewrite, per-sender uplink queue
"""
import argparse
import csv
import heapq
import json
import math
import os
import random
import sys

VERSION = "2.3"

# Client constants (node client 24.x defaults; not part of a peer profile)
BLOCK_PERIOD_MS = 5000
DIAL_TICK_MS = 10000          # each node checks its outbound slots this often
DIALS_PER_TICK = 3            # dial attempts per check
KEEPALIVE_MIN_MS = 15000      # a silent peer is dropped after 15 to 30 s
KEEPALIVE_MAX_MS = 30000
ANNOUNCE_WAIT_MS = 500        # wait for a push before fetching an announced block
FETCH_TIMEOUT_MS = 3000
SYNC_TIMEOUT_MS = 10000
SYNC_BATCH = 64
ANNOUNCE_BYTES = 130
REQUEST_BYTES = 160
WIRE_OVERHEAD = 1.06          # TCP/IP and framing
HEADER_CHECK_MS = 4
IMPORT_MS = {"validator": 15, "boot": 15, "full": 25, "edge": 60}


class Node:
    __slots__ = ("idx", "id", "region", "link", "role", "inbound", "status",
                 "up", "peers", "out", "have", "head", "base", "waiting",
                 "syncing", "uplink_free", "bytes_in", "bytes_out", "full_in",
                 "dup_in", "ann_in", "dial_fail", "known")

    def __init__(self, idx, row):
        self.idx = idx
        self.id = row["node_id"]
        self.region = row["region"]
        self.link = row["link_class"]
        self.role = row["role"]
        self.inbound = row["accepts_inbound"] == "Y"
        self.status = row["status"]
        self.up = True
        self.peers = {}          # peer idx -> connection number
        self.out = {}            # peers this node dialed, oldest first
        self.have = {}           # block -> True
        self.head = 0            # highest block held
        self.base = 0            # every block up to here is held
        self.waiting = {}        # announced, not yet held: block -> True
        self.syncing = 0         # time the current sync request expires
        self.uplink_free = 0.0
        self.known = {}          # (block, peer idx) -> True
        self.bytes_in = self.bytes_out = 0
        self.full_in = self.dup_in = self.ann_in = 0
        self.dial_fail = 0


class Sim:
    def __init__(self, run, data_dir):
        self.run = run
        self.profile = run["profile"]
        self.rng = random.Random(run["seed"])
        self.warmup = int(run.get("warmup_s", 120) * 1000)
        self.end = int(run["duration_s"] * 1000)
        self.snap_every = int(run.get("snapshot_every_s", 30) * 1000)
        self.q = []
        self.n_ev = 0
        self.now = 0.0
        self.conn_no = 0
        self.cut = {}            # regions currently cut off from the rest
        self.load(data_dir)
        self.blocks = []         # (block, minted_ms, proposer id, bytes)
        self.size = {}
        self.seen = []
        self.state_log = []
        self.snaps = []

    # ---- input -----------------------------------------------------------
    def load(self, d):
        inc = self.run.get("include_status", ["in_service"])
        with open(os.path.join(d, self.run["nodes"]), newline="", encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(f) if r["status"] in inc]
        self.nodes = [Node(i, r) for i, r in enumerate(rows)]
        self.by_id = {n.id: n for n in self.nodes}
        with open(os.path.join(d, self.run.get("rtt", "region_rtt.csv")), newline="", encoding="utf-8") as f:
            self.rtt = {}
            for r in csv.DictReader(f):
                a = r.pop("region")
                for b, v in r.items():
                    self.rtt[a, b] = float(v)
        with open(os.path.join(d, self.run.get("links", "link_classes.csv")), newline="", encoding="utf-8") as f:
            self.links = {r["link_class"]: {k: float(v) for k, v in r.items()
                                            if k in ("access_ms", "jitter_ms", "loss_pct", "uplink_kbps")}
                          for r in csv.DictReader(f)}
        self.listeners = [n.idx for n in self.nodes if n.inbound]
        self.validators = [n for n in self.nodes if n.role == "validator"]
        self.boot = [n.idx for n in self.nodes if n.role == "boot"]

    def select(self, sel):
        """Nodes matching every key in sel (node_id, region, link_class, role, status)."""
        keys = {"node_id": "id", "region": "region", "link_class": "link",
                "role": "role", "status": "status"}
        bad = [k for k in sel if k not in keys]
        if bad:
            sys.exit("unknown select key: %s" % ", ".join(bad))
        out = self.nodes
        for k, want in sel.items():
            want = want if isinstance(want, list) else [want]
            out = [n for n in out if getattr(n, keys[k]) in want]
        if not out:
            sys.exit("select matches no nodes: %r" % (sel,))
        return out

    # ---- helpers ---------------------------------------------------------
    def at(self, t, fn, *args):
        self.n_ev += 1
        heapq.heappush(self.q, (t, self.n_ev, fn, args))

    def pick(self, seq):
        return seq[int(self.rng.random() * len(seq))]

    def reachable(self, a, b):
        return (a.region in self.cut) == (b.region in self.cut)

    def live(self, a, b, conn):
        return (a.up and b.up and a.peers.get(b.idx) == conn
                and b.peers.get(a.idx) == conn and self.reachable(a, b))

    def send(self, a, b, size, fn, *args):
        """Queue size bytes on a's uplink and deliver to b, if still connected."""
        conn = a.peers.get(b.idx)
        la, lb = self.links[a.link], self.links[b.link]
        wire = size * WIRE_OVERHEAD
        start = max(self.now, a.uplink_free)
        a.uplink_free = start + wire * 8 / la["uplink_kbps"]
        rtt = self.rtt[a.region, b.region] + 2 * (la["access_ms"] + lb["access_ms"])
        delay = rtt / 2 + self.rng.random() * (la["jitter_ms"] + lb["jitter_ms"])
        packets = math.ceil(size / 1400)
        p_loss = 1 - (1 - (la["loss_pct"] + lb["loss_pct"]) / 100) ** packets
        if self.rng.random() < p_loss:
            delay += max(200, 2 * rtt)          # one retransmission timeout
        if self.now >= self.warmup:
            a.bytes_out += wire
        self.at(a.uplink_free + delay, self.deliver, a, b, conn, wire, fn, args)

    def deliver(self, a, b, conn, wire, fn, args):
        if conn is None or not self.live(a, b, conn):
            return
        if self.now >= self.warmup:
            b.bytes_in += wire
        fn(b, a, *args)

    # ---- peers -----------------------------------------------------------
    def connect(self, a, b):
        self.conn_no += 1
        a.peers[b.idx] = b.peers[a.idx] = self.conn_no
        a.out[b.idx] = True
        b.out.pop(a.idx, None)
        self.at(self.now + self.rtt[a.region, b.region], self.status, a, b, self.conn_no)

    def status(self, a, b, conn):
        """Both ends compare heads once connected; the one behind syncs."""
        if self.live(a, b, conn):
            if b.head > a.base:
                self.start_sync(a, b)
            if a.head > b.base:
                self.start_sync(b, a)

    def drop(self, a, b, conn):
        if a.peers.get(b.idx) == conn:
            del a.peers[b.idx]
            a.out.pop(b.idx, None)
        if b.peers.get(a.idx) == conn:
            del b.peers[a.idx]
            b.out.pop(a.idx, None)

    def drop_one_side(self, a, b, conn):
        """Keepalive timeout at a for a peer that has gone silent."""
        if a.peers.get(b.idx) == conn and not self.live(a, b, conn):
            del a.peers[b.idx]
            a.out.pop(b.idx, None)

    def timeout(self):
        return KEEPALIVE_MIN_MS + self.rng.random() * (KEEPALIVE_MAX_MS - KEEPALIVE_MIN_MS)

    def try_dial(self, a, target=None):
        b = self.nodes[self.pick(self.listeners) if target is None else target]
        if b is a or b.idx in a.peers:
            return None
        limit = self.profile["max_peers"]
        used = len(b.peers) - (1 if a.idx in b.peers else 0)
        if not b.up or not self.reachable(a, b) or used >= limit:
            a.dial_fail += 1
            return None
        self.connect(a, b)
        return b

    def dial_tick(self, a):
        if a.up:
            p = self.profile
            for k in range(DIALS_PER_TICK):
                if len(a.out) >= p["dial_target"] or len(a.peers) >= p["max_peers"]:
                    break
                # a node with no peers at all tries a boot node first
                self.try_dial(a, self.pick(self.boot) if k == 0 and not a.peers else None)
        self.at(self.now + DIAL_TICK_MS, self.dial_tick, a)

    def refresh_tick(self, a):
        """Dial one new peer; if it answers, let go of the longest-held outbound peer."""
        if a.up and len(a.out) >= self.profile["dial_target"] and len(a.peers) <= self.profile["max_peers"]:
            oldest = next(iter(a.out))
            if self.try_dial(a) is not None:
                self.drop(a, self.nodes[oldest], a.peers[oldest])
        self.at(self.now + self.profile["refresh_s"] * 1000, self.refresh_tick, a)

    # ---- blocks ----------------------------------------------------------
    def mint(self, num):
        # round robin; a proposer that is down or cut off is skipped
        n_val = len(self.validators)
        for k in range(n_val):
            v = self.validators[(num + k) % n_val]
            if v.up and v.region not in self.cut:
                break
        else:
            sys.exit("no validator available at %.0f ms" % self.now)
        u = self.rng.random()
        # once a minute a block carries the meter batch
        size = int(38000 + 16000 * u) if num % 12 == 0 else int(6000 + 7000 * u)
        self.size[num] = size
        self.blocks.append((num, int(self.now), v.id, size))
        self.accept(v, num, None, "mint")
        self.at(self.now + BLOCK_PERIOD_MS, self.mint, num + 1)

    def accept(self, n, num, frm, via):
        n.have[num] = True
        n.waiting.pop(num, None)
        n.head = max(n.head, num)
        while n.base + 1 in n.have:
            n.base += 1
        self.seen.append((num, n.id, round(self.now, 1), via))
        if via == "sync":
            return
        self.at(self.now + HEADER_CHECK_MS, self.push, n, num)
        self.at(self.now + HEADER_CHECK_MS + IMPORT_MS[n.role], self.announce, n, num)

    def push(self, n, num):
        """Send the whole block to ceil(sqrt(peers)) peers not known to have it."""
        if not n.up:
            return
        fan = math.ceil(math.sqrt(len(n.peers))) if n.peers else 0
        cand = [i for i in n.peers if (num, i) not in n.known]
        for _ in range(min(fan, len(cand))):
            i = cand.pop(int(self.rng.random() * len(cand)))
            n.known[num, i] = True
            self.send(n, self.nodes[i], self.size[num], self.on_block, num, "push")

    def announce(self, n, num):
        if not n.up:
            return
        for i in list(n.peers):
            if (num, i) not in n.known:
                n.known[num, i] = True
                self.send(n, self.nodes[i], ANNOUNCE_BYTES, self.on_announce, num)

    def on_block(self, n, frm, num, via):
        n.known[num, frm.idx] = True
        if self.now >= self.warmup:
            n.full_in += 1
        if num in n.have:
            if self.now >= self.warmup:
                n.dup_in += 1
            return
        self.accept(n, num, frm, via)
        if n.base < num:
            self.start_sync(n, frm)

    def on_announce(self, n, frm, num):
        n.known[num, frm.idx] = True
        if self.now >= self.warmup:
            n.ann_in += 1
        if num in n.have:
            return
        if n.base < num - 1:
            self.start_sync(n, frm)
        elif num not in n.waiting:
            n.waiting[num] = True
            self.at(self.now + ANNOUNCE_WAIT_MS, self.fetch, n, frm, num)

    def fetch(self, n, frm, num):
        if not n.up or num in n.have:
            return
        if frm.idx not in n.peers:
            holders = [i for i in n.peers if (num, i) in n.known]
            if not holders:
                n.waiting.pop(num, None)
                return
            frm = self.nodes[self.pick(holders)]
        self.send(n, frm, REQUEST_BYTES, self.on_request, num)
        self.at(self.now + FETCH_TIMEOUT_MS, self.fetch, n, frm, num)

    def on_request(self, n, frm, num):
        if num in n.have:
            self.send(n, frm, self.size[num], self.on_block, num, "fetch")

    def start_sync(self, n, frm):
        if n.syncing > self.now:
            return
        want = [b for b in range(n.base + 1, frm.head + 1)
                if b not in n.have and b in frm.have][:SYNC_BATCH]
        if want:
            n.syncing = self.now + SYNC_TIMEOUT_MS
            self.send(n, frm, REQUEST_BYTES, self.on_sync_request, want)

    def on_sync_request(self, n, frm, want):
        self.send(n, frm, sum(self.size[b] for b in want), self.on_sync_blocks, want)

    def on_sync_blocks(self, n, frm, want):
        n.syncing = 0
        for b in want:
            if b not in n.have:
                self.accept(n, b, frm, "sync")
        if frm.head > n.base:
            self.start_sync(n, frm)
        self.at(self.now + IMPORT_MS[n.role], self.announce, n, n.head)

    # ---- scenario --------------------------------------------------------
    def stop(self, n):
        if not n.up:
            return
        n.up = False
        self.state_log.append((int(self.now), n.id, "down"))
        for i, conn in n.peers.items():
            self.at(self.now + self.timeout(), self.drop_one_side, self.nodes[i], n, conn)
        n.peers, n.out, n.waiting = {}, {}, {}
        n.syncing = 0

    def start(self, n):
        if n.up:
            return
        n.up = True
        n.uplink_free = self.now
        self.state_log.append((int(self.now), n.id, "up"))

    def do_cut(self, regions):
        for n in self.nodes:
            if n.region in regions:
                self.state_log.append((int(self.now), n.id, "cut"))
        for r in regions:
            self.cut[r] = True
        for a in self.nodes:
            for i, conn in a.peers.items():
                if not self.reachable(a, self.nodes[i]):
                    self.at(self.now + self.timeout(), self.drop_one_side, a, self.nodes[i], conn)

    def do_restore(self, regions):
        for n in self.nodes:
            if n.region in regions:
                self.state_log.append((int(self.now), n.id, "restored"))
        for r in regions:
            self.cut.pop(r, None)

    def churn_tick(self, e, pool):
        if self.now >= e["until_s"] * 1000:
            return
        ups = [n for n in pool if n.up]
        for _ in range(min(e["count"], len(ups))):
            n = ups.pop(int(self.rng.random() * len(ups)))
            self.stop(n)
            self.at(self.now + e["down_s"] * 1000, self.start, n)
        self.at(self.now + e["every_s"] * 1000, self.churn_tick, e, pool)

    def schedule(self):
        for e in self.run.get("events", []):
            t, act = e["at_s"] * 1000, e["action"]
            if act == "stop":
                for n in self.select(e["select"]):
                    self.at(t, self.stop, n)
            elif act == "start":
                for n in self.select(e["select"]):
                    self.at(t, self.start, n)
            elif act == "cut":
                self.at(t, self.do_cut, e["regions"])
            elif act == "restore":
                self.at(t, self.do_restore, e["regions"])
            elif act == "churn":
                self.at(t, self.churn_tick, e, self.select(e["select"]))
            else:
                sys.exit("unknown action: %s" % act)

    def snapshot(self):
        t = int(self.now / 1000)
        for a in self.nodes:
            for i in a.out:
                b = self.nodes[i]
                if self.live(a, b, a.peers[i]):
                    self.snaps.append((t, a.id, b.id))
        self.at(self.now + self.snap_every, self.snapshot)

    # ---- run -------------------------------------------------------------
    def execute(self):
        if "down_at_start" in self.run:
            for n in self.select(self.run["down_at_start"]):
                n.up = False
                self.state_log.append((0, n.id, "down"))
        for n in self.nodes:
            self.at(self.rng.random() * DIAL_TICK_MS, self.dial_tick, n)
            if self.profile.get("refresh_s"):
                self.at(self.rng.random() * self.profile["refresh_s"] * 1000, self.refresh_tick, n)
        self.at(self.warmup, self.mint, 1)
        self.at(self.warmup + 1, self.snapshot)     # 1 ms after any event due on the same second
        self.schedule()
        while self.q and self.q[0][0] <= self.end:
            self.now, _, fn, args = heapq.heappop(self.q)
            fn(*args)

    def write(self, out):
        os.makedirs(out, exist_ok=True)

        def dump(name, header, rows):
            with open(os.path.join(out, name), "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(header)
                w.writerows(rows)
        dump("blocks.csv", ["block", "minted_ms", "proposer", "bytes"], self.blocks)
        dump("seen.csv", ["block", "node_id", "seen_ms", "via"], self.seen)
        dump("peers.csv", ["t_s", "dialer", "listener"], self.snaps)
        dump("state.csv", ["t_ms", "node_id", "event"], self.state_log)
        dump("traffic.csv",
             ["node_id", "bytes_in", "bytes_out", "full_blocks_in", "duplicate_blocks_in",
              "announcements_in", "dials_refused"],
             [(n.id, int(n.bytes_in), int(n.bytes_out), n.full_in, n.dup_in, n.ann_in, n.dial_fail)
              for n in self.nodes])
        with open(os.path.join(out, "run.json"), "w", encoding="utf-8") as f:
            json.dump(dict(self.run, peersim_version=VERSION), f, indent=2)


def main():
    ap = argparse.ArgumentParser(description="Peer network test harness")
    ap.add_argument("runfile")
    ap.add_argument("--out", help="output folder (default: results/<run_id>)")
    ap.add_argument("--data", help="folder holding the CSV inputs (default: this script's folder)")
    args = ap.parse_args()
    with open(args.runfile, encoding="utf-8") as f:
        run = json.load(f)
    sim = Sim(run, args.data or os.path.dirname(os.path.abspath(__file__)))
    sim.execute()
    out = args.out or os.path.join("results", run["run_id"])
    sim.write(out)
    print("%s: %d nodes, %d blocks, %d arrivals -> %s"
          % (run["run_id"], len(sim.nodes), len(sim.blocks), len(sim.seen), out))


if __name__ == "__main__":
    main()
