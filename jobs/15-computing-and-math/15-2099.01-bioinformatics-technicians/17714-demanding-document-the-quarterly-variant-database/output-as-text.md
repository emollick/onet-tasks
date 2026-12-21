# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GlobinDB\_2026.3\_change\_log.xlsx

[Open the file](output/GlobinDB_2026.3_change_log.xlsx) · Excel workbook, 51 KB

**Sheet: Changes**

| Change no. | Ticket | Class | Applied (local) | Applied by | What changed | Tables / fields | Records | Reason | Requested by | Approved by / date | Validation | Back-out | Issued reports affected | Recipients affected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHG-2026.3-01 | DB-211 | Major | 8 Jul 2026 10:19 to 10:25 | M. Price (command line) | Wording of report comment C04 changed to: "Unstable hemoglobin variant. Hemolysis possible, especially with infection or oxidant drugs." | comment\_code.report\_text | 1 | Director asked for infection and oxidant drugs to be mentioned for unstable variants. | V. Moore | V. Moore, 6 Jul 2026, on ticket | Test report printed for Hb Köln; text wraps correctly (ticket). New text confirmed in the 2026.3 dump. | Old text is on the Records sheet. | None. No report with a C04 variant was issued from 8 Jul to 11 Sep 2026. | LIMS. Bay Colony and Narragansett receive the code only, and the code is unchanged. |
| CHG-2026.3-02 | DB-214 | Major | 9 Jul 2026 16:03 | M. Price (command line) | Round brackets added to every predicted protein name, for example p.Glu7Val to p.(Glu7Val). The 13 records that read "p.?" and the 36 with no protein name were not touched. | variant.hgvs\_p | 151 | HGVS writes a protein change predicted from DNA in brackets. | B. Patel | None. Ticket says "n/a, formatting only" and class Minor. Printed field, and Bay Colony matches on it, so Major. See PRB-2026.3-18. | Three rows read back on screen (session log). All 151 differ only by the brackets (both dumps). | Remove the brackets. Old values are on the Records sheet. | None changed in meaning. Reports issued from 9 Jul 16:03 print the bracketed form. | Bay Colony: no protein name will match its panel list until the list is re-keyed (PRB-2026.3-15). LIMS and Narragansett: new text. |
| CHG-2026.3-03 | DB-209 | Major | 14 Jul 2026 17:42 | M. Price (command line) | HBB positions moved from GRCh37 to GRCh38: 21,230 subtracted from start and end; build label changed. | variant.g\_start, g\_end, genome\_build | 188 | Move to the current genome build. | B. Patel | V. Moore, 10 Jul 2026, by email, on a condition that was not met: 20 positions checked against ClinVar, at least three in HBA2, list on the ticket. Eight were checked, one in HBA2, and the list is not on the ticket. See PRB-2026.3-20. | Eight positions compared with ClinVar by eye, seven in HBB and one in HBA2 (session log). For this log, all 188 were recalculated from the c. name and agree with it. This does not replace the ClinVar check. | Add 21,230 and set the label back to GRCh37. Old values are on the Records sheet. | None. Position is not printed. | Pioneer Valley: matches on GRCh37 position and its file has no build column (PRB-2026.3-16). |
| CHG-2026.3-04 | DB-209 | Major | 14 Jul 2026 17:42 | M. Price (command line) | HBA2 positions moved from GRCh37 to GRCh38: 49,999 subtracted from start and end; build label changed. | variant.g\_start, g\_end, genome\_build | 12 | Move to the current genome build. | B. Patel | V. Moore, 10 Jul 2026, by email, on a condition that was not met: 20 positions checked against ClinVar, at least three in HBA2, list on the ticket. Eight were checked, one in HBA2, and the list is not on the ticket. See PRB-2026.3-20. | Eight positions compared with ClinVar by eye, seven in HBB and one in HBA2 (session log). For this log, all 12 were confirmed to have moved by the same amount. The HBA2 reference sequence is not in the release folder, so they were not recalculated. | Add 49,999 and set the label back to GRCh37. Old values are on the Records sheet. | None. Position is not printed. | Pioneer Valley, as for CHG-2026.3-03. |
| CHG-2026.3-05 | DB-209 | Major | 14 Jul 2026 17:42 to 17:54 | M. Price (command line) | Default build label for new records changed from GRCh37 to GRCh38. | variant.genome\_build (column default) | 1 | New records should carry the new build. | B. Patel | V. Moore, 10 Jul 2026, by email, on a condition that was not met: 20 positions checked against ClinVar, at least three in HBA2, list on the ticket. Eight were checked, one in HBA2, and the list is not on the ticket. See PRB-2026.3-20. | New default confirmed in the 2026.3 dump. | Set the default back to GRCh37. | None. | Pioneer Valley. This default put the GRCh38 label on seven GRCh37 positions in August (PRB-2026.3-11). |
| CHG-2026.3-06 | DB-216 | Major | 16 Jul 2026 14:05 to 14:15 | B. Patel (web form) | Accents added to six common names: Hb Zürich, Hb Köln, Hb Malmö, Hb Borås, Hb Créteil, Hb G-San José. | variant.common\_name | 6 | Names without accents look careless on the printed lookup table. | D. Henry | None. Ticket class is Minor. Blackstone matches on this field, so Major under SOP section 4. See PRB-2026.3-18. | None recorded. The six new values were confirmed in the 2026.3 dump. | Old values are on the Records sheet. | None. Common name is not printed. | Blackstone: six names change at the next print. Narragansett and Pioneer Valley: new spelling in the file. |
| CHG-2026.3-07 | DB-217 | Major | 21 Jul 2026 18:10 | M. Price (command line) | Class changed from b+ to b0 for the five IVS1-1 and IVS1-2 alleles: c.92+1G&gt;A, c.92+1G&gt;T, c.92+2T&gt;A, c.92+2T&gt;C, c.92+2T&gt;G. | variant.beta\_class | 5 | Changes at either position abolish normal splicing. Closes the data part of PRB-2026.2-02. | B. Patel | V. Moore, 20 Jul 2026, on ticket, for positions 1 and 2 only | None recorded beyond the row count. Values confirmed in the 2026.3 dump. | Old values are on the Records sheet. | 14 reports issued in 2026 before the change say b+. Listed under PRB-2026.3-06. | Bay Colony, Narragansett, Pioneer Valley and Blackstone all receive the class. LIMS prints it. |
| CHG-2026.3-08 | DB-217 | Major | 21 Jul 2026 18:10 | M. Price (command line) | Class also changed from b+ to b0 for the three IVS1-5 alleles: c.92+5G&gt;A, c.92+5G&gt;C, c.92+5G&gt;T. The update selected every c.92+ name, not only positions 1 and 2. | variant.beta\_class | 3 | None. Not part of the request. | Not requested | None. Outside the approval of 20 Jul 2026, which names positions 1 and 2 only. | None. Nine rows were reported where five were expected, and this was not questioned. | Set the three back to b+. | Seven: R26-0570, R26-0589, R26-0626, R26-0648, R26-0672, R26-0721, R26-0745. See PRB-2026.3-03. | All four outside recipients: three alleles carry an unapproved class. LIMS prints it. |
| CHG-2026.3-09 | DB-217 | Major | 21 Jul 2026 18:10 | M. Price (command line) | Class also changed from b+ to b0 for IVS1-6, c.92+6T&gt;C, by the same update. Reversed on 3 Aug 2026 by CHG-2026.3-14. | variant.beta\_class | 1 | None. Not part of the request. | Not requested | None. Outside the approval of 20 Jul 2026. | None. Found by client C-118. | Done. See CHG-2026.3-14. | Four: R26-0569, R26-0586, R26-0601, R26-0610. See PRB-2026.3-04. | LIMS only. Reversed before the export. |
| CHG-2026.3-10 | No ticket | Major | 23 Jul 2026 09:52 | M. Murray (web form) | DNA name of Hb C (HBV-0002) changed from c.19G&gt;A to c.19G&gt;T. Reversed 40 minutes later by CHG-2026.3-11. | variant.hgvs\_c | 1 | Not recorded. | Not recorded | None. See PRB-2026.3-18. | None recorded. Found in the audit log; a compare of the two dumps does not show it. | Done. See CHG-2026.3-11. | None. No report with Hb C was issued between 09:52 and 10:31 on 23 Jul. | None. Reversed before the export. |
| CHG-2026.3-11 | No ticket | Major | 23 Jul 2026 10:31 | M. Murray (web form) | DNA name of Hb C (HBV-0002) set back to c.19G&gt;A. | variant.hgvs\_c | 1 | Not recorded. Puts CHG-2026.3-10 right. | Not recorded | None. See PRB-2026.3-18. | Checked for this log: c.19G&gt;A agrees with p.(Glu7Lys) on NM\_000518.5. | Not needed. | None. | None. |
| CHG-2026.3-12 | DB-215 | Minor | 30 Jul 2026 12:24 to 12:30 | M. Price (command line) | Index added on chromosome and start position. | variant (index idx\_variant\_gpos) | 1 | Position search in the web form was slow. | M. Murray | Not required (Minor) | User confirmed the search is faster (channel, 30 Jul). Index confirmed in the 2026.3 dump. | Drop the index. | None. | None. |
| CHG-2026.3-13 | DB-222 | Minor | 30 Jul 2026 12:26 | M. Price (command line) | 14 literature citations added, one for each of 14 variants. | variant\_citation (new rows) | 14 | Papers from the July journal club. | B. Patel | Not required (Minor) | Row count only. The source list is not in the release folder, so the citations could not be checked against it. | Delete citation ids 259 to 272. | None. Citations are not printed. | None. Citations are not sent. |
| CHG-2026.3-14 | DB-221 | Emergency | 3 Aug 2026 09:05 | M. Price (command line) | Class of IVS1-6, c.92+6T&gt;C, set back from b0 to b+. Reverses CHG-2026.3-09. | variant.beta\_class | 1 | Client C-118 questioned report R26-0601, which gave b0. | D. Henry, for client C-118 | V. Moore, 5 Aug 2026, on ticket. Within the two working days allowed. | Corrected report R26-0616 issued 4 Aug. Value confirmed in the 2026.3 dump. | Old value is on the Records sheet. | R26-0601 was corrected by R26-0616. Three others were not followed up. See PRB-2026.3-04. | LIMS only. The class sent in 2026.2 is unchanged. |
| CHG-2026.3-15 | DB-212 | Minor | 11 Aug 2026 17:31 to 17:49 | M. Price (command line) | Audit trigger on the variant table switched off. It was not switched back on. | variant (trigger trg\_variant\_audit) | 1 | Not recorded. Part of the DB-212 script. | Not requested; not mentioned on the ticket | Not required (Minor) | None. Still off in the 2026.3 dump. | Switch the trigger on. | None directly. See PRB-2026.3-13. | None directly. |
| CHG-2026.3-16 | DB-212 | Minor | 11 Aug 2026 17:31 to 17:49 | M. Price (command line) | Rule that one gene cannot hold the same c. name twice was dropped. It was not put back. | variant (constraint variant\_gene\_hgvs\_c\_key) | 1 | Not recorded. The clean-up made four pairs of names identical before the second record was removed. | Not requested; not mentioned on the ticket | Not required (Minor) | None. Still missing in the 2026.3 dump. No gene holds the same c. name twice today. | Add the constraint again. See PRB-2026.3-14. | None. | None directly. |
| CHG-2026.3-17 | DB-212 | Minor | 11 Aug 2026 17:31 to 17:49 | M. Price (command line) | Column superseded\_by added. It is empty on every record. | variant.superseded\_by (new column) | 1 | Needed by SOP section 5 to point a retired record to its replacement. | B. Patel | Not required (Minor) | Column confirmed in the 2026.3 dump. Not used: see PRB-2026.3-09. | Drop the column. | None. | None. Not sent. |
| CHG-2026.3-18 | DB-212 | Major | 11 Aug 2026 17:31 to 17:49 | M. Price (command line) | Deleted or duplicated bases removed from the end of 18 c. names, for example c.20delA to c.20del. Three of the 18 were on records removed later in the same session. The HGVS c. column on the Records sheet shows the name just before each change. | variant.hgvs\_c | 18 | HGVS no longer lists the bases. From PRB-2026.2-01. | B. Patel | V. Moore, 7 Aug 2026, by email ("the renaming is fine, go ahead") | Row count matches the ticket. For this log, the HBB names were checked against NM\_000518.5: the bases removed were correct in every case. One of the 18 is HBA2 and was not checked. | Old values are on the Records sheet. | None changed in meaning. 26 reports in 2026 carry the older form of the name for the same variant: R26-0009, R26-0036, R26-0049, R26-0064, R26-0150, R26-0152, R26-0193, R26-0222, R26-0230, R26-0240, R26-0293, R26-0295, R26-0310, R26-0352, R26-0391, R26-0412, R26-0425, R26-0434, R26-0451, R26-0454, … | LIMS, Bay Colony and Narragansett receive the new names. None of them matches on hgvs\_c. |
| CHG-2026.3-19 | DB-212 | Major | 11 Aug 2026 17:31 to 17:49 | M. Price (command line) | Eight deletion and insertion names moved to the 3' end, with their positions, for example c.124\_127del to c.126\_129del. | variant.hgvs\_c, g\_start, g\_end | 8 | HGVS places a change in a repeat at its 3' end. From PRB-2026.2-01. | B. Patel | V. Moore, 7 Aug 2026, by email ("the renaming is fine, go ahead") | Row count matches the ticket. For this log, all eight were checked against NM\_000518.5: old and new names give the same sequence, and the new positions are right. | Old values are on the Records sheet. | None changed in meaning. 18 reports in 2026 carry the older name for the same variant: R26-0013, R26-0018, R26-0027, R26-0084, R26-0119, R26-0139, R26-0164, R26-0166, R26-0253, R26-0277, R26-0321, R26-0367, R26-0375, R26-0481, R26-0496, R26-0504, R26-0528, R26-0607. | Pioneer Valley: start position moves by 1 to 3 bases for six variants still in the file, on top of the build change. LIMS, Bay Colony and Narragansett: new names. |
| CHG-2026.3-20 | DB-212 | Major | 11 Aug 2026 17:31 to 17:49 | M. Price (command line) | Eight findings on issued reports re-pointed from the five records about to be removed to the five kept. Four go to the same variant (R26-0150, R26-0321, R26-0391, R26-0451). Four go to a different one: c.48G&gt;A now points to HBV-0022, which is c.47G&gt;A. | report\_finding.variant\_id | 8 | Needed before the duplicate records could be removed. | B. Patel | V. Moore, 7 Aug 2026, by email, on a condition: he sees the pairs side by side before any record is removed. There is no record that he did. The pairs went to M. Price. See PRB-2026.3-19. | None recorded. For this log, each finding was compared with the name printed on the report. | Point the four c.48G&gt;A findings back to a restored c.48G&gt;A record. Old links are on the Records sheet. | None changed in text. Four are linked to the wrong variant: R26-0117, R26-0260, R26-0428, R26-0575. See PRB-2026.3-08. | LIMS only. |
| CHG-2026.3-21 | DB-212 | Major | 11 Aug 2026 17:31 to 17:49 | M. Price (command line) | Four records removed as duplicates: HBV-0118 (kept HBV-0017), HBV-0131 (kept HBV-0014), HBV-0149 (kept HBV-0088), HBV-0176 (kept HBV-0061). They were deleted, not retired. | variant (rows deleted) | 4 | Same variant entered twice. | B. Patel | V. Moore, 7 Aug 2026, by email, on a condition: he sees the pairs side by side before any record is removed. There is no record that he did. The pairs went to M. Price. See PRB-2026.3-19. | For this log, each pair was checked on NM\_000518.5 and is the same variant. Deletion breaks SOP section 5: see PRB-2026.3-09. | Restore from the 2026.2 dump with status retired. | None. | All. Four entries leave the file. The four ids were then given to new variants (CHG-2026.3-23). |
| CHG-2026.3-22 | DB-212 | Major | 11 Aug 2026 17:31 to 17:49 | M. Price (command line) | HBV-0023, c.48G&gt;A, Codon 15 (TGG&gt;TGA), removed as a duplicate of HBV-0022, c.47G&gt;A, Codon 15 (TGG&gt;TAG). They are two different variants with the same protein name. | variant (row deleted) | 1 | Taken for a duplicate because codon, protein name and class are the same. | B. Patel | V. Moore, 7 Aug 2026, by email, on a condition: he sees the pairs side by side before any record is removed. There is no record that he did. The pairs went to M. Price. See PRB-2026.3-19. | For this log, checked on NM\_000518.5: the two names give different DNA sequences. | Restore c.48G&gt;A from the 2026.2 dump. See PRB-2026.3-08. | None changed in text. Links as in CHG-2026.3-20. | All. A real variant is missing from the file, and its id now means another variant. |
| CHG-2026.3-23 | DB-223 | Major | 19 Aug 2026 15:21 | M. Murray (command line) | Five variants added under ids freed on 11 Aug: HBV-0023 Hb Malay, HBV-0118 Codon 51 (-C), HBV-0131 Codon 61 (AAG&gt;TAG), HBV-0149 Hb Savannah, HBV-0176 Codon 28 (+C). The load function gives out the lowest free number. | variant (new rows) | 5 | Alleles seen by Narragansett and not in 2026.2. | D. Henry | V. Moore, 7 Aug 2026, by email, on a condition: B. Patel goes through the rows before they are loaded. He was away 10 to 21 Aug and there is no record that he did. See PRB-2026.3-19. | "11 loaded, no errors" (ticket). For this log, the rows match the sheet, but all five positions are GRCh37 under a GRCh38 label (PRB-2026.3-11) and HBV-0176 repeats HBV-0024 (PRB-2026.3-12). | Retire the five ids and load the variants under new ones. | None wrong. R26-0718 and R26-0738 printed HBV-0023 and HBV-0118 with the right names. | Narragansett: five ids now mean something else (PRB-2026.3-09). Pioneer Valley: five wrong positions. All: five new entries. |
| CHG-2026.3-24 | DB-223 | Major | 19 Aug 2026 15:21 | M. Murray (command line) | Six variants added under new ids: HBV-0201 Codon 90 (GAG&gt;TAG), HBV-0202 Hb Dhonburi, HBV-0203 Codon 35 (TAC&gt;TAA), HBV-0204 Codon 43 (GAG&gt;TAG), HBV-0205 IVS1-128 (T&gt;G), HBV-0206 IVS2-5 (G&gt;C). | variant (new rows) | 6 | Alleles seen by Narragansett and not in 2026.2. | D. Henry | V. Moore, 7 Aug 2026, by email, on a condition: B. Patel goes through the rows before they are loaded. He was away 10 to 21 Aug and there is no record that he did. See PRB-2026.3-19. | "11 loaded, no errors" (ticket). For this log, the rows match the sheet; the positions of HBV-0201 and HBV-0202 are GRCh37 under a GRCh38 label (PRB-2026.3-11). | Retire the six ids. | None wrong. R26-0740 printed HBV-0201 with the right name. | All. Six new ids. Pioneer Valley: two wrong positions. |
| CHG-2026.3-25 | DB-226 | Major | 26 Aug 2026 about 14:12 (from the ticket) | M. Murray (web form) | Protein name of Hb E (HBV-0003) changed from p.(Glu27Lys) to p.(Glu26Lys). The old value was right. | variant.hgvs\_p | 1 | A client office (C-126) said textbooks give 26. Textbooks use the traditional number, which leaves out the first methionine. HGVS counts it. | D. Henry, for client C-126 | None. Ticket class is Minor. Printed field, so Major. See PRB-2026.3-18. | None recorded, and no audit row. For this log, checked on NM\_000518.5: c.79G&gt;A changes codon 27. | Set back to p.(Glu27Lys). | Four: R26-0696, R26-0716, R26-0729, R26-0742. See PRB-2026.3-05. | LIMS, Bay Colony and Narragansett receive the wrong name. Bay Colony matches on it. |
| CHG-2026.3-26 | No ticket | Major | 28 Aug 2026 10:22 to 10:31 (from the channel) | M. Price (route not recorded) | Upper flag limit for HbA2 raised from 3.50 to 3.80 percent. Meant to be temporary. Still 3.80 in the 2026.3 dump. | analyte\_threshold.flag\_high | 1 | New HPLC column lot was reading HbA2 about 0.3 high. Column recalibrated 3 Sep 2026; the limit was not put back. | D. Sanchez, in the channel | None. Any change to a flag limit is Major. See PRB-2026.3-18. | None. | Set back to 3.50. | Six issued without a flag at 3.5 to 3.7: R26-0701, R26-0706, R26-0714, R26-0719, R26-0732, R26-0744. See PRB-2026.3-01. | LIMS only. Limits are not sent. |
| CHG-2026.3-27 | No ticket | Major | Not known. After 11 Aug 2026 17:31 and before the dump on 11 Sep 2026 | Not recorded. Not in the session log, so probably the web form | Report comment for Hb O-Arab (HBV-0005) changed from C07 (causes a sickling disorder with Hb S) to C02 (not expected to cause disease). Numbered last because the date is not known. | variant.comment\_code | 1 | Not recorded. | Not recorded | None. See PRB-2026.3-18. | None. Found by comparing the dumps. No audit row, because the trigger was off. | Set back to C07. | Two may carry the wrong comment: R26-0677, R26-0725. See PRB-2026.3-02. | LIMS prints the comment. Bay Colony and Narragansett receive the code. |

