Graciela,

ES-100 draft Rev E is ready for the committee as a tracked-changes Word file, along with the Excel change list. Rejecting all the changes gives back Rev D's text exactly. I checked the layout in LibreOffice rather than Word, so page through it once in Word before you send it on.

The change list has 114 lines: 91 revised, 17 added and 6 deleted. It has a vote column, which Judith should delete before it goes to the vendors. Two extra sheets show what I left alone and where each bulletin and standing deviation went. Selam's numbering rules are followed throughout.

**Please look into this one first; it goes beyond ES-100.** The new transformer raised the fault current above the old Rev D minimum ratings at all five connection points it feeds. Panels bought to those minimums may now be underrated:

| Connection point | Rev D minimum (kA) | Available now (kA) | Rev E minimum (kA) |
|---|---|---|---|
| DP-1 | 25 | 31.1 | 35 |
| DP-2 | 30 | 42.7 | 50 |
| BW-1 | 22 | 28.1 | 30 |
| BW-2 | 25 | 35.8 | 42 |
| MCC-3 | 30 | 43.7 | 50 |

Rev E only fixes new orders. Someone should check the nameplates on installed machines, including anything ordered before IB-06 took effect on October 6, 2025. I kept this out of both files because they go to vendors.

**Changes the committee may want to discuss**
- **4.6 Surge protection:** this is now required on every machine with safety interlock circuits, because the 2023 NEC requires it. It was optional before.
- **7.7 Motor starters:** Ben's parts pick calls for electronic overloads on the NEMA starters too, so the bimetallic type is gone. NEMA starters stay above 25 hp.
- **6.5 Drive cable:** IB-04 replaced the whole clause, so the old "run separately from all other circuits" wording is gone.
- **3.9 Supplier portal:** this is a new clause I wrote from Ben's comment, so one rule covers every submittal.

**For you to fill in or confirm**
- **At issue:** replace "DRAFT" with the date in three places (cover, revision history, footer). Enter the preparer's name and initials where it says "[enter at issue]".
- **Selam:** IEC 60617 symbols are allowed in 3.2 but aren't in her register, so I cited them without an edition.
- **Code references:** I worked from the register, not the code books. Someone should check NEC 110.16, 409.110, 670.3(A), Table 310.16 and NFPA 79 Chapter 18 against the adopted editions.
- **Ben:** Table 4 has no approved part for heater controllers, surge protectors or drive cable, so vendors can choose their own.
- **Appendix A, item 12:** it says test results are due at or after startup, but 11.2 wants them before the acceptance test. Rev D has the same mismatch, and I left it alone.

The lake question I'll leave for Emeka to answer himself.

Files are in output/:
- ES-100_Rev_E_DRAFT_tracked.docx
- ES-100_Rev_E_Change_List.xlsx
