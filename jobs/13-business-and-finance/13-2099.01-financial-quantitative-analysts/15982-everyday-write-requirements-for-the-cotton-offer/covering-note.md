Bryan,

The requirements document and the test workbook are ready for you, Peter and Anthony to review. The document is SRS-2026-11, on IT's template, 21 pages. The workbook has 98 system tests and 66 single-step cases, and every requirement has at least one. I calculated the July 16 prices two independent ways and they agree. The tests themselves can't be run until there is a build.

**July 16 under the new rules**
- All 60 prices are open, Kansas included.
- Of the 48 prices Paul's workbook also has, 44 are the same. The four May 75.00 floors come out 0.05 lower.
- Matching July 16 does not prove the build is right. Nine likely mistakes, including rounding the floor to the nearest 0.05, leave every July 16 floor unchanged. The boundary tests catch all nine, so please don't accept a build on the July 16 sheet alone.

**Questions for you**

The first three are due July 24, before the sprint. The fourth is due August 7, with P2.
1. If a good settlement file arrives after 7:30, may Paul start a run by hand? I wrote no, as the notes say.
2. Does the 10:00 cut-off also stop a correction to a sheet already published? I wrote no; a correction can be approved until 1:15.
3. "Draft within 2 minutes of good files arriving" conflicts with trying every 15 minutes. May we measure from the start of the try? I assumed so.
4. Only you can release a HOLD. If you are out on a limit day there is no sheet, even with a backup approver. Should someone else have that right? I wrote you only.

**Questions for others**
- **Peter:** the Grower Contract System (GCS) has no place for expiry dates, day-only changes, the action log or role members. I proposed new tables in section 8.7, and he needs to agree to them by July 24.
- **Anthony:** may one person change a basis for the day, rerun, and approve the result alone? The notes allow it, so I did too, with a log entry and a warning on the draft.
- **Paul:** his workbook has no Kansas column, so the parallel run can't check Kansas unless he adds one by August 21.
- **Julia:** should the email list be told when a sheet is suspended? The notes mention only the portal. I also need her assistants' names and the Network IDs.

P1 and P2 are carried as open, with the owners and dates from the notes. Section 12 also lists 14 smaller assumptions, each with a named owner; they stand unless someone objects by sign-off. Signatures and dates are blank.

Files are in output/:
- SRS-2026-11_Price_Floor_Offer_Sheet.docx
- SRS-2026-11_Acceptance_Tests.xlsx
