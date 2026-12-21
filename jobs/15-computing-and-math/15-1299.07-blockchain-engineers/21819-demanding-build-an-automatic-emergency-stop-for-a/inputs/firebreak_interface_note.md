# Firebreak: interface note

Dmitri Dean, Settlement Platform Engineering. Draft 5, 8 September 2026. Ticket SET-4471.

Firebreak sits between two things I already run:

- the **collector**, which turns both chains into one stream of JSON lines, and
- the **sender**, which takes an action, signs it with the Firebreak key and gets it onto the right chain.

You are writing the part in the middle. It decides; it does not sign or send. Please don't import my client package, it won't be on your machine. Python 3.10 or later, standard library only so it goes through image review without a wait.

## 1. Running it

    python firebreak.py --feed <file.jsonl | file.jsonl.gz | -> --opening <opening_state.json> --out <actions.csv>

In production `--feed -` reads the live stream from stdin, one line at a time, and it runs for months. Same code path for the replay. Add other flags or a config file if you need them, with defaults that reproduce your replay.

The decision made on a line may use that line and the lines before it.

## 2. The feed

Every line has `seq`, `rx` (UTC, when the collector handed it over), `chain` (`eth` or `haul`) and `kind`.

`kind: "log"` is one contract event: `block`, `ts` (block time), `tx`, `li` (log index), `removed`, `event`, `args`. Ethereum lines also carry `bh`, the block hash. Amounts are integers with 6 decimals on both chains. `signers` is the contract's signer mask unpacked to relayer numbers 1 to 5. Bank redemption refs are formatted as the Treasury workstation shows them.

`kind: "head"` comes about once a minute per chain. When the collector writes a head line with `number` N, it has already handed over every log up to and including block N on the chain as it stood then. `finalized` is the chain's finalized block at that moment. Haulway is QBFT, so a block is final when it is made.

Delivery is at least once. After a reconnect the collector goes back a little and sends some lines again with new `seq` numbers. Where Ethereum replaces a block, the logs of the old block are sent again with `removed: true`, then the logs of the new one.

The two chains are read separately. Each is in order; there is no promise about how one lines up with the other.

Today the Ethereum side reads from one managed RPC endpoint and the Haulway side from validator 3. Collector and sender both run in AWS account `brf-settle-prod`, us-east-2.

`UsdcTransfer` is any USDC arriving at the vault, whether or not it came through `deposit()`.

## 3. What the relayers do

Five relayers, any three signatures. They sign a mint once the deposit's block is finalized on Ethereum. They sign a release as soon as the burn is in a Haulway block. They quote nonce and block (and tx, for mints) from the source chain. Three signatures are enough for both contracts; neither contract can see the other chain.

## 4. Actions

`actions.csv`, header row, in the order sent:

    seq,rx,action,target,amount_usd,reason

`seq` and `rx` are copied from the line that made you act. `amount_usd` is dollars with two decimals, blank where it means nothing. `reason` is for a tired person at 3 a.m.

`action` is one of:

| action | target |
|---|---|
| `vault.<function>` | arguments, e.g. a `rid`. Any function the guardian may call |
| `gateway.<function>` | same |
| `brsd.<function>` | same |
| `treasury.holdRedemption` | redemption ref. Keeps that item out of the next ACH file until Treasury clears it |
| `page.oncall` | short text |
| `page.council` | short text. Goes to all Council signers |
| `log.alert` | short text |

A `rid` is the same whether the vault pays that release at once or queues it.

## 5. Timing, for the replay

| | counts as in force |
|---|---|
| action on Ethereum | 24 seconds after `rx` of the line that caused it (about two blocks, measured on our sender) |
| action on Haulway | 4 seconds after `rx` |
| Treasury hold, pages | at once |

A transaction whose block time is at or after that moment meets the new state. One before it doesn't.

## 6. The recording

`bridge_feed_2026-08-28_2026-09-06.jsonl.gz` covers Friday 28 August 00:00 to Sunday 6 September 24:00, Austin time. It was taken on the pre-production mirror: production traffic copied across as it happened, same contracts, same addresses, vault limits at 50,000 instant and 2,000,000 an hour. Guardian pause had never been used there. `opening_state_2026-08-28.json` is how things stood when it starts: deposits not yet minted, burns not yet paid, releases waiting in the queue, and the last nonces used.

Nobody acted during the recording. Once Firebreak acts, the chain you would have had and the chain on the recording part company. The log should have what Firebreak would send on each line as it comes. The money figures in the memo should be for the chain you would have had.

## 7. Not in scope

Signing, gas, the ACH system, the pager. `onchain_roles_params_2026-09-08.json` is a production snapshot I pulled yesterday evening with the role members read straight from the contracts.
