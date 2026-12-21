**TP-214: Circuit breaker for the payout service**
Opened by: Glenda Little, Fri Dec 11, 2026
Assigned to: Carlos Nichols
Priority: High. Due: Fri Dec 18

Hi Carlos!

This is the one we keep talking about since Alan emptied the test vault with the operator key. Coastal crab could open as early as Dec 31 and I don't want to go into that with nothing standing between a stolen key and the buyers' money.

So: please build the breaker and wire it into the payout worker. What it watches for, the limits, and what happens when it trips are all in breaker_rules.docx, which we all signed off on, so just build that. Oh, and the contract stays as it is. It's audited and I'm not paying for that twice this year.

What I need back, in one zip:

- **breaker.py**, with commands to watch, show status, reset, and play back an old log, plus the changed **payout_worker.py** and **settings.toml** (and vaultlib.py if you had to touch it)
- **Tests** that run without a network. Please put all six of Alan's drill recordings through it, and a pause that fails the first couple of times. The FakeVault in vaultlib.py is for this.
- **november_replay.csv**: play November through the breaker and list everything it would have done, one line each. Time (ours, not UTC), which rule, what set it off, and how many payouts and dollars got stopped or parked. When it trips, pretend we reset it at 8 the next morning and keep going.

If November trips it on an honest busy day, leave the limits alone and just tell me in your reply here, with how close the other days came. We'll decide together before the opener.

The database copy is November only. Alan's drill file has its own approvals in it.

Thank you!! Also there is leftover pie in the office fridge, please save me from it.

Glenda
