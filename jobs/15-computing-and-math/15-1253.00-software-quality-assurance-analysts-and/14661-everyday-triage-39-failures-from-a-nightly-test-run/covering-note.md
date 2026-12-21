I've filled in `triage_2026-05-12_rc2.xlsx` in Monday's layout, with the Routing tab unchanged. The 39 tests come down to nine sources: seven new, and two known (DKL-2240 and DKL-2256).

| Ref | What broke | Tests | Route to |
|---|---|---|---|
| S1 | Migration 0187 was skipped, so every appointment booking fails | 7 | Lisa Stone, copy Wanda Snyder |
| S2 | The fuel table key was renamed in rc2 but not in rev 41, so the wrong fuel table is used | 8, plus 2 under Also | Wei Thomas, copy Wanda Snyder |
| S3 | Weights exactly on a break are rated one break too low | 6 | Daniel Griffin, copy Wanda Snyder |
| S4 | The business time zone was changed to UTC, so evening dates move to the next day | 4 | Wei Thomas |
| S5 | The AS2 partner stub's certificate expired Monday evening | 7 | Wei Thomas |
| S6 | Two pickup payload files carry a fixed date of 11 May | 4 | Billy Turner |
| S7 | The nightly backup overlapped the Atlanta manifest report | 1 | Wei Thomas |
| S8 | DKL-2240, consignee name cut on the BOL | 1 | Anita Sims, copy Wanda Snyder |
| S9 | DKL-2256, ZIP 351 loaded against Huntsville | 1 | Lisa Stone |

**For the call**
- **Production:** S1, S2 and S3 would follow 4.18 into production. Appointment bookings would fail, and customers would be overcharged for fuel and at break weights. The S1 and S2 production effects are inferred, because no production config or schema is in the folder. S8 also ships with 4.18, as already planned.
- **Rerun:** S1 and S3 need a new build. Once everything is corrected, DOC-006 and TRM-002 will still fail.
- **Two sources:** BIL-010 and RAT-030 need both S2 and S3 corrected.

**Not proven**
- **S7:** the timing fits, but a pass on the rerun won't prove it. Correcting S5 shortens the run, so it should finish before the backup starts. The row gives the check that would settle it.
- **S6:** the payload files aren't in the folder. The date comes from the error message, so Billy should open them to confirm.
- **BIL-013:** it may also meet S2. The rest of that test isn't in the folder.

"Triaged by" is blank for you to fill in. I put today's 14:00 call under "Sent to triage call". I corrected nothing in QA.
