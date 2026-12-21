"""Model of the Roost dispatcher and the trunk under load. Standard library only.

Follows dispatcher.yaml on its 5 s tick: one queue in queued_at order, first calls and repeat calls
together; a call the carrier refuses goes to the back of the queue and is tried again after 20 s.
Whether a contact picks up, and how long the call holds the line, are drawn from our own call
records. A phone that is already on one of our calls answers busy.
"""
import heapq
import math
import random


class CallModel:
    """What happens when a phone is called, drawn from the call records."""

    def __init__(self, outcome_counts, call_shapes):
        # outcome_counts: {(contact_no, pass_no): {outcome: n}} with trunk refusals left out
        # call_shapes:    {outcome: [(secs to ring, secs to keypress, secs line held), ...]}
        self.cum = {}
        for key, counts in outcome_counts.items():
            total, acc, rows = sum(counts.values()), 0, []
            for outcome in sorted(counts):
                acc += counts[outcome]
                rows.append((acc / total, outcome))
            self.cum[key] = rows
        self.shapes = call_shapes

    def draw(self, rng, contact_no, pass_no):
        r = rng.random()
        for edge, outcome in self.cum[(contact_no, pass_no)]:
            if r <= edge:
                break
        return (outcome,) + rng.choice(self.shapes[outcome])


def run_event(incidents, calls, cfg, lines, max_calls, rng, trace=None):
    """incidents: list of dicts with start, arrive (secs) and phones (tuple, call order).
    Returns a list of (secs to first ring | None, secs to person reached | None) per incident.
    `lines` is what the trunk really carries, `max_calls` is the dispatcher setting."""
    poll, wait_next, retry = cfg["poll"], cfg["wait_next"], cfg["retry"]
    queue = []                               # (queued_at, tiebreak, incident, step)
    n = 0
    for i, inc in enumerate(incidents):
        heapq.heappush(queue, (inc["arrive"] + cfg["coalesce"], n, i, 0)); n += 1
    ring = [None] * len(incidents)
    ack = [None] * len(incidents)
    busy_until = []                          # end times of calls holding a line
    engaged = {}                             # phone -> end of the call it is on
    refused = peak = 0
    while queue:
        t = math.ceil(queue[0][0] / poll) * poll
        while busy_until and busy_until[0] <= t:
            heapq.heappop(busy_until)
        if len(busy_until) >= max_calls:     # dispatcher is full: next tick after a call ends
            t = max(t, math.ceil(busy_until[0] / poll) * poll)
            while busy_until and busy_until[0] <= t:
                heapq.heappop(busy_until)
        attempts = len(busy_until)           # refused calls use up a slot for this tick only
        requeue = []
        while queue and queue[0][0] <= t and attempts < max_calls:
            _, _, i, step = heapq.heappop(queue)
            attempts += 1
            if len(busy_until) >= lines:     # trunk full, carrier answers 503
                refused += 1
                requeue.append((t + retry, i, step))
                if trace is not None: trace.append((t, "FAILED"))
                continue
            phones = incidents[i]["phones"]
            k = len(phones)
            contact, pas = step % k, step // k + 1
            phone = phones[contact]
            script = incidents[i].get("script")
            if script is not None:           # replay of a real day: use what really happened
                outcome, to_ring, to_ack, held = script[step]
            elif engaged.get(phone, -1) > t:
                outcome = "BUSY"; _, _, held = rng.choice(calls.shapes["BUSY"])
                to_ring = to_ack = None
            else:
                outcome, to_ring, to_ack, held = calls.draw(rng, contact + 1, pas)
                if outcome != "BUSY":
                    engaged[phone] = t + held
            heapq.heappush(busy_until, t + held)
            peak = max(peak, len(busy_until))
            if trace is not None: trace.append((t, outcome))
            if to_ring is not None and ring[i] is None:
                ring[i] = t + to_ring - incidents[i]["start"]
            if outcome == "ACK":
                ack[i] = t + to_ack - incidents[i]["start"]
            elif step + 1 < (len(script) if script is not None else k * cfg["passes"]):
                requeue.append((t + held + wait_next, i, step + 1))
        for q, i, step in requeue:
            heapq.heappush(queue, (q, n, i, step)); n += 1
        if attempts >= max_calls and queue and queue[0][0] <= t:
            # leftovers wait for the next tick
            late = []
            while queue and queue[0][0] <= t:
                late.append(heapq.heappop(queue))
            run_at = t + poll
            # keep FIFO order: hold them at the next tick but in queued_at order
            for j, (q, m, i, step) in enumerate(sorted(late)):
                heapq.heappush(queue, (t + 1e-6 * (j + 1), m, i, step))
    return ring, ack, refused, peak
