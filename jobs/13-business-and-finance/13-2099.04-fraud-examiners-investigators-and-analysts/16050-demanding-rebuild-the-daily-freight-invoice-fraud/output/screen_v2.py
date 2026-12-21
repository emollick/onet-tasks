#!/usr/bin/env python3
"""
screen_v2.py - Pole Mountain Freight Funding daily invoice screen
Version 2, for use from 2026-06-22. Replaces screen_v1.py (last changed 2024-09-16).

RUN IT THE SAME WAY, FROM THE SAME FOLDER
    python screen_v2.py submissions_2026-06-08_to_06-12.csv
Writes alerts_<name of the input file>.csv. Needs pandas. Re-run it as often as you like through the
morning; each run replaces the list. Export the week to date (on a Monday, from the previous Friday) so
that anything still on hold carries over.

FILES (same seven version 1 describes, same layouts)
  invoices_purchased.csv, submissions_declined.csv, submissions_*.csv, client_master.csv,
  client_changes.csv, debtor_master.csv, alert_log.csv
  alert_log.csv matters now. Put version 2's codes (H1, V1 ...) in its "rules" column. An invoice logged
  that way drops off the list and its minutes come off the day; one that is not logged stays on it.
  Once the owner has confirmed a bank account, log the H1 call with a result that starts "Client
  callback"; that clears the hold. Any other result leaves the client's other invoices on hold.
  Other submissions_*.csv files in the folder are read as history, so a load billed twice is still
  caught when invoices_purchased.csv is a few days behind.

THE LIST
  One row per invoice, in working order, within the minutes available that day.
  action   HOLD   do not fund until cleared (client agreements allow two business days)
           VERIFY fund as usual today; verification must be done by the "due" date
  plan     WORK TODAY, SAME CALL (answered by the row named in "ask"), or CARRY OVER (does not fit today)

RULES
  HOLD - something on the invoice or the client record cannot be right, or is usually fraud
  H1 bank account   Client's bank account was changed on an emailed request and nobody called the owner
                    back. Applies for 14 days or until a call-back or in-person confirmation is recorded.
  H2 same load      Broker + load number (digits only, so "LD 344768" = "344768") was already billed, by
                    this client or any other; or the client has already used the invoice number. An
                    accessorial that matches one load we bought is not an alert.
  H3 not delivered  Submitted more than 1 hour before the delivery time on the POD. Times on paperwork are
                    local; the portal is Cheyenne time. Both are converted first.
  H4 drive time     Solo driver could not have done it: miles at 60 mph plus a 10-hour rest after each 11
                    hours driving, with 2 hours' allowance.
  H5 truck          Same truck on two full loads at once, or not enough time to get from one to the next
                    at 65 mph with 1 hour's allowance. Partial loads are left out; they share a trailer.
  H6 fleet          More different trucks used in 14 days than the client has on file.
  H7 rate           At least 1.5 times the usual rate per mile AND at least $750 over. "Usual" is the middle
                    of the 40 past loads closest in miles with the same trailer and service.
  VERIFY - required or sampled, for every client including Preferred
  V1 $5,000         Face amount $5,000.00 or more (bank agreement 5.2(a)).
  V2 new client     First 45 days, drawn ahead of the sample while there is time.
  V3 sample         Random draw from everything else, enough to keep the month at or above 12% verified
                    (bank agreement 5.2(b) requires 10%).
  Only confirmations through the debtor's portal or the number in our debtor file count. A contact taken
  from the rate confirmation does not.
"""
import glob
import hashlib
import math
import os
import re
import sys
from bisect import bisect_left
from collections import defaultdict
import pandas as pd

# ---- Brandon's time. Change these when the desk changes. ----------------------------------------
MINUTES = {0: 180, 1: 180, 2: 180, 3: 180, 4: 120}        # Monday = 0
SPECIAL_DAYS = {"2026-06-10": (90, "10:30")}              # minutes, and time he leaves
HOLIDAYS = set()   # "YYYY-MM-DD" days to skip in due dates. Left empty so dates err early; ask the bank.
MIN_PORTAL, MIN_PHONE, MIN_FILE = 14, 23, 4               # average minutes in alert_log.csv to 2026-06-12
LAST_BATCH = "14:00"                                      # Charlotte's last funding batch

