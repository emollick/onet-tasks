Glenda,

The 2026Q3 library is ready: database, fasta and changelog workbook, built from 2026Q2 under SOP-07. The fasta headers follow last release's format exactly, so Gary should be able to load it as is. I checked the format but couldn't run it through the pipeline here.

| | 2026Q2 | 2026Q3 |
|---|---|---|
| Active rows | 237 | 274 |
| Species covered | 137 of 148 | 145 of 152 |
| On hold | 2 | 4 |

**One thing for you:** I left `prepared_by` blank because I didn't have initials to put there. To fill it in, run this with the right initials: `UPDATE release SET prepared_by='XX' WHERE release='2026Q3';`

**For Yasmin**
- **Channel darter is now a gap.** GenBank suppressed our only reference in June, and nothing in this pull replaces it.
- **The other gaps** are redside dace, bigeye chub, pugnose shiner, pugnose minnow, northern madtom and wels catfish.
- **Two shared groups are new:** common shiner with striped shiner, and silver lamprey with chestnut lamprey. Some reads that were named to species last quarter may not be in Gary's rerun.
- **Seven species can't be named by this marker at all:** chestnut, silver and northern brook lamprey, plus cisco, bloater, kiyi and shortjaw cisco.

**For Julie, next week**
- **Both April holds are done.** Deepwater sculpin is active and the "green sunfish" is retired.
- **There are four new holds.** Each is a 100% match to a fish in another genus:

| Row | Accession | Labelled | Matches |
|---|---|---|---|
| TC12S-0253 | PZ948382.1 | Slimy sculpin | Round goby |
| TC12S-0257 | PZ330093.1 | Iowa darter | Logperch |
| TC12S-0274 | TCEG-F-0519 (ours, no photo) | Golden redhorse | White sucker |
| TC12S-0285 | PZ293773.1 | Bluntnose minnow | Emerald shiner |

- **One active row is worth a look.** TC12S-0269 is labelled striped shiner but is identical to a common shiner row, and only 95.4% to our other striped shiner. It passes the SOP because the genus matches, so I loaded it. It is also what creates the new shiner group above.

**For Sergio**
- **Photo numbers:** the voucher log has IMG_2216 against both TCEG-F-0515 and 0516, and IMG_2240 against both 0523 and 0524. The sequences themselves look right.
- **Not loaded:** TCEG-F-0520 (blackside darter) has two unresolved bases. TCEG-F-0525 (black buffalo) had no sequence.

Files are in output/:
- tceg_12S_2026Q3.sqlite
- tceg_12S_2026Q3.fasta
- tceg_12S_2026Q3_changelog.xlsx
