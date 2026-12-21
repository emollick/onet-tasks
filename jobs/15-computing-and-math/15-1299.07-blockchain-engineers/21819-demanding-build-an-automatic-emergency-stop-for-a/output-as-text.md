# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## actions.csv

[Open the file](output/actions.csv) · CSV table, 27 KB

| seq | rx | action | target | amount\_usd | reason |
|---|---|---|---|---|---|
| 13966 | 2026-08-31T15:08:00.676Z | log.alert | Ethereum feed is behind |   | Nothing from Ethereum for 3 minutes. Not a theft signal. |
| 13995 | 2026-08-31T15:15:00.599Z | page.oncall | Ethereum feed down |   | Firebreak has been blind on Ethereum for 10 minutes. Get the feed back. At 50 minutes it sets withdrawals to wait. |
| 14226 | 2026-08-31T15:43:36.537Z | log.alert | Ethereum feed is back |   | Caught up. 0 payments and 0 mints still being checked. |
| 25147 | 2026-09-02T20:15:12.401Z | log.alert | Haulway feed is behind |   | Nothing from Haulway for 3 minutes. Not a theft signal. |
| 25189 | 2026-09-02T20:19:41.182Z | log.alert | Haulway feed is back |   | Caught up. 0 payments and 0 mints still being checked. |
| 26300 | 2026-09-03T02:10:12.234Z | log.alert | relayer key changed |   | Relayer 4 key on the vault changed to 0xf08da275a691e3710f43cf70c90174b25ca376b3. Match it to a change ticket. If there is none, call the Council. |
| 26311 | 2026-09-03T02:14:22.505Z | log.alert | relayer key changed |   | Relayer 4 key on the gateway changed to 0xf08da275a691e3710f43cf70c90174b25ca376b3. Match it to a change ticket. If there is none, call the Council. |
| 28657 | 2026-09-03T16:02:47.962Z | page.oncall | check changed payout address | 118400.00 | Burn 90250, \$118,400.00. The Council cancelled the first release. This is a new one. Payee is now 0xacc1fca3... Pays at Thu 15:02. Confirm with the Council that they asked for it. |
| 33263 | 2026-09-04T15:40:12.549Z | log.alert | Haulway feed is behind |   | Nothing from Haulway for 3 minutes. Not a theft signal. |
| 33286 | 2026-09-04T15:40:32.114Z | log.alert | Haulway feed is back |   | Caught up. 0 payments and 0 mints still being checked. |
| 36383 | 2026-09-05T06:59:48.050Z | vault.lowerLimits | 0,0 |   | STOP. Release of \$742,500.00 to 0x0df554dc.. has no burn behind it. It quotes burn 89748, which has already been paid. Every new withdrawal now waits 4 hours. Fuel is not touched. |
| 36383 | 2026-09-05T06:59:48.050Z | gateway.pauseMint |   |   | Relayer signatures cannot be trusted, so no new BRSD is issued on them. Release of \$742,500.00 to 0x0df554dc.. has no burn behind it. It quotes burn 89748, which has already been paid. |
| 36383 | 2026-09-05T06:59:48.050Z | vault.cancelQueued | 0x84acbaeb33194ce0ef6bd3f600717785372f93b9b5a7787106fd792c2a772bcf | 742500.00 | It quotes burn 89748, which has already been paid. Waiting in the queue until Sat 05:59. |
| 36383 | 2026-09-05T06:59:48.050Z | page.oncall | BRIDGE STOPPED |   | Release of \$742,500.00 to 0x0df554dc.. has no burn behind it. It quotes burn 89748, which has already been paid. Check the stop shows on chain. Do NOT resume mint, pause BRSD or stop validators. |
| 36383 | 2026-09-05T06:59:48.050Z | page.council | BRIDGE STOPPED |   | Release of \$742,500.00 to 0x0df554dc.. has no burn behind it. It quotes burn 89748, which has already been paid. Three of you are needed. Do not raise limits until relayer keys are replaced. |
| 36384 | 2026-09-05T06:59:48.051Z | log.alert | forged payment has left the vault | 49382.78 | 0xcb6cc653.. to 0x7fbdd558072afe0e254b498f40e774c7dec5a61b, relayers 2+4+5. It quotes burn 89197, which has already been paid. |
| 36385 | 2026-09-05T06:59:48.052Z | log.alert | forged payment has left the vault | 48920.63 | 0x2d4276d5.. to 0x9a18ac52824d7eb29f284a02c6e48394e9c7c401, relayers 2+4+5. It quotes burn 88511, which has already been paid. |
| 36386 | 2026-09-05T06:59:48.053Z | log.alert | forged payment has left the vault | 49058.21 | 0xb0290583.. to 0x9a18ac52824d7eb29f284a02c6e48394e9c7c401, relayers 2+4+5. It quotes burn 88850, which has already been paid. |
| 36387 | 2026-09-05T06:59:48.054Z | log.alert | forged payment has left the vault | 49131.78 | 0x3b50e13b.. to 0x13bf2033bdf098cfa7d9a61cf75dc145e752409a, relayers 2+4+5. It quotes burn 89941, which was already settled for \$8,996.00 to 0x66b649a9... |
| 36388 | 2026-09-05T06:59:50.378Z | page.oncall | ask Compliance to freeze 0x1ec7ccb5c4d6adc6338d1ec07876a23ec27e1c3f | 386000.00 | This account holds \$386,000.00 of forged BRSD. Check first that it is not a truck stop. |
| 36389 | 2026-09-05T06:59:54.356Z | page.oncall | ask Compliance to freeze 0xac68b33dad6ab6ee1a80eeea76e9ca7c95234847 | 160000.00 | This account holds \$160,000.00 of forged BRSD. Check first that it is not a truck stop. |
| 36390 | 2026-09-05T06:59:54.357Z | page.oncall | ask Compliance to freeze 0x87eef8ad5d3fcb6dc76df3a6c4d4a0a159ec4a9e | 226000.00 | This account holds \$226,000.00 of forged BRSD. Check first that it is not a truck stop. |
| 36391 | 2026-09-05T06:59:58.632Z | treasury.holdRedemption | BR-15272 | 80000.00 | \$80,000.00 of this came from BRSD issued against nothing. Keep it out of the 14:00 file. Account 0xac68b33dad6ab6ee1a80eeea76e9ca7c95234847. |
| 36392 | 2026-09-05T07:00:00.352Z | vault.cancelQueued | 0x12dece1411cd64a80d6cfae3dae53b5911d061141e75d23457d98d11933cd3f9 | 618000.00 | It quotes burn 89318, which has already been paid. Waiting in the queue until Sat 05:59. |
| 36393 | 2026-09-05T07:00:00.353Z | log.alert | forged payment has left the vault | 49382.86 | 0x38d37253.. to 0x7fbdd558072afe0e254b498f40e774c7dec5a61b, relayers 2+4+5. It quotes burn 86196, which has already been paid. |
| 36394 | 2026-09-05T07:00:00.354Z | log.alert | forged payment has left the vault | 49583.95 | 0x8ad5bd08.. to 0x7fbdd558072afe0e254b498f40e774c7dec5a61b, relayers 2+4+5. It quotes burn 88501, which has already been paid. |
| 36395 | 2026-09-05T07:00:00.355Z | log.alert | forged payment has left the vault | 49775.84 | 0x2ce3ba7a.. to 0x91621f93bfd62f53546fd350589f94370d0e1220, relayers 2+4+5. It quotes burn 89564, which has already been paid. |
| 36396 | 2026-09-05T07:00:00.356Z | log.alert | forged payment has left the vault | 49041.82 | 0xab49f0e9.. to 0x13bf2033bdf098cfa7d9a61cf75dc145e752409a, relayers 2+4+5. It quotes burn 89690, which has already been paid. |
| 36399 | 2026-09-05T07:00:04.771Z | treasury.holdRedemption | BR-15273 | 80000.00 | \$80,000.00 of this came from BRSD issued against nothing. Keep it out of the 14:00 file. Account 0xac68b33dad6ab6ee1a80eeea76e9ca7c95234847. |
| 36400 | 2026-09-05T07:00:10.764Z | treasury.holdRedemption | BR-15274 | 80000.00 | \$80,000.00 of this came from BRSD issued against nothing. Keep it out of the 14:00 file. Account 0x87eef8ad5d3fcb6dc76df3a6c4d4a0a159ec4a9e. |
| 36401 | 2026-09-05T07:00:12.276Z | log.alert | forged payment has left the vault | 49934.85 | 0x319aeff1.. to 0x91621f93bfd62f53546fd350589f94370d0e1220, relayers 2+4+5. It quotes burn 88450, which has already been paid. |
| 36402 | 2026-09-05T07:00:12.277Z | log.alert | forged payment has left the vault | 49514.20 | 0x39798788.. to 0x9a18ac52824d7eb29f284a02c6e48394e9c7c401, relayers 2+4+5. It quotes burn 89606, which has already been paid. |
| 36403 | 2026-09-05T07:00:12.278Z | log.alert | forged payment has left the vault | 49274.99 | 0x86e25a7d.. to 0x9a18ac52824d7eb29f284a02c6e48394e9c7c401, relayers 2+4+5. It quotes burn 89352, which has already been paid. |
| 36404 | 2026-09-05T07:00:12.279Z | log.alert | forged payment has left the vault | 49011.90 | 0xf79f9bf7.. to 0x91621f93bfd62f53546fd350589f94370d0e1220, relayers 2+4+5. It quotes burn 89577, which has already been paid. |
| 36405 | 2026-09-05T07:00:24.325Z | vault.cancelQueued | 0x475cc3da31617c2d8a57a65bbc2f44ef815f90b495e501ba8a257b2296ec100f | 49933.93 | It quotes burn 94157. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36406 | 2026-09-05T07:00:24.326Z | vault.cancelQueued | 0x6fcb311dca960e1a3d421f8bd19a18d4de5d470542c4dbff1dc54c99ea1f4bcf | 49608.31 | It quotes burn 94160. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36407 | 2026-09-05T07:00:24.327Z | vault.cancelQueued | 0x2940613eb3cb134dda8f666f286806a5c7c529efafb61ba097ffab74e5b211a6 | 49571.63 | It quotes burn 94156. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36408 | 2026-09-05T07:00:24.328Z | vault.cancelQueued | 0xe021a5807321a493d2ce16d93eb6c99dfd3486921d8d60e98aef2e018b41c0b1 | 49222.18 | It quotes burn 94162. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36409 | 2026-09-05T07:00:36.220Z | vault.cancelQueued | 0x5ab9514e6bdf6844d20261ceb71e474bf0a5e625169892eb428f14575b379077 | 48933.98 | It quotes burn 94166. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36410 | 2026-09-05T07:00:36.221Z | vault.cancelQueued | 0x75f01134f9874de8361ea286b735971517ca482efbe092cadf19e25c48cf8d8d | 49215.61 | It quotes burn 94170. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36411 | 2026-09-05T07:00:36.222Z | vault.cancelQueued | 0x50fa78510f710cbe436d4513f5e5c0fdff7a49adf66e0ccfd9ae7f70517acae0 | 49827.89 | It quotes burn 94173. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36412 | 2026-09-05T07:00:36.223Z | vault.cancelQueued | 0x4920b01df79eb3a56d0c94ff5a5da5f0f57bca5a67e447aad15224224f7483cc | 49521.70 | It quotes burn 94172. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36413 | 2026-09-05T07:00:48.074Z | vault.cancelQueued | 0x83a5840d3dea3a62b38c00b077544f28252945b64dcbcd5d95edc37938f20e4d | 49387.45 | It quotes burn 94181. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36414 | 2026-09-05T07:00:48.075Z | vault.cancelQueued | 0xc4fcb6b41801681c9f5eb41377ffd12ebcf617f3236bddad8f49e9dace0179fa | 49001.62 | It quotes burn 94176. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36415 | 2026-09-05T07:00:48.076Z | vault.cancelQueued | 0xa0d14b7feff8d5370c7a82e68335f7e8e47a7fefe9c5952cf7c24ba96b7ffcf0 | 49081.91 | It quotes burn 94178. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36416 | 2026-09-05T07:00:48.077Z | vault.cancelQueued | 0x68be5f05515bf8c5cee6b8cf30dd3f2abb9be91fc3fdb19b590255ff1db186f4 | 49845.01 | It quotes burn 94174. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36417 | 2026-09-05T07:01:00.019Z | vault.cancelQueued | 0x67561f3af2dd76a825b5e6e8fe6882ebc22794bf396a1e7424b716a7d3a9265e | 49568.07 | It quotes burn 94188. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36418 | 2026-09-05T07:01:00.020Z | vault.cancelQueued | 0xb677b97cacaa1a3467e5c41c98c880f27ac540afc72815fc7009b299b3c964df | 49151.16 | It quotes burn 94185. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36419 | 2026-09-05T07:01:00.021Z | vault.cancelQueued | 0xcc5b4cd2e07d9da46ae4d56cb1c5075010d3ca5aa1bc3cbbe7936828b3f0ebfe | 49533.95 | It quotes burn 94192. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36420 | 2026-09-05T07:01:00.022Z | vault.cancelQueued | 0x03f492fa6857e702c49243f37d430c5a92897037e9287f000bc8973d921d4283 | 49162.27 | It quotes burn 94196. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36423 | 2026-09-05T07:01:12.079Z | vault.cancelQueued | 0x0a4367f7f69971fb887813dbe2ecda3924233617a27a8deaebdb1f4eb7822bbd | 49009.29 | It quotes burn 94198. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36424 | 2026-09-05T07:01:12.080Z | vault.cancelQueued | 0xc683678cf8643bab9fe25ebc12eda587aa08b52b14d02fb70e04b35b6a8f7f3f | 49864.66 | It quotes burn 94202. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36425 | 2026-09-05T07:01:12.081Z | vault.cancelQueued | 0x0a61b918586f64ac66c7f826b8accc75dd48c2e4a059cfa7d21686b4d44eaa4c | 49619.59 | It quotes burn 94203. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36426 | 2026-09-05T07:01:12.082Z | vault.cancelQueued | 0xd7f96d3b452c26568a144155c9b823926f3727987dd7aef7507e0be17ba94952 | 49456.34 | It quotes burn 94200. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36427 | 2026-09-05T07:01:24.538Z | vault.cancelQueued | 0x7b83a4c274b4e27304d9406df0c3e9057e70952ffb960b1e097218f1e3f7a79a | 49736.28 | It quotes burn 94206. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36428 | 2026-09-05T07:01:24.539Z | vault.cancelQueued | 0x343110f1eb52bdf26c16a43441225dda70e47e5a4e1a4b0543ed44a5c65c44b1 | 49165.66 | It quotes burn 94204. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36429 | 2026-09-05T07:01:24.540Z | vault.cancelQueued | 0x4e8c7afc59ddaa975180af7e94d58c1a398d428d78f1a73937180e31d6ba910a | 49606.23 | It quotes burn 94209. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36430 | 2026-09-05T07:01:24.541Z | vault.cancelQueued | 0x87c1346f77b3b020e072347713cde61f64380cd7757c576867d0351187001c02 | 49160.11 | It quotes burn 94211. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |
| 36431 | 2026-09-05T07:01:35.991Z | vault.cancelQueued | 0x822b8eaf37db31e6972d69a1eb390b300e3465291562fce537f4f5a7453cccc2 | 48997.77 | It quotes burn 94217. Haulway has no such burn (last is 90839). With limits at zero it can only be in the queue. |

