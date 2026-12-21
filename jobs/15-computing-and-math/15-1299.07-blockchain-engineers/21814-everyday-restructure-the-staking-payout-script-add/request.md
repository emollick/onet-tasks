**From:** Cheyenne Price, Latir Ridge Staking
**To:** Kwame Salazar, Hosted Systems, Cebolla Mesa Telephone Cooperative, Questa, NM <ksalazar@cebollamesatel.coop>
**Date:** Monday, December 7, 2026
**Subject:** cleaning up our payout script (and adding Waves)

Hey Kwame,

Got one for your programming hours.

You know payout.py, the thing Willie started for Tezos and then copied for Mina. It works, but it's one giant function and every little change means fixing it in two places. Now we've got a Waves node too, and I really don't want a third copy.

Could you turn it into a proper codebase? Classes, shared stuff in one place, each network in its own spot, settings like fees and minimums out of the code. We'll probably pick up another network or two next year, and I'd like that to mean adding one piece and leaving Tezos and Mina alone.

Then add Waves. Elizabeth and I wrote up the lease terms and the files we want, that's the Word doc.

A few things:

- Tezos and Mina have to come out exactly like they do now, October and November, file for file. They figure fees differently and that's on purpose, it's what we agreed with people. The only change is Waves rows at the bottom of November's carry file.
- I reran both months this morning from the exports I'm attaching. The log has the totals and checksums.
- `python3 payout.py 2026-11` should still work, it's on our month-end checklist.
- It runs on the little box you host for us: Python 3.11, nothing installed with pip, and I'd like to keep it that way.
- Some tests I can run with `python3 -m unittest` before I trust a change.

Send it back as one zip: the code, the tests, a short README (how to run it, how to add a network), and the out folder from running October and November. I'll pay Waves from that November batch. It's due to people on the 15th, so Monday the 14th would be great.

Thanks! Green chile stew's on me next time you're down at the office.

Cheyenne