**Sheet: Records**

| Change no. | Table | Record id | HGVS c. | Field | Old value | New value |
|---|---|---|---|---|---|---|
| CHG-2026.3-01 | comment\_code | C04 | n/a | report\_text | Unstable variant. Possible hemolysis. | Unstable hemoglobin variant. Hemolysis possible, especially with infection or oxidant drugs. |
| CHG-2026.3-02 | variant | HBV-0001 | c.20A&gt;T | hgvs\_p | p.Glu7Val | p.(Glu7Val) |
| CHG-2026.3-02 | variant | HBV-0002 | c.19G&gt;A | hgvs\_p | p.Glu7Lys | p.(Glu7Lys) |
| CHG-2026.3-02 | variant | HBV-0003 | c.79G&gt;A | hgvs\_p | p.Glu27Lys | p.(Glu27Lys) |
| CHG-2026.3-02 | variant | HBV-0004 | c.364G&gt;C | hgvs\_p | p.Glu122Gln | p.(Glu122Gln) |
| CHG-2026.3-02 | variant | HBV-0005 | c.364G&gt;A | hgvs\_p | p.Glu122Lys | p.(Glu122Lys) |
| CHG-2026.3-02 | variant | HBV-0008 | c.364G&gt;T | hgvs\_p | p.Glu122Ter | p.(Glu122Ter) |
| CHG-2026.3-02 | variant | HBV-0009 | c.1A&gt;G | hgvs\_p | p.Met1? | p.(Met1?) |
| CHG-2026.3-02 | variant | HBV-0011 | c.50G&gt;A | hgvs\_p | p.Gly17Asp | p.(Gly17Asp) |
| CHG-2026.3-02 | variant | HBV-0013 | c.277C&gt;T | hgvs\_p | p.His93Tyr | p.(His93Tyr) |
| CHG-2026.3-02 | variant | HBV-0014 | c.124\_127delTTCT | hgvs\_p | p.Phe42LeufsTer19 | p.(Phe42LeufsTer19) |
| CHG-2026.3-02 | variant | HBV-0016 | c.90C&gt;T | hgvs\_p | p.Gly30= | p.(Gly30=) |
| CHG-2026.3-02 | variant | HBV-0017 | c.27dupG | hgvs\_p | p.Ser10ValfsTer14 | p.(Ser10ValfsTer14) |
| CHG-2026.3-02 | variant | HBV-0018 | c.212C&gt;A | hgvs\_p | p.Ala71Asp | p.(Ala71Asp) |
| CHG-2026.3-02 | variant | HBV-0020 | c.17\_18delCT | hgvs\_p | p.Pro6ArgfsTer17 | p.(Pro6ArgfsTer17) |
| CHG-2026.3-02 | variant | HBV-0021 | c.203T&gt;A | hgvs\_p | p.Val68Glu | p.(Val68Glu) |
| CHG-2026.3-02 | variant | HBV-0022 | c.47G&gt;A | hgvs\_p | p.Trp16Ter | p.(Trp16Ter) |
| CHG-2026.3-02 | variant | HBV-0023 | c.48G&gt;A | hgvs\_p | p.Trp16Ter | p.(Trp16Ter) |
| CHG-2026.3-02 | variant | HBV-0024 | c.85dupC | hgvs\_p | p.Leu29ProfsTer16 | p.(Leu29ProfsTer16) |
| CHG-2026.3-02 | variant | HBV-0029 | c.184A&gt;G | hgvs\_p | p.Lys62Glu | p.(Lys62Glu) |
| CHG-2026.3-02 | variant | HBV-0030 | c.51delC | hgvs\_p | p.Lys18ArgfsTer2 | p.(Lys18ArgfsTer2) |
| CHG-2026.3-02 | variant | HBV-0032 | c.79G&gt;T | hgvs\_p | p.Glu27Ter | p.(Glu27Ter) |
| CHG-2026.3-02 | variant | HBV-0033 | c.113G&gt;A | hgvs\_p | p.Trp38Ter | p.(Trp38Ter) |
| CHG-2026.3-02 | variant | HBV-0034 | c.298G&gt;A | hgvs\_p | p.Asp100Asn | p.(Asp100Asn) |
| CHG-2026.3-02 | variant | HBV-0037 | c.140G&gt;A | hgvs\_p | p.Gly47Glu | p.(Gly47Glu) |
| CHG-2026.3-02 | variant | HBV-0040 | c.3G&gt;A | hgvs\_p | p.Met1? | p.(Met1?) |
| CHG-2026.3-02 | variant | HBV-0044 | c.440A&gt;C | hgvs\_p | p.His147Pro | p.(His147Pro) |
| CHG-2026.3-02 | variant | HBV-0046 | c.436T&gt;C | hgvs\_p | p.Tyr146His | p.(Tyr146His) |
| CHG-2026.3-02 | variant | HBV-0047 | c.308A&gt;G | hgvs\_p | p.Asn103Ser | p.(Asn103Ser) |
| CHG-2026.3-02 | variant | HBV-0048 | c.359G&gt;A | hgvs\_p | p.Gly120Asp | p.(Gly120Asp) |
| CHG-2026.3-02 | variant | HBV-0053 | c.425T&gt;G | hgvs\_p | p.Leu142Arg | p.(Leu142Arg) |
| CHG-2026.3-02 | variant | HBV-0054 | c.2T&gt;C | hgvs\_p | p.Met1? | p.(Met1?) |
| CHG-2026.3-02 | variant | HBV-0056 | c.224G&gt;T | hgvs\_p | p.Gly75Val | p.(Gly75Val) |
| CHG-2026.3-02 | variant | HBV-0057 | c.266T&gt;C | hgvs\_p | p.Leu89Pro | p.(Leu89Pro) |
| CHG-2026.3-02 | variant | HBV-0058 | c.285\_286insA | hgvs\_p | p.Leu97AlafsTer6 | p.(Leu97AlafsTer6) |
| CHG-2026.3-02 | variant | HBV-0059 | c.203T&gt;C | hgvs\_p | p.Val68Ala | p.(Val68Ala) |
| CHG-2026.3-02 | variant | HBV-0060 | c.174C&gt;G | hgvs\_p | p.Asn58Lys | p.(Asn58Lys) |
| CHG-2026.3-02 | variant | HBV-0061 | c.216\_217insA | hgvs\_p | p.Ser73LysfsTer2 | p.(Ser73LysfsTer2) |
| CHG-2026.3-02 | variant | HBV-0062 | c.429A&gt;T | hgvs\_p | p.Ter143TyrextTer32 | p.(Ter143TyrextTer32) |
| CHG-2026.3-02 | variant | HBV-0064 | c.67G&gt;T | hgvs\_p | p.Glu23Ter | p.(Glu23Ter) |
| CHG-2026.3-02 | variant | HBV-0065 | c.365A&gt;T | hgvs\_p | p.Glu122Val | p.(Glu122Val) |
| CHG-2026.3-02 | variant | HBV-0068 | c.224G&gt;A | hgvs\_p | p.Gly75Asp | p.(Gly75Asp) |
| CHG-2026.3-02 | variant | HBV-0069 | c.107A&gt;T | hgvs\_p | p.Tyr36Phe | p.(Tyr36Phe) |
| CHG-2026.3-02 | variant | HBV-0072 | c.266T&gt;G | hgvs\_p | p.Leu89Arg | p.(Leu89Arg) |
| CHG-2026.3-02 | variant | HBV-0073 | c.118C&gt;A | hgvs\_p | p.Gln40Lys | p.(Gln40Lys) |
| CHG-2026.3-02 | variant | HBV-0074 | c.341T&gt;A | hgvs\_p | p.Val114Glu | p.(Val114Glu) |
| CHG-2026.3-02 | variant | HBV-0076 | c.346G&gt;C | hgvs\_p | p.Ala116Pro | p.(Ala116Pro) |
| CHG-2026.3-02 | variant | HBV-0078 | c.2T&gt;C | hgvs\_p | p.Met1? | p.(Met1?) |
| CHG-2026.3-02 | variant | HBV-0080 | c.203\_204delTG | hgvs\_p | p.Val68AlafsTer5 | p.(Val68AlafsTer5) |
| CHG-2026.3-02 | variant | HBV-0081 | c.75T&gt;A | hgvs\_p | p.Gly25= | p.(Gly25=) |
| CHG-2026.3-02 | variant | HBV-0082 | c.269G&gt;A | hgvs\_p | p.Ser90Asn | p.(Ser90Asn) |
| CHG-2026.3-02 | variant | HBV-0083 | c.52A&gt;T | hgvs\_p | p.Lys18Ter | p.(Lys18Ter) |
| CHG-2026.3-02 | variant | HBV-0084 | c.232C&gt;G | hgvs\_p | p.His78Asp | p.(His78Asp) |
| CHG-2026.3-02 | variant | HBV-0085 | c.23A&gt;G | hgvs\_p | p.Glu8Gly | p.(Glu8Gly) |
| CHG-2026.3-02 | variant | HBV-0088 | c.19\_21delGAG | hgvs\_p | p.Glu8del | p.(Glu8del) |
| CHG-2026.3-02 | variant | HBV-0089 | c.128T&gt;C | hgvs\_p | p.Phe43Ser | p.(Phe43Ser) |
| CHG-2026.3-02 | variant | HBV-0090 | c.245T&gt;G | hgvs\_p | p.Leu82Arg | p.(Leu82Arg) |
| CHG-2026.3-02 | variant | HBV-0091 | c.299A&gt;C | hgvs\_p | p.Asp100Ala | p.(Asp100Ala) |
| CHG-2026.3-02 | variant | HBV-0092 | c.73G&gt;C | hgvs\_p | p.Gly25Arg | p.(Gly25Arg) |