# ---- Rule thresholds. Any change here goes in the written procedure with the date and reason. ---
BANK_DAYS = 14            # H1
CONTACT_DAYS = 14         # H1 phone or email changed this soon before the bank account
EARLY_HOURS = 1           # H3
DRIVE_MPH, DRIVE_SLACK = 60, 2                            # H4
MOVE_MPH, MOVE_SLACK = 65, 1                              # H5
FLEET_DAYS = 14           # H6
RATE_TIMES, RATE_OVER, RATE_N = 1.5, 750, 40              # H7
BIG = 5000                # V1
NEW_DAYS = 45             # V2
SAMPLE_TARGET = 0.12      # V3
VERIFY_DAYS = 5           # bank agreement 5.3, business days after purchase
MAX_CALLS_PER_CLIENT = 3  # after this many loads checked today, the rest of that client waits on them

TEXT = {"client_inv_no": str, "load_ref": str, "truck_no": str}
INDEPENDENT = {"Broker portal", "Debtor file"}
ORDER = {"H1": 0, "H2": 1, "H5": 1, "H3": 1, "H4": 1, "H6": 1, "H7": 2, "V1": 3, "V2": 4, "V3": 5}

# Hours ahead of Cheyenne, by state; cities that differ from most of their state are listed below.
ZONE = {**dict.fromkeys("CT DC DE FL GA IN KY MA MD ME MI NC NH NJ NY OH PA RI SC VA VT WV".split(), 2),
        **dict.fromkeys("AL AR IA IL KS LA MN MO MS ND NE OK SD TN TX WI".split(), 1),
        **dict.fromkeys("CO ID MT NM UT WY".split(), 0), **dict.fromkeys("CA NV OR WA".split(), -1)}
ZONE_CITY = {"El Paso TX": 0, "Scottsbluff NE": 0, "Rapid City SD": 0, "Knoxville TN": 2,
             "Chattanooga TN": 2, "Pensacola FL": 1, "Evansville IN": 1, "Gary IN": 1}


def money(x):
    return f"${x:,.2f}"


def day_text(t):
    return f"{t:%b} {t.day}"


def cheyenne(when, city):
    """Local time on the paperwork -> Cheyenne time. None if we do not know the time zone."""
    z = ZONE_CITY.get(city, ZONE.get(str(city)[-2:]))
    return None if z is None or pd.isna(when) else when - pd.Timedelta(hours=z)


def load_digits(ref):
    """Digits of the load number without '-2', '-A', 'R' or 'LD ' tacked on."""
    s = str(ref).upper().strip()
    s = re.sub(r"\s*-\s*[0-9A-Z]$", "", s)
    return re.sub(r"\D", "", s)


def business_days_after(day, n):
    d = pd.Timestamp(day)
    while n:
        d += pd.Timedelta(days=1)
        if d.weekday() < 5 and str(d.date()) not in HOLIDAYS:
            n -= 1
    return d


class Records:
    """Client and change records as they stood at a given moment, not as they stand tonight."""

    def __init__(self, clients, changes):
        self.c = clients.set_index("client_id")
        self.ch = changes.assign(t=pd.to_datetime(changes.changed_at)).sort_values("t")
        self.by = {k: g.to_dict("records") for k, g in self.ch.groupby("client_id")}

    def at(self, cid, field, t):
        for r in self.by.get(cid, []):
            if r["field"] == field and r["t"] > t:
                return r["old_value"]
        return self.c.at[cid, field]

    def bank_problem(self, cid, t, calls):
        """Latest bank change, if it came by email and is not yet confirmed."""
        rows = [r for r in self.by.get(cid, []) if r["t"] <= t]
        bank = [r for r in rows if r["field"] == "bank_acct"]
        if not bank:
            return None
        b, note = bank[-1], str(bank[-1]["note"]).lower()
        if t - b["t"] > pd.Timedelta(days=BANK_DAYS):
            return None
        if re.search(r"call(ed)?\s?back|in office|in person", note):
            return None
        if any(c >= b["t"] for c in calls.get(cid, [])):
            return None
        contact = [r for r in rows if r["field"] in ("phone", "email", "contact")
                   and pd.Timedelta(0) <= b["t"] - r["t"] <= pd.Timedelta(days=CONTACT_DAYS)]
        return b, (contact[-1] if contact else None)


