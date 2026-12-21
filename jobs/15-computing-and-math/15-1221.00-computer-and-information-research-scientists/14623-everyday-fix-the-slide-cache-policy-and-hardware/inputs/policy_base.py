"""
slidecached - eviction/admission plugin interface, and the policy in production.

A plugin is one Python file that defines a subclass of CachePolicy. slidecached
loads it at start-up with the usable capacity of the cache volume in MB and then
calls it, single threaded, once per whole-slide request.

What the daemon guarantees
  * on_hit    - the slide is resident and is being read (op is always "GET").
  * on_miss   - the slide is not resident. op is "GET" for a viewer, QC or batch
                read and "PUT" for a new image arriving from the scanners.
                Return (admit, evict):
                  admit  True  -> the slide is written to the cache volume
                         False -> it is served from (or stored in) the archive only
                  evict  list of resident slide ids to drop before the write
  * on_remove - the daemon has dropped a resident slide itself. This happens when
                a slide is rescanned: the old image is removed, then on_miss is
                called with op "PUT" for the new one. Slides named in an evict
                list do NOT come back through on_remove.

What the daemon requires
  * The resident set never exceeds capacity_mb.
  * Only resident slides are named in evict.
  * Decisions use only the arguments given here. The gateway does not pass the
    calling client to slidecached.
  * Work per call stays small as the cache grows (constant or logarithmic in the
    number of slides; no scans of the whole cache), and any history kept for
    slides that are no longer resident is bounded.
  * Standard library only (production runs Python 3.11, no third-party packages).
"""
from collections import OrderedDict


class CachePolicy:
    name = "base"

    def __init__(self, capacity_mb):
        self.capacity_mb = int(capacity_mb)

    def on_hit(self, key, size_mb, op, ts):
        raise NotImplementedError

    def on_miss(self, key, size_mb, op, ts):
        raise NotImplementedError

    def on_remove(self, key):
        raise NotImplementedError


class LRUPolicy(CachePolicy):
    """In production since slidecached 1.0. Admits everything."""
    name = "lru"

    def __init__(self, capacity_mb):
        super().__init__(capacity_mb)
        self.entries = OrderedDict()      # slide id -> size_mb, oldest first
        self.used_mb = 0

    def on_hit(self, key, size_mb, op, ts):
        self.entries.move_to_end(key)

    def on_miss(self, key, size_mb, op, ts):
        if size_mb > self.capacity_mb:
            return False, []
        evict = []
        while self.used_mb + size_mb > self.capacity_mb:
            victim, victim_mb = self.entries.popitem(last=False)
            self.used_mb -= victim_mb
            evict.append(victim)
        self.entries[key] = size_mb
        self.used_mb += size_mb
        return True, evict

    def on_remove(self, key):
        self.used_mb -= self.entries.pop(key)