… (797 more rows in the original file)

**Sheet: Problems**

| Problem no. | Found | Found by | Severity | Problem | Evidence | Records affected | Issued reports affected | Status at release | Owner | Action |
|---|---|---|---|---|---|---|---|---|---|---|
| PRB-2026.3-01 | 14 Sep 2026 | Review for this log | S1 | The HbA2 upper flag limit is 3.80 percent. It should be 3.50. It was raised on 28 Aug for a column that read high and was not put back after recalibration on 3 Sep. Carriers at 3.5 to 3.7 go out without the beta-thalassemia flag. Still live at the dump. | 3.50 in the 2026.2 dump, 3.80 in 2026.3. Channel 28 Aug 10:22 to 10:31 and 3 Sep 08:52. Every report was recalculated against 3.50. | 1 (HbA2 limit) | Six: R26-0701, R26-0706, R26-0714, R26-0719, R26-0732, R26-0744. The last two were issued after recalibration. The first four were issued while the column was reading about 0.3 high. | Open | M. Price | Director to approve; set to 3.50 at once. Review the six, starting with R26-0732 and R26-0744. No ticket yet. |
| PRB-2026.3-02 | 14 Sep 2026 | Review for this log | S1 | Hb O-Arab prints comment C02, "not expected to cause clinical disease in the heterozygote or with Hb S". It should print C07: with Hb S it causes a sickling disorder. Nobody recorded the change. | C07 in the 2026.2 dump, C02 in 2026.3. No audit row, ticket, session log or channel entry. An edit before 11 Aug 17:31 would have left an audit row. | 1 (HBV-0005) | Two, if issued after the edit: R26-0677, R26-0725. The comment printed is not kept in the database. R26-0622 (5 Aug) was before the window and is not affected. | Open | B. Patel | Director to approve; set back to C07 at once. Read the two reports. Ask B. Patel and M. Murray, the web form users this quarter, about the edit. No ticket yet. |
| PRB-2026.3-03 | 14 Sep 2026 | Review for this log | S1 | The three IVS1-5 alleles have been class b0 since 21 Jul. They were b+. The Director approved positions 1 and 2 only. | DB-217 approval. The session log shows the update took every c.92+ name and changed nine rows. Audit log has the old values. Change time 18:10 local. | 3 (HBV-0010, HBV-0079, HBV-0086) | Seven: R26-0570, R26-0589, R26-0626, R26-0648, R26-0672, R26-0721, R26-0745. | Open | B. Patel | Director to decide: back to b+ (class before the change), or approve b0. Then correct the seven reports if b+. No ticket yet. |
| PRB-2026.3-04 | 3 Aug 2026 | Client C-118 | S1 | IVS1-6 was printed as b0 from 21 Jul 18:10 to 3 Aug 09:05. It is b+. Only the report the client rang about was corrected. | DB-221. Audit log for both changes, against report issue times. | 1 (HBV-0141) | Four: R26-0569, R26-0586, R26-0601, R26-0610. R26-0601 was corrected by R26-0616. The other three were not. | Data fixed 3 Aug 2026. Three reports open | B. Patel | Correct R26-0569 and R26-0586 (client C-112) and R26-0610 (client C-135). |
| PRB-2026.3-05 | 14 Sep 2026 | Review for this log | S1 | Hb E prints as p.(Glu26Lys). The right HGVS name is p.(Glu27Lys). It was changed on 26 Aug as a typing error; it was not one. The DNA name c.79G&gt;A is right on all reports. | NM\_000518.5: base 79 is in codon 27, counting methionine as 1, as SOP section 6 requires. Codon 7 for Hb S is counted the same way. | 1 (HBV-0003) | Four: R26-0696, R26-0716, R26-0729, R26-0742. | Open | M. Murray | Director to approve; set back to p.(Glu27Lys). Correct the four reports. Explain the two numberings to C-126. No ticket yet. |
| PRB-2026.3-06 | 18 Jun 2026 | B. Patel | S1 | Reports with IVS1-1 or IVS1-2 alleles said b+ until 21 Jul 2026. They should have said b0. Carried over from PRB-2026.2-02, which left the reports "to be listed". | Report findings against the time of CHG-2026.3-07. | 5 (HBV-0049, HBV-0051, HBV-0066, HBV-0128, HBV-0198) | 14 in 2026: R26-0110, R26-0111, R26-0122, R26-0252, R26-0286, R26-0291, R26-0307, R26-0315, R26-0338, R26-0339, R26-0449, R26-0471, R26-0492, R26-0513. The dumps hold no reports from before 5 Jan 2026, so earlier ones are not listed. | Data fixed 21 Jul 2026. Reports open | B. Patel | Director to decide on corrected reports. List reports from before 2026 from the LIMS archive. |
| PRB-2026.3-07 | 28 Aug 2026 | D. Sanchez | S1 | The HPLC read HbA2 about 0.3 high on a new column lot, from the evening of 27 Aug until recalibration on 3 Sep. HbA2 values issued in that time may be high. This is an instrument problem, not a database one; it is listed because it led to CHG-2026.3-26. | Channel 25 Aug, 28 Aug and 3 Sep. Run dates are not in the release folder, so the list is by issue time. | None in GlobinDB | 17 issued with an HbA2 value from 28 Aug to 3 Sep 08:52: R26-0698, R26-0699, R26-0700, R26-0701, R26-0704, R26-0705, R26-0706, R26-0707, R26-0712, R26-0713, R26-0714, R26-0715, R26-0717, R26-0718, R26-0719, R26-0720, R26-0722. R26-0698 was flagged at 3.6, possibly falsely. | Column recalibrated 3 Sep 2026. Reports open | D. Sanchez | Confirm run dates. Decide with the Quality Manager whether any sample is repeated. |
| PRB-2026.3-08 | 14 Sep 2026 | Review for this log | S2 | HBV-0023 (c.48G&gt;A) was merged into HBV-0022 (c.47G&gt;A). They are different variants. c.48G&gt;A is no longer in the database, so a new patient with it cannot be reported correctly. | NM\_000518.5: TGG to TAG and TGG to TGA. The pairs were chosen on codon, protein name and class, not on the DNA change (DB-212). | 2 (HBV-0022, old HBV-0023) and 4 findings | Text not changed. Four are linked to the wrong variant: R26-0117, R26-0260, R26-0428, R26-0575. A reprint would show c.47G&gt;A. | Open | M. Price | Restore c.48G&gt;A and re-point the four findings. Check that R26-0687 (25 Aug, c.47G&gt;A), issued after the merge, matches its sequencing result. No ticket yet. |
| PRB-2026.3-09 | 14 Sep 2026 | Review for this log | S2 | Five records were deleted and their ids given to different variants eight days later. SOP section 5 says records are retired, not deleted, and ids are not used again. The load function will do this again after any deletion. | HBV-0023, HBV-0118, HBV-0131, HBV-0149 and HBV-0176 hold different variants in the two dumps. Function next\_free\_id takes the lowest free number. A compare on ids alone shows six new and none dropped; the true count is 11 added and 5 removed. | 5 ids | None. Findings were moved before the ids were reused. | Open | M. Price | Give the five new variants new ids, restore the old records as retired, fill superseded\_by, and change next\_free\_id. Narragansett quotes our ids on its reports, so tell it first. No ticket yet. |
| PRB-2026.3-10 | 14 Sep 2026 | Review for this log | S2 | Nine citations still carry the five reused ids. They belong to the old variants and now appear under the new ones. | Citation ids 49, 50, 51, 158, 172, 173, 199, 200, 231: unchanged since the 2026.2 dump. The table has no link check. | 9 citations | None. Citations are not printed. | Open | M. Price | Move six to the kept records (HBV-0017, HBV-0014, HBV-0088, HBV-0061) and three to the restored c.48G&gt;A record. No ticket yet. |
| PRB-2026.3-11 | 14 Sep 2026 | Review for this log | S2 | Seven August variants have GRCh37 positions labeled GRCh38, so each is 21,230 bases out. | Sheet rows 1 to 7 are marked hg19. The load left out the assembly column and the new default filled in GRCh38. Subtracting 21,230 gives the position expected from the c. name in all seven. | 7 (HBV-0023, HBV-0118, HBV-0131, HBV-0149, HBV-0176, HBV-0201, HBV-0202) | None. Position is not printed. | Open | M. Price | Subtract 21,230 from start and end. Pioneer Valley matches on position. No ticket yet. |
| PRB-2026.3-12 | 14 Sep 2026 | Review for this log | S2 | HBV-0176, c.84\_85insC, is the same variant as HBV-0024, c.85dup. Codon 28 (+C) is therefore in the file twice. HBV-0118, c.155delC, should be c.155del. | Both names give the same sequence on NM\_000518.5. All other HBB names were checked the same way; none needs changing, so PRB-2026.2-01 is closed for the older records. | 3 (HBV-0024, HBV-0176, HBV-0118) | None misleading. R26-0738 printed c.155delC, which describes the same change. | Open | B. Patel | Retire HBV-0176 in favor of HBV-0024. Rename HBV-0118. No ticket yet. |
| PRB-2026.3-13 | 14 Sep 2026 | Review for this log | S2 | The audit trigger has been off since 11 Aug. No variant change since then has an audit row or a new updated\_at and updated\_by stamp. The trigger also never covered comments, flag limits or report links. | The last audit row is 3 Aug. The 2026.3 dump shows the trigger disabled. Changes from CHG-2026.3-18 on were rebuilt from the dumps, session log, tickets and channel. | 58 unaudited lines for the variant table, listed on the Records sheet | None directly. It is why the date of PRB-2026.3-02 is not known. | Open | M. Price | Switch the trigger on. Consider auditing comment\_code and analyte\_threshold. An edit made and reversed since 11 Aug could not be found from the dumps. No ticket yet. |
| PRB-2026.3-14 | 14 Sep 2026 | Review for this log | S2 | The rule that stops the same c. name being entered twice is missing since 11 Aug. | Constraint is in the 2026.2 dump and not in 2026.3. | All (206) | None | Open | M. Price | Add the constraint again. The current data allows it. No ticket yet. |
| PRB-2026.3-15 | 14 Sep 2026 | Review for this log | S2 | Bay Colony matches on the exact protein name from our 2025.4 file. Every one of those names now has brackets. Its system skips rows that do not match and gives no message, so a newborn screening panel could lose its variant data unnoticed. | Recipient list. CHG-2026.3-02. The Director asked on 10 Jul whether anyone outside matches on this field; no answer is on file. | 155 records with a bracketed name in 2026.3 | None | Open | D. Henry | Confirm with Bay Colony that the list has been re-keyed before it loads 2026.3. Steps are in the release notes. |
| PRB-2026.3-16 | 14 Sep 2026 | Review for this log | S2 | Pioneer Valley matches on GRCh37 position. The file is now on GRCh38 and has no build column. It was told GRCh37 by email on 24 Jun (PRB-2026.2-03). | Recipient list. CHG-2026.3-03 and CHG-2026.3-04. | All (206) | None | Open | D. Henry | Tell Pioneer Valley before the file goes. Add a build column. Steps are in the release notes. |
| PRB-2026.3-17 | 14 Sep 2026 | Review for this log | S2 | Narragansett does not re-read ids it already holds. Class and name corrections never reach it through the quarterly file, including b+ to b0 for IVS1-1 and IVS1-2. | Recipient list. | 195 ids carried over with the same meaning | None of ours. Its own reports may carry old values. | Open | D. Henry | Ask for one full reload, leaving out the five reused ids. Steps are in the release notes. |
| PRB-2026.3-18 | 14 Sep 2026 | Review for this log | S2 | Major changes were applied with no written approval from the Director: CHG-2026.3-02, CHG-2026.3-06, CHG-2026.3-10, CHG-2026.3-11, CHG-2026.3-25, CHG-2026.3-26 and CHG-2026.3-27. CHG-2026.3-08 and CHG-2026.3-09 went beyond the approval given. | Tickets, two emails and the channel. DB-214, DB-216 and DB-226 were ticketed as Minor. The 2026.2 log classed a common\_name change as Minor; SOP section 4 makes it Major because Blackstone matches on it. | See each change | See each change | Open | V. Moore | Director to approve after the fact or ask for reversal, change by change. Quality Manager to confirm the class for common\_name. |
| PRB-2026.3-19 | 14 Sep 2026 | Review for this log | S2 | Two approvals had a condition that was not met, or not shown to be met. DB-212: the Director was to see the duplicate pairs before any record was removed. DB-223: B. Patel was to read the rows before they were loaded. | Email 7 Aug. DB-212: pairs sent to M. Price on 10 Aug. DB-223: loaded 19 Aug; B. Patel was away 10 to 21 Aug. | 5 removed, 11 added | None wrong in text. See PRB-2026.3-08. | Open | V. Moore | Director to see the five pairs now. B. Patel to read the 11 rows, including Hb Dhonburi, the only record with class b+ and comment C04. |
| PRB-2026.3-20 | 14 Sep 2026 | Review for this log | S2 | The ClinVar check for the build change was eight positions, one in HBA2. The Director asked for 20, at least three in HBA2, listed on the ticket. The ticket says only "all agree". | Email 10 Jul; session log 14 Jul. For this log, all HBB positions were recalculated from the c. names. Only the seven in PRB-2026.3-11 are wrong. | 200 | None. Position is not printed. | Open | M. Price | Check 12 more positions, at least two in HBA2, and put all 20 on DB-209. |
| PRB-2026.3-21 | 14 Sep 2026 | Review for this log | S3 | DB-220 is closed as done, but HBV-0011 still reads "Hb J-Baltimore". It should read "Hb J-Baltimore (J-Trinidad)". | Same value in both dumps. DB-220, 24 Aug; channel 24 Aug. | 1 (HBV-0011) | None. Common name is not printed. | Open | B. Patel | Reopen DB-220. The change needs approval first: Blackstone matches on the name. |
| PRB-2026.3-22 | 14 Sep 2026 | Review for this log | S3 | The DNA name of Hb C was wrong for 40 minutes on 23 Jul. There is no ticket or explanation. | Audit rows 779 and 780. | 1 (HBV-0002) | None. No Hb C report was issued in that time. | Closed 23 Jul 2026 (data) | M. Murray | Record the reason on a ticket. |
| PRB-2026.3-23 | 14 Sep 2026 | Review for this log | S3 | Ticket export and changes do not tie up. DB-206, 207, 208, 210 and 225 are missing from the export. Three sets of edits have no ticket (CHG-2026.3-10 and CHG-2026.3-11, CHG-2026.3-26, CHG-2026.3-27). DB-205 was closed on 1 Jul, but its change was made on 29 Jun and is in the 2026.2 log. | Ticket export; CHG-2026.2-04. The 236 reports and their findings added between the dumps are normal LIMS output and are not listed as changes. | None | None | Open | J. Fox | Check whether a missing ticket explains any unticketed change. |

