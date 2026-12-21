Kavita,

The findings document for PT-2026-03 is ready: six findings, with the summary table in front and both annexes at the back. It's a 15-page Word file, written to PTST-07 with an issue date of 16 July.

| No. | Finding | Severity | Status at 10 July | Target | Repeat |
|---|---|---|---|---|---|
| F01 | Vendor VPN pool to the tokenization gateway | Critical | Fixed, verified | None | No |
| F02 | HQ user LAN to the POS reporting database | High | Open, booked 21 July | 15 Aug | No |
| F03 | Whole server LAN to the CDE jump host, RDP | High | Open, booked 21 July | 15 Aug | PT-2025-02-F02 |
| F04 | Store back offices to POS controllers and lanes (stores 014, 063, 117) | High | Partially fixed: 117 done; 014 and 063 booked 28 and 30 July | 15 Aug | PT-2025-02-F03 |
| F05 | Whole server LAN to metrics pages on three payment hosts | Medium | Open, no change raised | 14 Oct | No |
| F06 | Whole out-of-band network to every port on the CDE backup server | Medium | Open, no change raised | 14 Oct | No |

Silvia is the fix owner for all six, because every fix is a firewall rule or store access list. F05 also needs a register entry from Monique.

**Please check my ruling on F03.** PTST-07 raises a Medium to High for an "extra open port" that is a remote admin service. Here the port is approved and the extra part is who can reach it. I read that as covered and rated it High, the same as last year. If you disagree, it becomes Medium with a 14 October target and moves below F04, so those two would swap numbers.

**Worth knowing for your summary:**
- **Untested stores:** another 20 stores were on the same old access list on 8 July and have no fix dates. F04 lists them as probably affected but not tested.
- **F01 rule hits:** the vendor rule shows four hits in 90 days, and the export doesn't say where they came from. I asked Silvia to confirm they were all ours.
- **Store lanes:** Tunde's notes record a check that the 12 CDE core hosts were live, but none for the store lanes. At the five clean stores, silent lanes fit the new access list but don't prove it. Annex B says so.

**Not in the document:** Marisol says POS software now comes from POSUPD-01, but I found no register entry or firewall rule for that path. We didn't test it, so it isn't a finding. It's worth asking her and Monique.

The file is `output/PT-2026-03_Findings.docx`.
