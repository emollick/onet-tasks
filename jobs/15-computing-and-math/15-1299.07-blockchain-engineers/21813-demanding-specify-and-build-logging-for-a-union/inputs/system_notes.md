# How the voting system fits together

Jeffrey Vasquez, last touched 4 May 2026

## A vote, start to finish

1. The member opens vote.halstedtally.com and gives member number and PIN to the **desk**. The browser has already made a random token and blinded it. If the member is on the roll and hasn't had a credential yet, the desk signs the blinded token. One member, one signature.
2. The browser unblinds it. What it now holds is a token with a good signature that the desk has never seen and could not pick out.
3. The member marks the ballot. The browser seals it to the trustees' key and sends sealed ballot, token and signature to the **relay**. The relay checks the signature, checks the token is unspent, and answers with a **receipt**, the SHA-256 of the sealed ballot. The member is told to keep it.
4. The relay groups receipts into **batches**. Every 15 seconds it looks at what is waiting, and it sends a batch once there are 25 or the oldest has waited ten minutes. A batch goes on chain as one transaction to the anchor contract: batch number, Merkle root, count. Live elections use Ethereum mainnet. Rehearsals use Sepolia.
5. The relay follows each transaction until its block is finalized. If nothing has happened after five minutes it sends again at the same nonce with a higher fee.
6. After close, three trustees open the ballots together. The **results page** then lists every ballot: receipt, batch number, link to the batch's transaction, and the choices on it. Anyone can check their own receipt and add up the votes.

A member who has a credential at 8:00 pm has until 8:15 pm to cast. Nobody new is let in after 8:00.

## What is kept where

| | |
|---|---|
| `/data/state/roll.db` | member number, PIN, issued yes/no, locked yes/no. No times. Committed before the desk answers. |
| `/data/state/relay.db` | spent tokens, receipts waiting, batches with their receipts, nonces and hashes. No times. Committed before the relay answers. |
| container stdout | everything both services log, one stream each |
| LogHarbor | hosted search and alerts, fed by the shipper. Keeps 14 days. |
| `/data/archive` | the shipper's own copy, one file a day, never rotated |

In the replay the two databases are plain Python objects.

## The code

`services/` is the build that is running, 1.3. `desk.py` and `relay.py` are the services, `common.py` is settings and logging, and `replay.py` runs a recorded election through them on a simulated clock. Use `common.clock`, not the system clock, for anything that carries a time. The HTTP layer in front of them only unpacks JSON and logs nothing.

`rehearsal_tape.jsonl` is the Local 52 rehearsal, 28 and 29 April. First line is settings, the roll and a throwaway desk key. Then a few lines on how the chain treated particular transactions (anything not listed was mined normally, within a minute). The rest is what browsers and staff sent, in time order. Member numbers are the volunteers' test numbers.

For staff actions the tape has the `operator` who was signed in to the staff page. It has always been sent with the request.

## Releases

| | | |
|---|---|---|
| 1.0 | 12 Jan | first version with the blind-signed desk |
| 1.1 | 2 Feb | finality check, stops calling a batch done on the first block |
| 1.2 | 23 Feb | at most 25 ballots a batch, so the proof stays short on a phone |
| 1.3 | 2 Mar | fee bump at five minutes. Review by Ridgeline signed off on the voting side of this build |

Elections run: Local 418, 10 and 11 March (live, 1.3). Local 52 rehearsal, 28 and 29 April (1.3). Local 52, 9 and 10 June (live, next).
