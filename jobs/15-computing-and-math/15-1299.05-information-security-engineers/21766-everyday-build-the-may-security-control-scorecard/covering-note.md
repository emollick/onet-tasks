The May scorecard is ready as `Control_Scorecard_2026-05.xlsx`. The main change for the committee is that Vulnerability remediation is now Not effective.

| Control | April | May | What moved it |
|---|---|---|---|
| Endpoint protection | Effective | Partly effective | Coverage was 96.5%, with 9 of 258 endpoints missed |
| Vulnerability remediation | Partly effective | **Not effective** | High findings were Red for a second month (79.4%), and past-due findings went Red (18) |
| Strong authentication | Partly effective | Effective | Coverage was 99.2%, and all 17 privileged accounts have FIDO2 keys |
| Account lifecycle | Partly effective | Partly effective | Leavers disabled on time went Red (76.9%, 3 of 13 late) |
| Detection and response | Effective | Partly effective | Precision fell to 32.8%, driven by the impossible travel rule |
| Security awareness | Partly effective | Effective | Click and report rates both met target |

**Needs someone before Tuesday** (as of the May 31 exports, so some may already be done)
1. **Cynthia, today:** contractor account `squarles` was still enabled 16 days after its May 15 end date. HR shows no IT notification. There is no sign-in after the end date.
2. **Adam, today:** alert AL-90737, an impossible travel sign-in on your own account on May 31 at 7:03 PM, was open and waiting for your reply.
3. **Service Desk:** four Critical Firefox findings were open. They will count as June misses if they aren't fixed by these dates:
   - CEP-LZ2HGNV: June 4
   - CEP-LPF3Q3T and CEP-LQYBKTC: June 5
   - CEP-DX2CPM9: June 6
4. **Victoria and Service Desk:** four laptops placed in service May 18 have no EDR agent. Separately, DESKTOP-7QK2M1A and DESKTOP-H04RB9T enrolled in EDR on May 20 and 21 but aren't in the asset inventory. They may be two of those four under default names. If so, coverage would be 97.3%, still Amber.
5. **Adam and Payroll Apps:** CEP-RPT01 is in Detect only mode, and its SMB signing exception (EX-2026-009) expired May 20 with the finding still open.

**Adam, on the May 23 window:** it closed 13 payroll server findings, but all 13 were already overdue, so none count as on time. Another 13 overdue findings were still open on those servers, and nothing closed on CEP-PAYDB02 that day.

**How I counted**
- **Late contractor notices:** these still count as late, because the definition runs from the end date. The two that were disabled late were handled within four hours of IT being told.
- **Phishing clicks:** I left out six clicks made by the mail link scanner. No clickers are named in the workbook.
- **Exceptions tab:** it has 57 rows. I added one column saying what each date means.

**Question for Nicole:** is `lpettway` on leave? The account and its laptop have both been silent since March 20, with no leave flag and no May separation. I counted the account as dormant. If it's leave, the dormant rate drops from 2.0% to 1.6%, still Amber.
