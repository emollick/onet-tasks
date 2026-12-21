"""
caseq - cache policy plugin for slidecached (class CaseQueuePolicy).

Install beside policy_base.py and load as  caseq_policy.py:CaseQueuePolicy
Standard library only, Python 3.11. See the accompanying technical report for
the measurements behind the design and the settings.

THE IDEA
A slide is filed by how it first reached the cache, because that is the one
dependable sign of who will want it next.

  scans    Arrived as a PUT: today's work. Kept in order of the case's most
           recent scan. When space is needed, the case that has gone longest
           without a new slide gives up its slides first. Any new slide for a
           case (a late block, a rescan, an IHC stain) moves the whole case to
           the back of the queue, because the pathologist is about to reopen it.
           Reading a slide does not change the order, so batch reads of new
           scans cannot disturb it.

  guests   Arrived as a GET that missed: nearly always an archived slide being
           read by the batch runner. Held in a short first-in, first-out queue,
           just long enough for the runner's second pass over the same chunk.

  readers  A guest that reaches the front of its queue without a second read
           was not part of a batch chunk; a person opened it. It moves here so
           that it is still resident the next day (tumor board preparation,
           comparison with an earlier case). Least recently used goes first.

Guests and readers have fixed size limits. Scans have all the remaining space.
The limits are enforced only once the volume is full, so that after a rebuild or
a restart everything read is kept while there is room for it.

COST PER CALL
Every step is a constant-time dictionary operation. A call that must free space
repeats it once per slide dropped, or moved from guests to readers, and a slide
is moved at most once in its stay. The cache is never scanned. Nothing is
remembered about a slide once it has left the cache.

Like the production policy, the plugin starts from an empty cache volume.
"""
from collections import OrderedDict

from policy_base import CachePolicy

# ---------------------------------------------------------------- settings ---
# Both are in MB and do NOT scale with the cache volume.

# Must exceed the data the batch runner reads between its first and second read
# of a slide. With 64-slide chunks the largest in the trace of 21 Sep to
# 11 Oct 2026 was 90,310 MB, so this leaves room for chunks of 128 slides.
# For larger chunks allow about 1,500 MB per slide in the chunk.
GUEST_MB = 200_000

# Archived slides opened by people. About three days' worth.
READER_MB = 200_000
# -----------------------------------------------------------------------------


def case_of(slide_id):
    """S26-067832-B2 -> S26-067832. An ID without a dash is its own case."""
    return slide_id.rpartition("-")[0] or slide_id


class CaseQueuePolicy(CachePolicy):
    name = "caseq"

    def __init__(self, capacity_mb, guest_mb=GUEST_MB, reader_mb=READER_MB):
        super().__init__(capacity_mb)
        # On a very small volume the two side queues never take over half of it.
        self.guest_limit = min(guest_mb, self.capacity_mb // 4)
        self.reader_limit = min(reader_mb, self.capacity_mb // 4)

        self.scans = OrderedDict()     # case -> {slide id: size_mb}, next to go first
        self.guests = OrderedDict()    # slide id -> size_mb, oldest first
        self.reread = set()            # guests that have been read a second time
        self.readers = OrderedDict()   # slide id -> size_mb, least recent first
        self.scans_mb = self.guests_mb = self.readers_mb = 0

    # ------------------------------------------------ calls from slidecached
    def on_hit(self, key, size_mb, op, ts):
        if key in self.guests:
            self.reread.add(key)
        elif key in self.readers:
            self.readers.move_to_end(key)
        # A read of a scan deliberately changes nothing.

    def on_miss(self, key, size_mb, op, ts):
        if size_mb > self.capacity_mb:
            return False, []
        evict = []
        if op == "PUT":
            case = case_of(key)
            if case in self.scans:
                self.scans.move_to_end(case)
            self._make_room(size_mb, 0, evict)
            self.scans.setdefault(case, {})[key] = size_mb
            self.scans_mb += size_mb
        else:
            self._make_room(size_mb, size_mb, evict)
            self.guests[key] = size_mb
            self.guests_mb += size_mb
        return True, evict

    def on_remove(self, key):
        self._forget(key)

    # ------------------------------------------------------------- internals
    def _make_room(self, incoming_mb, incoming_guest_mb, evict):
        """Free space for one slide. Does nothing while the volume has room."""
        while (self.scans_mb + self.guests_mb + self.readers_mb + incoming_mb
               > self.capacity_mb):
            if self.guests and self.guests_mb + incoming_guest_mb > self.guest_limit:
                key = next(iter(self.guests))
                if key in self.reread:            # batch has finished with it
                    self._drop(key, evict)
                else:                             # a person opened it: keep it on
                    self._guest_to_readers(key)
            elif self.readers and self.readers_mb > self.reader_limit:
                self._drop(next(iter(self.readers)), evict)
            elif self.scans:                      # case longest without a new scan
                oldest_case = next(iter(self.scans.values()))
                self._drop(next(iter(oldest_case)), evict)
            else:                                 # only on a very small volume
                self._drop(next(iter(self.guests or self.readers)), evict)

    def _guest_to_readers(self, key):
        size_mb = self.guests.pop(key)
        self.guests_mb -= size_mb
        self.readers[key] = size_mb
        self.readers_mb += size_mb

    def _drop(self, key, evict):
        self._forget(key)
        evict.append(key)

    def _forget(self, key):
        """Remove a resident slide from whichever queue holds it."""
        if key in self.guests:
            self.guests_mb -= self.guests.pop(key)
            self.reread.discard(key)
        elif key in self.readers:
            self.readers_mb -= self.readers.pop(key)
        else:
            case = case_of(key)
            slides = self.scans[case]
            self.scans_mb -= slides.pop(key)
            if not slides:
                del self.scans[case]
