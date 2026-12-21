# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## screen\_v2.py

[Open the file](output/screen_v2.py) · Python code, 29 KB

```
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
```

## screen\_v2\_memo.docx

[Open the file](output/screen_v2_memo.docx) · Word document, 41 KB

**To:** Ingrid Williams, Brandon Garcia **Copy:** Maria Hollis **From:** Astrid Bradley  
**For use from:** Monday, June 22, 2026. Based on the files as of June 12.

#### Stop or chase today

Version 2 found these in last week's funding and the open invoices behind it. They are grounds to stop and ask, not findings. The full list (63 invoices, \$131,435) is on the "Act now" tab.

| **Client**               | **What we see**                                                                                                                                                                            | **Invoices** | **In question** | **Do today**                                                                                                   |
|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|-----------------|----------------------------------------------------------------------------------------------------------------|
| **Baggs Valley**         | Phone, then bank account, changed by email June 8 and 9. No call-back. Same order as both earlier email thefts.                                                                            | 5            | \$5,850         | Ask our bank to recall the June 10 and 12 payments to x8011. Call the owner on (307) 555-0130, the old number. |
| **Deer Creek**           | New client, two trucks on file, five used in a week, some in two places at once.                                                                                                           | 14           | \$29,224        | Stop funding. Verify all 14.                                                                                   |
| **La Prele** (Preferred) | Since April 24, 19 loads on a truck that was already on another load.                                                                                                                      | 19           | \$24,830        | Hold. Check both loads in each pair.                                                                           |
| **Medicine Wheel**       | Billed before delivery, or drives one person could not do. None paid.                                                                                                                      | 9            | \$22,211        | Hold. Ask debtors if and when they delivered.                                                                  |
| **Rawhide Butte**        | Already case LR-26-11. We bought seven more last week.                                                                                                                                     | 5            | \$11,600        | Stop buying until the brokers answer.                                                                          |
| **This week**            | Torrington and Lusk Station: loads billed twice under altered numbers. Scotts Bluff and Sherman Summit: both billed one load. Burns Crossing and Dry Fork (Preferred): rates about double. | 9            | \$22,565        | Hold and ask. See the tab.                                                                                     |
| **By Friday, June 19**   | Battle Mountain (Preferred): two invoices over \$5,000 not yet verified. No sign of fraud.                                                                                                 | 2            | \$15,155        | Verify both.                                                                                                   |

Stopping the money takes minutes. The calls behind this list take about 24 hours, and Brandon has 14 a week, all spoken for. Maria is the only backup; **Ingrid, please free her for this week and next.**

#### What Ingrid has to decide

1.  **Does a HOLD really hold?** I recommend yes: no funding until the debtor or owner answers, up to the two business days our agreements allow, with no exception for speed or for Preferred. On history that is about five invoices a week.

2.  **Preferred accounts.** We cannot keep them off the list. The bank agreement (5.4) allows no exclusion, and the record does not support one. The six look clean because accounts that fail lose the flag: of ten that have been Preferred since January 2025, four were confirmed frauds (Big Piney, Fort Bridger, Goshen Hole, Little Laramie), 85 invoices and \$140,560. La Prele may be the fifth. What we can keep is same-day money unless an invoice is on HOLD, and no call to the broker where a portal will do (about four in ten). Expect about eight Preferred checks a week out of the 65 they send. Zachary should tell the six before June 22.

3.  **Contacts from the rate confirmation.** I recommend they stop counting as verification now, not on the 22nd. They are printed on paper the client sends us. In 3,265 checks they never found a problem, and they cleared 38 invoices that were fraud.

4.  **What to tell the bank.** Since January 1 we have bought 51 invoices of \$5,000 or more (\$314,595) that nobody verified, all but one from Battle Mountain, and 20 more (\$124,129) checked only through the rate confirmation. The bank can make us buy back any still open: 12 and 6 invoices, \$115,676. Two can still be verified in time, by Friday, June 19. Without rate confirmation contacts we were also under the 10% monthly minimum in four of the five months to May, and June stands at 8.3%. We need about 75 more real verifications by June 30. I would have our attorney read 5.2 and 5.8, then raise it with Dennis Hanson before July 14 instead of waiting for him to find it.

5.  **Notice of suspected fraud.** The bank is owed written notice within three business days of reasonable grounds (5.7). I found none for Rawhide Butte, opened May 28. Name one person to own that clock.

6.  **Bank account changes.** Require a call to the onboarding number by someone other than the person who enters the change, before it takes effect.

#### What changed, and why

| **Version 1**          | **Version 2**                                                                                                                              | **Why**                                                                                                                                |
|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| R1 \$5,000 and over    | Kept (V1), Preferred included                                                                                                              | The bank requires it.                                                                                                                  |
| R2 Same invoice number | Kept and widened (H2) to the load number, across all clients                                                                               | Brandon suggested dropping it. It made 27 of our 38 real stops; those sit in the declined file, so the loss register never shows them. |
| R3 Round amounts       | Dropped                                                                                                                                    | 3,667 alerts and about 700 hours. Fraud invoices are round less often than good ones.                                                  |
| R4 Over \$5 a mile     | Replaced (H7) by 1.5 times the usual rate and \$750 over                                                                                   | It caught short hauls and missed long runs billed at double.                                                                           |
| R5 New client, 45 days | Kept (V2), when time allows                                                                                                                | It finds bad loads. The two run-and-vanish clients waited past day 45, so H6 covers them.                                              |
| Nothing                | New: emailed bank change (H1), billed before delivery (H3), impossible drive (H4), truck in two places (H5), more trucks than on file (H6) | These are how the register's cases were done.                                                                                          |
| Nothing                | New: random sample (V3) up to 12% a month                                                                                                  | The bank's 10%, and our only chance at clean-looking fraud.                                                                            |

#### How it did on our history

| **January 2025 to June 5, 2026**                                   | **Version 1**  | **Version 2**         |
|--------------------------------------------------------------------|----------------|-----------------------|
| Bad invoices stopped, of 263 (225 that got through, 38 declined)   | 38             | 200                   |
| Dollars on those                                                   | \$71,058       | \$372,245             |
| Fraud cases where at least one invoice would have been held, of 22 | 0              | 20                    |
| Minutes a day if every check uses a real debtor contact            | 292            | 137                   |
| Good invoices held along the way                                   | not applicable | 174, about two a week |

Version 1 did raise an alert on 39 of the 225. All 39 came back "Verified", 38 of them through the rate confirmation contact. **Changing who we call matters as much as changing the rules.**

**What it would still miss:** 59 invoices, \$92,733. Bear Lodge and Weld Line pass every rule: real trucks, believable timing, normal rates, and at Bear Lodge a dock clerk who vouched for them. It would also have let through four of the 38 that version 1 stopped. I wrote the rules after reading these cases, so expect less from it on something new.

#### Brandon: working the list

1.  Run it as you run version 1, as often as you like. Export the week to date; on Mondays, start from Friday. Work the rows marked **WORK TODAY** from the top. They fit your minutes: 180, or 120 on Fridays. If a day is shorter, change it at the top of the script.

2.  Send Charlotte the **HOLD** rows before each batch. A HOLD is not funded. A **VERIFY** row is funded as usual and has until the date shown.

3.  Use the debtor's portal, or the number in our debtor file. Never the phone or email on the rate confirmation. At a shipper, ask accounts payable, not the dock.

4.  Ask the question in the row. For an H1 row, call the owner on the onboarding number and let them tell you the account; do not read it out. If they confirm it, log a result that starts "Client callback"; that clears the client.

5.  **It checks out:** log it and release it. **It does not, or they do not know the load:** do not discuss it with the client. Hold everything from that client, log it as declined, and tell Ingrid and Melissa the same day. Ingrid starts the bank's three-day clock.

6.  **No answer:** do not log it. It stays on hold and comes back at the top tomorrow. After the second business day it goes to Ingrid. It is never funded by default.

7.  Log every check in the alert log with the code from the list (H1, V1 and so on); that is what takes it off the list. Add two columns, the person you spoke to and the number you used. The bank requires both (5.5) and the log has neither.

8.  When the minutes are gone, stop. **CARRY OVER** rows wait for tomorrow.

#### For the July 14 exam

The "Rules" tab is the written procedure the bank asks for in 5.6: each rule, its threshold, and the date and reason it changed. Print it, and keep version 1 with it. Any later change to a threshold should be added there with a date and reason.

## screen\_v2\_results.xlsx

[Open the file](output/screen_v2_results.xlsx) · Excel workbook, 79 KB

**Sheet: Act now**

| Stop or chase now |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Found by running version 2 over the June 8 to 12 submissions and the open invoices behind them. Balances are from the June 12 files; add anything funded since. |   |   |   |   |   |   |   |
| These are grounds to stop and ask, not findings. Any of them may have an innocent answer. Invoice numbers are on the "Chase detail" tab. |   |   |   |   |   |   |   |
| # | Client | What we found | Invoices | Amount in question | All open with client, June 12 | Do now | By |
| 1 | Baggs Valley Carriers (C1056) | Phone changed June 8 by email, bank account changed June 9 by email, no call-back. Egbert (Sept 2025) and Horse Creek (March 2026) were both robbed the same way, in the same order. We have since paid x8011 twice: June 10 and June 12. | 5 | 5850.15 | 46044.2 | Ask our bank to recall both payments to x8011. Pay nothing more to it. Call the owner on (307) 555-0130, the number before the change. If the owner did not open x8011, restore x1655 and notify the bank. | Today |
| 2 | Deer Creek Carriers (C1434) | Five truck numbers in a week; two trucks on file. Truck 404 was on overlapping loads. 14 invoices in the week, starting day 50 after onboarding, just past the old 45-day rule. Oregon Trail and Granite Springs ended this way. | 14 | 29223.5 | 63065.2 | Stop funding. Verify all 14 with the debtors before any more money goes out, starting with the overlapping loads. Get the insurance schedule. | Today |
| 3 | La Prele Freight (C1175), Preferred | 19 loads since April 24 where the same truck was already on another load, up to 23 hours of overlap. Version 1 never looked: Preferred accounts are skipped. Same pattern as Big Piney and Fort Bridger, both Preferred at the time. | 19 | 24829.9 | 89930.1 | Hold new funding. Verify both loads in each pair. One of each pair may be real. | Today |
| 4 | Medicine Wheel Carriers (C1385) | Nine loads that could not have run as billed: three sent in 1 to 3 days before delivery, five long solo runs with no time for rest, one truck that could not have reached its next load. None has been paid. | 9 | 22210.9 | 54475.9 | Hold new funding. Ask each debtor whether the load delivered, and when. | Today |
| 5 | Torrington Prairie Lines (C1168) | Two loads from May billed again last week under altered load numbers. | 2 | 4923 | 39554 | Hold both. Ask each broker how many loads moved. Offset from the next funding if confirmed. | This week |
| 6 | Lusk Station Trucking (C1112) | Four loads billed twice in April and May under altered load numbers. The first bill on each was paid; the second is still open. | 4 | 7867 | 45664.8 | Hold new funding. Same questions as above. Open a register case. | This week |
| 7 | Rawhide Butte Transport (C1294) | Already under review as LR-26-11 for double billing (opened May 28). We bought seven more invoices, \$11,330.03, last week. | 5 | 11600.2 | 51867.7 | Stop buying until the two brokers answer. The folder shows no notice to the bank on this one; three business days from May 28 ended June 2. | Today |
| 8 | Scotts Bluff Haulers (C1350) and Sherman Summit (C1245) | Both billed load BSP-673390 for Big Sandy Pipe: Sherman on June 1 for \$1,950, Scotts Bluff on June 9 for \$2,175. Only one hauled it. We do not know which. | 1 | 2175 | 161990 | Ask Big Sandy which carrier it tendered to and who signed the POD. Hold the other. | This week |
| 9 | Burns Crossing (C1392) and Dry Fork (C1287, Preferred) | Rates about twice the usual. Burns Crossing billed \$4,960.00, \$40 under the \$5,000 line. | 2 | 7600.25 | 127649 | Ask each broker for the rate on its own copy of the confirmation. | This week |
| 10 | Battle Mountain (C1133), Preferred | Two invoices of \$5,000 or more bought June 12 and not verified. No sign of fraud. | 2 | 15154.8 | 240206 | Verify both with the debtor. After June 19 the bank can call them ineligible. | Fri, June 19 |
|   | Total |   | 63 | 131435 |   |   |   |
|   | Bank notice | Bank agreement 5.7: written notice within three business days once there are reasonable grounds to believe an invoice is fictitious, duplicated or misstated, or that the client was not the one paid. Record the day each answer comes in and count from there. |   |   |   |   |   |