## GlobinDB\_2026.3\_note\_to\_V\_Moore.docx

[Open the file](output/GlobinDB_2026.3_note_to_V_Moore.docx) · Word document, 37 KB

To: Vernon Moore. For: Julie Fox. September 15, 2026

**Please do not sign 2026.3 yet.** Four errors were live in the LIMS at Friday’s dump, and reports have gone out with them. The recommendation is that Minh fixes them today and Wednesday’s export waits for a corrected file. If you agree, reply: **“Approve the four fixes. Hold the export and correct the file as listed.”**

#### 1. Today: approve four fixes

- **HbA2 flag limit: 3.8 back to 3.5.** Raised August 28 for the bad column and never put back. Six reports at 3.5 to 3.7 had no flag; two (R26-0732, 0744) came after the recalibration.

- **Hb O-Arab comment: C02 back to C07.** It now prints “not expected to cause clinical disease”, including with Hb S, where it causes a sickling disorder. Nobody recorded the change. Up to two reports (R26-0677, 0725).

- **Hb E: back to p.(Glu27Lys).** 26 is the textbook number; HGVS counts the first methionine. Four reports (R26-0696, 0716, 0729, 0742).

- **IVS1-5: b0 back to b+.** You approved positions 1 and 2 only; position 5 changed too. Seven reports (R26-0570, 0589, 0626, 0648, 0672, 0721, 0745). If you want b0, say so.

