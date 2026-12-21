"""
payout_worker.py - sends approved payouts from the landing vault

Runs as payout-worker.service on the payouts box.  One loop, every poll_seconds:
  1. look at the chain, log it, mark anything that landed as paid
  2. send whatever Margaret has approved since last time

  python payout_worker.py              run
  python payout_worker.py --once       one pass and stop

Request statuses:  requested -> approved -> sent -> paid      (or cancelled)

AS 2025-03  first version
AS 2025-09  feed log
AS 2026-11-04  new operator key after the laptop swap, old one revoked
"""
from __future__ import annotations

import json
import logging
import sys
import time

import vaultlib as vl

log = logging.getLogger("payout-worker")


def mark_paid(db, poll: vl.Poll) -> None:
    for ev in poll.events:
        if ev.name != "PayoutSent":
            continue
        request_id = vl.hex_to_ref(ev.args["ref"])
        row = db.execute("SELECT status FROM payout_requests WHERE request_id=?",
                         (request_id,)).fetchone()
        if row is None:
            log.warning("payout on chain with a ref we don't know: %s", ev.args["ref"])
            continue
        if row["status"] != "paid":
            vl.set_status(db, request_id, "paid", tx_hash=ev.tx, paid_at=vl.fmt_t(ev.t))


def send_approved(db, vault) -> int:
    n = 0
    for r in vl.approved_requests(db):
        # TODO breaker goes here
        try:
            tx = vault.send_payout(vl.ref_to_hex(r["request_id"]), r["to_address"],
                                   vl.cents_to_units(r["amount_cents"]))
        except vl.VaultError as e:
            log.error("%s not sent, will try again: %s", r["request_id"], e)
            continue
        except vl.SendTimeout as e:
            log.error("%s timed out, will try again: %s", r["request_id"], e)
            continue
        vl.set_status(db, r["request_id"], "sent", tx_hash=tx)
        log.info("%s sent, $%.2f to %s, %s", r["request_id"], r["amount_cents"] / 100,
                 r["to_address"], tx)
        n += 1
    return n


def run_once(db, vault, feed_log=None) -> None:
    poll = vault.poll()
    if feed_log:
        feed_log.write(json.dumps(vl.poll_to_dict(poll)) + "\n")
        feed_log.flush()
    if not poll.ok:
        log.warning("poll failed: %s", poll.err)
        return
    mark_paid(db, poll)
    send_approved(db, vault)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    settings = vl.load_settings()
    db = vl.open_db(settings["service"]["database"])
    vault = vl.LiveVault(settings, key_env="OPERATOR_KEY")
    with open(settings["service"]["feed_log"], "a", encoding="utf-8") as feed_log:
        while True:
            try:
                run_once(db, vault, feed_log)
            except Exception:
                log.exception("pass failed")
            if "--once" in sys.argv:
                break
            time.sleep(settings["service"]["poll_seconds"])


if __name__ == "__main__":
    main()
