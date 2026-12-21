Samantha, the detector is done. Run on 5–11 October it writes 14 tickets: 5 attacks and 9 opened accounts. On the September log it finds all four of Piotr's attacks and the four opened accounts, with the same counts and times, and nothing else.

**Please don't wait for Friday on these**
- **`messerb82` (Deer Fork):** the attacker changed the email and asked for a refund at 02:29 on Tue 6 Oct. That day's 2 pm payment run has gone, so ask Virginia now whether it was paid. No new payment method was added in that session, so the money may have gone to the customer's own card or bank.
- **`pgrimes89` (Deer Fork) and `wanda37aker` (Cedar Bluff):** email changed and a payment method added on both.
- **`danapace` (Wildhorse):** email changed.

**The five attacks**

| When | Where | What | Got into |
|---|---|---|---|
| 6 Oct, 02:11 | Deer Fork | 309 logins from one address | 5 accounts |
| 7 Oct, 22:38, to 8 Oct, 04:30 | 7 districts | 181 logins from 61 addresses | 3 accounts |
| 9 Oct, 06:47 to 13:12 | Redbank | 137 tries at clerk login `rbr1.lpruitt` | None |
| 10 Oct, 11:32 | Cedar Bluff | 203 logins through the forgot-password form | None, but 30 real customers were sent a reset email |
| 11 Oct, 19:22 | Wildhorse | 24 logins from one IPv6 range | 1 account |

**For Theresa**
- **`barbdeaton9`:** this ticket is P2. A card was added two days after the break-in, from an address that customer had used before, so it looks like theirs. The ticket says to ask.
- **An exception to her ID rule:** if an attacker changes something on a later day than they signed in, that account gets a second ticket. With the same ID, the import would skip the news. It didn't happen in either log, but check she is happy with it.

**What makes no ticket**
- Salt Creek's first days, the other offices and kiosks, and the customers who locked themselves out.
- The Wildhorse meter import, which failed 44 times on 7 Oct.
- Scanners trying names like "admin" a few times each.

**What it can't catch**
- A stolen password that works first time, with no attack around it.
- An attack where every try has a new address and a new JA4 fingerprint.

**Before it goes live**
- Put `known_sources.csv` in the same folder as the script. I left it out of the zip so there is only one copy to keep up to date.
- Set your own paths in the README's cron line. I tested nightly runs by splitting both logs into daily files, and they gave the same tickets as one run. I haven't run it on the log host.
- Don't load a September run. Theresa has already keyed at least three of those tickets by hand, and the IDs won't match.
- I counted service logins such as the meter import as staff, so a break-in on one is P1.

The zip is `output/login_attack_detector.zip`.
