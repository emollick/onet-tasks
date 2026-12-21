**From:** Raul Contreras
**To:** Amy Morales
**Date:** Monday, May 18, 2026
**Subject:** New program for the PPR curves

Hey Amy,

Time to let Stephen's SAS program go. He's retired, the license runs out at the end of June, and the spring Product Performance Report needs its neurostim section soon. Could you write us a replacement in Python?

What I'm after is one program. You point it at the registry extract, give it a cut-off date, and out come the numbers and the charts:

- malfunction-free survival for each stimulator and lead model
- why stimulators get taken out, by year (Table 4 in the old report)
- the Weibull fits Kelly wants for the stimulators. Her email is in the folder.

Please stick to numpy, pandas, scipy, matplotlib and openpyxl, since that's what's on the validated image. Other people will be running this every six months, so make it something they can pick up and trust.

Run it at March 31, 2026 for the spring report, and at September 30, 2025 so we can see how it lines up with what we published last fall. That report is in the folder, along with the method (SM-0147), Stephen's code and Keith's note on the extract.

By Thursday the 28th I'd like a folder with:

1. the program (.py), its tests, and a short README
2. the result tables for both dates as CSV, laid out per SM-0147 Appendix A, plus one for the Weibull fits
3. a chart book for both dates (PDF)
4. a memo to me, two pages at most (Word). Tell me where spring lands, how fall compares with what we published and why, and anything we should sort out before this goes out. I'll pass it on to Katherine Turner in Regulatory, so write it for her too.

One more thing for the memo. Astrid in Medical Affairs is doing a patient leaflet and wants to reuse the line about Meridian 16 at four years, plus Table 4. Let me know if she's good to go on both.

Thanks, and shout if you want me to look at a draft.

Raul
