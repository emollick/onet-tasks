Lauren,

The Analysis Schedule Rev C and the replacement Section 7 are finished. Four of Sergio's methods are right and stay as they are: Q3, Q4, Q9 and Q10. The other six are not appropriate. None fell in the middle category, because each of the six could give a wrong answer if run as written.

**Claims and the ship decision**
- **Claim 1 (Q1): wrong test.** It treats one group of 240 as two separate groups. With no real preference, it would still name a winner 10% to 18% of the time, not 5%. The replacement is an exact test on the people who state a preference.
- **Claim 2 (Q3): right.** You can tell the retailer's technical desk that Wilcoxon is not required.
- **Claim 3 (Q10): right.**
- **Decision 1 (Q2 and Q7): both rules are backwards.** "Not significant" does not show that two products are alike.
  - **Q2** now passes only if we are 95% confident that N is less than 0.5 point below C.
  - **Q7** passes at 25 or fewer correct out of 60. Sergio's rule would also have passed 26.

**Internal questions**
- **Q5, Q6 and Q8 are replaced.** The reasons are on their lines.

**Sample size limits**
- **Q7:** 60 people are enough, with little to spare. If nobody notices the change, you pass 93% of the time; if 15% notice, 45%.
- **Q8:** ten panelists cannot reliably detect a 1.0-point difference in sweetness, sweet aftertaste or coffee flavor.
- **Q9:** a 24-to-6 split between two milks can just miss the cutoff if the third is always ranked first or last. We will report the head-to-head counts as well.

**Before the protocol locks**
1. **2024 chocolate oat work.** Sergio notes it used the same test as Q1. If a preference claim from that study is still in use, it should be rechecked.
2. **For Dennis, on Claim 1.** The claim can pass without a majority of all 240. If 200 people state a preference, 115 for N is enough, which is 48% of everyone tested. He should confirm the wording is safe in that case.
3. **Q5 and marketing copy.** Q5 is internal. A line such as "smoother than the leading brand" would be a new claim and needs its own support.
4. **Protocol edits outside Section 7.** Section 2 still cites Schedule Rev B, and Section 10 needs a new revision row. Section 4 should also say that the 24 foam cartons are steamed in random order.

The R code in Section 7 ran cleanly on the pilot data. The pilot had no triangle or barista data, so I tested those two parts on made-up data and set their file layouts in Section 7.5. I dated Rev C June 12; change that if you issue it on another day.

Files are in /work/output:
- TRO-26-03_Analysis_Schedule_RevC.xlsx
- TRO-26-03_Section_7_Replacement.docx