**Sheet: Daily lists**

| Last week as Brandon would have had it |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Version 2 run as if live, each day using only what was on record by then. Each list is shown as it stood at the last batch; it grows through the morning as submissions arrive. |   |   |   |   |   |   |   |   |   |   |   |   |
| WORK TODAY: do it, in this order. SAME CALL: on hold, answered by a check already on the list. CARRY OVER: did not fit today; top of the next list, or verify by the date shown. Minutes use 14 for a portal look-up and 23 for a call. |   |   |   |   |   |   |   |   |   |   |   |   |
| Monday, June 8   \|   76 submissions   \|   171 of 180 minutes used   \|   8 rows to work   \|   4 invoices held, \$12,658.13 |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Action | Plan | Invoice | Client | Amount | Why it is on the list | What to ask | Check with | Min. | Came in | Clear or verify by | What version 1 did |
| 1 | HOLD | WORK TODAY | PM-139394 | Torrington Prairie Lines LLC | 3507.88 | Same load billed before under a different-looking number (PM-138679, submitted May 21 for \$3,507.88). The load number was NLS-677078 then and is 677078-2 now. | Compare both PODs in our file, then ask Northline Load Services: how many loads moved under NLS-677078, and have you been billed twice? | Debtor file number | 23 | 10:06 | 2026-06-10 | No alert |
| 2 | HOLD | WORK TODAY | PM-139383 | La Prele Freight LLC (Preferred) | 1550 | Truck 12 was also on PM-139341 (Casper WY to Evanston WY) at the same time. | Check both loads. Ask Continental Divide Foods about this one and Bridger Valley Freight about PM-139341: did you tender it to La Prele Freight LLC, and which truck delivered it? | Debtor file number | 46 | 08:53 | 2026-06-10 | Preferred, skipped |
| 3 | HOLD | WORK TODAY | PM-139327 | Burns Crossing Trucking LLC | 4960 | Billed \$4,960.00 for 1,164 miles. Loads like it usually run about \$2,510. | Ask Fairway Dispatch &amp; Brokerage: what rate is on your copy of the rate confirmation? | Debtor portal | 14 | 07:57 | 2026-06-10 | No alert |
| 4 | HOLD | WORK TODAY | PM-139376 | Dry Fork Transport LLC (Preferred) | 2640.25 | Billed \$2,640.25 for 514 miles. Loads like it usually run about \$1,370. | Ask Osage Plains Logistics: what rate is on your copy of the rate confirmation? | Debtor portal | 14 | 08:50 | 2026-06-10 | Preferred, skipped |
| 5 | VERIFY | WORK TODAY | PM-139370 | Bar Nunn Transport Inc | 2100 | New client, onboarded May 18. | Ask Lodgepole Supply Chain: did you tender this load to Bar Nunn Transport Inc, at this rate, and did it deliver? | Debtor portal | 14 | 08:45 | 2026-06-15 | Alert (R3;R5), rate con, verified |
| 6 | VERIFY | WORK TODAY | PM-139372 | Bar Nunn Transport Inc | 1300 | New client, onboarded May 18. | Ask Continental Divide Foods: did you tender this load to Bar Nunn Transport Inc, at this rate, and did it deliver? | Debtor file number | 23 | 08:47 | 2026-06-15 | Alert (R3;R5), rate con, verified |
| 7 | VERIFY | WORK TODAY | PM-139357 | Bar Nunn Transport Inc | 1050 | New client, onboarded May 18. | Ask Continental Divide Foods: did you tender this load to Bar Nunn Transport Inc, at this rate, and did it deliver? | Debtor file number | 23 | 08:28 | 2026-06-15 | Alert (R5), rate con, verified |
| 8 | VERIFY | WORK TODAY | PM-139322 | Bar Nunn Transport Inc | 502 | New client, onboarded May 18. | Ask Lodgepole Supply Chain: did you tender this load to Bar Nunn Transport Inc, at this rate, and did it deliver? | Debtor portal | 14 | 07:00 | 2026-06-15 | Alert (R5), rate con, verified |
| Tuesday, June 9   \|   54 submissions   \|   180 of 180 minutes used   \|   7 rows to work   \|   11 invoices held, \$22,263.50 |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Action | Plan | Invoice | Client | Amount | Why it is on the list | What to ask | Check with | Min. | Came in | Clear or verify by | What version 1 did |
| 1 | HOLD | WORK TODAY | PM-139412 | Deer Creek Carriers LLC | 2829 | Truck 404 was also on PM-139404 (Boise ID to Gillette WY) at the same time. 3 different trucks in 14 days; we have 2 on file. | Check both loads. Ask Great Basin Truck Brokers about this one and Copper Ridge Logistics about PM-139404: did you tender it to Deer Creek Carriers LLC, and which truck delivered it? | Debtor portal | 28 | 09:12 | 2026-06-11 | No alert |
| 2 | HOLD | WORK TODAY | PM-139443 | Deer Creek Carriers LLC | 2028 | Truck 410 is also on PM-139416. It had 3 hours to get 234 miles from Evanston WY to Grand Junction CO. 4 different trucks in 14 days; we have 2 on file. | Check both loads. Ask Twin Buttes Brokerage about this one and Great Basin Truck Brokers about PM-139416: did you tender it to Deer Creek Carriers LLC, and which truck delivered it? | Debtor file number | 37 | 12:56 | 2026-06-11 | No alert |
| 3 | HOLD | SAME CALL | PM-139425 | Deer Creek Carriers LLC | 1550 | Truck 404 is also on PM-139412. It had 3 hours to get 934 miles from Evanston WY to Omaha NE. 4 different trucks in 14 days; we have 2 on file. | No extra call. Hold with this client's loads already being checked. If any of those fails, decline this one too. |   | 0 | 10:34 | 2026-06-11 | No alert |
| 4 | HOLD | SAME CALL | PM-139409 | Deer Creek Carriers LLC | 1150 | Truck 404 is also on PM-139399. It had 3 hours to get 1,368 miles from Minneapolis MN to Boise ID. 3 different trucks in 14 days; we have 2 on file. | No extra call. Hold with this client's loads already being checked. If any of those fails, decline this one too. |   | 0 | 08:16 | 2026-06-11 | No alert |
| 5 | HOLD | SAME CALL | PM-139448 | Deer Creek Carriers LLC | 3100 | 5 different trucks in 14 days; we have 2 on file. | No extra call. Hold with this client's loads already being checked. If any of those fails, decline this one too. |   | 0 | 13:53 | 2026-06-11 | Alert (R3), rate con, verified |
| 6 | HOLD | SAME CALL | PM-139438 | Deer Creek Carriers LLC | 2706.5 | 4 different trucks in 14 days; we have 2 on file. | No extra call. Hold with this client's loads already being checked. If any of those fails, decline this one too. |   | 0 | 12:14 | 2026-06-11 | No alert |
| 7 | HOLD | SAME CALL | PM-139399 | Deer Creek Carriers LLC | 2150 | 3 different trucks in 14 days; we have 2 on file. | No extra call. Hold with this client's loads already being checked. If any of those fails, decline this one too. |   | 0 | 07:07 | 2026-06-11 | No alert |
| 8 | HOLD | SAME CALL | PM-139404 | Deer Creek Carriers LLC | 2000 | 3 different trucks in 14 days; we have 2 on file. | Already being checked with PM-139412 on this list. Log the answer for this one too. |   | 0 | 08:01 | 2026-06-11 | Alert (R3), rate con, verified |
| 9 | HOLD | SAME CALL | PM-139416 | Deer Creek Carriers LLC | 1500 | 4 different trucks in 14 days; we have 2 on file. | Already being checked with PM-139443 on this list. Log the answer for this one too. |   | 0 | 09:46 | 2026-06-11 | Alert (R3), rate con, verified |
| 10 | HOLD | SAME CALL | PM-139444 | Deer Creek Carriers LLC | 1075 | 4 different trucks in 14 days; we have 2 on file. | No extra call. Hold with this client's loads already being checked. If any of those fails, decline this one too. |   | 0 | 12:57 | 2026-06-11 | No alert |
| 11 | HOLD | WORK TODAY | PM-139428 | Scotts Bluff Haulers Inc | 2175 | Sherman Summit Trucking Inc already billed this load (PM-139127, submitted Jun 1 for \$1,950.00). | Ask Big Sandy Pipe &amp; Equipment: which carrier did you tender load BSP-673390 to, at what rate, and who signed the POD? | Debtor file number | 23 | 10:59 | 2026-06-11 | Alert (R4), rate con, verified |
| 12 | VERIFY | WORK TODAY | PM-139402 | Bar Nunn Transport Inc | 2600 | New client, onboarded May 18. | Ask Meridian West Logistics: did you tender this load to Bar Nunn Transport Inc, at this rate, and did it deliver? | Debtor file number | 23 | 07:56 | 2026-06-16 | Alert (R3;R5), debtor file, verified |
| 13 | VERIFY | WORK TODAY | PM-139426 | Wheatland Flats Trucking Inc | 2158.12 | Random draw for the bank's 10% minimum. | Ask Summit Harbor Logistics: load exists, amount is right, delivered with no claim? | Debtor file number | 23 | 10:35 | 2026-06-16 | No alert |
| 14 | VERIFY | WORK TODAY | PM-139451 | Horse Creek Trucking LLC | 769.12 | Random draw for the bank's 10% minimum. | Ask Riverbend Packaging: load exists, amount is right, delivered with no claim? | Debtor file number | 23 | 14:25 | 2026-06-16 | No alert |
| 15 | VERIFY | WORK TODAY | PM-139440 | Sweetwater Basin Transport LLC | 838 | Random draw for the bank's 10% minimum. | Ask Redstone Freight Partners: load exists, amount is right, delivered with no claim? | Debtor file number | 23 | 12:29 | 2026-06-16 | No alert |
| Wednesday, June 10   \|   31 submissions   \|   83 of 90 minutes used   \|   4 rows to work   \|   4 invoices held, \$6,549.24   \|   Brandon out from 10:30 |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Action | Plan | Invoice | Client | Amount | Why it is on the list | What to ask | Check with | Min. | Came in | Clear or verify by | What version 1 did |
| 1 | HOLD | WORK TODAY | PM-139466 | Baggs Valley Carriers LLC | 250 | Bank account changed x1655 to x8011 on Jun 9 by email. No call-back to the owner is on record. The phone on file was changed Jun 8, just before it. | Do not pay x8011. Call the owner on (307) 555-0130 (the number before the change): did you change your bank account, and to what last four? | Owner, onboarding number | 23 | 09:16 | 2026-06-12 | No alert |
| 2 | HOLD | WORK TODAY | PM-139460 | Medicine Wheel Carriers LLC | 3134.12 | 1,185 miles with one driver in 23 hours. With required rest it takes at least 30. | Ask High Desert Beverage Distributing: actual pickup and delivery times, and which carrier's truck was it? | Debtor file number | 23 | 08:23 | 2026-06-12 | No alert |
| 3 | HOLD | CARRY OVER | PM-139475 | La Prele Freight LLC (Preferred) | 1750 | Truck 10 was also on PM-139429 (Dallas TX to Oklahoma City OK) at the same time. | Check both loads. Ask Continental Divide Foods about this one and Meridian West Logistics about PM-139429: did you tender it to La Prele Freight LLC, and which truck delivered it? | Debtor file number | 0 | 10:57 | 2026-06-12 | Preferred, skipped |
| 4 | HOLD | WORK TODAY | PM-139467 | Torrington Prairie Lines LLC | 1415.12 | Same load billed before under a different-looking number (PM-138950, submitted May 28 for \$1,415.12). The load number was PLB-497031 then and is LD 497031 now. | Compare both PODs in our file, then ask Pinnacle Lane Brokerage: how many loads moved under PLB-497031, and have you been billed twice? | Debtor file number | 23 | 09:25 | 2026-06-12 | No alert |
| 5 | VERIFY | WORK TODAY | PM-139461 | Lone Antelope Trucking LLC (Preferred) | 2650 | Random draw for the bank's 10% minimum. | Ask Lodgepole Supply Chain: load exists, amount is right, delivered with no claim? | Debtor portal | 14 | 08:25 | 2026-06-17 | Preferred, skipped |
| Thursday, June 11   \|   37 submissions   \|   175 of 180 minutes used   \|   6 rows to work   \|   4 invoices held, \$7,313.50 |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Action | Plan | Invoice | Client | Amount | Why it is on the list | What to ask | Check with | Min. | Came in | Clear or verify by | What version 1 did |
| 1 | HOLD | WORK TODAY | PM-139475 | La Prele Freight LLC (Preferred) | 1750 | Truck 10 was also on PM-139429 (Dallas TX to Oklahoma City OK) at the same time. | Check both loads. Ask Continental Divide Foods about this one and Meridian West Logistics about PM-139429: did you tender it to La Prele Freight LLC, and which truck delivered it? | Debtor file number | 46 | Jun 10 10:57 | 2026-06-12 | Preferred, skipped |
| 2 | HOLD | WORK TODAY | PM-139492 | La Prele Freight LLC (Preferred) | 1108 | Truck 13 was also on PM-139491 (Little Rock AR to Des Moines IA) at the same time. | Check both loads. Ask Continental Divide Foods about this one and Bridger Valley Freight about PM-139491: did you tender it to La Prele Freight LLC, and which truck delivered it? | Debtor file number | 46 | 08:02 | 2026-06-15 | Preferred, skipped |
| 3 | HOLD | SAME CALL | PM-139519 | La Prele Freight LLC (Preferred) | 925 | Truck 13 was also on PM-139492 (Milwaukee WI to Sioux Falls SD) at the same time. | No extra call. Hold with this client's loads already being checked. If any of those fails, decline this one too. |   | 0 | 14:08 | 2026-06-15 | Preferred, skipped |
| 4 | HOLD | WORK TODAY | PM-139488 | Medicine Wheel Carriers LLC | 3530.5 | 1,205 miles with one driver in 24 hours. With required rest it takes at least 30. | Ask Twin Buttes Brokerage: actual pickup and delivery times, and which carrier's truck was it? | Debtor file number | 23 | 07:45 | 2026-06-15 | No alert |
| 5 | VERIFY | WORK TODAY | PM-139493 | Scotts Bluff Haulers Inc | 7479.5 | \$7,479.50 is \$5,000 or more. The bank requires every one to be verified. | Ask Prairie Gold Milling: load exists, amount is right, delivered with no claim? | Debtor file number | 23 | 08:05 | 2026-06-18 | Alert (R1;R4), debtor file, verified |
| 6 | VERIFY | WORK TODAY | PM-139489 | Bar Nunn Transport Inc | 2450 | New client, onboarded May 18. | Ask Sandhills Produce Company: did you tender this load to Bar Nunn Transport Inc, at this rate, and did it deliver? | Debtor file number | 23 | 07:48 | 2026-06-18 | Alert (R5), rate con, verified |
| 7 | VERIFY | WORK TODAY | PM-139510 | Egbert Line Haul LLC | 200 | Random draw for the bank's 10% minimum. | Ask Keel Mountain Logistics: load exists, amount is right, delivered with no claim? | Debtor portal | 14 | 10:50 | 2026-06-18 | Alert (R3), broker portal, verified |
| Friday, June 12   \|   99 submissions   \|   120 of 120 minutes used   \|   4 rows to work   \|   9 invoices held, \$16,084.40 |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Action | Plan | Invoice | Client | Amount | Why it is on the list | What to ask | Check with | Min. | Came in | Clear or verify by | What version 1 did |
| 1 | HOLD | SAME CALL | PM-139544 | Baggs Valley Carriers LLC | 2292.4 | Bank account changed x1655 to x8011 on Jun 9 by email. No call-back to the owner is on record. The phone on file was changed Jun 8, just before it. | One call to the owner settles this; it was on an earlier list. Keep holding until the owner confirms. |   | 0 | 08:08 | 2026-06-16 | No alert |
| 2 | HOLD | SAME CALL | PM-139525 | Baggs Valley Carriers LLC | 2000 | Bank account changed x1655 to x8011 on Jun 9 by email. No call-back to the owner is on record. The phone on file was changed Jun 8, just before it. | One call to the owner settles this; it was on an earlier list. Keep holding until the owner confirms. |   | 0 | 07:09 | 2026-06-16 | Alert (R3), rate con, verified |
| 3 | HOLD | SAME CALL | PM-139572 | Baggs Valley Carriers LLC | 679.25 | Bank account changed x1655 to x8011 on Jun 9 by email. No call-back to the owner is on record. The phone on file was changed Jun 8, just before it. | One call to the owner settles this; it was on an earlier list. Keep holding until the owner confirms. |   | 0 | 10:17 | 2026-06-16 | No alert |
| 4 | HOLD | SAME CALL | PM-139589 | Baggs Valley Carriers LLC | 628.5 | Bank account changed x1655 to x8011 on Jun 9 by email. No call-back to the owner is on record. The phone on file was changed Jun 8, just before it. | One call to the owner settles this; it was on an earlier list. Keep holding until the owner confirms. |   | 0 | 11:52 | 2026-06-16 | No alert |
| 5 | HOLD | WORK TODAY | PM-139581 | Deer Creek Carriers LLC | 2250 | Truck 404 was also on PM-139409 (Boise ID to Portland OR) at the same time. 5 different trucks in 14 days; we have 2 on file. | Check both loads. Ask Clearfork Brokerage about this one and Copper Ridge Logistics about PM-139409: did you tender it to Deer Creek Carriers LLC, and which truck delivered it? | Debtor file number | 37 | 11:10 | 2026-06-16 | No alert |
| 6 | HOLD | WORK TODAY | PM-139590 | Deer Creek Carriers LLC | 1625 | Truck 404 is also on PM-139570. It had 5 hours to get 833 miles from Detroit MI to Sioux Falls SD. 5 different trucks in 14 days; we have 2 on file. | Ask Continental Divide Foods about this load and PM-139570: did you tender both to Deer Creek Carriers LLC, and which truck delivered each? | Debtor file number | 46 | 12:02 | 2026-06-16 | No alert |
| 7 | HOLD | SAME CALL | PM-139552 | Deer Creek Carriers LLC | 3360 | 5 different trucks in 14 days; we have 2 on file. | No extra call. Hold with this client's loads already being checked. If any of those fails, decline this one too. |   | 0 | 08:49 | 2026-06-16 | No alert |
| 8 | HOLD | SAME CALL | PM-139570 | Deer Creek Carriers LLC | 1900 | 5 different trucks in 14 days; we have 2 on file. | Already being checked with PM-139590 on this list. Log the answer for this one too. |   | 0 | 10:10 | 2026-06-16 | Alert (R3), rate con, verified |
| 9 | HOLD | WORK TODAY | PM-139534 | Medicine Wheel Carriers LLC | 1349.25 | Truck T1 is also on PM-139488. It had 2 hours to get 1,280 miles from Boise ID to Wichita KS. | Ask Twin Buttes Brokerage about this load and PM-139488: did you tender both to Medicine Wheel Carriers LLC, and which truck delivered each? | Debtor file number | 23 | 07:48 | 2026-06-16 | No alert |
| 10 | VERIFY | WORK TODAY | PM-139576 | Battle Mountain Trucking LLC (Preferred) | 7968.4 | \$7,968.40 is \$5,000 or more. The bank requires every one to be verified. | Ask Fairway Dispatch &amp; Brokerage: load exists, amount is right, delivered with no claim? | Debtor portal | 14 | 10:40 | 2026-06-19 | Preferred, skipped |
| 11 | VERIFY | CARRY OVER | PM-139614 | Battle Mountain Trucking LLC (Preferred) | 7186.4 | \$7,186.40 is \$5,000 or more. The bank requires every one to be verified. | Ask Overland Crossroads Freight: load exists, amount is right, delivered with no claim? | Debtor portal | 0 | 13:34 | 2026-06-19 | Preferred, skipped |