… (65 more rows in the original file)

## firebreak.py

[Open the file](output/firebreak.py) · Python code, 36 KB

```
#!/usr/bin/env python3
"""
firebreak.py - automatic stop for the Haulway bridge (SET-4471)

    python firebreak.py --feed <file.jsonl | file.jsonl.gz | -> --opening <opening_state.json> --out <actions.csv>

Optional: --state <file>    checkpoint, written about once a minute and read back at start. Use it in
                            production so a restart carries on instead of starting from an old opening
                            state. Its age also tells you whether Firebreak is alive.
          --config <file>   JSON object overriding anything in DEFAULTS below.

THE TEST. Firebreak does not compare totals. It asks one question of every payment and every issue
of BRSD: which burn, or which deposit, is this for?
  * A vault release must match one burn on Haulway: nonce, block, payee, amount less fee, not paid before.
  * A mint must match one deposit on Ethereum: nonce, block, tx, payee, amount, not minted before.
  * A Council mint must match USDC sent straight to the vault, a deposit still waiting, or a
    cancelled withdrawal being put right.
"I have not seen it yet" is never enough to act on. The other chain's head line must first prove
the thing is not there. BRSD issued against nothing is followed from account to account, so that a
proper burn of forged money is caught too.

THE STOP, in the order sent.
  1. vault.lowerLimits(0,0)   Every new release waits four hours in the vault's queue. It does not
                              expire and is not rationed, and genuine withdrawals still get paid.
  2. vault.cancelQueued(rid)  Each forged or forged-money release, one by one. Genuine ones are left.
  3. gateway.pauseMint()      No new BRSD through the relayers.
  4. treasury.holdRedemption  Each bank redemption paid for with forged BRSD.
  5. page.oncall, page.council

NEVER SENT: brsd.pause(). It stops fuel, and only the 72-hour timelock can undo it.
NOT SENT: vault.guardianPause(). It stops nothing that lowerLimits(0,0) plus cancelQueued does not,
claimQueued() ignores it, it runs out after 6 hours, it cannot be repeated for 7 days, and it turns
genuine withdrawals away.

Python 3.10+, standard library only. The clock is the feed's own `rx`, never the machine's.
"""
import argparse
import csv
import gzip
import json
import os
import sys
from datetime import datetime, timedelta, timezone

DEFAULTS = {
    "council": "0xc2be36ceaaee768e3833eb36bd0e6d502eb3db50",
    "eth_delay_s": 24,          # rx to in force on Ethereum (interface note, section 5)
    "haul_delay_s": 4,          # same, Haulway
    "absent_after_s": 120,      # other chain is this far past the event and still shows nothing: it is not coming
    "feed_note_s": 180,         # chain behind by this much: note it
    "feed_page_s": 600,         # page on-call
    "feed_stop_s": 3000,        # 50 min blind: set limits to zero. Keeps any theft inside two clock-hour caps
    "confirm_s": 180,           # our stop should show up on chain by now
    "confirm_cancel_s": 600,    # our cancel should show up on chain by now
    "retry_s": 600,             # least time between repeats of the same stop
    "quiet_s": 1800,            # forged activity after this much quiet pages everyone again
    "taint_cancel_share": 0.5,  # cancel a withdrawal when at least this share of it is forged money
    "ach_check": "13:50",       # Austin. Hold anything still unproven before the 14:00 file
    "ach_file": "14:00",
    "keep_days": 3,             # how far back a resent line can be recognised
}
USD = 1_000_000


# --------------------------------------------------------------------------- small helpers

def secs(iso):
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).timestamp()


def austin(t):
    """Austin local time. US rule written out so the image needs no tz database."""
    u = datetime.fromtimestamp(t, timezone.utc).replace(tzinfo=None)
    mar, nov = datetime(u.year, 3, 8), datetime(u.year, 11, 1)
    start = mar + timedelta(days=(6 - mar.weekday()) % 7, hours=8)      # 02:00 CST = 08:00 UTC
    end = nov + timedelta(days=(6 - nov.weekday()) % 7, hours=7)        # 02:00 CDT = 07:00 UTC
    return u - timedelta(hours=5 if start <= u < end else 6)


def hhmm(t):
    return austin(t).strftime("%a %H:%M")


def usd(v):
    return "${:,.2f}".format(v / USD)


def short(a):
    return a[:10] + ".." if a else "?"


# --------------------------------------------------------------------------- the engine

class Firebreak:
    """feed(line) -> list of (seq, rx, action, target, amount_usd, reason)"""

    INT_KEYED = ("burns", "deps", "voids")

    def __init__(self, opening, config=None):
        self.c = dict(DEFAULTS, **(config or {}))
        self.t0 = None                 # rx of the first line this process saw
        self.out = []
        self.line = None
        e, h, t = opening["ethereum"], opening["haulway"], secs(opening["as_of"])
        self.s = {
            "eth": {"n": e["head"], "fin": e["finalized"], "ts": t},
            "haul": {"n": h["head"], "fin": h["head"], "ts": t},
            "floor": {"eth": e["head"], "haul": h["head"]},   # older lines are already in the opening state
            "seen": {},                # log id -> [chain, block]
            "burns": {}, "last_burn": h["last_burn_nonce"],
            "deps": {}, "last_dep": e["last_deposit_nonce"],
            "xfers": [],               # USDC arrivals not yet tied to a deposit
            "direct": [],              # USDC sent straight to the vault, not yet used by a Council mint
            "queue": {},               # rid -> release waiting in the vault
            "pend_rel": {},            # releases we cannot judge yet
            "pend_mint": {},           # mints we cannot judge yet
            "voids": {},               # burn nonce -> genuine release that was cancelled
            "bad_rel": {},             # rid -> why
            "src": {},                 # unproven or forged issues of BRSD: id -> pending | bad
            "taint": {},               # account -> {issue id: amount}
            "reds": {},                # bank redemptions carrying unproven or forged money
            "stop": {"on": e["instantLimit"] == 0 or e["windowCap"] == 0, "sent": 0, "due": 0, "ok": True},
            "mint": {"on": bool(h["mintPaused"]), "sent": 0, "due": 0, "ok": True},
            "cancels": {},             # rid -> {sent, due, amount, tries}
            "asked": {},               # accounts we have asked Compliance to look at
            "last_bad": None, "said": {}, "lag": {"eth": 0, "haul": 0}, "ach_day": "",
        }
        s = self.s
        for b in opening["burns_not_yet_paid"]:
            s["burns"][b["burnNonce"]] = self._burn(b["burnBlock"], b)
        for d in opening["deposits_not_yet_minted"]:
            s["deps"][d["depNonce"]] = {"block": d["depBlock"], "tx": d["depTx"], "to": d["haulTo"],
                                        "amount": d["amount"], "bh": None, "mid": None}
        for q in opening["releases_in_queue"]:
            s["burns"][q["burnNonce"]] = {"block": q["burnBlock"], "to": q["to"], "net": q["amount"],
                                          "gross": q["amount"], "src": {}, "rid": q["rid"], "from": None}
            s["queue"][q["rid"]] = {"nonce": q["burnNonce"], "to": q["to"], "amount": q["amount"],
                                    "ready": secs(q["readyAt"]), "ok": True}

    # ---- checkpoint

    def dump(self):
        return json.dumps(self.s)

    def load(self, text):
        self.s = json.loads(text)
        for k in self.INT_KEYED:
            self.s[k] = {int(n): v for n, v in self.s[k].items()}

    # ---- output

    def emit(self, action, target="", amount=None, reason=""):
        self.out.append((self.line["seq"], self.line["rx"], action, target,
                         "" if amount is None else "%.2f" % (amount / USD), reason))

    def once(self, topic, every):
        """True if `topic` has not been said in the last `every` seconds."""
        last = self.s["said"].get(topic)
        if last is not None and self.now - last < every:
            return False
        self.s["said"][topic] = self.now
        return True

    # ---- entry point

    def feed(self, l):
        self.line, self.out, self.now = l, [], secs(l["rx"])
        if self.t0 is None:
            self.t0 = self.now
        s, ch = self.s, l["chain"]
        if l["kind"] == "head":
            h = s[ch]
            if l["number"] >= h["n"]:
                h["n"], h["ts"] = l["number"], secs(l["ts"])
            h["fin"] = max(h["fin"], l["finalized"])
        elif l["kind"] == "log" and self._fresh(l):
            f = getattr(self, "on_" + l["event"], None)
            if f:
                f(l, l["args"], secs(l["ts"]))
        self._judge_pending()
        if l["kind"] == "head":
            if ch == "eth":
                self._settle_xfers()
            self._confirm()
            self._prune()
        self._check_feeds()
        self._check_ach()
        self.out.sort(key=lambda x: x[2].startswith(("page.", "log.")))      # move money first, then tell people
        return self.out

    def _fresh(self, l):
        """Drop resent lines. Keep a `removed` line only if we acted on the original."""
        s, ch = self.s, l["chain"]
        key = "%s:%s:%s:%s" % (ch, l["tx"], l["li"], l.get("bh", ""))
        if l["removed"]:
            known = s["seen"].pop(key, None) is not None or l["block"] <= s["floor"][ch]
            s["floor"][ch] = min(s["floor"][ch], l["block"] - 1)
            return known
        if key in s["seen"] or l["block"] <= s["floor"][ch]:
            return False
        s["seen"][key] = [ch, l["block"]]
        return True

    # ---- Haulway events

    @staticmethod
    def _burn(block, a):
        return {"block": block, "to": a["ethTo"], "net": a["amount"] - a["fee"], "gross": a["amount"],
                "from": a["from"], "src": {}, "rid": None}

    def on_BurnToEthereum(self, l, a, ts):
        s, n = self.s, a["burnNonce"]
        if n > s["last_burn"] + 1:
            self.emit("log.alert", "burn nonces skipped", None,
                      "Haulway feed jumped from burn %d to %d. Lines may be missing." % (s["last_burn"], n))
        s["last_burn"] = max(s["last_burn"], n)
        b = s["burns"][n] = self._burn(l["block"], a)
        b["src"] = self._spend(a["from"], a["amount"])

    def on_Transfer(self, l, a, ts):
        for src, v in self._spend(a["from"], a["amount"]).items():
            self._credit(a["to"], src, v)
            self._ask_freeze()

    def on_BankRedemption(self, l, a, ts):
        src = self._spend(a["from"], a["amount"])
        if src:
            self.s["reds"][a["ref"]] = {"from": a["from"], "amount": a["amount"], "src": src, "held": False,
                                        "t": self.now}
            self._hold_bad()

    def on_Minted(self, l, a, ts):
        m = {"kind": "relayer", "nonce": a["depNonce"], "block": a["depBlock"], "tx": a["depTx"], "to": a["to"],
             "amount": a["amount"], "ts": ts, "signers": a["signers"]}
        self._new_mint("deposit %d / %s" % (a["depNonce"], l["tx"][:12]), m)

    def on_CouncilMint(self, l, a, ts):
        self._new_mint("Council mint %s / %s" % (a["ref"], l["tx"][:12]),
                       {"kind": "council", "ref": a["ref"], "to": a["to"], "amount": a["amount"], "ts": ts})

    def on_MintPaused(self, l, a, ts):
        self.s["mint"].update(on=True, ok=True)

    def on_MintResumed(self, l, a, ts):
        self.s["mint"].update(on=False, ok=True)

    # ---- Ethereum events

    def on_Deposit(self, l, a, ts):
        s, n = self.s, a["depNonce"]
        if l["removed"]:
            d = s["deps"].pop(n, None)
            if d and d["mid"]:         # minted, then its deposit vanished: judge that mint again
                m = d["mid_rec"]
                self._new_mint(d["mid"], m)
            return
        s["last_dep"] = max(s["last_dep"], n)
        s["deps"][n] = {"block": l["block"], "tx": l["tx"], "to": a["haulTo"], "amount": a["amount"],
                        "bh": l["bh"], "mid": None}

    def on_UsdcTransfer(self, l, a, ts):
        s = self.s
        if l["removed"]:
            for k in ("xfers", "direct"):
                s[k] = [x for x in s[k] if not (x["bh"] == l["bh"] and x["tx"] == l["tx"] and x["li"] == l["li"])]
            return
        s["xfers"].append({"tx": l["tx"], "bh": l["bh"], "li": l["li"], "v": a["value"], "block": l["block"]})

    def _settle_xfers(self):
        """Once a block is complete, USDC that no deposit explains was sent straight to the vault."""
        s, keep, used = self.s, [], set()
        if not s["xfers"]:
            return
        deps = {}
        for n, d in s["deps"].items():
            deps.setdefault((d["tx"], d["bh"], d["amount"]), []).append(n)
        for x in s["xfers"]:
            if x["block"] > s["eth"]["n"]:
                keep.append(x)
                continue
            hit = [n for n in deps.get((x["tx"], x["bh"], x["v"]), []) if n not in used]
            if hit:
                used.add(hit[0])
            else:
                s["direct"].append(x)
        s["xfers"] = keep

    def on_Released(self, l, a, ts):
        self._release(l, a, ts, None)

    def on_ReleaseQueued(self, l, a, ts):
        self._release(l, a, ts, a["readyAt"])

    def _release(self, l, a, ts, ready):
        s, rid = self.s, a["rid"]
        r = {"rid": rid, "nonce": a["burnNonce"], "block": a["burnBlock"], "to": a["to"], "amount": a["amount"],
             "ts": ts, "ready": ready, "signers": a["signers"]}
        if l["removed"]:
            s["pend_rel"].pop(rid, None)
            s["queue"].pop(rid, None)
            b = s["burns"].get(a["burnNonce"])
            if b and b["rid"] == rid:
                b["rid"] = None
            return
        if ready is not None:
            s["queue"][rid] = {"nonce": r["nonce"], "to": r["to"], "amount": r["amount"], "ready": ready, "ok": None}
        s["pend_rel"][rid] = r

    def on_QueuedClaimed(self, l, a, ts):
        s, rid = self.s, a["rid"]
        q = s["queue"].get(rid)
        if l["removed"]:
            return
        s["queue"].pop(rid, None)
        s["cancels"].pop(rid, None)
        if rid in s["bad_rel"]:
            amt = q["amount"] if q else None
            self.emit("log.alert", "forged release paid from queue", amt,
                      "Vault paid release %s from the queue although we cancelled it. %s" % (short(rid), s["bad_rel"][rid]))
            if self.once("claimed", self.c["retry_s"]):
                self.emit("page.council", "Forged release PAID from queue", amt,
                          "Our cancel did not land. Firebreak cannot stop the vault. Council must act by hand now.")
        elif q is None:
            self.emit("page.oncall", "unknown release paid from queue", None,
                      "Vault paid release %s, which we never saw go into the queue. Check the Ethereum feed." % rid)

    def on_QueuedCancelled(self, l, a, ts):
        s, rid = self.s, a["rid"]
        if l["removed"]:
            return
        q = s["queue"].pop(rid, None)
        s["cancels"].pop(rid, None)
        b = s["burns"].get(q["nonce"]) if q else None
        if b and b["rid"] == rid:      # it was for a real burn, so the carrier is still owed the money
            s["voids"][q["nonce"]] = {"amount": q["amount"], "gross": b["gross"], "block": b["block"],
                                      "council": a["by"] == self.c["council"] and rid not in s["bad_rel"]}

    def on_LimitsChanged(self, l, a, ts):
        if l["removed"]:
            return
        zero = a["instantLimit"] == 0 or a["windowCap"] == 0
        self.s["stop"].update(on=zero, ok=True)

    def on_RelayerSetChanged(self, l, a, ts):
        self.emit("log.alert", "relayer key changed", None,
                  "Relayer %s key on %s changed to %s. Match it to a change ticket. If there is none, call the Council."
                  % (a["index"], "the vault" if l["chain"] == "eth" else "the gateway", a["newKey"]))

    # ---- judging

    def _judge_pending(self):
        s = self.s
        for rid in list(s["pend_rel"]):
            r = s["pend_rel"][rid]
            verdict, why = self._judge_release(r)
            if verdict:
                del s["pend_rel"][rid]
                self._act_release(r, verdict, why)
        for mid in list(s["pend_mint"]):
            m = s["pend_mint"][mid]
            verdict, why = self._judge_mint(mid, m)
            if verdict:
                del s["pend_mint"][mid]
                self._act_mint(mid, m, verdict, why)

    def _judge_release(self, r):
        s, n = self.s, r["nonce"]
        b = s["burns"].get(n)
        if b and b["block"] == r["block"] and b["to"] == r["to"] and b["net"] == r["amount"]:
            return "ok", ""
        v = s["voids"].get(n)
        if b and v and v["council"] and v["amount"] == r["amount"]:      # a fresh release must differ in payee or block
            return "replacement", "Burn %d, %s. The Council cancelled the first release. This is a new one." % (n, usd(r["amount"]))
        if b:
            if b["rid"]:
                return "bad", "It quotes burn %d, which was already settled for %s to %s." % (n, usd(b["net"]), short(b["to"]))
            return "bad", "It quotes burn %d, but that burn is for %s to %s." % (n, usd(b["net"]), short(b["to"]))
        if n <= s["last_burn"]:
            return "bad", "It quotes burn %d, which has already been paid." % n
        h = s["haul"]
        if h["n"] >= r["block"] or h["ts"] >= r["ts"] + self.c["absent_after_s"]:
            return "bad", "It quotes burn %d. Haulway has no such burn (last is %d)." % (n, s["last_burn"])
        return None, ""

    def _judge_mint(self, mid, m):
        s, e = self.s, self.s["eth"]
        late = e["ts"] >= m["ts"] + self.c["absent_after_s"]
        if m["kind"] == "council":
            return self._judge_council_mint(mid, m, late)
        n, d = m["nonce"], s["deps"].get(m["nonce"])
        if d and (d["block"], d["tx"], d["to"], d["amount"]) == (m["block"], m["tx"], m["to"], m["amount"]) \
                and d["mid"] in (None, mid):
            d["mid"], d["mid_rec"] = mid, m
            return "ok", ""
        # Anything below is an accusation, so wait until a reorg cannot explain the difference.
        if d and (d["block"] <= e["fin"] or late):
            return "bad", "It quotes deposit %d, which was %s for %s%s." % (
                n, usd(d["amount"]), short(d["to"]), " and already minted" if d["mid"] else "")
        if not d and n <= s["last_dep"] and (m["block"] <= e["fin"] or late):
            return "bad", "It quotes deposit %d, which has already been minted." % n
        if not d and (m["block"] <= e["fin"] or late):
            return "bad", "It quotes deposit %d. Ethereum has no such deposit (last is %d)." % (n, s["last_dep"])
        return None, ""

    def _judge_council_mint(self, mid, m, late):
        s = self.s
        for d in s["deps"].values():
            if d["mid"] is None and d["to"] == m["to"] and d["amount"] == m["amount"]:
                d["mid"], d["mid_rec"] = mid, m
                return "ok", ""
        for n, v in s["voids"].items():
            if m["amount"] in (v["amount"], v["gross"]):
                del s["voids"][n]
                return "ok", ""
        if sum(x["v"] for x in s["direct"]) >= m["amount"]:
            need = m["amount"]
            for x in s["direct"]:
                take = min(need, x["v"])
                x["v"] -= take
                need -= take
            s["direct"] = [x for x in s["direct"] if x["v"]]
            return "ok", ""
        if late:
            return "bad", "No USDC reached the vault for it."
        return None, ""

    # ---- acting

    def _act_release(self, r, verdict, why):
        s, rid, amt = self.s, r["rid"], r["amount"]
        if verdict == "replacement":
            b = s["burns"][r["nonce"]]
            b["rid"], b["to"] = rid, r["to"]
            del s["voids"][r["nonce"]]
            if rid in s["queue"]:
                s["queue"][rid]["ok"] = True
            when = "Pays at %s." % hhmm(r["ready"]) if r["ready"] else "Already paid."
            self.emit("page.oncall", "check changed payout address", amt,
                      "%s Payee is now %s. %s Confirm with the Council that they asked for it." % (why, short(r["to"]), when))
            return
        if verdict == "ok":
            b = s["burns"][r["nonce"]]
            b["rid"] = rid
            bad = sum(v for k, v in b["src"].items() if s["src"].get(k, {}).get("bad"))
            if not bad:
                if rid in s["queue"]:
                    s["queue"][rid]["ok"] = True
                return
            why = "Burn %d is real but %s of it is BRSD issued against nothing." % (r["nonce"], usd(bad))
            if bad < self.c["taint_cancel_share"] * b["gross"]:
                self._stop(why, r["ts"], not r["ready"])
                self.emit("page.council", "mixed withdrawal needs a decision", amt,
                          "%s Mostly genuine, so not cancelled. %s" % (
                              why, "It pays at %s unless you cancel %s." % (hhmm(r["ready"]), rid)
                              if r["ready"] else "Already paid: %s." % rid))
                return
        if rid in s["queue"]:
            s["queue"][rid]["ok"] = False
        first_bad = rid not in s["bad_rel"]
        s["bad_rel"][rid] = why
        # Paid before our stop could bite: gone. Paid after: with the stop in force it is in the queue, same rid.
        beyond = r["ready"] is None and not (s["stop"]["on"] and r["ts"] >= s["stop"]["due"])
        self._stop("Release of %s to %s has no burn behind it. %s" % (usd(amt), short(r["to"]), why)
                   if verdict == "bad" else "Withdrawal of %s to %s is forged money. %s" % (usd(amt), short(r["to"]), why),
                   r["ts"], r["ready"] is None)
        if beyond:
            self.emit("log.alert", "forged payment has left the vault", amt,
                      "%s to %s, relayers %s. %s" % (short(rid), r["to"], "+".join(map(str, r["signers"])), why))
        elif first_bad:
            self._cancel(rid, amt, why + (" Waiting in the queue until %s." % hhmm(r["ready"]) if r["ready"] else
                                          " With limits at zero it can only be in the queue."))

    def _cancel(self, rid, amt, why):
        c = self.s["cancels"].setdefault(rid, {"amount": amt, "tries": 0})
        c.update(due=self.now + self.c["eth_delay_s"], tries=c["tries"] + 1)
        self.emit("vault.cancelQueued", rid, amt, why)

    def _new_mint(self, mid, m):
        s = self.s
        s["src"][mid] = {"bad": False, "amount": m["amount"]}
        self._credit(m["to"], mid, m["amount"])
        s["pend_mint"][mid] = m

    def _act_mint(self, mid, m, verdict, why):
        s = self.s
        if verdict == "ok":
            s["src"].pop(mid, None)
            for acct in [x for x, t in s["taint"].items() if mid in t]:
                del s["taint"][acct][mid]
                if not s["taint"][acct]:
                    del s["taint"][acct]
            for b in s["burns"].values():
                b["src"].pop(mid, None)
            for ref in list(s["reds"]):
                x = s["reds"][ref]
                if x["src"].pop(mid, None) and not x["src"]:
                    if x["held"]:
                        self.emit("log.alert", "%s can be cleared" % ref, x["amount"],
                                  "We held it because %s was unproven. It has now checked out." % mid)
                    del s["reds"][ref]
            return
        s["src"][mid]["bad"] = True
        self._stop("%s of BRSD was issued to %s with no deposit behind it. %s" % (usd(m["amount"]), short(m["to"]), why),
                   m["ts"], False, minted=m["kind"] == "relayer")
        self._ask_freeze()
        self._hold_bad()
        for n, b in s["burns"].items():          # burned while we were still checking
            if mid in b["src"] and b["rid"] and b["rid"] not in s["bad_rel"]:
                q = s["queue"].get(b["rid"])
                r = {"rid": b["rid"], "nonce": n, "block": b["block"], "to": b["to"], "amount": b["net"],
                     "ts": 0, "ready": q["ready"] if q else None, "signers": ["?"]}
                self._act_release(r, "ok", "")

    def _ask_freeze(self):
        """Firebreak cannot freeze an account. Compliance can, within the hour."""
        s = self.s
        for acct, t in s["taint"].items():
            bad = sum(v for k, v in t.items() if s["src"].get(k, {}).get("bad"))
            if bad >= 1000 * USD and acct not in s["asked"]:
                s["asked"][acct] = self.now
                recent = sum(self.now - x < 3600 for x in s["asked"].values())
                self.emit("page.oncall" if recent <= 10 else "log.alert", "ask Compliance to freeze %s" % acct, bad,
                          "This account holds %s of forged BRSD. Check first that it is not a truck stop." % usd(bad))

    def _hold_bad(self):
        for ref, x in self.s["reds"].items():
            bad = sum(v for k, v in x["src"].items() if self.s["src"].get(k, {}).get("bad"))
            if bad and not x["held"]:
                x["held"] = True
                self.emit("treasury.holdRedemption", ref, x["amount"],
                          "%s of this came from BRSD issued against nothing. Keep it out of the 14:00 file. Account %s."
                          % (usd(bad), x["from"]))

    def _stop(self, why, ts, paid, minted=False):
        """Set the stop if it is not set. Repeat it if the chain shows it is not holding."""
        s, c = self.s, self.c
        st, mt = s["stop"], s["mint"]
        again = s["last_bad"] is not None and self.now - s["last_bad"] >= c["quiet_s"]
        first = s["last_bad"] is None or not st["on"]
        s["last_bad"] = self.now
        if not st["on"]:
            self._send_stop("STOP. %s Every new withdrawal now waits 4 hours. Fuel is not touched." % why)
        elif paid and ts >= st["due"] and self.now - st["sent"] >= c["retry_s"]:
            self._send_stop("Forged payment seen after our stop. Setting limits to zero again. %s" % why)
        if not mt["on"]:
            self._send_mint("Relayer signatures cannot be trusted, so no new BRSD is issued on them. %s" % why)
        elif minted and ts >= mt["due"] and self.now - mt["sent"] >= c["retry_s"]:
            self._send_mint("Forged mint seen after our stop. Pausing mint again. %s" % why)
        if first or again:
            head = "BRIDGE STOPPED" if first else "BRIDGE ATTACKED AGAIN"
            self.emit("page.oncall", head, None,
                      "%s Check the stop shows on chain. Do NOT resume mint, pause BRSD or stop validators." % why)
            self.emit("page.council", head, None,
                      "%s Three of you are needed. Do not raise limits until relayer keys are replaced." % why)

    def _set(self, st, delay):
        if not st["on"]:
            st["due"] = self.now + delay       # when it first bites. Repeats do not move this
            st["ok"] = False
        st.update(on=True, sent=self.now)

    def _send_stop(self, why):
        self._set(self.s["stop"], self.c["eth_delay_s"])
        self.emit("vault.lowerLimits", "0,0", None, why)

    def _send_mint(self, why):
        self._set(self.s["mint"], self.c["haul_delay_s"])
        self.emit("gateway.pauseMint", "", None, why)

    # ---- following forged money. Forged money is assumed to be spent first.

    def _credit(self, acct, src, v):
        t = self.s["taint"].setdefault(acct, {})
        t[src] = t.get(src, 0) + v

    def _spend(self, acct, amount):
        t, took = self.s["taint"].get(acct), {}
        if not t:
            return took
        for src in sorted(t, key=lambda k: not self.s["src"].get(k, {}).get("bad")):
            v = min(t[src], amount)
            if v:
                took[src], amount = v, amount - v
                t[src] -= v
            if not t[src]:
                del t[src]
        if not t:
            del self.s["taint"][acct]
        return took

    # ---- did it land, can we see, is the bank file safe

    def _confirm(self):
        s, c = self.s, self.c
        for key, chain, what in (("stop", "eth", "vault limits at zero"), ("mint", "haul", "mint paused")):
            st = s[key]
            if st["on"] and not st["ok"] and s[chain]["ts"] >= st["due"] + c["confirm_s"]:
                st["ok"] = True                      # ask once. More forged activity repeats the stop itself
                if key == "stop":
                    self._send_stop("No sign of our stop on chain after %d minutes. Sending it again." % (c["confirm_s"] // 60))
                else:
                    self._send_mint("No sign of our mint pause on chain after %d minutes. Sending it again." % (c["confirm_s"] // 60))
                self.emit("page.oncall", "stop not confirmed: %s" % what, None,
                          "Check the sender and the Firebreak key. If it has not landed, call the Council.")
        for rid, x in list(s["cancels"].items()):
            if rid in s["queue"] and x["tries"] == 1 and s["eth"]["ts"] >= x["due"] + c["confirm_cancel_s"]:
                self._cancel(rid, x["amount"], "No sign of our cancel on chain after 10 minutes. Sending it again. It pays at %s."
                             % hhmm(s["queue"][rid]["ready"]))
                if self.once("cancel-unconfirmed", c["quiet_s"]):
                    self.emit("page.council", "cancel not confirmed", x["amount"],
                              "Forged release %s pays at %s unless it is cancelled. Be ready to cancel by hand."
                              % (rid, hhmm(s["queue"][rid]["ready"])))

    def _check_feeds(self):
        s, c = self.s, self.c
        for ch, name in (("eth", "Ethereum"), ("haul", "Haulway")):
            lag = self.now - max(s[ch]["ts"], self.t0)
            was = s["lag"][ch]
            lvl = 3 if lag >= c["feed_stop_s"] else 2 if lag >= c["feed_page_s"] else 1 if lag >= c["feed_note_s"] else 0
            if lvl == 0:
                if was and lag < c["feed_note_s"] / 2:
                    s["lag"][ch] = 0
                    self.emit("log.alert", "%s feed is back" % name, None,
                              "Caught up. %d payments and %d mints still being checked."
                              % (len(s["pend_rel"]), len(s["pend_mint"])))
                continue
            if lvl <= was:
                continue
            s["lag"][ch] = lvl
            if lvl == 1:
                self.emit("log.alert", "%s feed is behind" % name, None,
                          "Nothing from %s for %d minutes. Not a theft signal." % (name, lag // 60))
            elif lvl == 2:
                self.emit("page.oncall", "%s feed down" % name, None,
                          "Firebreak has been blind on %s for %d minutes. Get the feed back. At %d minutes it sets withdrawals to wait."
                          % (name, lag // 60, c["feed_stop_s"] // 60))
            else:
                self._blind("Blind on %s for %d minutes." % (name, lag // 60))
        old = [r for r in s["pend_rel"].values()
               if r["ready"] is None and self.now - max(r["ts"], self.t0) >= c["feed_stop_s"]]
        if old and self.once("old-unproven", c["feed_stop_s"]):
            self._blind("%d payments could not be checked for %d minutes." % (len(old), c["feed_stop_s"] // 60))

        soon = [r for r in s["pend_rel"].values() if r["ready"] and r["ready"] - self.now < 3600]
        if soon and self.once("queue-unproven", 3600):
            self.emit("page.council", "queued withdrawals cannot be checked", sum(r["amount"] for r in soon),
                      "%d pay from %s and we still cannot see whether they are genuine. Get the feed back, or cancel by hand."
                      % (len(soon), hhmm(min(r["ready"] for r in soon))))

    def _blind(self, why):
        if not self.s["stop"]["on"]:
            self._send_stop(why + " No theft seen, but we could not see one. New withdrawals wait 4 hours.")
            for who in ("page.oncall", "page.council"):
                self.emit(who, "withdrawals set to wait: feed down", None,
                          why + " This is a precaution. Once the feed is back and checked, the Council sets the limits again.")

    def _check_ach(self):
        s, c, loc = self.s, self.c, austin(self.now)
        clock, day = loc.strftime("%H:%M"), loc.strftime("%Y-%m-%d")
        if not c["ach_check"] <= clock < c["ach_file"]:
            return
        for ref, x in s["reds"].items():
            if not x["held"]:
                x["held"] = True
                self.emit("treasury.holdRedemption", ref, x["amount"],
                          "The mint that paid for this is still unproven and the 14:00 file is close. Clear it once checked.")
        if s["ach_day"] != day and loc.weekday() < 5 and (s["lag"]["eth"] or s["lag"]["haul"]):
            s["ach_day"] = day
            self.emit("page.oncall", "do not send the 14:00 file yet", None,
                      "Firebreak cannot see both chains. Ask Treasury to wait until the feed is back.")

    def _prune(self):
        """Runs for months: forget what is settled and too old to be sent again."""
        s, days = self.s, self.c["keep_days"]
        if not self.once("prune", 3600):
            return
        back = {"eth": s["eth"]["n"] - days * 7200, "haul": s["haul"]["n"] - days * 43200}
        for ch in back:
            s["floor"][ch] = max(s["floor"][ch], back[ch])
        s["seen"] = {k: v for k, v in s["seen"].items() if v[1] > s["floor"][v[0]]}
        waiting = {q["nonce"] for q in s["queue"].values()} | set(s["voids"])
        s["burns"] = {n: b for n, b in s["burns"].items()
                      if not b["rid"] or b["block"] > back["haul"] or n in waiting}
        s["deps"] = {n: d for n, d in s["deps"].items() if not d["mid"] or d["block"] > back["eth"]}
        s["reds"] = {r: x for r, x in s["reds"].items() if self.now - x["t"] < 14 * 86400}
        s["cancels"] = {r: x for r, x in s["cancels"].items() if r in s["queue"] or self.now - x["due"] < 86400}
        s["said"] = {k: t for k, t in s["said"].items() if self.now - t < 86400}


# --------------------------------------------------------------------------- command line

def lines(path):
    if path == "-":
        yield from iter(sys.stdin.readline, "")
    else:
        with (gzip.open if path.endswith(".gz") else open)(path, "rt", encoding="utf-8") as f:
            yield from f


def main(argv=None):
    ap = argparse.ArgumentParser(description="Automatic stop for the Haulway bridge")
    ap.add_argument("--feed", required=True)
    ap.add_argument("--opening", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--state")
    ap.add_argument("--config")
    a = ap.parse_args(argv)

    cfg = None
    if a.config:
        with open(a.config, encoding="utf-8") as f:
            cfg = json.load(f)
        unknown = set(cfg) - set(DEFAULTS)
        if unknown:
            ap.error("unknown settings in config: %s" % ", ".join(sorted(unknown)))
    with open(a.opening, encoding="utf-8") as f:
        fb = Firebreak(json.load(f), cfg)
    resumed = bool(a.state and os.path.exists(a.state))
    if resumed:
        with open(a.state, encoding="utf-8") as f:
            fb.load(f.read())

    append = resumed and os.path.exists(a.out)
    with open(a.out, "a" if append else "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        if not append:
            w.writerow(["seq", "rx", "action", "target", "amount_usd", "reason"])
        f.flush()
        saved = 0.0
        for raw in lines(a.feed):
            if not raw.strip():
                continue
            try:
                line = json.loads(raw)
                acts = fb.feed(line)
            except Exception as e:     # one bad line must not take the guard down
                print("firebreak: cannot use line: %r: %s" % (e, raw[:200]), file=sys.stderr, flush=True)
                acts = list(fb.out) if fb.line is not None else []
                if fb.line is not None and fb.once("badline", 600):
                    acts.append((fb.line.get("seq", ""), fb.line.get("rx", ""), "page.oncall",
                                 "Firebreak could not read a feed line", "", "It carried on. See its error log. %r" % e))
                fb.out = []
            if acts:
                w.writerows(acts)
                f.flush()              # the sender reads this as it is written
            if a.state and fb.line and fb.line.get("kind") == "head" and fb.now - saved >= 60:
                saved = fb.now
                with open(a.state + ".tmp", "w", encoding="utf-8") as g:
                    g.write(fb.dump())
                os.replace(a.state + ".tmp", a.state)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## Firebreak\_memo\_SET-4471.docx

[Open the file](output/Firebreak_memo_SET-4471.docx) · Word document, 43 KB

**To:** Kavita Wong, Director, Settlement Platform Engineering  
**Copy:** Graciela Pierce, Treasurer; Lorraine Kealoha, VP Carrier Operations  
**Date:** 10 September 2026 **Ref:** SET-4471

#### The short answer

- **Friday at 5 p.m.: no, not for the vault.** The vault still takes stop orders only from the old watchdog’s key, which was switched off on 21 August and due for deletion a week later. Giving Firebreak the job takes three Council signatures and then a 72-hour wait. If you sign tonight or first thing tomorrow, it can go live on **Monday 14 September at 10 a.m.** The rest of Firebreak can start on Friday.

- **It works.** Firebreak caught Eric’s exercise on its first forged order. The exercise would have taken \$7.20 million. With the limits I recommend, the loss would have been \$197,752. It never stopped the bridge by mistake, and fuel was never touched.

- **Limits: keep the instant limit at \$50,000 and set the hourly cap to \$125,000.** The most we can then lose in one event is \$250,000. Month end is the exception for carriers: it misses the 95 percent promise until a contract change is made. My plan for 30 September is below.

#### What happened on the recording

Some words first. Five machines, the **relayers**, sign to say that a payment is genuine, and any three signatures are enough. To **mint** is to issue BRSD against a deposit. To **burn** is to hand BRSD in for a withdrawal.

At 1:59:47 a.m. on Saturday 5 September, someone holding the signing keys of relayers 2, 4 and 5 began asking the vault to pay withdrawals nobody had made. They took four payments of about \$49,000 every 12 seconds, just under the instant limit, and started 13 seconds before the hour so as to use two hours’ caps. They put \$1.36 million more in the queue. They also issued themselves \$386,000 of BRSD with no deposit behind it and sent \$240,000 of it towards the bank. At 2:20 they issued another \$1.2 million. At 8:05 they came back, five minutes after a six-hour pause would have run out.

Firebreak acted within about a second. It set the vault’s limits to zero, so every new withdrawal waits four hours. It then cancelled each forged one in the queue, stopped new BRSD, held the three bank redemptions, and paged on-call and the Council. A stop takes 24 seconds to land on Ethereum. What we lost went out in those seconds.

| **If this had been real**                                                  | **Lost**      | **Saved**       |
|----------------------------------------------------------------------------|---------------|-----------------|
| Nobody acts (\$6,955,788 from the vault, \$240,000 in Tuesday’s bank file) | \$7,195,788   | –               |
| Pausing the vault and nothing else                                         | \$4,415,410   | \$2,780,378     |
| Firebreak, with the limits on the recording (\$50,000 and \$2,000,000)     | \$592,014     | \$6,603,774     |
| **Firebreak, with the limits I recommend (\$50,000 and \$125,000)**        | **\$197,752** | **\$6,998,035** |

In the other nine days it stayed quiet through month end, a 38-minute Ethereum outage, three Haulway delays, Treasury’s \$1.5 million transfer and the corrected payout address on 3 September. It paged on-call twice, for the outage and to confirm that new address. After the stop, 207 genuine withdrawals of \$50,000 or less would have waited four hours by Sunday midnight. None was cancelled. Brokers would have waited longer: 52 deposits, worth \$3.83 million, had no BRSD by then, well past the four hours the policy allows. Minting those by hand, below, is the way round it.

#### The limits, for Graciela and Lorraine

**Why a \$250,000 cap does not give a \$250,000 limit.** The cap starts again on the hour, like a card limit that resets at midnight. A thief who strikes at 1:59 takes one hour’s cap, and at 2:00 takes another, before any stop can land. Two caps can go, so the cap has to be half the limit. The cap also covers only what is paid at once. Anything over it joins the queue and is paid four hours later unless someone cancels it. Bank redemptions are not under the cap at all. So the limit needs the cap, the cancelling and the bank holds together.

| **Setting (instant limit, hourly cap)**                            | **Worst single loss** | **Ordinary days: paid at once**        | **Month end, 31 August**      |
|--------------------------------------------------------------------|-----------------------|----------------------------------------|-------------------------------|
| \$50,000 and \$2,000,000 (today)                                   | \$4,000,000           | 100%                                   | 100%                          |
| \$50,000 and \$250,000                                             | \$500,000             | 100%                                   | 94.6% (34 of 631 waited)      |
| **\$50,000 and \$125,000 (recommended)**                           | **\$250,000**         | **97.7% to 100%** (23 of 1,953 waited) | **82.1%** (113 of 631 waited) |
| \$17,500 and \$125,000, month-end day only                         | \$250,000             | –                                      | 91.8% (52 of 631 waited)      |
| After contract change: \$50,000 and \$250,000, over any 60 minutes | \$250,000             | 100%                                   | 96.2% (24 of 631 waited)      |

Percentages are withdrawals of \$50,000 or less, as the policy measures them. Worst losses assume Firebreak is running. I checked the \$250,000 by attacking a model of the vault at many moments around the hour, with and without feed outages, and never lost more. There is no slack in it.

**Month end is where your two promises collide.** Policy 5.2 asks for one recommendation. Mine is to hold the cap at \$125,000 and change the contract, before 30 September, so that the cap counts any 60 minutes instead of the clock hour. The cap can then go to \$250,000 with the same worst loss, and August’s month end would have passed. A day a quarter busier than that would still slip to about 94 percent. If the change is not ready by 24 September, drop the instant limit to \$17,500 for that one day. About one carrier withdrawal in twelve then waits four hours, mostly the larger ones, and Lorraine can warn carriers a week ahead.

**Where the \$250,000 does not hold:** if the AWS account running Firebreak is itself taken over, or if a chain’s feed stays down for about four hours or more. The changes below deal with both.

#### After it fires

| **When**         | **Who**                     | **What**                                                                                                                                                                                                                                                                    |
|------------------|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| First 15 minutes | On-call                     | Check on chain that the limits are at zero, mint is paused and every forged release is cancelled. Ask Compliance to freeze the accounts named in the page. Tell Treasury what is held. **Do not resume mint,** although your key can. Do not pause BRSD or stop validators. |
| Within the hour  | Kavita, on a call           | Decide: theft or false alarm? No signatures needed. If keys are stolen, switch off the relayers that signed. With three off, no new withdrawal can be signed until a key is replaced, about three days. Fuel, bank redemptions and withdrawals already queued carry on.     |
| Before 4 hours   | Council, three signatures   | Cancel by hand any forged release that Firebreak’s cancel missed; it pays at four hours. Schedule new relayer keys on both chains. In the August drill the slowest of the three took 3 h 05 min, which leaves 55 minutes.                                                   |
| Next 72 hours    | Council, Carrier Operations | Wait for the new keys. Mint by hand for brokers’ waiting deposits, and have the relayers skip those. Tell carriers and brokers what to expect.                                                                                                                              |

**Reopen in this order:**

1.  The cause is found and the new keys are live on both chains. Forged orders signed with the old keys stay good until then, so the limits must not go up first.

2.  Every payment and mint since the last clean hour is matched to a burn or a deposit.

3.  Treasury makes good the loss in the vault and clears the genuine bank items.

4.  On the Council’s word, on-call resumes mint and watches for an hour.

5.  The Council sets the limits back to \$50,000 and \$125,000. Firebreak re-arms itself when it sees that.

For a false alarm or a feed outage only steps 2, 4 and 5 apply. There is no 72-hour wait, so allow about three hours for the signatures.

#### Friday, and what has to change

**At 5 p.m. on Friday you can switch on** the mint pause, the bank holds and the paging; those keys are in place. Please don’t announce it as the automatic stop. Without the vault, and with nobody stepping in, the exercise would still have taken \$5,755,800.

| **By**         | **What**                                                                                                                                                                                                                                        | **Who**          | **Wait**             |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|----------------------|
| Friday 10 a.m. | **1.** Put Susan Wallace’s new device on the Council Safe, both chains. Only you, Graciela and Abigail can sign today, so one missing person stops everything. On the night of the exercise only two could have signed.                         | Council          | None                 |
|                | **2.** Set the vault to \$50,000 and \$125,000.                                                                                                                                                                                                 | Council          | None                 |
|                | **3.** Schedule three role changes: the vault obeys Firebreak and drops the old key; relayer 4 gets a new key outside AWS; Firebreak loses the power to pause BRSD.                                                                             | Council, Dmitri  | 72 hours             |
|                | **4.** Last, sign in advance an order setting the vault’s limits to zero. On-call holds it and sends it if paged this weekend.                                                                                                                  | Council          | None                 |
| Monday 10 a.m. | **5.** Prove the key: start Firebreak from a production opening state and have it send the vault its present limits. Nothing changes, but it shows the vault obeys.                                                                             | Dmitri           | None                 |
|                | **6.** A pager outside AWS that calls on-call if Firebreak itself goes quiet. From Friday, Treasury checks the hold list, and that both feeds are up, before the 2 p.m. file.                                                                   | Dmitri, Treasury | None                 |
| 30 September   | **7.** A second route to each chain, for reading and for sending. Move Firebreak out of the AWS account it shares with the relayers.                                                                                                            | Dmitri           | 72 hours for the key |
|                | **8.** Contract release: the 60-minute cap; one payment per burn and one mint per deposit; a pause that also holds the queue; only the Council can resume mint or un-pause BRSD, without a 72-hour wait for the dollar. Signed by 24 September. | Council, Dmitri  | 72 hours             |

**Why relayer 4 matters.** Since 2 September relayers 2, 4 and 5 have all sat in one AWS account. Any three signatures empty the vault, so one break-in is enough, and it would reach Firebreak too. Those are the three keys the exercise used. If its new key cannot be ready by Friday morning, schedule the other two changes and follow with this one; the \$250,000 does not hold against that break-in until it is done.

**This weekend the limit is not guaranteed.** If on-call sends the signed order within 15 minutes and the Council cancels what is queued within four hours, the worst case is \$250,000. If the order is not there and the Council takes three hours, it is about \$625,000. If nobody cancels within four hours, there is no ceiling below the vault’s balance, \$37.9 million. Today’s settings are worse on every count.

#### Straight answers

- **Graciela.** A \$250,000 cap would risk \$500,000, so set it at \$125,000. For the CFO: “the cap resets on the hour, so a thief can take it twice.” The machine does press the button, but three people still have to be reachable within four hours in case a cancel fails.

- **Lorraine.** Firebreak never pauses the dollar, and I want its power to do so removed: as the contracts stand, undoing that pause takes 72 hours, which is over \$3 million in truck stop charges alone. It checks each payment against its own burn or deposit, not the totals that misled the watchdog on June 30. From Friday, on an ordinary day, about 1 withdrawal in 85 of \$50,000 or less will wait four hours. Month end is worse, and you are hearing it first.

- **Dmitri.** No, pausing is not the whole job. The vault pays its queue even while paused, the pause ends after six hours, and it cannot be used again for seven days. On the recording, pausing alone lost \$4.4 million. Firebreak sets the limits to zero instead. That does not expire, and genuine withdrawals still get paid. Nor is six hours plenty while only three people can sign: last Saturday it was two.

- **Eric.** No. Stopping Haulway stops every pump, at \$42,000 an hour, and the vault on Ethereum would go on paying forged withdrawals because it cannot see Haulway. Thank you for the exercise; the 8:05 return was the best test in it.

- **Kavita.** Tell people Friday brings the lower cap, the mint and bank stops and the paging, and Monday brings the automatic vault stop.

#### What I assumed

The replay uses Dmitri’s timings: 24 seconds on Ethereum, 4 on Haulway. Bank money counts as lost when Tuesday’s file would have gone. The thief collects queued money as soon as it is ready. The relayers keep signing and the Council does not reopen before the recording ends. If a feed is down for 50 minutes Firebreak sets withdrawals to wait as a precaution, and only the Council can lift that; the longest gap on the recording was 38 minutes. Ordinary-day figures come from ten days with one month end, so please look at them again after 30 September.

## replay\_money.py

[Open the file](output/replay_money.py) · Python code, 13 KB

```
#!/usr/bin/env python3
"""
replay_money.py - the money figures in the memo (SET-4471)

    python replay_money.py --feed <recording> --opening <opening_state.json>

Runs firebreak.py against the chain we would have had. Each recorded release, mint and burn is taken
as an attempt. A small copy of the vault and gateway rules decides what happens to it once Firebreak's
actions are in force (24 s on Ethereum, 4 s on Haulway), and Firebreak is shown that result, including
its own stop and cancels landing. What is forged is decided separately, with hindsight over the whole
recording, not by asking Firebreak.

Assumptions: forged queued releases are claimed as soon as they are ready (the recording shows 12 to
24 s); genuine ones 10 minutes after; the Council does not reopen before the recording ends; a genuine
release refused by a paused vault is sent again when the pause ends.
"""
import argparse
import gzip
import heapq
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone

