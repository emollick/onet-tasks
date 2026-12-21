Gloria,

The Q1 BAS workbook is complete. Of the 13 controls, 4 are effective, 4 are effective with exceptions, and 5 are not effective: batch order, batch tickets, nightly and offsite backup, restore, and alerting. There are 44 exceptions on 26 lines and 11 new findings: 6 High, 5 Moderate, no Critical.

**Start on these now**
- **Claims and eligibility:** On 1/27 and 2/11, claims adjudication ran without that night's eligibility update. That covers 834 claim records, and nothing shows they were rechecked. I can't tell from the evidence how much was paid wrongly, if anything.
- **Lockbox:** The 2/3 file ($105,195.37) was loaded twice. Only employer 4417 is shown as corrected.
- **Partner-file keys:** The private key and passphrase are left out of the BASBAT01 backup. Please find out whether another copy exists.
- **BASFTP01:** Root can log on directly over SSH on our one internet-facing server.

**Q4 findings**
- **Close:** F-2025-12 (rejects) and F-2025-13 (BASDB01 updates).
- **Overdue:** F-2025-11 (tickets) and F-2025-14 (TLS 1.0, whose exception expired 1/31). I kept their old numbers on the Findings tab with new proposed dates. Tickets now scores High because it repeated.

**Causes for you to chase**
- Why the eligibility update never ran on 2/11
- Why the lockbox file loaded again
- Why the EFT share was down on 1/14
- Who turned on root logon, and why
- Why adding an administrator raised no alert
- Why the Sunday offsite copy keeps slowing
- Why eight nights of failed BASFTP01 backups went a week without a ticket

The smaller unknowns are marked NOT KNOWN in the Cause column.

**Please check**
- **Ratings:** Likelihood and impact are my judgment. If you change either, the rating and due date recalculate.
- **Due dates:** High items fall on Sunday, April 5, and April 3 is a holiday, so the last working day is April 2.
- **Recovery time:** It passed at 6h 45m, but the batch cycle wasn't run and only two of the five servers were restored.
- **Trustees' packet:** The Findings tab describes open security weaknesses, so consider what goes in.

I added five workpaper tabs at the back with the line-by-line checks. The Test Plan, rating scale and approved exceptions are unchanged.

The file is `output/BAS_Control_Test_2026-Q1.xlsx`.

Austin