**Sheet: History test**

| Version 2 against our own history |   |   |   |
|---|---|---|---|
| January 2, 2025 to June 5, 2026: 21,118 submissions (21,080 bought, 38 declined), replayed in order. Each was judged only on records that existed when it came in. |   |   |   |
| What each would have caught |   |   |   |
|   | Version 1 | Version 2 | How to read it |
| Fraud invoices we bought | 225 | 225 | 22 cases, client and third-party fraud, per the loss register. |
| Flagged before funding | 39 | 166 | Version 1 alerted on these and every one came back "Verified", 38 of 39 through the contact on the rate confirmation. |
| Stopped | 0 | 166 | Version 2 assumes the hold is worked with the debtor or owner, not the rate confirmation contact, and that they tell us the truth. |
| Share of fraud invoices stopped | 0 | 0.7378 |   |
| Exposure on fraud invoices | 398478 | 398478 | Exposure is the register figure, so altered rates count only the overbilled part. |
| Exposure stopped | 0 | 305745 |   |
| Exposure missed | 398478 | 92733.2 | Two whole cases (Bear Lodge, Weld Line) and part of four others. See By case and Invoice detail. |
| Cases with at least one invoice held | 0 | 20 | Of 22. One hold is usually enough to stop a client, so this matters more than the invoice count. |
| Plain duplicates declined, of 27 (\$43,748.12) | 27 | 27 | These are in the declined file, not the loss register, because old rule R2 stopped them. That is why R2 looks useless from the register alone. |
| Other bad submissions declined, of 11 (\$27,309.80) | 11 | 7 | Version 1 is better here. Version 2 reaches seven through the \$5,000 and new-client rules; the other four would have gone through unless drawn in the sample. |
| All bad invoices stopped, of 263 | 38 | 200 | The fair comparison: 225 fraud invoices that got through plus the 38 version 1 did stop. The loss register alone only shows what version 1 missed. |
| Dollars on those | 71057.9 | 372245 | Exposure on the 225, face amount on the 38. |
| What it costs the desk |   |   |   |
|   | Version 1 | Version 2 | How to read it |
| Items a day, average | 14.3123 | 6.7671 | Version 1 from the alert log. Version 2 counts rows marked WORK TODAY. |
| Minutes a day, average, as version 1 was worked | 162.11 |   | 63% of alerts were cleared in about six minutes through the contact on the rate confirmation. |
| Minutes a day, average, with a real debtor contact | 292.315 | 137.293 | 14 minutes through a portal, 23 by phone, 4 in our own file. These are the averages in the alert log. |
| Days over Brandon's limit, with a real debtor contact | 0.6849 | 0 | 180 minutes Monday to Thursday, 120 on Friday. Version 2 is built to stop at the limit; 22 rows in 17 months carried to the next day. |
| Good invoices held |   | 174 | \$295,823.43 in 75 weeks, about two a week. 85 belong to clients that were later confirmed as frauds. 88 are bank-account holds that one call to each of seven owners would have cleared. |
| What each version 1 rule produced |   |   |   |
| Rule | Alerts | Bad ones stopped | What we did with it |
| R1  \$5,000 and over | 103 | 3 | Kept as V1, now including Preferred. The bank requires it. |
| R2  Same invoice number | 110 | 27 | Kept and widened as H2. It made 27 of the 38 real stops since January 2025. Detention bills that match a load no longer alert. |
| R3  Round amount | 3667 | 7 | Dropped. 3,667 alerts and 697 hours for 7 stops, 6 of which R2 also caught. Fraud invoices are round less often (20%) than good ones (26%). |
| R4  Over \$5 a mile | 1522 | 6 | Replaced by H7. A flat \$5 flags short hauls and misses long ones; the real cases ran \$3.73 to \$11.11 a mile. |
| R5  New client | 623 | 8 | Kept as V2 for spare time. Both run-and-vanish cases waited until after day 45, so H6 (fleet) covers that now. |
| An invoice can trip more than one rule, so these add to more than 5,224 alerts and 38 stops. |   |   |   |
| Where the answer came from |   |   |   |
| Contact used, all version 1 checks to June 5 | Checks | Problems found | Average minutes and what it means |
| Rate con | 3265 | 0 | 6 minutes. The contact is printed on paper the client sends us. It has never once found a problem, and it cleared 38 invoices that were fraud. |
| Debtor file | 1405 | 29 | 23 minutes. The number we got when we approved the debtor. |
| Broker portal | 471 | 9 | 14 minutes. Our own log-in to the broker's payables system. 11 of 36 debtors have one. |
| In file | 83 | 0 | 4 minutes. Detention bill matched to a load. No contact needed. |
| Preferred accounts |   |   |   |
|   | Invoices | Exposure | How to read it |
| Fraud by clients that were Preferred at the time | 85 | 140560 | Big Piney, Fort Bridger, Goshen Hole, Little Laramie. Their Preferred flag was removed within a day of each case closing, which is why today's list of six looks clean. Four of the ten accounts that have been Preferred since January 2025. |
| Share of all client fraud | 0.4126 | 0.3777 | Version 1 skipped every one of these invoices. |
| Alerts version 1 would show if re-run on today's client file | 546 |   | On those four clients. They never happened: the accounts were Preferred then. This test uses the alert log instead. |
| How far to trust this |   |   |   |
| The rules were written after reading these cases. They will do worse on a scheme we have not seen. Expect the history figures to be the best case. |   |   |   |
| Records were put back to how they stood on each date (Preferred flag, truck count, bank account) using client\_changes.csv. Tonight's files would have given the answer away. |   |   |   |
| Local times were converted to Cheyenne time. Without that, honest loads delivered in the Eastern and Central zones look as if they were billed early. |   |   |   |
| Stopping a client after the first failed check would raise the exposure stopped to about \$368,700. We do not count on it. |   |   |   |
| Broker insolvencies cost \$89,883.59 net over the same period (Platte River and Halvorsen). No invoice screen will catch those; that is a credit limit question. |   |   |   |