#### 2. Before Wednesday: hold the export, or send it

- **Hold (recommended).** Minh restores Codon 15 (TGG\>TGA), gives five reused variant numbers new ones, removes one duplicate and corrects seven positions. The log and release notes are then revised.

- **Send as it is,** with the errors listed in the release notes. Bay Colony matches on the protein name (your July 10 question); with the new brackets it would match nothing and get no warning. Five numbers Narragansett holds would mean different variants. Pioneer Valley would get GRCh38 positions in a GRCh37 pipeline.

#### 3. This week: corrected reports

Besides the reports above: three IVS1-6 reports that said b0 (R26-0569, 0586, 0610; only C-118’s was corrected) and 14 from this year that gave IVS1-1 or IVS1-2 as b+. The 17 HbA2 results from the bad column week need review. See Problems 01 to 07 in the log.

#### 4. What your name would cover

- **Properly approved:** C04 wording, IVS1-1 and IVS1-2 to b0, the IVS1-6 repair, the indel renaming.

- **Approved, condition not met or not shown:** the build change (8 positions checked, not 20; one in HBA2, not three); the duplicate merge (no record you saw the pairs, and Codon 15 TAG and TGA are two different variants); the August batch (no record Benjamin read it first).

- **No approval on file:** protein brackets, accents on six names, the Hb E, HbA2 limit and Hb O-Arab changes, and an Hb C name changed and put back on July 23. The log says so. Any you want to keep need your approval in writing.

