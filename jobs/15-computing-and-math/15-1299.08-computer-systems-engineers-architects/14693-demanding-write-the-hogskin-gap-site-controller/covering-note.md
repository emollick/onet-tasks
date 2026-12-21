Russell,

The new controller and the two-page memo are done. Everything in them comes from simulation; nothing has run at the site yet.

**For Theresa: no, not on "any day" as things stand.** There are two reasons:

- **Propane, which one call to Debra fixes.** The 78% Luis read October 6 is plenty. But Debra isn't called until the tank falls to 25%, and from there we can make 96 hours once, with 59 customers off for most of it. Have her move the call point to 60%. From 60%, the county stayed up in every run with a working generator, down to −10 °F. In January's weather, no customers were dropped.
- **The generator, which that call doesn't fix.** If it quits for good, the county gets about another day. If it never starts, the county gets about 33 hours in all. The agreement makes no exception for that, so tell her plainly. Wording you can use is in the memo.

**January wasn't a bad plug.** The tank was too cold and too low to feed the engine at full charge. The old script then held the fault in place for a day and a half, with about 27 usable gallons left. That script is still running up there.

**Before Kwame loads it:**
- **Don't switch off SEC_WS by hand.** Since March the county's link to dispatch has run through that switch, and the bench doesn't show it.
- **Give dispatch 48 hours' notice, and stay clear of 6 to 8 pm.** Loading it will blink the repeater.
- **Use today's battery on the bench:** `python bench.py controller.py --cap 264 --modules 3 --tank 78`. The defaults still assume the old four-module battery.
- **Don't take a zero on that bench as proof.** The old script scores zero downtime there too, because the bench can't fault the generator. I added the gas limit and the battery's quirks in my own copy for the memo's numbers.

**What I assumed:**
- Debra's propane chart is right. It matches January's fault closely, but that is only one fault.
- The site draws about what the site book says.

I had no prices for the backhaul injector or the relay rewiring, so those need quotes.

The most useful next step after Debra's call is the one-day rehearsal in the memo, with the generator carrying the site while Luis is there.

Yasmin

Files are in output/:
- controller.py
- Hogskin_Gap_memo.docx