**Sheet: By case**

| Every fraud case in the register, version 1 against version 2 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Version 1 figures are from the alert log. "Held" means version 2 would have put the invoice on hold before funding. Disputes and broker insolvencies are not fraud and are left out. |   |   |   |   |   |   |   |   |   |   |   |
| Case | Client | Preferred at the time | What happened | Invoices | Exposure | Version 1 alerts | Version 1 stopped | Version 2 held | Exposure held | Rule that caught it | Note |
| LR-25-01 | Hat Six Trucking LLC | No | Loads billed that brokers/shippers say were never tendered to this carrier. | 8 | 14694.2 | 2 | 0 | 3 | 4928.5 | truck 3 | Missed loads used a truck that looked free that day. |
| LR-25-02 | Lander Bench Transport LLC | No | Rate confirmations altered. Broker paid the true rate; difference short. | 8 | 15760.6 | 5 | 0 | 8 | 15760.6 | rate 8 |   |
| LR-25-03 | Little Laramie Haulers LLC | Yes | Same loads billed to us twice under changed load numbers. Broker paid once. | 9 | 13943.3 | 0 | 0 | 9 | 13943.3 | same load 9 |   |
| LR-25-04 | Little Snake Transport LLC | No | Invoices sent before freight was delivered or for runs never made. Debtors refused payment. | 7 | 14934.6 | 1 | 0 | 7 | 14934.6 | not delivered 4, drive time 3 |   |
| LR-25-05 | Oregon Trail Motor Lines LLC | No | Run of invoices in final weeks for loads never hauled. Carrier phone disconnected. | 22 | 39576 | 8 | 0 | 22 | 39576 | fleet 22, truck 9 |   |
| LR-25-07 | Thunder Basin Haulers LLC | No | Same loads billed to us twice under changed load numbers. Broker paid once. | 5 | 13503.4 | 2 | 0 | 5 | 13503.4 | same load 5 |   |
| LR-25-08 | Niobrara Crossing Transport LLC | No | Rate confirmations altered. Broker paid the true rate; difference short. | 6 | 12287.5 | 2 | 0 | 6 | 12287.5 | rate 6 |   |
| LR-25-09 | Big Piney Freight LLC | Yes | Loads billed that brokers/shippers say were never tendered to this carrier. | 46 | 71934.6 | 0 | 0 | 19 | 31086.9 | truck 19 | Missed loads used trucks that looked free that day. 12 of the 27 were exposed later by the next load. |
| LR-25-12 | Poudre Canyon Express LLC | No | Invoices for runs never completed. Debtors refused payment. | 5 | 16936.5 | 0 | 0 | 5 | 16936.5 | drive time 5 |   |
| LR-25-13 | Egbert Line Haul LLC | No | Carrier email compromised. Funding sent to an account the owner did not open. Invoices themselves good. | 12 | 16073.9 | 2 | 0 | 12 | 16073.9 | bank account 12 |   |
| LR-25-15 | Pronghorn Line Haul LLC | No | Same loads billed to us twice under changed load numbers. Broker paid once. | 4 | 7587.15 | 1 | 0 | 4 | 7587.15 | same load 4 |   |
| LR-25-16 | Bear Lodge Carriers LLC | No | Loads not hauled. Debtor dock clerk had been confirming them. | 9 | 12756.3 | 1 | 0 | 0 | 0 | none | Missed. A real truck, real gaps between loads, normal rates. A dock clerk confirmed them. |
| LR-25-18 | Crazy Woman Creek Transport LLC | No | Loads billed that brokers/shippers say were never tendered to this carrier. | 6 | 11012.5 | 3 | 0 | 3 | 5937.5 | truck 3 | As above. |
| LR-25-19 | Wind River Motor Lines LLC | No | Rate confirmations altered. Broker paid the true rate; difference short. | 5 | 10607.4 | 5 | 0 | 5 | 10607.4 | rate 5 |   |
| LR-25-20 | Fort Bridger Express LLC | Yes | Loads billed that brokers/shippers say were never tendered to this carrier. | 18 | 29162.4 | 0 | 0 | 9 | 14746.4 | truck 9 | As above. 4 of the 9 were exposed later. |
| LR-26-01 | Granite Springs Transport LLC | No | Run of invoices in final weeks for loads never hauled. Carrier phone disconnected. | 17 | 27652.2 | 2 | 0 | 17 | 27652.2 | fleet 17, truck 6 |   |
| LR-26-03 | Goshen Hole Carriers LLC | Yes | Invoices sent before freight was delivered or for runs never made. Debtors refused payment. | 12 | 25520 | 0 | 0 | 12 | 25520 | not delivered 6, drive time 6, truck 1 |   |
| LR-26-04 | Weld Line Trucking LLC | No | Loads not hauled. Paperwork looked complete. | 6 | 9872.5 | 1 | 0 | 0 | 0 | none | Missed. Nothing in our records is out of line. Only the random sample could find it. |
| LR-26-05 | Kimball Ridge Transport LLC | No | Loads already billed by the carrier that actually hauled them. This client never had the freight. | 3 | 7875 | 2 | 0 | 3 | 7875 | same load 3, truck 1, rate 1 |   |
| LR-26-06 | Horse Creek Trucking LLC | No | Carrier email compromised. Funding sent to an account the owner did not open. Invoices themselves good. | 7 | 10237.8 | 0 | 0 | 7 | 10237.8 | bank account 7 |   |
| LR-26-07 | Pine Bluffs Carriers LLC | No | Same loads billed to us twice under changed load numbers. Broker paid once. | 6 | 8773.5 | 1 | 0 | 6 | 8773.5 | same load 6 |   |
| LR-26-10 | Sand Creek Freight LLC | No | Rate confirmations altered. Broker paid the true rate; difference short. | 4 | 7777 | 1 | 0 | 4 | 7777 | rate 4 |   |
| LR-26-11 | Rawhide Butte Transport LLC | No | Possible double billing. Waiting on two brokers. | 5 | 11600.2 | 0 | 0 | 5 | 11600.2 | same load 5 | Still open. Not counted in the fraud totals. |
| Total | 22 cases, without LR-26-11 |   |   | 225 | 398478 | 39 | 0 | 166 | 305745 |   |   |