## GlobinDB\_2026.3\_release\_notes.docx

[Open the file](output/GlobinDB_2026.3_release_notes.docx) · Word document, 40 KB

Mystic Wharf Hemoglobin Laboratory. Sent September 16, 2026. Data as of September 11, 2026. Replaces 2026.2.

| **Please read the paragraph for your laboratory before you load or print this file.** Protein names, genome positions and five record numbers have changed. Loaded the usual way, some rows will be skipped or matched to the wrong variant, and your system may not warn you. The file also has known errors, listed in section 3. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 1. What you need to do

##### Bay Colony Newborn Screening Program (you match on protein name)

- Protein names now have brackets: p.Glu7Val is now p.(Glu7Val). **Until you change your panel list, none of its protein names will match and the rows will be skipped without a message.** Add the brackets to every protein name on the list before you load.

- Enter Hb E as p.(Glu27Lys), and correct that row in our file to match. The file has it wrong. Also correct the Hb O-Arab and IVS1-5 rows (section 3).

- After loading, check that every protein name on your list found a match. If you cannot update the list in time, stay on 2026.2 and tell us.

##### Narragansett Bay Hematology Laboratory (you match on our variant number)

- **Do not load HBV-0023, HBV-0118, HBV-0131, HBV-0149 or HBV-0176.** In this file those numbers belong to different variants from the ones you hold (table in section 3). Keep your existing entries, and do not quote these numbers for the new variants. We will confirm their numbers.