def usual_rate(book, r):
    """Middle rate per mile of the RATE_N past loads closest in miles, same trailer and service."""
    b = book[(r.equipment, r.service)]
    if len(b) < RATE_N:
        return None
    i = bisect_left(b, (r.miles, 0))
    near = sorted(b[max(0, i - RATE_N):i + RATE_N], key=lambda p: abs(p[0] - r.miles))[:RATE_N]
    v = sorted(p[1] for p in near)
    return (v[(RATE_N - 1) // 2] + v[RATE_N // 2]) / 2


def prepare(df):
    df = df.copy()
    for c in ("pickup_at", "delivered_at", "submitted_at"):
        df[c] = pd.to_datetime(df[c])
    df["out"] = [cheyenne(t, p) for t, p in zip(df.pickup_at, df.origin)]
    df["in_"] = [cheyenne(t, p) for t, p in zip(df.delivered_at, df.destination)]
    df["digits"] = df.load_ref.map(load_digits)
    df["truck"] = df.truck_no.astype(str).str.replace(r"\D", "", regex=True).str.lstrip("0")
    return df.sort_values(["submitted_at", "invoice_id"])


def screen(new, past, clients, changes, debtors, log):
    """Every rule hit on every new submission, using only what was on record when it came in."""
    rec = Records(clients, changes)
    name = clients.set_index("client_id").client_name.to_dict()
    dname = debtors.set_index("debtor_id").debtor_name.to_dict()
    portal = debtors.set_index("debtor_id").ap_portal.eq("Y").to_dict()
    ok = log[log.contact_source.isin(INDEPENDENT) & log.result.str.startswith("Verified")]
    checked = {i: pd.Timestamp(t) for i, t in zip(ok.invoice_id, ok.alert_time)}
    cb = log[log.result.str.startswith("Client callback")]
    calls = defaultdict(list)
    for cid, t in zip(cb.client_id, cb.alert_time):
        calls[cid].append(pd.Timestamp(t))
    new_ids = set(new.invoice_id)
    both = prepare(pd.concat([past[~past.invoice_id.isin(new_ids)], new]))
    loads, numbers, extras = {}, {}, {}
    trucks, fleet, book, dist = defaultdict(list), defaultdict(list), defaultdict(list), {}
    out = []

    for r in both.itertuples():
        hits = []                      # (code, reason, ask, other invoice to check with it)
        lh = r.inv_type != "ACC"
        key, t = (r.debtor_id, r.digits), r.submitted_at
        who = dname.get(r.debtor_id, r.debtor_id)
        first = loads.get(key)
        if r.invoice_id in new_ids:
            # H1 - who are we paying?
            b = rec.bank_problem(r.client_id, max(t, t.normalize() + pd.Timedelta(LAST_BATCH + ":00")), calls)
            if b:
                chg, con = b
                why = (f"Bank account changed {chg['old_value']} to {chg['new_value']} on {day_text(chg['t'])} by "
                       "email. No call-back to the owner is on record.")
                number = "the number in the onboarding file"
                if con is not None:
                    why += f" The {con['field']} on file was changed {day_text(con['t'])}, just before it."
                    if con["field"] == "phone":
                        number = f"{con['old_value']} (the number before the change)"
                hits.append(("H1", why, f"Do not pay {chg['new_value']}. Call the owner on {number}: did you change your bank "
                             "account, and to what last four?", None))
            # H2 - has this load or invoice number been billed before?
            if lh:
                prior = first or numbers.get((r.client_id, r.client_inv_no))
                if prior is not None and first is None:
                    hits.append(("H2", f"Invoice number {r.client_inv_no} was already used on {prior.invoice_id} for a different "
                                 "load.", f"Ask {who}: which load is this invoice for, and did it deliver?", None))
                elif prior is not None:
                    when = f"{prior.invoice_id}, submitted {day_text(prior.submitted_at)} for {money(prior.amount)}"
                    if prior.client_id != r.client_id:
                        hits.append(("H2", f"{name[prior.client_id]} already billed this load ({when}).",
                                     f"Ask {who}: which carrier did you tender load {first.load_ref} to, at what rate, and "
                                     "who signed the POD?", None))
                    elif prior.load_ref == r.load_ref:
                        hits.append(("H2", f"Same load and number already submitted ({when}).",
                                     f"No call needed. Compare with {prior.invoice_id} in our file; if it is the same load, "
                                     "decline it.", None))
                    else:
                        hits.append(("H2", f"Same load billed before under a different-looking number ({when}). The load "
                                     f"number was {prior.load_ref} then and is {r.load_ref} now.",
                                     f"Compare both PODs in our file, then ask {who}: how many loads moved under "
                                     f"{prior.load_ref}, and have you been billed twice?", None))
            else:
                again = extras.get((r.client_id, r.digits))
                if first is None or first.client_id != r.client_id or again or r.amount > first.amount:
                    hits.append(("H2", "Accessorial does not match one load we bought from this client." if not again else
                                 f"Second accessorial on this load (first was {again}).",
                                 f"Ask {who}: did you approve this charge, for which load and how much?", None))
            if lh:
                # H3 - billed before it was delivered
                if not pd.isna(r.in_) and (r.in_ - t).total_seconds() / 3600 > EARLY_HOURS:
                    hits.append(("H3", f"Sent to us {t:%b} {t.day} {t:%H:%M}, but the POD says delivered "
                                 f"{r.delivered_at:%b} {r.delivered_at.day} {r.delivered_at:%H:%M} in {r.destination}. It could not "
                                 "have been delivered yet.",
                                 f"Ask {who}: has this load delivered, when, and is there a signed POD?", None))
                # H4 - drive that cannot be done
                if r.service != "Team" and not pd.isna(r.in_) and not pd.isna(r.out):
                    took = (r.in_ - r.out).total_seconds() / 3600
                    need = r.miles / DRIVE_MPH
                    need += 10 * max(0, math.ceil(need / 11) - 1)
                    if took < need - DRIVE_SLACK:
                        hits.append(("H4", f"{r.miles:,} miles with one driver in {took:.0f} hours. With required rest it "
                                     f"takes at least {need:.0f}.",
                                     f"Ask {who}: actual pickup and delivery times, and which carrier's truck was it?", None))
                # H5 - one truck, two places
                if r.service != "Partial" and r.truck and not pd.isna(r.in_) and not pd.isna(r.out):
                    for o in reversed(trucks[(r.client_id, r.truck)]):
                        if o.digits == r.digits and o.debtor_id == r.debtor_id:
                            continue
                        a, z = (o, r) if o.out <= r.out else (r, o)
                        miles = 0 if a.destination == z.origin else dist.get((a.destination, z.origin))
                        gap = (z.out - a.in_).total_seconds() / 3600
                        if gap < 0 and -gap > MOVE_SLACK or miles and gap < miles / MOVE_MPH - MOVE_SLACK:
                            if gap < 0:
                                why = (f"Truck {r.truck_no} was also on {o.invoice_id} ({o.origin} to {o.destination}) at "
                                       "the same time.")
                            else:
                                why = (f"Truck {r.truck_no} is also on {o.invoice_id}. It had {gap:.0f} hours to get "
                                       f"{miles:,.0f} miles from {a.destination} to {z.origin}.")
                            owho = dname.get(o.debtor_id, o.debtor_id)
                            both_q = (f"Check both loads. Ask {who} about this one and {owho} about {o.invoice_id}: did you tender "
                                      f"it to {name[r.client_id]}, and which truck delivered it?") if owho != who else \
                                     (f"Ask {who} about this load and {o.invoice_id}: did you tender both to {name[r.client_id]}, and "
                                      "which truck delivered each?")
                            done = o.invoice_id in checked and checked[o.invoice_id] < t
                            hits.append(("H5", why, both_q, None if done else o.invoice_id))
                            break
                # H6 - more trucks than they own
                used = {k for d, k in fleet[r.client_id] if d > t - pd.Timedelta(days=FLEET_DAYS)} | {r.truck}
                have = int(rec.at(r.client_id, "trucks", t))
                if len(used) > have:
                    hits.append(("H6", f"{len(used)} different trucks in {FLEET_DAYS} days; we have {have} on file.",
                                 f"Ask {who}: did you tender this load to {name[r.client_id]}, and did it deliver? "
                                 "Then check the insurance schedule for added trucks.", None))
                # H7 - rate well over the usual
                u = usual_rate(book, r)
                if u and r.amount >= RATE_TIMES * u * r.miles and r.amount - u * r.miles >= RATE_OVER:
                    hits.append(("H7", f"Billed {money(r.amount)} for {r.miles:,} miles. Loads like it usually run about "
                                 f"{money(round(u * r.miles, -1))[:-3]}.",
                                 f"Ask {who}: what rate is on your copy of the rate confirmation?", None))
            if r.amount >= BIG:
                hits.append(("V1", f"{money(r.amount)} is $5,000 or more. The bank requires every one to be verified.",
                             f"Ask {who}: load exists, amount is right, delivered with no claim?", None))
            elif (t.normalize() - pd.Timestamp(rec.c.at[r.client_id, "onboarded"])).days < NEW_DAYS and lh:
                hits.append(("V2", f"New client, onboarded {day_text(pd.Timestamp(rec.c.at[r.client_id, 'onboarded']))}.",
                             f"Ask {who}: did you tender this load to {name[r.client_id]}, at this rate, and did it deliver?", None))
            hits.sort(key=lambda h: (ORDER[h[0]], h[0]))
            need = 0
            if hits:
                file_only = len(hits) == 1 and hits[0][2].startswith("No call")
                need = MIN_FILE if file_only else MIN_PORTAL if portal.get(r.debtor_id) else MIN_PHONE
                if hits[0][0] == "H1":
                    need = MIN_PHONE
            out.append({"invoice_id": r.invoice_id, "client_id": r.client_id, "client": name[r.client_id],
                        "debtor": who, "debtor_id": r.debtor_id, "submitted_at": t, "amount": r.amount,
                        "preferred": rec.at(r.client_id, "preferred", t), "rules": ";".join(h[0] for h in hits),
                        "reason": " ".join(h[1] for h in hits), "ask": hits[0][2] if hits else "",
                        "pair": next((h[3] for h in hits if h[3]), ""), "minutes": need,
                        "portal": bool(portal.get(r.debtor_id)), "lh": lh})
        # remember it for the next one
        numbers.setdefault((r.client_id, r.client_inv_no), r) if lh else extras.setdefault((r.client_id, r.digits), r.invoice_id)
        if lh:
            loads.setdefault(key, r)
            if r.service != "Partial" and not pd.isna(r.in_) and not pd.isna(r.out):
                trucks[(r.client_id, r.truck)].append(r)
                trucks[(r.client_id, r.truck)] = trucks[(r.client_id, r.truck)][-25:]
            fleet[r.client_id].append((t, r.truck))
            fleet[r.client_id] = fleet[r.client_id][-80:]
            b = book[(r.equipment, r.service)]
            b.insert(bisect_left(b, (r.miles, r.amount / r.miles)), (r.miles, r.amount / r.miles))
            dist[(r.origin, r.destination)] = dist[(r.destination, r.origin)] = r.miles
    return pd.DataFrame(out)


def draw(invoice_id):
    """Fixed random number for an invoice, so a re-run gives the same sample."""
    return int(hashlib.sha256(("PMFF-v2:" + invoice_id).encode()).hexdigest()[:8], 16)


def plan(res, past, log, debtors, history=False):
    """Turn rule hits into one list a day that fits the minutes available."""
    portal = debtors.set_index("debtor_id").ap_portal.eq("Y").to_dict()
    info = {r.invoice_id: (r.debtor_id, r.amount) for r in past.itertuples()}
    info.update({r.invoice_id: (r.debtor_id, r.amount) for r in res.itertuples()})
    res = res.assign(day=res.submitted_at.dt.normalize())
    days = sorted(res.day.unique())
    v2 = log[log.rules.astype(str).str.contains(r"[HV]\d")]
    mine = {i: (pd.Timestamp(t).normalize(), m) for i, t, m in zip(v2.invoice_id, v2.alert_time, v2.minutes)}
    # month to date before this file: what we bought and what was verified with an independent contact
    bought, done = defaultdict(int), defaultdict(int)
    if not history:
        ids = set(res.invoice_id)
        p = past[~past.invoice_id.isin(ids) & past.status.ne("Declined")]
        for m, n in pd.to_datetime(p.submitted_at).dt.to_period("M").value_counts().items():
            bought[m] = n
        good = log[log.contact_source.isin(INDEPENDENT) & log.result.astype(str).str.startswith("Verified")
                   & ~log.invoice_id.isin(ids)]
        for i, t in zip(good.invoice_id, good.alert_time):
            done[pd.Timestamp(t).to_period("M")] += 1
    live = any(days[0] <= d <= days[-1] for d, _ in mine.values()) if len(days) else False
    for i, t, c, out in zip(v2.invoice_id, v2.alert_time, v2.contact_source, v2.result.astype(str)):
        if i in set(res.invoice_id) and c in INDEPENDENT and out.startswith("Verified"):
            done[pd.Timestamp(t).to_period("M")] += 1
    waiting, rows, verified = [], [], set()
    owner_called = set()
    for day in days:
        today = res[res.day == day]
        month = day.to_period("M")
        bought[month] += len(today)
        left, leaves = SPECIAL_DAYS.get(str(day.date()), (MINUTES.get(day.weekday(), 0), "23:59"))
        leaves = day + pd.Timedelta(leaves + ":00")
        left -= sum(m for d, m in mine.values() if d == day)
        if live and day < days[-1]:
            left = 0                   # that day is over: what was not logged was not done, so it carries over
        pool = waiting + [dict(r._asdict(), first_day=day) for r in today[today.rules != ""].itertuples(index=False)]
        pool = [w for w in pool if w["invoice_id"] not in mine]
        for w in pool:
            w["hold"] = w["rules"].startswith("H")
            w["due"] = business_days_after(w["first_day"], 2 if w["hold"] else VERIFY_DAYS)
        def rank(w):
            return (ORDER[w["rules"][:2]], -(w["first_day"] < day), -w["rules"].count("H"), -w["amount"], w["invoice_id"])
        best = {}                      # keep one client's holds together, placed by its strongest one
        for w in pool:
            k = (w["client_id"], rank(w)[0])
            best[k] = min(best.get(k, rank(w)), rank(w))
        pool.sort(key=lambda w: (best[(w["client_id"], rank(w)[0])], rank(w)))
        waiting, calls, lines = [], defaultdict(int), []
        lead, paired = {}, {}
        for w in pool:
            cid, code = w["client_id"], w["rules"][:2]
            w = dict(w)
            late = w["submitted_at"] > leaves and w["first_day"] == day
            if code == "H1" and (cid in lead or cid in owner_called):
                w.update(plan="SAME CALL", minutes=0, ask=f"One call to the owner settles this"
                         f"{' with ' + lead[cid] if cid in lead else '; it was on an earlier list'}. Keep holding until the owner confirms.")
            elif code != "H1" and w["invoice_id"] in paired:
                w.update(plan="SAME CALL", minutes=0, ask=f"Already being checked with {paired[w['invoice_id']]} on this list. "
                         "Log the answer for this one too.")
            elif w["hold"] and code != "H1" and calls[cid] >= MAX_CALLS_PER_CLIENT:
                w.update(plan="SAME CALL", minutes=0, ask="No extra call. Hold with this client's loads already being checked. "
                         "If any of those fails, decline this one too.")
            else:
                cost = w["minutes"]
                if w["pair"] and w["pair"] not in verified:
                    cost += MIN_PORTAL if portal.get(info[w["pair"]][0]) else MIN_PHONE
                if code == "V2" and w["first_day"] < day:
                    continue
                if late or cost > left:
                    if code != "V2":
                        w.update(plan="CARRY OVER", minutes=0)
                        waiting.append({k: v for k, v in w.items() if k != "plan"} |
                                       {"minutes": next(x["minutes"] for x in pool if x["invoice_id"] == w["invoice_id"])})
                        lines.append(w)
                    continue
                left -= cost
                w.update(plan="WORK TODAY", minutes=cost)
                if code == "H1":
                    owner_called.add(cid)
                else:
                    calls[cid] += 1 + bool(w["pair"] and w["pair"] not in verified)
                    if w["minutes"] > MIN_FILE:
                        verified.add(w["invoice_id"])
                        done[month] += 1
                    if w["pair"] and w["pair"] not in verified:
                        verified.add(w["pair"])
                        paired[w["pair"]] = w["invoice_id"]
                lead.setdefault(cid, w["invoice_id"])
            lines.append(w)
        # V3 - top up to the monthly target, at random, every client in the draw
        picked = {w["invoice_id"] for w in lines}
        rest = today[~today.invoice_id.isin(picked) & ~today.invoice_id.isin(mine) & (today.submitted_at <= leaves)]
        for r in sorted(rest.to_dict("records"), key=lambda x: draw(x["invoice_id"])):
            if done[month] >= math.ceil(SAMPLE_TARGET * bought[month]):
                break
            cost = MIN_PORTAL if r["portal"] else MIN_PHONE
            if cost > left:
                continue
            left -= cost
            done[month] += 1
            verified.add(r["invoice_id"])
            lines.append(dict(r, rules="V3", reason="Random draw for the bank's 10% minimum.", plan="WORK TODAY",
                              ask=f"Ask {r['debtor']}: load exists, amount is right, delivered with no claim?", minutes=cost,
                              hold=False, first_day=day, due=business_days_after(day, VERIFY_DAYS)))
        for i, w in enumerate(lines, 1):
            how = ("Owner, onboarding number" if w["rules"].startswith("H1") else "Our file" if w["minutes"] == MIN_FILE
                   else "Debtor portal" if w["portal"] else "Debtor file number")
            rows.append({"invoice_id": w["invoice_id"], "client_id": w["client_id"], "submitted_at": w["submitted_at"],
                         "amount": w["amount"], "rules": w["rules"], "list_date": day, "order": i, "plan": w["plan"],
                         "action": "HOLD" if w["hold"] else "VERIFY", "client": w["client"], "debtor": w["debtor"],
                         "reason": w["reason"], "ask": w["ask"], "check_with": how if w["plan"] != "SAME CALL" else "",
                         "minutes": w["minutes"], "due": w["due"], "preferred": w["preferred"]})
    cols = ["list_date", "order", "plan", "action", "invoice_id", "client_id", "client", "debtor", "amount", "reason", "ask",
            "check_with", "minutes", "due", "rules", "submitted_at", "preferred"]
    return pd.DataFrame(rows, columns=cols)


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python screen_v2.py <submissions file>")
    new = pd.read_csv(sys.argv[1], dtype=TEXT)
    past = pd.concat([pd.read_csv("invoices_purchased.csv", dtype=TEXT),
                      pd.read_csv("submissions_declined.csv", dtype=TEXT)])
    known = set(past.invoice_id) | set(new.invoice_id)
    for f in sorted(glob.glob("submissions_*.csv")):
        if f not in (os.path.basename(sys.argv[1]), "submissions_declined.csv"):
            more = pd.read_csv(f, dtype=TEXT)
            past = pd.concat([past, more[~more.invoice_id.isin(known) & (more.submitted_at <= new.submitted_at.max())]])
            known |= set(more.invoice_id)
    debtors, log = pd.read_csv("debtor_master.csv"), pd.read_csv("alert_log.csv")
    clients = pd.read_csv("client_master.csv")
    if new.empty:
        sys.exit("No submissions in that file.")
    strange = set(new.client_id) - set(clients.client_id)
    if strange:
        sys.exit(f"Not in client_master.csv: {', '.join(sorted(strange))}. Export it again, then re-run.")
    res = screen(new, past, clients, pd.read_csv("client_changes.csv"), debtors, log)
    alerts = plan(res, past, log, debtors)
    name = "alerts_" + os.path.basename(sys.argv[1])
    tidy = alerts.assign(list_date=alerts.list_date.dt.date, due=alerts.due.dt.date)
    tidy.to_csv(name, index=False, date_format="%Y-%m-%d %H:%M")
    towns = {t for t in set(new.origin) | set(new.destination) if t not in ZONE_CITY and str(t)[-2:] not in ZONE}
    if towns:
        print(f"  Time zone not known, so H3 to H5 were not checked for: {', '.join(sorted(map(str, towns)))}")
    work = alerts[alerts.plan == "WORK TODAY"]
    print(f"{len(new)} submissions, {alerts.invoice_id.nunique()} alerts -> {name}")
    for day, g in alerts.groupby("list_date"):
        w = work[work.list_date == day]
        print(f"  {day:%a %b %d}: {len(w)} to work, {w.minutes.sum()} minutes; "
              f"{g[g.action == 'HOLD'].invoice_id.nunique()} on hold, {money(g[g.action == 'HOLD'].amount.sum())}")


if __name__ == "__main__":
    main()
