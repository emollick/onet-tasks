Wei, the new save code and the July 6–17 fix are done. Run `recover.js` on the live database before Melissa files on Thursday. Filed lines can't change, so 14 wrong dates and 5 duplicates that are easy fixes now would each need an LADWP letter.

**July 6–17**
- 86 missing tests are in: 67 were stuck on the phones, and 19 the phones had wrongly marked as sent.
- 14 test dates are corrected and 5 duplicates are void. 12 assemblies are corrected and 1 is new.
- No visit is left at scheduled, and no filed test was touched.
- I rebuilt the expected tests separately from the phone files, and they match the corrected database.

**Melissa's list has 34 lines**
- 12 LADWP correction letters.
- 18 tests on hold because gauges G-04 and G-07 were past their due dates.
- 2 visits Pedro marked done with no test anywhere.
- 1 model number that Duane and Carmen disagree on.
- 1 filed test from June with the same date mistake, which I listed but did not change.

Give her the CSV from your live run, not my copy, because the new test numbers can differ.

**New code**
- The pages stay as they are, as long as you also copy the new file over `fieldsheet-save.js`.
- Saves stay on the phone until our server confirms them. Sending one twice does no harm.
- You also need the new `sw.js`. With no signal, the old one answered with the offline page, and the phones took that for "sent".

**Before you leave**
- I tested in Chrome with the storage from all six phones, but not on an iPhone or with your real pages. Do one iPhone first.
- The office has to enter the paper tests with the real date. Typed into a phone, they would get that day's date.
- 49 saves got a server error and 15 got no answer within 8 seconds. The log doesn't show why, so the server needs a look.
- The photo uploader may have the same offline page problem. I left it alone, as you asked.

The rollout steps and my other decisions are in `NOTE.md` inside the zip.

Files are in output/:
- fieldsheet-sync.zip