**Sheet: Invoice detail**

| Every fraud invoice, every version 2 hold and every declined submission in the history test |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 468 invoices. Filter on "Outcome" to see what version 2 would have missed. |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice | Submitted | Client | Debtor | Amount | Exposure | Status June 12 | Case | Outcome | Version 1 rules | Version 1 contact | Version 2 rules | Version 2 reason |
| PM-118211 | 2025-01-02 | Torrington Prairie Lines LLC | Anvil Rock Cement | 350 |   | Paid |   | Good, held |   |   | H2 | Accessorial does not match one load we bought from this client. |
| PM-118220 | 2025-01-02 | La Prele Freight LLC | Pinnacle Lane Brokerage | 50 |   | Paid |   | Good, held |   |   | H2 | Accessorial does not match one load we bought from this client. |
| PM-118297 | 2025-01-03 | Big Piney Freight LLC | Continental Divide Foods | 250 |   | Paid |   | Good, held |   |   | H2 | Accessorial does not match one load we bought from this client. |
| PM-118369 | 2025-01-06 | La Prele Freight LLC | Continental Divide Foods | 300 |   | Paid |   | Good, held |   |   | H2 | Accessorial does not match one load we bought from this client. |
| PM-119406 | 2025-01-31 | Bear Lodge Carriers LLC | Redstone Freight Partners | 1785.25 |   | Paid |   | Good, held |   |   | H1 | Bank account changed x7910 to x9723 on Jan 30 by email. No call-back to the owner is on record. |
| PM-119522 | 2025-02-03 | Bear Lodge Carriers LLC | Larkspur Freight Management | 700 |   | Paid |   | Good, held | R3 | Rate con | H1 | Bank account changed x7910 to x9723 on Jan 30 by email. No call-back to the owner is on record. |
| PM-119554 | 2025-02-04 | Hat Six Trucking LLC | Larkspur Freight Management | 2028.5 | 2028.5 | Written off | LR-25-01 | Fraud, held |   |   | H5 | Truck 402 was also on PM-119538 (Evanston WY to Salt Lake City UT) at the same time. |
| PM-119602 | 2025-02-05 | Bear Lodge Carriers LLC | Larkspur Freight Management | 2225 |   | Paid |   | Good, held |   |   | H1 | Bank account changed x7910 to x9723 on Jan 30 by email. No call-back to the owner is on record. |
| PM-119635 | 2025-02-06 | Bear Lodge Carriers LLC | Meridian West Logistics | 1700 |   | Paid |   | Good, held | R3 | Debtor file | H1 | Bank account changed x7910 to x9723 on Jan 30 by email. No call-back to the owner is on record. |
| PM-119636 | 2025-02-06 | Bear Lodge Carriers LLC | Pinnacle Lane Brokerage | 462 |   | Paid |   | Good, held | R4 | Debtor file | H1 | Bank account changed x7910 to x9723 on Jan 30 by email. No call-back to the owner is on record. |
| PM-119675 | 2025-02-07 | Hat Six Trucking LLC | Union Draw Logistics | 1550 | 1550 | Written off | LR-25-01 | Fraud, missed; exposed by a later load |   |   |   |   |
| PM-119690 | 2025-02-07 | Hat Six Trucking LLC | Westbrook Building Products | 1900 | 1900 | Written off | LR-25-01 | Fraud, missed; exposed by a later load | R3 | Rate con |   |   |
| PM-119705 | 2025-02-07 | Hat Six Trucking LLC | Great Basin Truck Brokers | 850 |   | Paid |   | Good, held |   |   | H5 | Truck 402 was also on PM-119690 (Boise ID to Gillette WY) at the same time. |
| PM-119773 | 2025-02-10 | Bear Lodge Carriers LLC | Redstone Freight Partners | 1550 |   | Paid |   | Good, held |   |   | H1 | Bank account changed x7910 to x9723 on Jan 30 by email. No call-back to the owner is on record. |
| PM-119782 | 2025-02-10 | Bear Lodge Carriers LLC | Anvil Rock Cement | 1900 |   | Paid |   | Good, held | R3 | Debtor file | H1 | Bank account changed x7910 to x9723 on Jan 30 by email. No call-back to the owner is on record. |
| PM-119835 | 2025-02-11 | Bear Lodge Carriers LLC | High Desert Beverage Distributing | 2250 |   | Paid |   | Good, held |   |   | H1 | Bank account changed x7910 to x9723 on Jan 30 by email. No call-back to the owner is on record. |
| PM-119840 | 2025-02-11 | Hat Six Trucking LLC | Westbrook Building Products | 1799 |   | Paid |   | Good, held |   |   | H5 | Truck 401 was also on PM-119675 (Stockton CA to Boise ID) at the same time. |
| PM-119855 | 2025-02-12 | Bear Lodge Carriers LLC | Cottonwood 3PL | 950 |   | Paid |   | Good, held |   |   | H1 | Bank account changed x7910 to x9723 on Jan 30 by email. No call-back to the owner is on record. |
| PM-119856 | 2025-02-12 | Shoshoni Line Haul LLC | Keel Mountain Logistics | 2775 |   | Paid |   | Good, held |   |   | H7 | Billed \$2,775.00 for 599 miles. Loads like it usually run about \$1,570. |
| PM-119868 | 2025-02-12 | Bear Lodge Carriers LLC | Meridian West Logistics | 450 |   | Paid |   | Good, held | R4 | Debtor file | H1 | Bank account changed x7910 to x9723 on Jan 30 by email. No call-back to the owner is on record. |
| PM-119979 | 2025-02-14 | Hat Six Trucking LLC | Larkspur Freight Management | 2660.5 | 2660.5 | Written off | LR-25-01 | Fraud, missed |   |   |   |   |
| PM-120059 | 2025-02-17 | Shoshoni Line Haul LLC | Big Sandy Pipe &amp; Equipment | 3000 |   | Declined |   | Declined, held | R2;R3 | Debtor file | H2 | Same load and number already submitted (PM-119185, submitted Jan 27 for \$3,000.00). |
| PM-120085 | 2025-02-18 | Chugwater Hauling Inc | Granger Feed &amp; Seed | 3251.12 |   | Declined |   | Declined, held | R2;R4 | Debtor file | H2 | Same load and number already submitted (PM-119917, submitted Feb 14 for \$3,251.12). |
| PM-120090 | 2025-02-18 | Hat Six Trucking LLC | Westbrook Building Products | 1800 | 1800 | Written off | LR-25-01 | Fraud, missed; exposed by a later load | R3 | Rate con |   |   |
| PM-120114 | 2025-02-18 | Hat Six Trucking LLC | Granger Feed &amp; Seed | 1850 | 1850 | Written off | LR-25-01 | Fraud, held |   |   | H5 | Truck 402 was also on PM-120090 (Rock Springs WY to Amarillo TX) at the same time. |
| PM-120122 | 2025-02-18 | Hat Six Trucking LLC | Union Draw Logistics | 1050 | 1050 | Written off | LR-25-01 | Fraud, held |   |   | H5 | Truck 401 was also on PM-120071 (Salina KS to Omaha NE) at the same time. |
| PM-120364 | 2025-02-25 | Vedauwoo Express LLC | Osage Plains Logistics | 925 |   | Declined |   | Declined, held | R2 | Broker portal | H2 | Same load and number already submitted (PM-119880, submitted Feb 13 for \$925.00). |
| PM-120382 | 2025-02-25 | Hat Six Trucking LLC | Westbrook Building Products | 1855.25 | 1855.25 | Written off | LR-25-01 | Fraud, missed; exposed by a later load |   |   |   |   |
| PM-120407 | 2025-02-25 | Hat Six Trucking LLC | Wagon Trace Transportation Services | 850 |   | Paid |   | Good, held |   |   | H5 | Truck 402 was also on PM-120382 (Lincoln NE to Detroit MI) at the same time. |
| PM-120922 | 2025-03-10 | Little Laramie Haulers LLC | Redstone Freight Partners | 2171.25 | 2171.25 | Written off | LR-25-03 | Fraud, held |   |   | H2 | Same load billed before under a different-looking number (PM-120190, submitted Feb 21 for \$2,171.25). The load number was RFP705376 then and is 705376-2 now. |
| PM-120924 | 2025-03-10 | Little Laramie Haulers LLC | Granger Feed &amp; Seed | 1150 | 1150 | Written off | LR-25-03 | Fraud, held |   |   | H2 | Same load billed before under a different-looking number (PM-120500, submitted Feb 28 for \$1,150.00). The load number was GFS-258919 then and is 258919R now. |
| PM-120930 | 2025-03-10 | Little Laramie Haulers LLC | Prairie Gold Milling | 1229.4 | 1229.4 | Written off | LR-25-03 | Fraud, held |   |   | H2 | Same load billed before under a different-looking number (PM-120667, submitted Mar 4 for \$1,229.40). The load number was PGM-660039 then and is LD 660039 now. |
| PM-120931 | 2025-03-10 | Little Laramie Haulers LLC | Prairie Gold Milling | 959.88 | 959.88 | Written off | LR-25-03 | Fraud, held |   |   | H2 | Same load billed before under a different-looking number (PM-120389, submitted Feb 25 for \$959.88). The load number was PGM-659719 then and is 659719-2 now. |
| PM-121055 | 2025-03-14 | Lander Bench Transport LLC | Anvil Rock Cement | 3331 | 1481 | Short-paid | LR-25-02 | Fraud, held |   |   | H7 | Billed \$3,331.00 for 774 miles. Loads like it usually run about \$1,650. |
| PM-121219 | 2025-03-18 | Oregon Trail Motor Lines LLC | Continental Divide Foods | 1250 |   | Declined |   | Declined, on list | R5 | Debtor file | V2 | New client, onboarded Mar 10. |
| PM-121351 | 2025-03-21 | Lander Bench Transport LLC | Pinnacle Lane Brokerage | 4875 | 3475 | Short-paid | LR-25-02 | Fraud, held | R4 | Rate con | H7 | Billed \$4,875.00 for 661 miles. Loads like it usually run about \$1,510. |
| PM-121363 | 2025-03-21 | Lander Bench Transport LLC | Tamarack Forest Products | 2725 | 1370.12 | Short-paid | LR-25-02 | Fraud, held | R4 | Rate con | H7 | Billed \$2,725.00 for 451 miles. Loads like it usually run about \$1,060. |
| PM-121413 | 2025-03-21 | Lander Bench Transport LLC | High Desert Beverage Distributing | 2300 | 1100 | Short-paid | LR-25-02 | Fraud, held | R3 | Rate con | H7 | Billed \$2,300.00 for 500 miles. Loads like it usually run about \$1,150. |
| PM-121481 | 2025-03-24 | Little Laramie Haulers LLC | Granger Feed &amp; Seed | 1513.25 | 1513.25 | Written off | LR-25-03 | Fraud, held |   |   | H2 | Same load billed before under a different-looking number (PM-121116, submitted Mar 14 for \$1,513.25). The load number was GFS-259684 then and is LD 259684 now. |
| PM-121602 | 2025-03-28 | Lander Bench Transport LLC | Redstone Freight Partners | 2899 | 1324 | Short-paid | LR-25-02 | Fraud, held |   |   | H7 | Billed \$2,899.00 for 778 miles. Loads like it usually run about \$1,660. |
| PM-121614 | 2025-03-28 | Lander Bench Transport LLC | Summit Harbor Logistics | 3625 | 1783.5 | Short-paid | LR-25-02 | Fraud, held | R4 | Rate con | H7 | Billed \$3,625.00 for 669 miles. Loads like it usually run about \$1,480. |
| PM-121633 | 2025-03-28 | Lander Bench Transport LLC | Anvil Rock Cement | 4925 | 2925 | Short-paid | LR-25-02 | Fraud, held |   |   | H7 | Billed \$4,925.00 for 1,043 miles. Loads like it usually run about \$2,090. |
| PM-121659 | 2025-03-28 | Lander Bench Transport LLC | Summit Harbor Logistics | 4852 | 2302 | Short-paid | LR-25-02 | Fraud, held | R4 | Rate con | H7 | Billed \$4,852.00 for 970 miles. Loads like it usually run about \$2,090. |
| PM-121838 | 2025-04-01 | Little Laramie Haulers LLC | Prairie Gold Milling | 2125 | 2125 | Written off | LR-25-03 | Fraud, held |   |   | H2 | Same load billed before under a different-looking number (PM-121383, submitted Mar 21 for \$2,125.00). The load number was PGM-659744 then and is 659 744 now. |
| PM-121842 | 2025-04-02 | Little Snake Transport LLC | Meridian West Logistics | 3075 | 3075 | Written off | LR-25-04 | Fraud, held |   |   | H4 | 1,227 miles with one driver in 23 hours. With required rest it takes at least 30. |
| PM-121991 | 2025-04-04 | Little Snake Transport LLC | Halvorsen Transport Solutions | 485.88 | 485.88 | Written off | LR-25-04 | Fraud, held |   |   | H3 | Sent to us Apr 4 13:25, but the POD says delivered Apr 5 12:36 in Lincoln NE. It could not have been delivered yet. |
| PM-122096 | 2025-04-08 | Little Laramie Haulers LLC | Bridger Valley Freight | 1219.5 | 1219.5 | Written off | LR-25-03 | Fraud, held |   |   | H2 | Same load billed before under a different-looking number (PM-121827, submitted Apr 1 for \$1,219.50). The load number was 299056 then and is LD 299056 now. |
| PM-122204 | 2025-04-11 | Little Snake Transport LLC | Cottonwood 3PL | 2700 | 2700 | Written off | LR-25-04 | Fraud, held | R3 | Rate con | H3 | Sent to us Apr 11 09:38, but the POD says delivered Apr 13 06:25 in Casper WY. It could not have been delivered yet. |
| PM-122342 | 2025-04-14 | Little Snake Transport LLC | Cottonwood 3PL | 2075 | 2075 | Written off | LR-25-04 | Fraud, held |   |   | H3 | Sent to us Apr 14 09:24, but the POD says delivered Apr 16 08:12 in Grand Island NE. It could not have been delivered yet. |
| PM-122433 | 2025-04-17 | Little Snake Transport LLC | Granger Feed &amp; Seed | 2850 | 2850 | Written off | LR-25-04 | Fraud, held |   |   | H4 | 1,106 miles with one driver in 21 hours. With required rest it takes at least 28. |
| PM-122475 | 2025-04-18 | Little Snake Transport LLC | Summit Harbor Logistics | 1149.25 | 1149.25 | Written off | LR-25-04 | Fraud, held |   |   | H3 | Sent to us Apr 18 08:13, but the POD says delivered Apr 21 15:40 in Reno NV. It could not have been delivered yet. |
| PM-122573 | 2025-04-21 | Popo Agie Freight LLC | Cottonwood 3PL | 1300 |   | Declined |   | Declined, held | R2;R3 | Debtor file | H2 | Same load and number already submitted (PM-122239, submitted Apr 11 for \$1,300.00). |
| PM-122585 | 2025-04-21 | Little Snake Transport LLC | Halvorsen Transport Solutions | 2599.5 | 2599.5 | Written off | LR-25-04 | Fraud, held |   |   | H4 | 1,068 miles with one driver in 20 hours. With required rest it takes at least 28. |
| PM-122703 | 2025-04-23 | Little Laramie Haulers LLC | Redstone Freight Partners | 1400 | 1400 | Written off | LR-25-03 | Fraud, held |   |   | H2 | Same load billed before under a different-looking number (PM-122401, submitted Apr 15 for \$1,400.00). The load number was RFP705545 then and is 705545-2 now. |
| PM-122705 | 2025-04-23 | Happy Jack Freight LLC | Sandhills Produce Company | 1500 |   | Declined |   | Declined, held | R2;R3 | Debtor file | H2 | Same load and number already submitted (PM-122198, submitted Apr 11 for \$1,500.00). |
| PM-122751 | 2025-04-25 | Little Laramie Haulers LLC | Redstone Freight Partners | 2175 | 2175 | Written off | LR-25-03 | Fraud, held |   |   | H2 | Same load billed before under a different-looking number (PM-122472, submitted Apr 18 for \$2,175.00). The load number was RFP705136 then and is 705136-2 now. |
| PM-123243 | 2025-05-06 | Oregon Trail Motor Lines LLC | Stateline Cold Storage | 2866.5 | 2866.5 | Written off | LR-25-05 | Fraud, held |   |   | H6 | 3 different trucks in 14 days; we have 2 on file. |

