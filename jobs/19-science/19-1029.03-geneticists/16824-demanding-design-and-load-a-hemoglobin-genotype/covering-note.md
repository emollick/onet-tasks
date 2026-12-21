Judy,

HGR-2 is built and loaded with everything in the folder: 497 people, 1,096 tests and 59 variants. All five of Omar's views run.

**Bellwether: please don't tell Alexis fifty.** 26 patients meet every criterion, and another 7 are softer, so 33 at most today.

| Genotype | Firm | Softer | Why softer |
|---|---|---|---|
| HbSS | 15 | 6 | Never tested for a hidden deletion |
| HbS/β0 | 6 | 0 | |
| HbS/β+ | 5 | 0 | |
| HbSS or HbS/β0 | 0 | 1 | Deletion test failed twice |

Adding the 19 patients who have only HPLC gives 52, which is probably where fifty came from. Alexis asks for molecular confirmation, so they don't count yet. Two of the 26 agreed to contact but not to research use. I counted them, and Rosa should confirm that. There is wording for Alexis in the note.

**One change to the requirements.** `v_genotype` shows the inherited genotype, not the most recent result. For 19 people the latest result is a transplant donor's, follows gene therapy, or belongs to a fetus. Jerry's most-recent-result line is in `v_latest_result`.

**Before Guadalupe's June families:**
- **Carriers who look affected:** Eight people in four families have two variants on one chromosome. This rests on parent testing only, so get an HPLC first.
- **FileMaker labels:** DNA changes or settles the "Hb SS" or "Hb SS / S-beta0" label for 13 people. Ten are S-β0 and three are S/HPFH.
- **"Normal" reports:** Eight people have an alpha-globin finding. One has a deletional Hb H disease genotype, and one carries --SEA.

**For you only; please remove this paragraph before forwarding.** In family F117, the results for child HRL-11080 (WP0049672) don't fit the recorded parents.
- **What doesn't fit:** The child's sequence shows only Hb S, and the recorded mother carries S. The recorded father (WP0049937) has no S, and his results argue against a deletion that would explain it.
- **What it could mean:** Rule out a sample mix-up first. A wrong link in the records or a new genetic event is also possible. The data can't say which, so nobody should draw a conclusion about parentage.
- **What to do:** Repeat all three samples before anyone counsels them. The child is also the one "HbSS or HbS/β0" patient in the table, so hold off on any sponsor contact.
- **What others can see:** The note says only that one family's links need review. The database marks the links "under review" and names you as having the details, but anyone who opens the full file can still see the underlying results.

**Access:** SQLite has no logins, so anyone with the file sees everything, including family links. Give research an export of `v_research_release`, not the file.

**What I assumed:**
- I set the β0/β+ classes and some alpha variant names from general knowledge. Katherine should sign off on them.
- I joined two pairs of registrations and 11 newborn referrals on matching details, without a shared number. Guadalupe and Lorraine should confirm them.
- Transplants or gene therapy done elsewhere may be missing.
- The move to PostgreSQL has not been tested.

105 people are loaded as unsettled, each with the reason; most have only a newborn screen or HPLC. Three old spellings in the crosswalk are also unsettled: "15 G>A", "Hb D" and "Hb G". The note lists who settles each open item.

Files are in `/work/output/`:
- hgr2.sqlite
- variant_crosswalk.xlsx
- hgr2_note.docx
