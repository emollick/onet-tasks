Dear Glenda Reid,

I have prepared the disposition file, the Python source and the three-page memorandum to Dr. Gilbert. **None of the four panels meets the protocol's sensitivity test (section 4.1), so I do not recommend that any go live on February 1 on the ordinary terms.** Showing 99% sensitivity takes at least 299 confirmed cases on a panel with none missed, and the most available is 68, on C3.

I tested each classifier 100 times, setting the operating point each time without the cases being tested. Typically it missed one case on C14:1 and none on the other panels. At worst it missed 3 of 68 on C3, 3 of 32 on C5DC, 2 of 51 on C14:1 and 1 of 22 on C5.

| Panel | Recommendation | Yield | Referrals avoided a year, if used |
|---|---|---|---|
| C3 | Only if the Committee grants an exception, with conditions | 65% | 144 of 226 |
| C5DC | No | 79% | 60 of 78 |
| C14:1 | No | 0% | 0 of 92 |
| C5 | No | 13% | 6 of 47 |

**Please look at these before January 12:**

- **C5 will not bring the relief you hoped for.** This year's extra referrals are infants not on parenteral nutrition, with C5 raised on its own. The classifier cannot tell them from isovaleric acidemia. I suspect a drug or skin-cream compound, but could not test that. A chromatographic C5 test on the original spot should settle it. Your office already holds the outcomes that would show whether these infants are affected. Referrals also rose during the year: at the June to October rate, 2027 would bring nearer 57 than 47.
- **The C3 evidence is thinnest where it matters most.** REPEAT falls only on infants on parenteral nutrition, and only 3 of your 31 known cases were. I therefore set the C3 operating point (0.041) from the known cases altered as if they were on it. In simulation, none or one of the other 65 cases would then be given REPEAT, depending on how strong the effect is. The memorandum shows the Committee a higher and a lower point and what each costs.
- **A clean C3 result on January 12 will say almost nothing about safety.** Only about 0.3 C3 cases on parenteral nutrition would be expected in the 2026 file. One miss would be decisive.
- **A normal repeat does not clear an infant on C14:1 or C5DC.** Repeats were within limits in 21 of 23 infants with VLCAD deficiency and in all 4 with low-excretor glutaric acidemia. I therefore marked every referral on these two panels RETAIN.
- **The C14:1 cutoff needs review.** Four of the 10 VLCAD cases found on the new kit before July 2024 would not be referred under today's cutoff.

**Dispositions:** there are 125 REPEAT (120 C3, 5 C5) and 244 RETAIN. The script gives REPEAT only to infants on parenteral nutrition who had not been transfused. Five transfused C3 infants are RETAIN, because no known case is recorded as transfused and the classifier is untested there. The script cannot see whether an infant is still in hospital, so your staff would need to check that in service. The 2026 infants are now past the 10 to 14 day repeat window, so if any of their referrals is still open, please complete the diagnostic work.

**For Albert Yang:**

- If C3 is to start on February 1, the script will need each laboratory's complete October to December 2026 medians before then, and each later quarter's as it closes. The README explains this.
- 38 Case Exchange records were your own Denver and Phoenix cases under site codes, so I removed them. This means Exchange site codes can be traced to a laboratory, which he may wish to raise with the Exchange.

I counted maternal conditions as false positives, because the protocol does not say how to treat them.

Yours sincerely,
Jordan Matthews

Attached:
- dispositions_2026.csv
- memo_second_tier_classifiers.docx
- second_tier_classifier/ (second_tier.py, README.txt with rerun instructions, and the validation records)