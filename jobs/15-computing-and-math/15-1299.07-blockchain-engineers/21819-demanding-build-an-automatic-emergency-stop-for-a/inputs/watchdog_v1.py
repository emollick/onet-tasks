#!/usr/bin/env python3
"""
watchdog_v1.py - settlement backing watchdog
D. Dean, 2025-12. Switched off 2026-07-01 after INC-2206. Kept for reference.

Every minute: compare BRSD supply on Haulway with USDC in the vault on
Ethereum. If supply is ahead of backing by more than TOLERANCE, pause the token.
"""
import logging
import os
import time

from brf_chain import haul, eth, sign_and_send   # internal client package

VAULT = os.environ["VAULT_ADDR"]
USDC = os.environ["USDC_ADDR"]
BRSD = os.environ["BRSD_ADDR"]

TOLERANCE = 0.005      # 0.5 percent. was 0.2 until 2026-03-31, tripped at quarter end
PERIOD_S = 60
CONFIRM = 2            # readings in a row before acting

log = logging.getLogger("watchdog")


def backing_gap():
    supply = haul.erc20_supply(BRSD)
    locked = eth.erc20_balance(USDC, VAULT)      # 'latest'
    return (supply - locked) / locked


def main():
    bad = 0
    while True:
        try:
            gap = backing_gap()
        except Exception as e:                   # node hiccup, try again next minute
            log.warning("read failed: %s", e)
            time.sleep(PERIOD_S)
            continue
        bad = bad + 1 if gap > TOLERANCE else 0
        log.info("gap %.4f%% bad=%d", gap * 100, bad)
        if bad >= CONFIRM:
            log.critical("backing gap, pausing token")
            sign_and_send(haul, BRSD, "pause()")
            return
        time.sleep(PERIOD_S)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
