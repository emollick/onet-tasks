The Release Test Record for 26.1 is complete on all five sheets, and the gate result is **Fail**. One severity 1 finding is open, and that decides it. In PAY-06, the same payment sent twice was accepted and posted to A/R twice, on both the first run and the re-run.

| | Result |
|---|---|
| Integration (66 cases) | 62 pass, 3 fail, 1 not run |
| Performance (11 transactions) | 9 pass (1 with a regression finding), 2 fail |
| Security (32 scored lines) | 27 pass, 4 fail, 1 fail (waived) |
| Findings | Open: 1 severity 1, 6 severity 2, 5 severity 3. 1 waived, 1 closed |

**Worth checking tonight**
- **BOL-05 stays failed, severity 2.** It passed on re-run, but David's log found no environment cause, so the first result stands. EDI-03 and EDI-04 count as passes because the log shows the expired test certificate and its replacement.
- **25.2-03 (CBC ciphers on the API host) is Open again, severity 2.** Its waiver, WVR-25-006, expired 12/31/2025. It was waived on the 25.4 record, so CAB may ask.
- **Rate quote fails on response time:** p95 is 4.62 s against a limit of 4.00 s.
- **Document image fails on errors:** 1.41% against a limit of 0.50%.
- **Track 25 PROs passes with a regression finding.** It is inside its limit but 24.8% slower than 25.4.
- **NTF-03 was not run.** It is Tier 2, so it is logged at severity 3 and does not make the gate Incomplete.
- **From 25.4:** 25.4-01 is closed because CLM-03 passed. 25.4-02 stays open, and 25.3-02 stays waived to 03/31/2026.

**How I worked the figures**
- Performance uses only samples that started from 20:55:00 up to 21:55:00, 12,355 in all. The abandoned first load attempt is excluded.
- Drift and change percentages use the rounded figures on the record, as the standard requires.
- "Re-run", "Severity" and "Finding no." are blank where they don't apply, as on the 25.4 record.

Ruben, the basis is 145 words and contains no fixes or suggestions.

"Prepared by" is signed Madison Henry, 01/20/2026. The other two sign-off lines are blank for you and Ruben. The 25.4 record is unchanged.

The file is `output/Release_Test_Record_26.1.xlsx`.
