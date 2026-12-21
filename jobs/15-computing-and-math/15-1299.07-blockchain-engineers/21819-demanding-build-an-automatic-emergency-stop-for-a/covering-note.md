Kavita,

Firebreak is built and tested, but it can't protect the vault by 5 p.m. this Friday. The memo, the script and its tests, and `actions.csv` are all in `output/`.

**Friday**
- The vault still takes stop orders only from the old watchdog's key, which was switched off on 21 August. Giving Firebreak that job takes three Council signatures and then a 72-hour wait.
- If you, Graciela and Abigail sign by 10 a.m. Friday, it can go live Monday 14 September at 10 a.m. You three are the only people who can sign right now.
- The mint pause, the bank holds and the paging can start on Friday.

**The recording**
- Eric's exercise began at 1:59 a.m. on Saturday 5 September and would have taken $7.20 million.
- Firebreak caught it on the first forged order. With the limits I recommend, we would have lost $197,752.
- It made no false stops in the ten days, and it never touched fuel.

**Limits**
- I recommend keeping the instant limit at $50,000 and setting the hourly cap to $125,000. A $250,000 cap can be taken twice, once on each side of the hour.
- On month-end volumes, about 18% of withdrawals of $50,000 or less would wait four hours, which misses Lorraine's 95 percent promise. The memo has one plan for 30 September. Please talk to her before she reads it.

**Before you forward anything**
- Relayers 2, 4 and 5 have shared one AWS account with Firebreak since 2 September. One break-in there could empty the vault, and the $250,000 limit doesn't hold against that until relayer 4 moves.
- Until Monday, the limit depends on people acting quickly. The memo says how to cover the weekend.

**For Dmitri**
- Nothing on the recording could answer Firebreak, so `actions.csv` contains some repeats and "not confirmed" pages. A live chain would not produce those.
- He will need to supply a production opening state before Firebreak starts; the one in the folder is from the mirror.
- The contract changes are specified in the memo but not written.
- I added `replay_money.py`, which reproduces the loss figures in the memo.

I dated the memo 10 September and left off a "From" line for you to fill in. My other assumptions are on its last page.