… (411 more rows in the original file)

**Sheet: Chase detail**

| Invoices behind the "Act now" tab |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All were bought. The first column is the line on "Act now". Where two loads conflict, check both; the other load is shown on the right. |   |   |   |   |   |   |   |   |   |   |   |   |
| A version 1 result of "Verified" through "Rate con" should not be relied on. |   |   |   |   |   |   |   |   |   |   |   |   |
| Act now # | Client ID | Client | Invoice | Debtor | Submitted | Amount | Status | What is wrong | Conflicts with | Its status | Its amount | Version 1 contact |
| 1 | C1056 | Baggs Valley Carriers LLC | PM-139466 | Overland Crossroads Freight | 2026-06-10 | 250 | Open | Paid to x8011, account changed by email |   |   |   | None |
| 1 | C1056 | Baggs Valley Carriers LLC | PM-139525 | Overland Crossroads Freight | 2026-06-12 | 2000 | Open | Paid to x8011, account changed by email |   |   |   | Rate con |
| 1 | C1056 | Baggs Valley Carriers LLC | PM-139544 | Union Draw Logistics | 2026-06-12 | 2292.4 | Open | Paid to x8011, account changed by email |   |   |   | None |
| 1 | C1056 | Baggs Valley Carriers LLC | PM-139572 | Union Draw Logistics | 2026-06-12 | 679.25 | Open | Paid to x8011, account changed by email |   |   |   | None |
| 1 | C1056 | Baggs Valley Carriers LLC | PM-139589 | Union Draw Logistics | 2026-06-12 | 628.5 | Open | Paid to x8011, account changed by email |   |   |   | None |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139399 | Keel Mountain Logistics | 2026-06-09 | 2150 | Open | More trucks than on file |   |   |   | None |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139404 | Copper Ridge Logistics | 2026-06-09 | 2000 | Open | More trucks than on file |   |   |   | Rate con |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139409 | Copper Ridge Logistics | 2026-06-09 | 1150 | Open | Truck conflict and too many trucks | PM-139399 | Open | 2150 | None |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139412 | Great Basin Truck Brokers | 2026-06-09 | 2829 | Open | Truck conflict and too many trucks | PM-139404 | Open | 2000 | None |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139416 | Great Basin Truck Brokers | 2026-06-09 | 1500 | Open | More trucks than on file |   |   |   | Rate con |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139425 | Continental Divide Foods | 2026-06-09 | 1550 | Open | Truck conflict and too many trucks | PM-139412 | Open | 2829 | None |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139438 | Copper Ridge Logistics | 2026-06-09 | 2706.5 | Open | More trucks than on file |   |   |   | None |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139443 | Twin Buttes Brokerage | 2026-06-09 | 2028 | Open | Truck conflict and too many trucks | PM-139416 | Open | 1500 | None |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139444 | Great Basin Truck Brokers | 2026-06-09 | 1075 | Open | More trucks than on file |   |   |   | None |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139448 | Clearfork Brokerage | 2026-06-09 | 3100 | Open | More trucks than on file |   |   |   | Rate con |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139552 | Great Basin Truck Brokers | 2026-06-12 | 3360 | Open | More trucks than on file |   |   |   | None |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139570 | Continental Divide Foods | 2026-06-12 | 1900 | Open | More trucks than on file |   |   |   | Rate con |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139581 | Clearfork Brokerage | 2026-06-12 | 2250 | Open | Truck conflict and too many trucks | PM-139409 | Open | 1150 | None |
| 2 | C1434 | Deer Creek Carriers LLC | PM-139590 | Continental Divide Foods | 2026-06-12 | 1625 | Open | Truck conflict and too many trucks | PM-139570 | Open | 1900 | None |
| 3 | C1175 | La Prele Freight LLC | PM-137680 | Riverbend Packaging | 2026-04-24 | 1811 | Paid | Truck on two loads at once | PM-137620 | Open | 902 | None |
| 3 | C1175 | La Prele Freight LLC | PM-138273 | Bridger Valley Freight | 2026-05-11 | 900 | Open | Truck on two loads at once | PM-138271 | Paid | 1300 | None |
| 3 | C1175 | La Prele Freight LLC | PM-138566 | Riverbend Packaging | 2026-05-18 | 1150 | Open | Truck on two loads at once | PM-138557 | Open | 1550 | None |
| 3 | C1175 | La Prele Freight LLC | PM-138806 | Meridian West Logistics | 2026-05-26 | 1800 | Open | Truck on two loads at once | PM-138743 | Open | 609.88 | None |
| 3 | C1175 | La Prele Freight LLC | PM-138837 | Twin Buttes Brokerage | 2026-05-26 | 689.88 | Open | Truck on two loads at once | PM-138806 | Open | 1800 | None |
| 3 | C1175 | La Prele Freight LLC | PM-138849 | Meridian West Logistics | 2026-05-26 | 1600 | Open | Truck on two loads at once | PM-138848 | Open | 1755.5 | None |
| 3 | C1175 | La Prele Freight LLC | PM-138854 | Riverbend Packaging | 2026-05-26 | 1824 | Open | Truck on two loads at once | PM-138849 | Open | 1600 | None |
| 3 | C1175 | La Prele Freight LLC | PM-138937 | Lodgepole Supply Chain | 2026-05-27 | 1250 | Open | Truck on two loads at once | PM-138913 | Open | 722.5 | None |
| 3 | C1175 | La Prele Freight LLC | PM-139118 | Big Sandy Pipe &amp; Equipment | 2026-06-01 | 1425 | Open | Truck on two loads at once | PM-139066 | Open | 1950 | None |
| 3 | C1175 | La Prele Freight LLC | PM-139130 | Big Sandy Pipe &amp; Equipment | 2026-06-02 | 1481.5 | Open | Truck on two loads at once | PM-139124 | Open | 750 | None |
| 3 | C1175 | La Prele Freight LLC | PM-139143 | Meridian West Logistics | 2026-06-02 | 1250 | Open | Truck on two loads at once | PM-139138 | Open | 1300 | None |
| 3 | C1175 | La Prele Freight LLC | PM-139174 | Continental Divide Foods | 2026-06-03 | 800 | Open | Truck on two loads at once | PM-139138 | Open | 1300 | None |
| 3 | C1175 | La Prele Freight LLC | PM-139200 | Riverbend Packaging | 2026-06-04 | 2265.5 | Open | Truck on two loads at once | PM-139130 | Open | 1481.5 | None |
| 3 | C1175 | La Prele Freight LLC | PM-139217 | Continental Divide Foods | 2026-06-04 | 450 | Open | Truck on two loads at once | PM-139211 | Open | 718 | None |
| 3 | C1175 | La Prele Freight LLC | PM-139265 | Big Sandy Pipe &amp; Equipment | 2026-06-05 | 800 | Open | Truck on two loads at once | PM-139211 | Open | 718 | None |
| 3 | C1175 | La Prele Freight LLC | PM-139383 | Continental Divide Foods | 2026-06-08 | 1550 | Open | Truck on two loads at once | PM-139341 | Open | 1000 | None |
| 3 | C1175 | La Prele Freight LLC | PM-139475 | Continental Divide Foods | 2026-06-10 | 1750 | Open | Truck on two loads at once | PM-139429 | Open | 744.25 | None |
| 3 | C1175 | La Prele Freight LLC | PM-139492 | Continental Divide Foods | 2026-06-11 | 1108 | Open | Truck on two loads at once | PM-139491 | Open | 1397.12 | None |
| 3 | C1175 | La Prele Freight LLC | PM-139519 | Pinnacle Lane Brokerage | 2026-06-11 | 925 | Open | Truck on two loads at once | PM-139492 | Open | 1108 | None |
| 4 | C1385 | Medicine Wheel Carriers LLC | PM-136291 | Osage Plains Logistics | 2026-03-20 | 1700 | Open | Billed before delivery |   |   |   | Rate con |
| 4 | C1385 | Medicine Wheel Carriers LLC | PM-136672 | Pinnacle Lane Brokerage | 2026-03-30 | 3050 | Open | Drive time not possible |   |   |   | None |
| 4 | C1385 | Medicine Wheel Carriers LLC | PM-136988 | Osage Plains Logistics | 2026-04-07 | 1350 | Open | Billed before delivery |   |   |   | None |
| 4 | C1385 | Medicine Wheel Carriers LLC | PM-137328 | Continental Divide Foods | 2026-04-17 | 2676.5 | Open | Drive time not possible |   |   |   | None |
| 4 | C1385 | Medicine Wheel Carriers LLC | PM-137511 | Great Basin Truck Brokers | 2026-04-20 | 3800 | Open | Drive time not possible |   |   |   | Rate con |
| 4 | C1385 | Medicine Wheel Carriers LLC | PM-137927 | Continental Divide Foods | 2026-05-01 | 1620.5 | Open | Billed before delivery |   |   |   | None |
| 4 | C1385 | Medicine Wheel Carriers LLC | PM-139460 | High Desert Beverage Distributing | 2026-06-10 | 3134.12 | Open | Drive time not possible |   |   |   | None |
| 4 | C1385 | Medicine Wheel Carriers LLC | PM-139488 | Twin Buttes Brokerage | 2026-06-11 | 3530.5 | Open | Drive time not possible |   |   |   | None |
| 4 | C1385 | Medicine Wheel Carriers LLC | PM-139534 | Twin Buttes Brokerage | 2026-06-12 | 1349.25 | Open | Truck could not reach this load | PM-139488 | Open | 3530.5 | None |
| 5 | C1168 | Torrington Prairie Lines LLC | PM-139394 | Northline Load Services | 2026-06-08 | 3507.88 | Open | Second bill for the same load | PM-138679 | Open | 3507.88 | None |
| 5 | C1168 | Torrington Prairie Lines LLC | PM-139467 | Pinnacle Lane Brokerage | 2026-06-10 | 1415.12 | Open | Second bill for the same load | PM-138950 | Open | 1415.12 | None |
| 6 | C1112 | Lusk Station Trucking LLC | PM-137128 | Clearfork Brokerage | 2026-04-10 | 1350 | Open | Second bill for the same load | PM-136859 | Paid | 1350 | None |
| 6 | C1112 | Lusk Station Trucking LLC | PM-138132 | Clearfork Brokerage | 2026-05-07 | 2017 | Open | Second bill for the same load | PM-137934 | Paid | 2017 | None |
| 6 | C1112 | Lusk Station Trucking LLC | PM-138189 | Big Sandy Pipe &amp; Equipment | 2026-05-08 | 1850 | Open | Second bill for the same load | PM-137806 | Paid | 1850 | None |
| 6 | C1112 | Lusk Station Trucking LLC | PM-138194 | Bridger Valley Freight | 2026-05-08 | 2650 | Open | Second bill for the same load | PM-137631 | Paid | 2650 | None |
| 7 | C1294 | Rawhide Butte Transport LLC | PM-135825 | Fairway Dispatch &amp; Brokerage | 2026-03-09 | 3150 | Open | Second bill for the same load (LR-26-11) | PM-135349 | Paid | 3150 | None |
| 7 | C1294 | Rawhide Butte Transport LLC | PM-135862 | Stateline Cold Storage | 2026-03-09 | 3045.25 | Open | Second bill for the same load (LR-26-11) | PM-135303 | Paid | 3045.25 | None |
| 7 | C1294 | Rawhide Butte Transport LLC | PM-135864 | Fairway Dispatch &amp; Brokerage | 2026-03-09 | 1625 | Open | Second bill for the same load (LR-26-11) | PM-135280 | Paid | 1625 | None |