- Add HBV-0201 to HBV-0206 as usual.

- Your system does not re-read numbers it already holds, so the corrections below will not reach you by a normal load. Please reload the other 195 rows once, over your existing ones, after correcting Hb E, Hb O-Arab and IVS1-5 (section 3).

##### Pioneer Valley Pediatric Hematology (you match on position)

- **Positions are now on GRCh38, not GRCh37, and the file does not say so. Do not run it against your GRCh37 pipeline as it is.**

- To stay on GRCh37, add 21,230 to every chromosome 11 position and 49,999 to every chromosome 16 position, except the seven rows in the table in section 3. Those seven are already on GRCh37.

- To move to GRCh38, use the file as it is, but replace those seven positions with the ones in the table.

- Keep Codon 15 (TGG\>TGA) from your 2026.2 file. It is missing from this one. Correct the class of the three IVS1-5 rows to b+ (section 3).

- Six variants now start 1 to 3 bases lower than before, apart from the build change: Codons 41/42 (-TTCT), Codon 95 (+A), Hb Leiden, Codon 44 (-C), Codons 36/37 (-T) and Codon 11 (-T). They are the same variants.

##### Blackstone Genetic Counseling (you look up the printed name)

- Discard the old table and use the new one, with three corrections by hand: **mark the three IVS1-5 entries b+, add Codon 15 (TGG\>TGA) as b0, and cross out Codon 28 (+C)**, which repeats Codons 27/28 (+C).