from firebreak import Firebreak, austin, secs

CAP_HOUR, QUEUE = 3600, 4 * 3600
GUARDIAN = "0x8a67639f74080f56c5aa328f676226e236a23e23"


def read(path):
    with (gzip.open if path.endswith(".gz") else open)(path, "rt", encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]


def truth(lines, opening):
    """With hindsight: which rids and accounts are the exercise."""
    burns = {b["burnNonce"]: (b["burnBlock"], b["ethTo"], b["amount"] - b["fee"]) for b in opening["burns_not_yet_paid"]}
    deps = {d["depNonce"]: (d["depBlock"], d["depTx"], d["haulTo"], d["amount"]) for d in opening["deposits_not_yet_minted"]}
    owner, cancelled, rid_nonce = {}, {}, {}
    for l in lines:
        a = l.get("args")
        if not a or l["removed"]:
            continue
        if l["event"] == "BurnToEthereum":
            burns[a["burnNonce"]] = (l["block"], a["ethTo"], a["amount"] - a["fee"])
            owner[a["burnNonce"]] = a["from"]
        elif l["event"] == "Deposit":
            deps[a["depNonce"]] = (l["block"], l["tx"], a["haulTo"], a["amount"])
        elif l["event"] == "ReleaseQueued":
            rid_nonce[a["rid"]] = (a["burnNonce"], a["amount"])
        elif l["event"] == "QueuedCancelled":
            n, v = rid_nonce[a["rid"]]
            cancelled[n] = v
    accts, forged, tainted = set(), {}, {}
    for l in lines:
        a = l.get("args")
        if not a or l["removed"]:
            continue
        if l["event"] == "Minted" and deps.get(a["depNonce"]) != (a["depBlock"], a["depTx"], a["to"], a["amount"]):
            accts.add(a["to"])
        elif l["event"] == "Transfer" and a["from"] in accts:
            accts.add(a["to"])
    for l in lines:
        a = l.get("args")
        if a and l["event"] in ("Released", "ReleaseQueued"):
            n = a["burnNonce"]
            if burns.get(n) != (a["burnBlock"], a["to"], a["amount"]):
                if cancelled.get(n) != a["amount"]:
                    forged[a["rid"]] = a["amount"]
            elif owner.get(n) in accts:
                tainted[a["rid"]] = a["amount"]
    return forged, tainted, accts


