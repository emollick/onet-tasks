#!/usr/bin/env python3
"""edgecache.py - trace-driven simulator for small object caches

D. Lopez, Anthony Wayne Institute of Computing      v0.9  2026-03-19
Used for Table 2 and Figure 1 of the GATE paper.

Trace rows are  t_s,obj,bytes  (see lab_notes.txt).
Every policy answers one call:

    policy.request(key, size) -> True on a hit, False on a miss

Convention (same as the paper, Section 4.2): if an object is cached but the
request carries a different size, the object has changed upstream.  That is a
miss, and the stale copy goes.
"""
import csv
import gzip
from collections import OrderedDict

MB = 1024 * 1024
GHOST_ENTRIES = 4096


class LRU:
    name = "LRU"

    def __init__(self, capacity):
        self.capacity = capacity
        self.items = OrderedDict()      # key -> size, oldest first
        self.used = 0
        self.written = 0                # bytes written to flash

    def request(self, key, size):
        old = self.items.get(key)
        if old == size:
            self.items.move_to_end(key)
            return True
        if old is not None:             # changed upstream
            self.used -= self.items.pop(key)
        self._insert(key, size)
        return False

    def _insert(self, key, size):
        if size > self.capacity:        # can never fit, pass it through
            return
        while self.used + size > self.capacity:
            _, gone = self.items.popitem(last=False)
            self.used -= gone
        self.items[key] = size
        self.used += size
        self.written += size


class FIFO(LRU):
    name = "FIFO"

    def request(self, key, size):
        if self.items.get(key) == size:
            return True                 # no reordering on a hit
        return super().request(key, size)


class GATE:
    """LRU behind two gates.

    size gate     only objects of at most alpha * capacity are admitted
    second gate   an object is admitted on its second miss; first misses are
                  remembered (key only) in a ghost list of GHOST_ENTRIES keys
    """
    name = "GATE"

    def __init__(self, capacity, alpha, ghost_entries=GHOST_ENTRIES):
        self.capacity = capacity
        self.limit = alpha * capacity
        self.items = OrderedDict()
        self.ghost = OrderedDict()
        self.ghost_entries = ghost_entries
        self.used = 0
        self.written = 0

    def request(self, key, size):
        old = self.items.get(key)
        if old == size:
            self.items.move_to_end(key)
            return True
        seen = key in self.ghost
        if old is not None:             # changed upstream
            self._drop(key)
            self.used -= old
            seen = True                 # known object, skip the second gate
        if size > self.limit:
            return False
        if not seen:
            self._remember(key)
            return False
        self.ghost.pop(key, None)
        while self.used + size > self.capacity:
            self._drop(next(iter(self.items)))
        self.items[key] = size
        self.used += size
        self.written += size
        return False

    def _drop(self, key):
        self.used -= self.items.pop(key)

    def _remember(self, key):
        self.ghost[key] = None
        if len(self.ghost) > self.ghost_entries:
            self.ghost.popitem(last=False)


def load(path):
    """Return the trace as a list of (t_s, obj, bytes), in file order."""
    with gzip.open(path, "rt", newline="") as fh:
        rows = csv.reader(fh)
        next(rows)
        return [(int(t), int(k), int(b)) for t, k, b in rows]


def simulate(policy, trace):
    hits = 0
    for _, key, size in trace:
        if policy.request(key, size):
            hits += 1
    return {
        "requests": len(trace),
        "hits": hits,
        "hit_ratio": hits / len(trace),
        "mb_requested": sum(b for _, _, b in trace) / MB,
        "mb_written": policy.written / MB,
    }
