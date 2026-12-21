#!/usr/bin/env python3
"""nodectl 2.3 rehearsal build - Great Basin Interline Exchange, Network Operations

Same commands, replies and refusals as the live nodectl, against a simulated
fleet and a simulated clock. The fleet is loaded from node_facts_20260605.json and
chain_capture_20260605.json in the same folder as this file.

Command line:   python3 nodectl.py --state fleet.json status val-slc-01
From Python:    from nodectl import Fleet;  f = Fleet("fleet.json");  f.status("val-slc-01")
Both return the same JSON. State is saved to --state after every command; delete the
file to start again at 00:00 UTC on 17 June 2026. --faults FILE is read only when a
new state file is created.

CLOCK
  clock                            current UTC time
  advance --minutes N | --to ISO   move the clock forward; jobs finish as time passes
JOBS  (slow commands return {"job": ID} at once and run in the background)
  job ID                           {"state": "running" | "done" | "failed", "error": ...}
READING
  head                             highest block the relay has seen
  status NODE                      what the node's agent reports
  validators                       validator set at head
STAGING AND CONFIG
  stage NODE DIGEST                pull an image to the node (job; node keeps running)
  push-config NODE FILE            replace genesis.json; read at next start
TAKING OUT AND PUTTING BACK
  drain NODE | undrain NODE        take an rpc node out of, or back into, its pool
  redirect POOL TARGET | none      send a pool's reads to another pool, or stop doing so
  stop NODE                        job, 5 min, clean shutdown
  start NODE [--no-sign]           job, 10 min with catch-up; runs the installed release
  signer NODE on | off             turn block signing on or off on a running node
DATABASE
  copy NODE local | bucket         rollback copy (job; node must be stopped; one copy kept)
  migrate NODE DIGEST              install a staged image and migrate the database in
                                   place (job; node must be stopped)
  restore NODE                     put back the rollback copy and the release it came from (job)
  prepare NODE DIGEST              archive nodes: copy to the spare volume and migrate
                                   there with a staged image (job; node keeps running)
  swap NODE                        archive nodes: change over to the prepared volume
                                   (job, 5 min; node must be stopped). Run again to go back.
VALIDATOR SET
  vote NODE add | remove ADDRESS   cast this validator's vote. Takes effect about two
                                   minutes after more than half the set has voted.

Refusals raise NodectlError (exit code 1). A command the relay got no reply to raises
NoReply (exit code 124).

FAULTS FILE   [{"node": ..., "command": ..., "kind": ..., "count": n}, ...]
  job_fails      the job runs its time and fails
  no_reply       NoReply is raised; "applied": true|false says what happened on the node
  stuck          for start: the node comes up and stays at the block it stopped at

NOT MODELLED
  Block production and timing, voting thresholds for blocks, milestones, read traffic,
  buildings, booking windows, people. Head goes up one block every five seconds
  whatever is running. A clean rehearsal shows the controller drives the agents properly.
  It does not show that the plan is right.
"""
import argparse, datetime as dt, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
START = dt.datetime(2026, 6, 17, 0, 0)
START_HEAD = 8531208
FMT = "%Y-%m-%dT%H:%M:%SZ"
COPY = {"nvme": 500.0, "ssd": 250.0}                                # GB/h
MIG = {("8", "nvme"): 240.0, ("8", "ssd"): 120.0, ("7", "nvme"): 900.0, ("7", "ssd"): 600.0}


class NodectlError(Exception):
    pass


class NoReply(Exception):
    pass