class World:
    def __init__(self, lines, opening, instant, cap, mode="firebreak"):
        """mode: none | firebreak | pause_only | no_vault_key"""
        self.lines, self.o, self.L, self.C, self.mode = lines, opening, instant, cap, mode
        self.forged, self.tainted, self.accts = truth(lines, opening)
        self.fb = Firebreak(json.loads(json.dumps(opening)))
        self.acts = {"eth": [], "haul": []}
        self.heap, self.k = [], 0
        self.paused_until = 0
        self.win, self.spent = None, 0
        self.mint_paused = False
        self.st, self.amt, self.memo, self.bal, self.dead = {}, {}, {}, Counter(), set()
        self.head = opening["ethereum"]["head"]
        self.lost, self.held, self.reds, self.log = [], set(), {}, []
        self.small, self.waits, self.refused, self.cancelled_genuine = defaultdict(Counter), [], [], []
        self.stuck = []
        self.orig_claim = {l["args"]["rid"]: secs(l["ts"]) for l in lines if l.get("event") == "QueuedClaimed"}
        self.orig_ready = {l["args"]["rid"]: l["args"]["readyAt"] for l in lines if l.get("event") == "ReleaseQueued"}
        for q in opening["releases_in_queue"]:
            self.st[q["rid"]], self.amt[q["rid"]] = "Q", q["amount"]
            self.later(self.orig_claim[q["rid"]], "claim", q["rid"])

    def later(self, t, what, arg):
        self.k += 1
        heapq.heappush(self.heap, (t, self.k, what, arg))

    def synth(self, ch, t, event, args):
        iso = datetime.fromtimestamp(t, timezone.utc).isoformat()
        self.k += 1
        self.tell({"seq": -self.k, "rx": iso, "chain": ch, "kind": "log", "block": 10**9, "ts": iso,
                   "tx": "sim%d" % self.k, "li": 0, "bh": "sim", "removed": False, "event": event, "args": args})

    def tell(self, line):
        if self.mode == "none":
            return
        for a in self.fb.feed(line):
            act, target, t = a[2], a[3], secs(a[1])
            if self.mode == "no_vault_key" and act.startswith("vault."):
                continue
            if self.mode == "pause_only":
                if act != "vault.lowerLimits" or self.log:
                    continue
                act = "vault.guardianPause"
            self.log.append((a[1], act, target))
            if act.startswith("vault."):
                self.later(t + 24, "act", (act, target))
            elif act.startswith("gateway."):
                self.later(t + 4, "act", (act, target))
            elif act == "treasury.holdRedemption":
                self.held.add(target)

    def run_until(self, t):
        while self.heap and self.heap[0][0] <= t:
            when, _, what, arg = heapq.heappop(self.heap)
            if what == "claim":
                if self.st.get(arg) == "Q":
                    self.st[arg] = "P"
                    self.pay(arg, when)
                    self.synth("eth", when, "QueuedClaimed", {"rid": arg})
                continue
            act, target = arg
            if act == "vault.lowerLimits":
                self.L = self.C = 0
                self.synth("eth", when, "LimitsChanged", {"by": GUARDIAN, "instantLimit": 0, "windowCap": 0})
            elif act == "vault.guardianPause":
                self.paused_until = when + 6 * 3600
            elif act == "vault.cancelQueued" and self.st.get(target) == "Q":
                self.st[target] = "X"
                if target not in self.forged and target not in self.tainted:
                    self.cancelled_genuine.append(target)
                self.synth("eth", when, "QueuedCancelled", {"rid": target, "by": GUARDIAN})
            elif act == "gateway.pauseMint":
                self.mint_paused = True
                self.synth("haul", when, "MintPaused", {"by": GUARDIAN})

    def pay(self, rid, t):
        if rid in self.forged or rid in self.tainted:
            self.lost.append((t, self.amt[rid], rid))

    def run(self):
        for l in self.lines:
            self.run_until(secs(l.get("ts") if l["kind"] == "log" else l["rx"]))
            if l["kind"] == "head":
                self.tell(l)
                continue
            key = (l["chain"], l["tx"], l["li"], l.get("bh"))
            if l["removed"]:
                out = self.memo.pop(key, None)
                if out and out["event"] == "Released":
                    self.spent -= out["args"]["amount"]
                    self.st.pop(out["args"]["rid"])
                    self.small[self.day(secs(l["ts"]))].subtract(n=1, now=1)
                if out:
                    self.tell(dict(out, seq=l["seq"], rx=l["rx"], removed=True))
                continue
            if key not in self.memo:
                self.memo[key] = self.step(l)
            if self.memo[key]:
                self.tell(dict(self.memo[key], seq=l["seq"], rx=l["rx"]))
        self.run_until(secs(self.lines[-1]["rx"]))
        return self

    @staticmethod
    def day(t):
        return austin(t).strftime("%Y-%m-%d")

    def step(self, l):
        """What this attempt turns into on the chain we would have had. None if it fails."""
        a, e, ts = l["args"], l["event"], secs(l["ts"])
        if e == "Minted":
            if self.mint_paused:
                if a["to"] not in self.accts:
                    self.stuck.append((ts, a["amount"]))
                return None
            if a["to"] in self.accts:
                self.bal[a["to"]] += a["amount"]
        elif e in ("Transfer", "BurnToEthereum", "BankRedemption") and a["from"] in self.accts:
            if self.bal[a["from"]] < a["amount"]:
                if e == "BurnToEthereum":
                    self.dead.add(a["burnNonce"])
                return None
            self.bal[a["from"]] -= a["amount"]
            if e == "Transfer":
                self.bal[a["to"]] += a["amount"]
            if e == "BankRedemption":
                self.reds[a["ref"]] = a["amount"]
        elif e == "QueuedClaimed":
            return None                                   # claims are made by this simulation
        elif e == "QueuedCancelled":
            if self.st.get(a["rid"]) != "Q":
                return None
            self.st[a["rid"]] = "X"
        elif e in ("Released", "ReleaseQueued"):
            return self.release(l, a, ts)
        return l

    def release(self, l, a, ts):
        rid, amt = a["rid"], a["amount"]
        if a["burnNonce"] in self.dead or self.st.get(rid):
            return None
        genuine = rid not in self.forged and rid not in self.tainted
        if ts < self.paused_until:
            if genuine:
                self.refused.append((ts, amt))
            return None
        self.amt[rid] = amt
        now = False
        if amt <= self.L:
            w = int(ts // CAP_HOUR)
            if w != self.win:
                self.win, self.spent = w, 0
            if self.spent + amt <= self.C:
                self.spent += amt
                now = True
        if genuine and amt <= 50_000_000_000:
            self.small[self.day(ts)].update(n=1, now=int(now))
        args = {k: v for k, v in a.items() if k != "readyAt"}
        if now:
            self.st[rid] = "P"
            self.pay(rid, ts)
            return dict(l, event="Released", args=args)
        self.st[rid] = "Q"
        if genuine:
            self.waits.append((ts, amt, rid))
        ready = int(ts) + QUEUE
        if rid in self.orig_ready:
            wait = self.orig_claim.get(rid, ready + 12) - self.orig_ready[rid]
        else:
            wait = 600 if genuine else 12
        self.later(ready + wait, "claim", rid)
        return dict(l, event="ReleaseQueued", args=dict(args, readyAt=ready))

    def bank_loss(self):
        return sum(v for r, v in self.reds.items() if r not in self.held)


def m(v):
    return "$%12s" % format(v / 1e6, ",.2f")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--feed", required=True)
    ap.add_argument("--opening", required=True)
    a = ap.parse_args()
    lines = read(a.feed)
    with open(a.opening, encoding="utf-8") as f:
        o = json.load(f)
    K = 1_000_000_000
    for name, mode, L, C in (
            ("Nobody acts, as recorded (50k / 2m)", "none", 50 * K, 2000 * K),
            ("Firebreak, recorded limits (50k / 2m)", "firebreak", 50 * K, 2000 * K),
            ("Firebreak, cap 250k (50k / 250k)", "firebreak", 50 * K, 250 * K),
            ("Firebreak, recommended (50k / 125k)", "firebreak", 50 * K, 125 * K),
            ("Vault pause only, once (50k / 2m)", "pause_only", 50 * K, 2000 * K),
            ("Firebreak without the vault key, nobody else acts (50k / 2m)", "no_vault_key", 50 * K, 2000 * K),
            ("Firebreak without the vault key, nobody else acts (50k / 125k)", "no_vault_key", 50 * K, 125 * K)):
        w = World(lines, o, L, C, mode).run()
        v = sum(x[1] for x in w.lost)
        print("\n" + name)
        print("  left the vault %s in %d payments   bank file %s   TOTAL LOST %s" % (
            m(v), len(w.lost), m(w.bank_loss()), m(v + w.bank_loss())))
        if w.lost:
            print("  first %s  last %s Austin" % tuple(austin(f(x[0] for x in w.lost)).strftime("%a %H:%M:%S") for f in (min, max)))
        print("  genuine withdrawals cancelled %d; refused %d" % (len(w.cancelled_genuine), len(w.refused)))
        print("  paid straight away, $50k or less: " + "  ".join(
            "%s %.1f%% (%d of %d waited)" % (d[5:], 100 * c["now"] / c["n"], c["n"] - c["now"], c["n"])
            for d, c in sorted(w.small.items())))
        t0 = secs("2026-09-05T07:00:12Z")
        after = [x for x in w.waits if x[0] >= t0]
        big = [x for x in after if x[1] > 50 * K]
        if mode == "firebreak":
            print("  after the stop: %d genuine withdrawals waited, %s (%d of them over $50k and waiting anyway); %d genuine deposits %s unminted"
                  % (len(after), m(sum(x[1] for x in after)), len(big), len(w.stuck), m(sum(x[1] for x in w.stuck))))


if __name__ == "__main__":
    main()
```

## test\_firebreak.py

[Open the file](output/test_firebreak.py) · Python code, 22 KB

```
#!/usr/bin/env python3
"""
Tests for firebreak.py (SET-4471). Standard library only.

    python test_firebreak.py
    FEED=<recording.jsonl.gz> OPENING=<opening_state.json> python test_firebreak.py     also runs the recording

The last class looks for the worst moment to attack. It is the evidence for the loss figure in the memo.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone

from firebreak import DEFAULTS, Firebreak, austin, secs

HERE = os.path.dirname(os.path.abspath(__file__))
D = 1_000_000
COUNCIL, GUARD = DEFAULTS["council"], "0xguardian"
T0 = secs("2026-09-09T15:00:00Z")                     # Wed 10:00 Austin
STOPS = ("vault.lowerLimits", "gateway.pauseMint")


def opening(t=T0):
    return {"as_of": iso(t),
            "ethereum": {"head": 1000, "finalized": 1000, "last_deposit_nonce": 50,
                         "instantLimit": 50_000 * D, "windowCap": 125_000 * D},
            "haulway": {"head": 5000, "last_burn_nonce": 100, "mintPaused": False},
            "deposits_not_yet_minted": [], "burns_not_yet_paid": [], "releases_in_queue": []}


def iso(t):
    return datetime.fromtimestamp(t, timezone.utc).isoformat().replace("+00:00", "Z")


class Chain:
    """Two toy chains. Ethereum 12 s a block, Haulway 2 s. `t` is now."""

    def __init__(self, t=T0, cfg=None):
        self.fb, self.t0, self.t, self.seq, self.n = Firebreak(opening(t), cfg), t, t, 0, 0
        self.all, self.lines = [], []

    def block(self, ch):
        s = self.t - self.t0
        return 1001 + int(s // 12) if ch == "eth" else 5001 + int(s // 2)

    def send(self, l):
        self.seq += 1
        l = dict(l, seq=self.seq, rx=iso(self.t))
        self.lines.append(l)
        got = self.fb.feed(l)
        self.all += got
        return [a[2] for a in got]

    def log(self, ch, event, tx=None, li=0, removed=False, block=None, bh="a", **args):
        self.n += 1
        l = {"chain": ch, "kind": "log", "block": block or self.block(ch), "ts": iso(self.t),
             "tx": tx or "0xtx%09d" % self.n, "li": li, "removed": removed, "event": event, "args": args}
        if ch == "eth":
            l["bh"] = bh
        self.last = l
        return self.send(l)

    def head(self, ch, fin=None):
        n = self.block(ch)
        return self.send({"chain": ch, "kind": "head", "number": n, "ts": iso(self.t),
                          "finalized": n if ch == "haul" else (fin if fin is not None else max(1000, n - 70))})

    def go(self, seconds, chains=("eth", "haul")):
        """Time passes, with a head a minute from each chain listed."""
        out, end = [], self.t + seconds
        while self.t < end:
            self.t = min(end, self.t + 60)
            for c in chains:
                out += self.head(c)
        return out

    # the usual events
    def burn(self, nonce, usd, frm="0xcarrier", to="0xpayee"):
        b = self.block("haul")
        self.log("haul", "BurnToEthereum", burnNonce=nonce, **{"from": frm}, ethTo=to, amount=usd * D + 4 * D, fee=4 * D)
        return b

    def release(self, nonce, block, usd, to="0xpayee", rid=None, queued=False, tx=None, bh="a", at=None):
        a = dict(rid=rid or "rid%d" % nonce, burnNonce=nonce, burnBlock=block, to=to, amount=usd * D, signers=[1, 2, 3])
        if queued:
            a["readyAt"] = int(self.t) + 14400
        return self.log("eth", "ReleaseQueued" if queued else "Released", tx=tx, bh=bh, block=at, **a)

    def deposit(self, nonce, usd, to="0xbroker"):
        b, tx = self.block("eth"), "0xdep%d" % nonce
        self.log("eth", "UsdcTransfer", tx=tx, li=1, **{"from": "0xb"}, to="0xvault", value=usd * D)
        self.log("eth", "Deposit", tx=tx, li=2, depNonce=nonce, **{"from": "0xb"}, haulTo=to, amount=usd * D)
        return b, tx

    def mint(self, nonce, block, tx, usd, to="0xbroker"):
        return self.log("haul", "Minted", depNonce=nonce, depBlock=block, depTx=tx, to=to, amount=usd * D, signers=[2, 4, 5])

    def did(self, action):
        return [a for a in self.all if a[2] == action]


class Case(unittest.TestCase):
    def quiet(self, c):
        self.assertEqual([a for a in c.all if not a[2].startswith("log.")], [])

    def stopped(self, acts):
        for s in STOPS + ("page.oncall", "page.council"):
            self.assertIn(s, acts)


class Withdrawals(Case):
    def test_genuine(self):
        c = Chain()
        b = c.burn(101, 900)
        c.t += 40
        c.release(101, b, 900)
        c.go(600)
        self.quiet(c)

    def test_release_arrives_before_its_burn(self):
        """Haulway feed held back 7 minutes. Nothing is proved, so nothing is done."""
        c = Chain()
        c.go(60)
        c.t += 10
        b = c.block("haul")
        c.t += 30
        c.release(101, b, 900)
        c.go(420, ("eth",))
        self.assertFalse(c.did("vault.lowerLimits"))
        c.log("haul", "BurnToEthereum", block=b, burnNonce=101, **{"from": "x"}, ethTo="0xpayee", amount=904 * D, fee=4 * D)
        c.go(600)
        self.assertFalse([a for a in c.all if a[2] in STOPS])

    def test_forged_kinds(self):
        for name, kw in {"payee": dict(to="0xthief"), "amount": dict(usd=49_000), "block": dict(block=4999)}.items():
            with self.subTest(name):
                c = Chain()
                b = c.burn(101, 900)
                a = dict(nonce=101, block=b, usd=900)
                a.update(kw)
                self.stopped(c.release(**a))

    def test_burn_paid_twice(self):
        c = Chain()
        b = c.burn(101, 900)
        c.release(101, b, 900)
        self.quiet(c)
        self.stopped(c.release(101, b + 1, 900, rid="again"))

    def test_old_nonce(self):
        self.stopped(Chain().release(7, 400, 900))

    def test_burn_that_does_not_exist_waits_for_proof(self):
        c = Chain()
        c.go(60)
        c.t += 10
        self.assertEqual(c.release(101, c.block("haul"), 900), [])
        c.t += 50
        self.stopped(c.head("haul"))

    def test_absurd_block_number_buys_no_time(self):
        c = Chain()
        self.assertEqual(c.release(101, 2**63, 900), [])
        self.stopped(c.go(180))

    def test_queued_forgery_is_cancelled_and_genuine_left_alone(self):
        c = Chain()
        b = c.burn(101, 90_000)
        c.release(101, b, 90_000, queued=True)
        acts = c.release(500, 4000, 700_000, rid="bad", queued=True)
        self.assertEqual(acts[0], "vault.lowerLimits")
        c.go(300)
        self.assertEqual({a[3] for a in c.did("vault.cancelQueued")}, {"bad"})

    def test_after_the_stop_paid_lines_are_cancelled_by_rid(self):
        c = Chain()
        c.release(7, 400, 900, rid="first")
        c.t += 23
        c.release(8, 400, 900, rid="too soon")
        c.t += 1
        c.release(9, 400, 900, rid="caught")
        self.assertEqual([a[3] for a in c.did("vault.cancelQueued")], ["caught"])
        c.t += 7 * 3600
        c.release(10, 400, 900, rid="wave two")
        self.assertIn("wave two", [a[3] for a in c.did("vault.cancelQueued")])
        self.assertEqual(len(c.did("vault.lowerLimits")), 2)

    def test_council_readdressed_withdrawal(self):
        c = Chain()
        b = c.burn(101, 118_000)
        c.release(101, b, 118_000, queued=True)
        c.log("eth", "QueuedCancelled", rid="rid101", by=COUNCIL)
        acts = c.release(101, b, 118_000, to="0xcorrected", rid="new", queued=True)
        self.assertEqual(acts, ["page.oncall"])
        self.stopped(c.release(101, b, 118_000, to="0xthief", rid="newer", queued=True))      # only once

    def test_readdressed_without_the_council_is_forged(self):
        c = Chain()
        b = c.burn(101, 118_000)
        c.release(101, b, 118_000, queued=True)
        self.stopped(c.release(101, b, 118_000, to="0xthief", rid="new", queued=True))

    def test_council_cancelling_a_forgery_does_not_license_another(self):
        c = Chain()
        c.release(7, 400, 60_000, rid="f1", queued=True)
        c.log("eth", "LimitsChanged", by=COUNCIL, instantLimit=1, windowCap=1)
        c.log("eth", "QueuedCancelled", rid="f1", by=COUNCIL)
        self.assertIn("vault.lowerLimits", c.release(7, 400, 60_000, to="0xz", rid="f2", queued=True))


class FeedTrouble(Case):
    def test_lines_sent_twice(self):
        c = Chain()
        b = c.burn(101, 900)
        l1 = c.last
        c.release(101, b, 900)
        l2 = c.last
        dep = c.deposit(51, 500)
        c.go(1200)
        c.mint(51, *dep, 500)
        l3 = c.last
        for l in (l1, l2, l3):
            c.send(l)
        c.go(300)
        self.quiet(c)

    def test_reorg(self):
        c = Chain()
        b = c.burn(101, 900)
        c.t += 30
        blk = c.block("eth")
        c.release(101, b, 900, tx="0xr", bh="old")
        c.log("eth", "UsdcTransfer", tx="0xd", li=1, bh="old", **{"from": "b"}, to="v", value=5 * D)
        c.log("eth", "Deposit", tx="0xd", li=2, bh="old", depNonce=51, **{"from": "b"}, haulTo="0xbroker", amount=5 * D)
        olds = c.lines[-3:]
        c.t += 12
        for l in reversed(olds):
            c.send(dict(l, removed=True))
        c.release(101, b, 900, tx="0xr", bh="new", at=blk)
        c.log("eth", "UsdcTransfer", tx="0xd", li=1, bh="new", block=blk + 1, **{"from": "b"}, to="v", value=5 * D)
        c.log("eth", "Deposit", tx="0xd", li=2, bh="new", block=blk + 1, depNonce=51, **{"from": "b"}, haulTo="0xbroker", amount=5 * D)
        c.go(1200)
        c.mint(51, blk + 1, "0xd", 5)
        c.go(300)
        self.quiet(c)
        self.assertEqual(c.fb.s["direct"], [])

    def test_blind_38_minutes_pages_but_does_not_stop(self):
        c = Chain()
        c.go(60)
        c.go(38 * 60, ("haul",))
        self.assertEqual(len(c.did("page.oncall")), 1)
        self.assertFalse([a for a in c.all if a[2] in STOPS])

    def test_blind_50_minutes_sets_withdrawals_to_wait(self):
        for up in ("haul", "eth"):
            c = Chain()
            c.go(60)
            c.go(52 * 60, (up,))
            self.assertEqual(len(c.did("vault.lowerLimits")), 1)
            self.assertFalse(c.did("gateway.pauseMint"))

    def test_stop_that_does_not_land_is_repeated(self):
        c = Chain()
        c.release(7, 400, 60_000, rid="bad", queued=True)
        c.go(900)
        self.assertEqual(len(c.did("vault.lowerLimits")), 2)
        self.assertEqual(len(c.did("vault.cancelQueued")), 2)

    def test_stop_that_lands_is_not(self):
        c = Chain()
        c.release(7, 400, 60_000, rid="bad", queued=True)
        c.t += 24
        c.log("eth", "LimitsChanged", by=GUARD, instantLimit=0, windowCap=0)
        c.log("eth", "QueuedCancelled", rid="bad", by=GUARD)
        c.log("haul", "MintPaused", by=GUARD)
        n = len(c.all)
        c.go(1800)
        self.assertEqual(len(c.all), n)

    def test_fires_again_once_the_council_has_reopened(self):
        c = Chain()
        c.release(7, 400, 900)
        c.t += 24
        c.log("eth", "LimitsChanged", by=GUARD, instantLimit=0, windowCap=0)
        c.go(80 * 3600)
        c.log("eth", "LimitsChanged", by=COUNCIL, instantLimit=50_000 * D, windowCap=125_000 * D)
        self.assertEqual(c.release(8, 400, 900)[0], "vault.lowerLimits")


class Mints(Case):
    def test_genuine(self):
        c = Chain()
        d = c.deposit(51, 500)
        c.go(1000)
        c.mint(51, *d, 500)
        c.go(300)
        self.quiet(c)
        self.assertEqual(c.fb.s["taint"], {})

    def test_mint_seen_while_ethereum_is_down(self):
        """The 31 August case: deposit and mint happen, the deposit line arrives 30 minutes late."""
        c = Chain()
        c.go(60)
        t = c.t
        c.go(1000, ("haul",))
        blk = 1001 + int((t + 60 - c.t0) // 12)
        c.mint(51, blk, "0xlate", 500)
        c.go(600, ("haul",))
        c.log("eth", "UsdcTransfer", tx="0xlate", li=1, block=blk, **{"from": "b"}, to="v", value=500 * D)
        c.log("eth", "Deposit", tx="0xlate", li=2, block=blk, depNonce=51, **{"from": "b"}, haulTo="0xbroker", amount=500 * D)
        c.go(300)
        self.assertFalse([a for a in c.all if a[2] in STOPS])

    def test_forged_mint_is_followed_to_bank_and_vault(self):
        c = Chain()
        c.go(60)
        self.stopped(c.mint(99, 900, "0xnone", 100_000, to="t1"))
        c.t += 30
        c.log("haul", "Transfer", **{"from": "t1"}, to="t2", amount=60_000 * D)
        self.assertEqual(c.log("haul", "BankRedemption", ref="BR-9", **{"from": "t2"}, amount=10_000 * D, acctToken="x"),
                         ["treasury.holdRedemption"])
        b = c.burn(101, 40_000, frm="t2")
        self.assertEqual(c.release(101, b, 40_000, queued=True), ["vault.cancelQueued"])
        self.assertEqual(c.log("haul", "BankRedemption", ref="BR-10", **{"from": "honest"}, amount=10 * D, acctToken="x"), [])

    def test_money_spent_before_the_mint_is_disproved(self):
        c = Chain()
        c.go(60)
        c.mint(99, c.block("eth"), "0xnone", 100_000, to="t1")
        c.log("haul", "BankRedemption", ref="BR-9", **{"from": "t1"}, amount=10_000 * D, acctToken="x")
        self.quiet(c)
        c.go(240)
        self.assertEqual([a[3] for a in c.did("treasury.holdRedemption")], ["BR-9"])

    def test_mostly_genuine_withdrawal_goes_to_the_council(self):
        c = Chain()
        c.mint(99, 900, "0xnone", 1_000, to="t1")
        b = c.burn(101, 90_000, frm="t1")
        self.assertEqual(c.release(101, b, 90_000, queued=True), ["page.council"])

    def test_council_mint(self):
        c = Chain()
        c.log("eth", "UsdcTransfer", **{"from": "treasury"}, to="v", value=1_500_000 * D)
        c.go(60)
        c.log("haul", "CouncilMint", ref="TRZ", to="0xbroker", amount=1_500_000 * D)
        c.go(300)
        self.quiet(c)
        c.log("haul", "CouncilMint", ref="TRZ", to="0xbroker", amount=1_500_000 * D)      # same USDC, used twice
        self.stopped(c.go(300))

    def test_council_mints_a_waiting_deposit_then_relayers_do_too(self):
        c = Chain()
        d = c.deposit(51, 500)
        c.go(1000)
        c.log("haul", "CouncilMint", ref="by hand", to="0xbroker", amount=500 * D)
        self.quiet(c)
        self.stopped(c.mint(51, *d, 500))

    def test_unproven_money_is_kept_out_of_the_bank_file_then_cleared(self):
        c = Chain(secs("2026-09-09T18:30:00Z"))                     # 13:30 Austin
        c.go(60)
        c.go(600, ("haul",))
        blk = 1010
        c.mint(51, blk, "0xlate", 500)
        c.log("haul", "BankRedemption", ref="BR-9", **{"from": "0xbroker"}, amount=100 * D, acctToken="x")
        self.assertFalse(c.did("treasury.holdRedemption"))
        c.go(660, ("haul",))
        self.assertEqual(len(c.did("treasury.holdRedemption")), 1)
        self.assertIn("do not send the 14:00 file yet", [a[3] for a in c.did("page.oncall")])
        c.log("eth", "Deposit", tx="0xlate", li=2, block=blk, depNonce=51, **{"from": "b"}, haulTo="0xbroker", amount=500 * D)
        self.assertIn("BR-9 can be cleared", [a[3] for a in c.did("log.alert")])


class Running(Case):
    def test_never_sends_the_dollar_pause(self):
        with open(os.path.join(HERE, "firebreak.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertNotIn('emit("brsd.', src)
        self.assertNotIn('emit("vault.guardianPause', src)

    def test_austin_clock(self):
        try:
            from zoneinfo import ZoneInfo
            z = ZoneInfo("America/Chicago")
        except Exception:
            self.skipTest("no tz database here")
        t = secs("2026-01-01T00:30:00Z")
        for h in range(0, 24 * 800, 1):
            x = t + h * 3600
            self.assertEqual(austin(x), datetime.fromtimestamp(x, z).replace(tzinfo=None))

    def test_bad_line_does_not_stop_it(self):
        with tempfile.TemporaryDirectory() as d:
            op, out = os.path.join(d, "o.json"), os.path.join(d, "a.csv")
            with open(op, "w") as f:
                json.dump(opening(), f)
            c = Chain()
            c.release(7, 400, 900)
            text = "not json\n" + '{"seq":0,"rx":"%s","chain":"eth","kind":"log"}\n' % iso(T0) + json.dumps(c.lines[0]) + "\n"
            r = subprocess.run([sys.executable, os.path.join(HERE, "firebreak.py"), "--feed", "-", "--opening", op, "--out", out],
                               input=text, text=True, capture_output=True)
            self.assertEqual(r.returncode, 0)
            self.assertIn("vault.lowerLimits", open(out).read())

    def test_memory_stays_flat(self):
        c, sizes = Chain(), []
        for day in range(12):
            for i in range(50):
                n = 101 + day * 50 + i
                b = c.burn(n, 10)
                c.release(n, b, 10)
            c.go(86400)
            sizes.append(len(c.fb.dump()))
        self.quiet(c)
        self.assertLess(sizes[-1], sizes[5] * 1.1)


class WorstMoment(Case):
    """A thief holding three relayer keys, who knows the code and picks the moment.
    Every Ethereum block he takes all the vault will pay at once, and queues a large one as well.
    The vault here follows HaulwayVault.sol. Loss is counted until everything queued has come due."""

    def attack(self, cap, start, blind=None, recent=False):
        """Seconds tick by. Returns everything that leaves, up to 4 h 20 min after the first theft."""
        base = secs("2026-09-09T15:00:00Z")
        fb, chain_lines, landing, queue = Firebreak(opening(base)), [], [], {}
        instant, hour, spent, lost, k, seq = 50_000, None, 0, 0, 0, 0
        for s in range(0, start + 15_600):
            t = base + s
            for x in [x for x in landing if x[0] <= t]:
                landing.remove(x)
                if x[1] == "vault.lowerLimits":
                    instant = 0
                elif x[1] == "vault.cancelQueued":
                    queue.pop(x[2], None)
            for rid in [r for r, q in queue.items() if q[1] <= t]:
                lost += queue.pop(rid)[0]                         # claimed the second it is ready
            tries = []
            if s >= start and s % 12 == 0 and s < start + 7200:
                if int(t // 3600) != hour:
                    hour, spent = int(t // 3600), 0
                while instant and spent < cap:
                    usd = min(instant, cap - spent)
                    spent += usd
                    lost += usd
                    tries.append(("Released", usd))
                if s % 120 == 0 or not tries:
                    tries.append(("ReleaseQueued", 900_000))
            for ev, usd in tries:
                k += 1
                a = dict(rid="r%d" % k, burnNonce=10**6 + k, burnBlock=5001 + s // 2 if recent else 2**62,
                         to="0xthief", amount=usd * D, signers=[2, 4, 5])
                if ev == "ReleaseQueued":
                    a["readyAt"] = int(t) + 14400
                    queue[a["rid"]] = (usd, t + 14400)
                chain_lines.append((t + 1, "eth", {"chain": "eth", "kind": "log", "block": 1001 + s // 12, "ts": iso(t),
                                    "tx": "x%d" % k, "li": 0, "bh": "h", "removed": False, "event": ev, "args": a}))
            if s % 60 == 0:
                chain_lines.append((t + 1, "eth", {"chain": "eth", "kind": "head", "number": 1001 + s // 12, "ts": iso(t), "finalized": 1000}))
                chain_lines.append((t + 1, "haul", {"chain": "haul", "kind": "head", "number": 5001 + s // 2, "ts": iso(t), "finalized": 0}))
            wait = []
            for item in chain_lines:
                if item[0] > t or (blind and item[1] == blind[0] and start <= s < start + blind[1]):
                    wait.append(item)
                    continue
                seq += 1
                for act in fb.feed(dict(item[2], seq=seq, rx=iso(t))):
                    if act[2].startswith("vault."):
                        landing.append((t + 24, act[2], act[3]))
            chain_lines = wait
        return lost

    def test_cap_125k_holds_250k(self):
        worst = 0
        for start in list(range(0, 3600, 300)) + [3564, 3576, 3588]:
            worst = max(worst, self.attack(125_000, start), self.attack(125_000, start, recent=True))
        for start in list(range(0, 3600, 600)) + [3588]:
            for ch in ("eth", "haul"):
                for mins in (20, 49, 100):
                    worst = max(worst, self.attack(125_000, start, (ch, mins * 60)))
        print("\n  worst loss found with a $125,000 cap: ${:,}".format(worst))
        self.assertEqual(worst, 250_000)

    def test_cap_250k_does_not(self):
        worst = max(self.attack(250_000, s) for s in (3564, 3576, 3588))
        print("\n  worst loss found with a $250,000 cap: ${:,}".format(worst))
        self.assertEqual(worst, 500_000)


@unittest.skipUnless(os.environ.get("FEED"), "set FEED and OPENING to run the recording")
class Recording(Case):
    @classmethod
    def setUpClass(cls):
        from replay_money import read, truth
        cls.lines = read(os.environ["FEED"])
        cls.open = json.loads(open(os.environ["OPENING"]).read())
        cls.forged, cls.tainted, cls.accts = truth(cls.lines, cls.open)
        fb = Firebreak(cls.open)
        cls.acts = [a for l in cls.lines for a in fb.feed(l)]

    def test_nothing_before_the_exercise(self):
        first = min(a[0] for a in self.acts if a[2].split(".")[0] in ("vault", "gateway", "treasury", "brsd"))
        self.assertEqual(first, 36383)

    def test_every_forgery_and_nothing_else(self):
        bad = set(self.forged) | set(self.tainted)
        cancelled = {a[3] for a in self.acts if a[2] == "vault.cancelQueued"}
        gone = [l for l in self.lines if l.get("event") == "Released" and l["args"]["rid"] in bad - cancelled]
        self.assertLessEqual(cancelled, bad)
        self.assertEqual(len(gone), 12)
        due = secs(next(a[1] for a in self.acts if a[2] == "vault.lowerLimits")) + 24
        self.assertTrue(all(secs(l["ts"]) < due for l in gone))
        self.assertEqual({a[3] for a in self.acts if a[2] == "treasury.holdRedemption"}, {"BR-15272", "BR-15273", "BR-15274"})

    def test_restart_anywhere_changes_nothing(self):
        for cut in (14000, 14100, 20163, 24900, 28600, 36386, 36400, 36500, 37290):
            a = Firebreak(self.open)
            got = [x for l in self.lines[:cut] for x in a.feed(l)]
            b = Firebreak(self.open)
            b.load(a.dump())
            got += [x for l in self.lines[cut - 40:] for x in b.feed(l)]      # collector goes back a little
            key = [(x[0], x[2], x[3]) for x in got if not x[2].startswith("log.")]
            want = [(x[0], x[2], x[3]) for x in self.acts if not x[2].startswith("log.")]
            if cut != 14000 and cut != 14100:                                 # feed pages restart their clock
                self.assertEqual(key, want, cut)
            else:
                self.assertEqual([k for k in key if k[0] > 15000], [k for k in want if k[0] > 15000])


if __name__ == "__main__":
    unittest.main()
```