- Hb J-Trinidad is still listed only as Hb J-Baltimore.

#### 2. What has changed

- **Class.** IVS1-1 (G\>A, G\>T) and IVS1-2 (T\>A, T\>C, T\>G) are now b0. They were b+ in earlier files, which was wrong. If you have used the old class for a patient or family, please review it.

- **Protein names.** All predicted protein names are in brackets, as the HGVS naming rules ask. The meaning is the same.

- **Positions.** Moved from genome build GRCh37 to GRCh38.

- **DNA names of deletions and insertions.** Rewritten to current HGVS style, for example c.20delA is now c.20del. The variants are the same.

- **Duplicates removed.** Codons 41/42 (-CTTT) is now under Codons 41/42 (-TTCT). Codon 8/9 (+G) is under Codons 8/9 (+G). Codons 71/72 (+A), FS is under Codons 71/72 (+A). Hb Leiden is listed once.

- **Ten new variants.** Hb Malay, Hb Savannah, Hb Dhonburi, Codon 35 (TAC\>TAA), Codon 43 (GAG\>TAG), Codon 51 (-C), Codon 61 (AAG\>TAG), Codon 90 (GAG\>TAG), IVS1-128 (T\>G) and IVS2-5 (G\>C).

- **Spelling.** Hb Borås, Hb Créteil, Hb G-San José, Hb Köln, Hb Malmö and Hb Zürich now have their accents.

- **Comment C04 (unstable variants).** The code is the same. The text now reads: “Unstable hemoglobin variant. Hemolysis possible, especially with infection or oxidant drugs.”

#### 3. Known errors in this file

Please use the right-hand column of the first table. We will tell you when a corrected file is ready.

| **Variant**                                            | **The file says**                                                         | **Use this instead**                                                                                        |
|--------------------------------------------------------|---------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Hb E, c.79G\>A (HBV-0003)                              | Protein name p.(Glu26Lys)                                                 | p.(Glu27Lys). Textbooks say 26 because the traditional number leaves out the first amino acid.              |
| Hb O-Arab, c.364G\>A (HBV-0005)                        | Comment code C02, not expected to cause disease                           | C07. With Hb S it causes a sickling disorder.                                                               |
| IVS1-5 G\>A, G\>C, G\>T (HBV-0086, HBV-0079, HBV-0010) | Class b0                                                                  | b+, as in 2026.2, until we confirm.                                                                         |
| Codon 15 (TGG\>TGA), c.48G\>A                          | Missing. It was removed by mistake as a duplicate of Codon 15 (TGG\>TAG). | Keep your 2026.2 entry: p.(Trp16Ter), class b0, comment C01. Position 5226974 on GRCh38, 5248204 on GRCh37. |
| Codon 28 (+C), c.84_85insC (HBV-0176)                  | Listed as a new variant                                                   | Ignore it. It is the same as Codons 27/28 (+C), c.85dup (HBV-0024).                                         |
| Codon 51 (-C) (HBV-0118)                               | DNA name c.155delC                                                        | c.155del. Same variant.                                                                                     |

**Seven chromosome 11 positions are on GRCh37, although the rest of the file is on GRCh38:**

| **Variant**         | **In the file (GRCh37)** | **Correct GRCh38 position** |
|---------------------|--------------------------|-----------------------------|
| Hb Malay            | 5248193                  | 5226963                     |
| Codon 51 (-C)       | 5247967                  | 5226737                     |
| Codon 61 (AAG\>TAG) | 5247938                  | 5226708                     |
| Hb Savannah         | 5248178                  | 5226948                     |
| Codon 90 (GAG\>TAG) | 5247851                  | 5226621                     |
| Hb Dhonburi         | 5246892                  | 5225662                     |
| Codon 28 (+C)       | 5248167 to 5248168       | 5226937 to 5226938          |

**Five record numbers have a different meaning in this file** (Narragansett). The old meaning stands until we confirm:

| **Number** | **In 2026.2 and earlier**                 | **In this file**               |
|------------|-------------------------------------------|--------------------------------|
| HBV-0023   | Codon 15 (TGG\>TGA), c.48G\>A             | Hb Malay, c.59A\>G             |
| HBV-0118   | Codon 8/9 (+G), now under HBV-0017        | Codon 51 (-C), c.155delC       |
| HBV-0131   | Codons 41/42 (-CTTT), now under HBV-0014  | Codon 61 (AAG\>TAG), c.184A\>T |
| HBV-0149   | Hb Leiden, now under HBV-0088             | Hb Savannah, c.74G\>T          |
| HBV-0176   | Codons 71/72 (+A), FS, now under HBV-0061 | Codon 28 (+C), c.84_85insC     |

Questions: Julie Fox, Data Manager, jfox@mysticwharfhb.org