… (7 more rows in the original file)

**Sheet: Over \$5,000**

| Invoices of \$5,000 or more not verified with the debtor, January 1 to June 12, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Bank agreement 5.2(a) took effect January 1 and requires every one to be verified within five business days of purchase. Section 5.8 lets the bank make us buy back its interest in any that were not, less collections. |   |   |   |   |   |   |   |   |
| Whether a contact taken from the rate confirmation counts is a question for the bank or our attorney. 5.5 requires us to show where each contact came from. |   |   |   |   |   |   |   |   |
| Invoice | Client | Debtor | Bought | Amount | Status | Contact used | Verify by | What to do |
| PM-133197 | Battle Mountain Trucking LLC | Larkspur Freight Management | 2026-01-02 | 6100 | Paid | None | 2026-01-09 | Paid in full; keep proof of payment |
| PM-133266 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-01-02 | 6100 | Paid | None | 2026-01-09 | Paid in full; keep proof of payment |
| PM-133278 | Battle Mountain Trucking LLC | Osage Plains Logistics | 2026-01-02 | 8050 | Paid | None | 2026-01-09 | Paid in full; keep proof of payment |
| PM-133280 | Battle Mountain Trucking LLC | Osage Plains Logistics | 2026-01-02 | 5200 | Paid | None | 2026-01-09 | Paid in full; keep proof of payment |
| PM-133792 | Battle Mountain Trucking LLC | Osage Plains Logistics | 2026-01-16 | 7139.12 | Paid | None | 2026-01-23 | Paid in full; keep proof of payment |
| PM-134577 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-02-06 | 7506 | Paid | None | 2026-02-13 | Paid in full; keep proof of payment |
| PM-134615 | Battle Mountain Trucking LLC | Meridian West Logistics | 2026-02-06 | 5750 | Paid | None | 2026-02-13 | Paid in full; keep proof of payment |
| PM-134839 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-02-13 | 5631.25 | Paid | None | 2026-02-20 | Paid in full; keep proof of payment |
| PM-134901 | Battle Mountain Trucking LLC | Riverbend Packaging | 2026-02-13 | 5000 | Paid | None | 2026-02-20 | Paid in full; keep proof of payment |
| PM-134914 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-02-13 | 5275 | Paid | None | 2026-02-20 | Paid in full; keep proof of payment |
| PM-134937 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-02-13 | 5661 | Paid | None | 2026-02-20 | Paid in full; keep proof of payment |
| PM-135135 | Battle Mountain Trucking LLC | Fairway Dispatch &amp; Brokerage | 2026-02-20 | 6468.88 | Paid | None | 2026-02-27 | Paid in full; keep proof of payment |
| PM-135156 | Battle Mountain Trucking LLC | Larkspur Freight Management | 2026-02-20 | 7021.5 | Paid | None | 2026-02-27 | Paid in full; keep proof of payment |
| PM-135209 | Battle Mountain Trucking LLC | Riverbend Packaging | 2026-02-20 | 6750 | Paid | None | 2026-02-27 | Paid in full; keep proof of payment |
| PM-135468 | Battle Mountain Trucking LLC | Osage Plains Logistics | 2026-02-27 | 5400 | Paid | None | 2026-03-06 | Paid in full; keep proof of payment |
| PM-135703 | Battle Mountain Trucking LLC | Meridian West Logistics | 2026-03-06 | 5285 | Paid | None | 2026-03-13 | Paid in full; keep proof of payment |
| PM-135975 | Battle Mountain Trucking LLC | Osage Plains Logistics | 2026-03-13 | 5736.5 | Paid | None | 2026-03-20 | Paid in full; keep proof of payment |
| PM-135976 | Battle Mountain Trucking LLC | Fairway Dispatch &amp; Brokerage | 2026-03-13 | 5725 | Paid | None | 2026-03-20 | Paid in full; keep proof of payment |
| PM-136023 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-03-13 | 6450 | Paid | None | 2026-03-20 | Paid in full; keep proof of payment |
| PM-136032 | Battle Mountain Trucking LLC | Meridian West Logistics | 2026-03-13 | 8823.25 | Paid | None | 2026-03-20 | Paid in full; keep proof of payment |
| PM-136311 | Battle Mountain Trucking LLC | Riverbend Packaging | 2026-03-20 | 5114.5 | Paid | None | 2026-03-27 | Paid in full; keep proof of payment |
| PM-136345 | Battle Mountain Trucking LLC | Fairway Dispatch &amp; Brokerage | 2026-03-20 | 8011.4 | Paid | None | 2026-03-27 | Paid in full; keep proof of payment |
| PM-136536 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-03-27 | 5346.25 | Paid | None | 2026-04-03 | Paid in full; keep proof of payment |
| PM-136590 | Battle Mountain Trucking LLC | Fairway Dispatch &amp; Brokerage | 2026-03-27 | 5224.12 | Paid | None | 2026-04-03 | Paid in full; keep proof of payment |
| PM-136794 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-04-03 | 5381.88 | Paid | None | 2026-04-10 | Paid in full; keep proof of payment |
| PM-136854 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-04-03 | 6450 | Paid | None | 2026-04-10 | Paid in full; keep proof of payment |
| PM-136856 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-04-03 | 7575 | Paid | None | 2026-04-10 | Paid in full; keep proof of payment |
| PM-137070 | Battle Mountain Trucking LLC | Larkspur Freight Management | 2026-04-10 | 6100 | Paid | None | 2026-04-17 | Paid in full; keep proof of payment |
| PM-137080 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-04-10 | 6004 | Paid | None | 2026-04-17 | Paid in full; keep proof of payment |
| PM-137123 | Battle Mountain Trucking LLC | Meridian West Logistics | 2026-04-10 | 5833 | Paid | None | 2026-04-17 | Paid in full; keep proof of payment |
| PM-137346 | Battle Mountain Trucking LLC | Riverbend Packaging | 2026-04-17 | 5850 | Paid | None | 2026-04-24 | Paid in full; keep proof of payment |
| PM-137420 | Battle Mountain Trucking LLC | Fairway Dispatch &amp; Brokerage | 2026-04-17 | 5083.88 | Paid | None | 2026-04-24 | Paid in full; keep proof of payment |
| PM-137423 | Hawk Springs Transport LLC | Bluestem Brokerage Group | 2026-04-17 | 5100 | Paid | None | 2026-04-24 | Paid in full; keep proof of payment |
| PM-137634 | Battle Mountain Trucking LLC | Riverbend Packaging | 2026-04-24 | 5900 | Paid | None | 2026-05-01 | Paid in full; keep proof of payment |
| PM-137666 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-04-24 | 6050 | Paid | None | 2026-05-01 | Paid in full; keep proof of payment |
| PM-137670 | Battle Mountain Trucking LLC | Meridian West Logistics | 2026-04-24 | 6000 | Paid | None | 2026-05-01 | Paid in full; keep proof of payment |
| PM-137940 | Battle Mountain Trucking LLC | Meridian West Logistics | 2026-05-01 | 5350.5 | Paid | None | 2026-05-08 | Paid in full; keep proof of payment |
| PM-137947 | Battle Mountain Trucking LLC | Osage Plains Logistics | 2026-05-01 | 5650 | Paid | None | 2026-05-08 | Paid in full; keep proof of payment |
| PM-138445 | Battle Mountain Trucking LLC | Larkspur Freight Management | 2026-05-15 | 6550 | Open | None | 2026-05-22 | Verify now and log it as late |
| PM-138449 | Battle Mountain Trucking LLC | Fairway Dispatch &amp; Brokerage | 2026-05-15 | 5961.4 | Open | None | 2026-05-22 | Verify now and log it as late |
| PM-138459 | Battle Mountain Trucking LLC | Osage Plains Logistics | 2026-05-15 | 5250 | Paid | None | 2026-05-22 | Paid in full; keep proof of payment |
| PM-138492 | Battle Mountain Trucking LLC | Fairway Dispatch &amp; Brokerage | 2026-05-15 | 5562 | Open | None | 2026-05-22 | Verify now and log it as late |
| PM-138722 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-05-22 | 5175.12 | Open | None | 2026-05-29 | Verify now and log it as late |
| PM-138994 | Battle Mountain Trucking LLC | Riverbend Packaging | 2026-05-29 | 6800 | Open | None | 2026-06-05 | Verify now and log it as late |
| PM-139038 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-05-29 | 5411.4 | Open | None | 2026-06-05 | Verify now and log it as late |
| PM-139055 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-05-29 | 7250 | Open | None | 2026-06-05 | Verify now and log it as late |
| PM-139277 | Battle Mountain Trucking LLC | Osage Plains Logistics | 2026-06-05 | 6324.12 | Open | None | 2026-06-12 | Verify now and log it as late |
| PM-139280 | Battle Mountain Trucking LLC | Riverbend Packaging | 2026-06-05 | 5825 | Open | None | 2026-06-12 | Verify now and log it as late |
| PM-139281 | Battle Mountain Trucking LLC | Meridian West Logistics | 2026-06-05 | 8234 | Open | None | 2026-06-12 | Verify now and log it as late |
| PM-139576 | Battle Mountain Trucking LLC | Fairway Dispatch &amp; Brokerage | 2026-06-12 | 7968.4 | Open | None | 2026-06-19 | Verify with the debtor by the date shown |
| PM-139614 | Battle Mountain Trucking LLC | Overland Crossroads Freight | 2026-06-12 | 7186.4 | Open | None | 2026-06-19 | Verify with the debtor by the date shown |
| PM-133276 | Chugwater Hauling Inc | Granger Feed &amp; Seed | 2026-01-02 | 6550 | Paid | Rate con | 2026-01-09 | Paid in full; keep proof of payment |
| PM-133519 | Sherman Summit Trucking Inc | Halvorsen Transport Solutions | 2026-01-09 | 5244.25 | Written off | Rate con | 2026-01-16 | Broker insolvency loss |
| PM-133632 | Sherman Summit Trucking Inc | Meridian West Logistics | 2026-01-12 | 5500 | Paid | Rate con | 2026-01-19 | Paid in full; keep proof of payment |
| PM-133829 | Chugwater Hauling Inc | Keel Mountain Logistics | 2026-01-16 | 5771.12 | Paid | Rate con | 2026-01-23 | Paid in full; keep proof of payment |
| PM-133926 | Sherman Summit Trucking Inc | Big Sandy Pipe &amp; Equipment | 2026-01-19 | 8550 | Paid | Rate con | 2026-01-26 | Paid in full; keep proof of payment |

