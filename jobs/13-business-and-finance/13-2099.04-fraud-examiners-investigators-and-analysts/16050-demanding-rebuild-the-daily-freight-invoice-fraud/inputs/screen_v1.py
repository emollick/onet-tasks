#!/usr/bin/env python3
"""
screen_v1.py - Pole Mountain Freight Funding daily invoice screen
Last changed 2024-09-16

Run from the folder the exports are in:
    python screen_v1.py submissions_2026-06-08_to_06-12.csv
Writes alerts_<name of the input file>.csv. Needs pandas.

FILES
  invoices_purchased.csv    every invoice bought 2025-01-02 to 2026-06-05, payment status as of 2026-06-12
  submissions_declined.csv  submissions not bought, same period
  submissions_*.csv         new submissions to be screened, same layout as invoices_purchased
  client_master.csv         one row per client, as it stands tonight
  client_changes.csv        every edit to a client record since 2025-01-01
  debtor_master.csv         who we collect from (brokers and shippers), as it stands tonight
  alert_log.csv             each alert this screen raised and what the desk did with it

FIELDS
  invoice_id      ours, given at submission       client_inv_no  the carrier's own number
  load_ref        broker or shipper load number   inv_type       LH line haul, ACC accessorial billed separately
  service         Solo, Team, or Partial (shares the trailer with other freight)
  miles           from the rate confirmation      truck_no       as written on the bill of lading
  pickup_at       out time at the shipper, as written on the bill of lading
  delivered_at    in time at the receiver, as written on the signed POD
  submitted_at    portal time stamp, Cheyenne     amount         face amount of the invoice
"""
import os
import sys
import pandas as pd

BIG = 5000          # R1 face amount at or over
ROUND_TO = 100      # R3 face amount a whole multiple of
RATE_PER_MILE = 5   # R4 amount / miles over
NEW_DAYS = 45       # R5 days since onboarding under
SKIP_PREFERRED = True

TEXT = {"client_inv_no": str, "load_ref": str, "truck_no": str}


def screen(new, past, clients):
    c = clients.set_index("client_id")
    seen = set(zip(past.client_id, past.client_inv_no))
    out = []
    for r in new.sort_values(["submitted_at", "invoice_id"]).itertuples():
        key = (r.client_id, r.client_inv_no)
        hits = []
        if r.amount >= BIG:
            hits.append("R1")
        if key in seen:
            hits.append("R2")
        if r.amount % ROUND_TO == 0:
            hits.append("R3")
        if r.amount / r.miles > RATE_PER_MILE:
            hits.append("R4")
        age = pd.Timestamp(r.submitted_at).normalize() - pd.Timestamp(c.onboarded[r.client_id])
        if age.days < NEW_DAYS:
            hits.append("R5")
        seen.add(key)
        if SKIP_PREFERRED and c.preferred[r.client_id] == "Y":
            continue
        if hits:
            out.append({"invoice_id": r.invoice_id, "client_id": r.client_id,
                        "submitted_at": r.submitted_at, "amount": r.amount,
                        "rules": ";".join(hits)})
    return pd.DataFrame(out, columns=["invoice_id", "client_id", "submitted_at", "amount", "rules"])


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python screen_v1.py <submissions file>")
    new = pd.read_csv(sys.argv[1], dtype=TEXT)
    past = pd.concat([pd.read_csv("invoices_purchased.csv", dtype=TEXT),
                      pd.read_csv("submissions_declined.csv", dtype=TEXT)])
    alerts = screen(new, past, pd.read_csv("client_master.csv"))
    name = "alerts_" + os.path.basename(sys.argv[1])
    alerts.to_csv(name, index=False)
    print(f"{len(new)} submissions, {len(alerts)} alerts -> {name}")


if __name__ == "__main__":
    main()