def _rd(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return json.load(fh)


class Fleet:
    def __init__(self, state="fleet.json", faults=None):
        self.path = state
        if state and os.path.exists(state):
            with open(state, encoding="utf-8") as fh:
                self.s = json.load(fh)
            return
        facts, cap = _rd("node_facts_20260605.json"), _rd("chain_capture_20260605.json")
        man = _rd("release_manifest.json")
        nodes = {}
        for f in facts["nodes"]:
            nodes[f["node"]] = dict(
                role=f["role"], pool=f.get("pool"), arch=f["arch"], disk=f["disk_class"], link=f["link_mbps"],
                db=f["db_gb"], free=f["db_volume_free_gb"], spare=f.get("spare_volume_gb", 0),
                release=f["release"], schema=f["db_schema"], genesis=f["genesis_sha256"],
                genesis_next=f["genesis_sha256"], address=f.get("validator_address"), sign=f.get("signing", False),
                up=True, stuck_at=None, serving=f["role"] == "rpc", staged=[], copy=None, prepared=None,
                partial=False, job=None, stopped_at=None)
        self.s = dict(now=0, nodes=nodes, jobs={}, seq=0, redirects={}, votes={},
                      vset=[v for v in cap["validators_at_head"]["result"]], pending=[],
                      images={i["digest"]: dict(release=r["release"], arch=i["arch"], size=i["size_gb"])
                              for r in man["releases"] for i in r["images"]},
                      faults=json.load(open(faults, encoding="utf-8")) if faults else [])
        self._save()

    # ---- internals
    def _save(self):
        if self.path:
            tmp = self.path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as fh:
                json.dump(self.s, fh, indent=1)
            os.replace(tmp, self.path)

    def _n(self, node):
        if node not in self.s["nodes"]:
            raise NodectlError(f"unknown node {node}")
        return self.s["nodes"][node]

    def _head(self):
        return START_HEAD + int(self.s["now"] * 60 // 5)

    def _t(self, m):
        return (START + dt.timedelta(minutes=m)).strftime(FMT)

    def _fault(self, node, command):
        for f in self.s["faults"]:
            if f["node"] == node and f["command"] == command and f.get("count", 1) > 0:
                f["count"] = f.get("count", 1) - 1
                return f
        return None

    def _do(self, node, command, fn):
        """apply fn (or not) and answer (or not), according to the faults file"""
        f = self._fault(node, command)
        if f and f["kind"] == "no_reply":
            if f.get("applied"):
                fn(None)
            self._save()
            raise NoReply(f"{command} {node}: no reply from agent in 60 s")
        r = fn(f)
        self._save()
        return r

    def _job(self, node, command, minutes, args, fault):
        n = self._n(node)
        self.s["seq"] += 1
        jid = f"J{self.s['seq']:04d}"
        self.s["jobs"][jid] = dict(id=jid, node=node, command=command, args=args, state="running", error=None,
                                   started=self._t(self.s["now"]), ends=self.s["now"] + minutes, finished=None,
                                   fault=fault["kind"] if fault else None)
        n["job"] = jid
        return {"job": jid}

    def _idle(self, n, node):
        if n["job"]:
            raise NodectlError(f"{node} is busy with {n['job']}")

    def _need(self, node, up):
        n = self._n(node)
        self._idle(n, node)
        if n["up"] != up:
            raise NodectlError(f"{node} is {'stopped' if up else 'running'}")
        return n

    def _img(self, node, digest):
        n = self._n(node)
        if digest not in n["staged"]:
            raise NodectlError(f"image not staged on {node}: {digest[:19]}")
        return self.s["images"][digest]

    def _finish(self, j):
        n = self.s["nodes"][j["node"]]
        c, a = j["command"], j["args"]
        n["job"] = None
        j["finished"] = self._t(j["ends"])
        err = "job failed on node, see agent log" if j["fault"] == "job_fails" else None
        at = START_HEAD + int(j["ends"] * 60 // 5)
        if c == "stage" and not err:
            if a[0] not in n["staged"]:
                n["staged"].append(a[0])
        elif c == "stop" and not err:
            n["up"], n["sign_was"], n["sign"] = False, n["sign"], False
            n["stopped_at"] = n["stuck_at"] if n["stuck_at"] is not None else at
            n["stuck_at"] = None
        elif c == "copy" and not err:
            if n["copy"] and n["copy"]["where"] == "local":
                n["free"] += n["copy"]["gb"]
            n["copy"] = dict(where=a[0], gb=n["db"], release=n["release"], schema=n["schema"])
            if a[0] == "local":
                n["free"] -= n["db"]
        elif c == "migrate":
            img = self.s["images"][a[0]]
            if not err and img["arch"] != n["arch"]:
                err = "exec format error"
            if err:
                n["partial"] = True
            else:
                n["release"], n["schema"] = img["release"], 9 if img["release"].startswith("5.") else 8
        elif c == "restore" and not err:
            n["release"], n["schema"], n["partial"] = n["copy"]["release"], n["copy"]["schema"], False
        elif c == "prepare":
            img = self.s["images"][a[0]]
            if not err and img["arch"] != n["arch"]:
                err = "exec format error"
            if not err:
                n["prepared"] = dict(release=img["release"], schema=9)
        elif c == "swap" and not err:
            p, n["prepared"] = n["prepared"], dict(release=n["release"], schema=n["schema"])
            n["release"], n["schema"] = p["release"], p["schema"]
        elif c == "start":
            want = 9 if n["release"].startswith("5.") else (8 if n["release"].startswith("4.9") else 7)
            if not err and (n["partial"] or n["schema"] != want):
                err = "database schema not readable by this release"
            if not err:
                n["up"], n["genesis"] = True, n["genesis_next"]
                n["sign"] = bool(n["address"]) and a[0]
                n["stuck_at"] = n["stopped_at"] if j["fault"] == "stuck" else None
        j["state"], j["error"] = ("failed", err) if err else ("done", None)

    # ---- clock and jobs
    def clock(self):
        return {"utc": self._t(self.s["now"])}

    def advance(self, minutes=None, to=None):
        if to:
            minutes = (dt.datetime.strptime(to, FMT) - START).total_seconds() / 60 - self.s["now"]
        if minutes is None or minutes < 0:
            raise NodectlError("the clock only goes forward")
        end = self.s["now"] + minutes
        due = sorted((j for j in self.s["jobs"].values() if j["state"] == "running" and j["ends"] <= end),
                     key=lambda j: j["ends"])
        for j in due:
            self._finish(j)
        for p in [p for p in self.s["pending"] if p["at"] <= end]:
            (self.s["vset"].remove if p["what"] == "remove" else self.s["vset"].append)(p["address"])
            self.s["pending"].remove(p)
        self.s["now"] = end
        self._save()
        return self.clock()

    def job(self, jid):
        if jid not in self.s["jobs"]:
            raise NodectlError(f"unknown job {jid}")
        j = self.s["jobs"][jid]
        return {k: j[k] for k in ("id", "node", "command", "state", "error", "started", "finished")}

    # ---- reading
    def head(self):
        return {"head": self._head(), "utc": self._t(self.s["now"])}

    def status(self, node):
        n = self._n(node)

        def fn(_):
            h = n["stopped_at"] if not n["up"] else (n["stuck_at"] if n["stuck_at"] is not None else self._head())
            return dict(node=node, utc=self._t(self.s["now"]), container="running" if n["up"] else "stopped",
                        release=n["release"], db_schema=n["schema"], height=h,
                        syncing=False if n["up"] else None, peers=(24 if n["up"] else 0),
                        signing=n["sign"], validator_address=n["address"], genesis_sha256=n["genesis"],
                        serving=n["serving"] and n["up"], staged=list(n["staged"]), db_volume_free_gb=round(n["free"], 1),
                        rollback_copy=n["copy"], spare_prepared=n["prepared"], job=n["job"])
        return self._do(node, "status", fn)

    def validators(self):
        return {"block": self._head(), "validators": sorted(self.s["vset"])}

    # ---- staging and config
    def stage(self, node, digest):
        n = self._n(node)
        self._idle(n, node)
        if digest not in self.s["images"]:
            raise NodectlError("manifest unknown")
        mins = math.ceil(self.s["images"][digest]["size"] * 8000 / n["link"] / 60)
        return self._do(node, "stage", lambda f: self._job(node, "stage", mins, [digest], f))

    def push_config(self, node, file):
        import hashlib
        n = self._n(node)
        with open(file, "rb") as fh:
            h = hashlib.sha256(fh.read()).hexdigest()

        def fn(_):
            n["genesis_next"] = h
            return {"node": node, "genesis_sha256_next_start": h}
        return self._do(node, "push-config", fn)

    # ---- taking out and putting back
    def _serve(self, node, v, c):
        n = self._n(node)
        if n["role"] != "rpc":
            raise NodectlError(f"{node} is not in a read pool")

        def fn(_):
            n["serving"] = v
            return {"node": node, "serving": v}
        return self._do(node, c, fn)

    def drain(self, node):
        return self._serve(node, False, "drain")

    def undrain(self, node):
        return self._serve(node, True, "undrain")

    def redirect(self, pool, target):
        pools = {n["pool"] for n in self.s["nodes"].values() if n["pool"]}
        if pool not in pools or target not in pools | {"none"}:
            raise NodectlError("unknown pool")
        if target == "none":
            self.s["redirects"].pop(pool, None)
        else:
            self.s["redirects"][pool] = target
        self._save()
        return {"redirects": self.s["redirects"]}

    def stop(self, node):
        self._need(node, True)
        return self._do(node, "stop", lambda f: self._job(node, "stop", 5, [], f))

    def start(self, node, sign=True):
        self._need(node, False)
        return self._do(node, "start", lambda f: self._job(node, "start", 10, [bool(sign)], f))

    def signer(self, node, on):
        n = self._need(node, True)
        if not n["address"]:
            raise NodectlError(f"{node} has no validator key")

        def fn(_):
            n["sign"] = bool(on)
            return {"node": node, "signing": n["sign"]}
        return self._do(node, "signer", fn)

    # ---- database
    def _rate(self, n, where):
        return COPY[n["disk"]] if where == "local" else n["link"] * 0.45

    def copy(self, node, where="local"):
        n = self._need(node, False)
        if where not in ("local", "bucket"):
            raise NodectlError("copy to local or bucket")
        free = n["free"] + (n["copy"]["gb"] if n["copy"] and n["copy"]["where"] == "local" else 0)
        if where == "local" and free < n["db"]:
            raise NodectlError(f"no space: {n['db']} GB needed, {free:.0f} GB free")
        return self._do(node, "copy", lambda f: self._job(node, "copy", n["db"] / self._rate(n, where) * 60, [where], f))

    def migrate(self, node, digest):
        n, img = self._need(node, False), self._img(node, digest)
        if n["partial"]:
            raise NodectlError("database is part-migrated; restore first")
        want = 8 if img["release"].startswith("5.") else 7
        if n["schema"] != want:
            raise NodectlError(f"{img['release']} migrates from schema {want}; database is schema {n['schema']}")
        if n["free"] < 0.30 * n["db"]:
            raise NodectlError(f"no space: migration needs {0.30 * n['db']:.0f} GB free, {n['free']:.0f} GB free")
        mins = n["db"] / MIG[(str(want), n["disk"])] * 60
        return self._do(node, "migrate", lambda f: self._job(node, "migrate", mins, [digest], f))

    def restore(self, node):
        n = self._need(node, False)
        if not n["copy"]:
            raise NodectlError("no rollback copy")
        mins = n["copy"]["gb"] / self._rate(n, n["copy"]["where"]) * 60
        return self._do(node, "restore", lambda f: self._job(node, "restore", mins, [], f))

    def prepare(self, node, digest):
        n, img = self._need(node, True), self._img(node, digest)
        if n["spare"] < 1.3 * n["db"]:
            raise NodectlError("no spare volume, or too small")
        if not img["release"].startswith("5."):
            raise NodectlError("prepare is a 5.x command")
        mins = (n["db"] / COPY[n["disk"]] + n["db"] / MIG[("8", n["disk"])]) * 60
        return self._do(node, "prepare", lambda f: self._job(node, "prepare", mins, [digest], f))

    def swap(self, node):
        n = self._need(node, False)
        if not n["prepared"]:
            raise NodectlError("nothing prepared on the spare volume")
        return self._do(node, "swap", lambda f: self._job(node, "swap", 5, [], f))

    # ---- validator set
    def vote(self, node, what, address):
        n = self._need(node, True)
        address = address.lower()
        vs = self.s["vset"]
        if n["address"] not in vs or not n["sign"]:
            raise NodectlError(f"{node} is not signing for a member of the validator set")
        if what not in ("add", "remove") or (what == "remove") != (address in vs):
            raise NodectlError("nothing to vote on")

        def fn(_):
            key = f"{what} {address}"
            v = self.s["votes"].setdefault(key, [])
            if n["address"] not in v:
                v.append(n["address"])
            if 2 * len(v) > len(vs) and not any(p["address"] == address for p in self.s["pending"]):
                self.s["pending"].append(dict(at=self.s["now"] + 2, what=what, address=address))
            return {"proposal": key, "votes": len(v), "set_size": len(vs)}
        return self._do(node, "vote", fn)


def main(argv=None):
    p = argparse.ArgumentParser(prog="nodectl", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--state", default="fleet.json")
    p.add_argument("--faults")
    p.add_argument("command")
    p.add_argument("args", nargs="*")
    p.add_argument("--minutes", type=float)
    p.add_argument("--to")
    p.add_argument("--no-sign", action="store_true")
    a = p.parse_args(argv)
    f, c, r = Fleet(a.state, a.faults), a.command.replace("-", "_"), a.args
    ok = {"clock", "advance", "job", "head", "status", "validators", "stage", "push_config", "drain", "undrain",
          "redirect", "stop", "start", "signer", "copy", "migrate", "restore", "prepare", "swap", "vote"}
    if c not in ok:
        p.error(f"unknown command {a.command}")
    try:
        if c == "advance":
            out = f.advance(a.minutes, a.to)
        elif c == "start":
            out = f.start(*r, sign=not a.no_sign)
        elif c == "signer":
            out = f.signer(r[0], {"on": True, "off": False}[r[1]])
        else:
            out = getattr(f, c)(*r)
        print(json.dumps(out, indent=1))
        return 0
    except NodectlError as e:
        print(f"nodectl: {e}", file=sys.stderr)
        return 1
    except NoReply as e:
        print(f"nodectl: {e}", file=sys.stderr)
        return 124
    except (TypeError, KeyError, IndexError):
        print(f"nodectl: wrong arguments for {a.command}; see --help", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