… (18 more rows in the original file)

**Sheet: Rules**

| Written screening procedure, version 2 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| For the bank file (agreement 5.6: each rule, its threshold, and the date and reason for any change). All changes take effect June 22, 2026. Until then version 1, last changed September 16, 2024, applies. |   |   |   |   |   |   |   |   |
| HOLD means no funding until the debtor or owner answers, up to two business days under the client agreements. VERIFY means fund as usual and verify within five business days. No client or debtor is excluded. |   |   |   |   |   |   |   |   |
| Code | Name | What trips it | Threshold | Version 1 rule | Why it changed | Fraud invoices caught | Good invoices tripped | Action |
| H1 | Bank account | Client's bank account was changed on an emailed request and no call-back to the owner is recorded. | 14 days from the change, or until a call-back or visit is logged | None | Both third-party frauds (Egbert, Horse Creek) were an emailed phone change followed a day later by an emailed bank change. | 19 | 88 | HOLD |
| H2 | Same load | Same broker and same load number, digits only, billed before by any client; or invoice number already used; or an accessorial that matches no load. | Any match since January 2, 2025 | R2 | R2 compared the client's invoice number. Every double billing in the register used a new invoice number and a disguised load number. | 27 | 4 | HOLD |
| H3 | Not delivered | Submitted before the delivery time on the POD, after converting both to Cheyenne time. | More than 1 hour early | None | Goshen Hole and Little Snake billed loads as much as 80 hours before delivery. | 10 | 0 | HOLD |
| H4 | Drive time | A solo driver could not have covered the miles in the time shown. | 60 mph, 10 hours' rest after each 11 driving, less 2 hours' allowance | None | Poudre Canyon and others billed 1,000 to 1,400 mile solo runs in under 27 hours. | 14 | 0 | HOLD |
| H5 | Truck | One truck on two full loads at once, or too far from its last delivery to make the next pickup. Partial loads are left out. | 65 mph between loads, less 1 hour's allowance | None | The largest cases (Big Piney, Fort Bridger) billed loads on trucks that were elsewhere. | 51 | 33 | HOLD |
| H6 | Fleet | More different truck numbers used than trucks on file. | 14 days | R5 in part | Oregon Trail and Granite Springs went from two trucks to five, 57 and 77 days after onboarding. Growth recorded with an insurance certificate does not trip it. | 39 | 33 | HOLD |
| H7 | Rate | Amount well over the usual for that distance, trailer and service. | 1.5 times usual and \$750 over; usual is the middle of the 40 closest past loads | R4 | A flat \$5 a mile flagged mostly short hauls and missed long runs at twice the going rate. | 24 | 17 | HOLD |
| V1 | \$5,000 | Face amount at or above the line. Includes Preferred. | \$5,000.00 | R1 | Bank agreement 5.2(a) and 5.4. Version 1 skipped Preferred. |   |   | VERIFY |
| V2 | New client | Recently onboarded. Worked after holds and V1 while time lasts. | First 45 days | R5 | Unchanged threshold. Found 8 of the 38 bad submissions. |   |   | VERIFY |
| V3 | Sample | Random draw from everything not already listed. Includes Preferred. | Until 12% of the month is verified | None | Bank agreement 5.2(b) needs 10% a month. Also the only defense against fraud with clean paperwork. |   |   | VERIFY |
| - | Round amount | Dropped. | Was: multiple of \$100 | R3 | 3,667 alerts to June 5. Round amounts are less common on fraud invoices than on good ones. |   |   |   |
| - | Preferred skip | Dropped. | Was: all rules skipped | All | Bank agreement 5.4 allows no exclusion. 85 fraud invoices came from accounts that were Preferred at the time. |   |   |   |
| - | Contact source | Only the debtor's portal or the number in our debtor file counts as verified. | Was: any contact | All | 3,265 checks through rate confirmation contacts found nothing and cleared 38 fraud invoices. |   |   |   |
| Working order: H1; then H2 to H6, strongest first; then H7, V1, V2, V3. Larger amounts first within a group. |   |   |   |   |   |   |   |   |
| Daily time: 180 minutes Monday to Thursday, 120 Friday. A check is 14 minutes by portal, 23 by phone, 4 in our file. At most about three loads are checked per client per day; the client's other flagged invoices wait on those answers. |   |   |   |   |   |   |   |   |
| Fraud invoices caught by more than one rule are counted under each. Good invoices are those bought and paid in full. |   |   |   |   |   |   |   |   |
| Known gaps: a believable load on an idle truck; a debtor employee who confirms false loads; a load marked Partial to avoid the truck check. The random sample is the backstop. |   |   |   |   |   |   |   |   |
