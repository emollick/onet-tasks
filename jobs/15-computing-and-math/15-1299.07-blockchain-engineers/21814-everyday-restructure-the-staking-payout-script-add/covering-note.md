Cheyenne,

The new codebase is in `latir-payouts.zip`, with Waves added. Tezos and Mina match the checksums in your log for October and November, file for file. The only difference is two Waves rows at the bottom of November's carry file.

**Waves for November**

| | |
|---|---|
| Blocks | 152 |
| Reward plus fees | 307.08920000 WAVES |
| To pay | 276.07519534 WAVES to 13 people, in one mass transfer |
| Network fee | 0.008 WAVES |
| Carried | 6.81868263 for red_river_pies (on hold) and 0.07033287 for wheeler13161 (under 0.1) |

- **Checks:** A separate calculation gave the same amount for everyone. The leases plus your own balance also match the node's generating balance at every block in the export.
- **Before you pay:** I couldn't try the batch file on a real node, so look over what `/transactions/sign` returns before you broadcast it.
- **Not in `delegators.csv`:** Two of the 13 aren't listed, so they get 8% and a blank name: `3PGpVRfv…` (25.36 WAVES) and `3P7KZWyz…` (2.51 WAVES).

**Setting it up**
- Unzip it into a new folder and add your exports and `delegators.csv`. `python3 payout.py 2026-11` works as before.
- Use the `out` folder from the zip. Your current November carry file has no Waves rows, so December would lose those two balances.
- Keep the old `payout.py` somewhere. I left out its unused 2024 fee function.

**What's different**
- Fees, minimums and addresses are in `settings.toml`. A new network is one new file plus a section there, and the README has an example.
- It works everything out before writing, so if something's wrong it stops with a message and leaves `out` alone. That includes a Waves export where the leases don't add up.
- `waves_node.json` now has to be in the folder every time, even to rerun October.
- `python3 -m unittest` runs 56 tests, and all pass on Python 3.11 with nothing installed. They use their own saved copies of your exports, so new exports or a fee change won't break them.

**One question for you**
- Did the node make any Waves blocks in the last days of October? By my estimate the first leases started counting around October 29, but the export's first block is November 1. If there were earlier blocks, they aren't in the file and nobody has been credited for them. November's numbers are right either way.

I'll take you up on the stew.
