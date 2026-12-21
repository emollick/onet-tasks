# Rebuild the print serials holdings records

[All jobs](../../../README.md) › [Education](../../README.md) › [Library Technicians](../README.md) › demanding assignment for O\*NET task 1702

> **O\*NET task:** Compile and maintain records relating to circulation, materials, and equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out exactly which journal volumes and issues a utility's library still holds, then write the catalog load file, a backup workbook and a one-page memo. |
|:---|:---|
| Employer (invented) | Central Sonoran Water & Power District, Technical Library, Phoenix, AZ |
| To hand over | MARC holdings load file (.mrk), Excel backup workbook and one-page Word memo |
| Time a person needs from scratch | **24 hours** (three estimates: 21, 24, 24) |
| Left for a person after the AI | **16 minutes**, so 98.9% of a person's time is saved (three judges: 15 minutes, 16 minutes, 16 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order LIB-3127**  
> **Opened:** Monday, December 14, 2026, 7:52 AM  
> **Requested by:** Priya Dixon, Technical Library, Central Sonoran Water & Power District  
> **Assigned to:** Library Technician, Serials  
> **Due:** Thursday, December 17, 2026, 8:00 AM  
> **Subject:** Rebuild serials holdings records for the catalog load
>
> The serials holdings in our catalog were typed in 1998 and nobody has kept them up since. Engineers and other libraries go by them when they ask us for an article, and we have been turning down requests we could fill and saying yes to ones we can't. Eric Jimenez is loading new holdings records on Friday, December 18. He loads the file as it comes, so it has to be right when he gets it.
>
> Please rebuild the holdings for every title on the serials master list, including the microfilm we bought this fall. Follow TL-07. Work from the check-in cards, the bindery file, the withdrawals log, the item status export and the November shelf survey. The catalog extract has the current bibliographic and holdings records. Use it for the record numbers and the bibliographic details, but do not trust its holdings statements.
>
> I need three things:
>
> 1. **holdings_load.mrk** - the replacement holdings records in MarcEdit text format, ready to load. Holdings records only, no bibliographic records.
> 2. **holdings_backup.xlsx** - the backup for the load file. One sheet listing every gap in what we hold, with the reason and where you found it. One sheet listing every volume or issue somebody has to do something about (shelf, label, item status, keep or recycle), and what to do.
> 3. **memo.docx** - one page to me. Tell me what changes for the people who use these titles, and what I need to decide or act on, with dates.
>
> I am in budget meetings through Wednesday and will not be able to answer questions, so make the call and tell me what you decided. Mary Begay ran the shelf survey. Her note about how it was done is in the folder.
>
> Everything is in the inputs folder.
>
> Priya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TL-07\_serials\_holdings\_records.docx](inputs/TL-07_serials_holdings_records.docx) · Word document, 37 KB
- [begay\_survey\_note.eml](inputs/begay_survey_note.eml) · email, 1 KB
- [bindery\_shipments.xlsx](inputs/bindery_shipments.xlsx) · Excel workbook, 15 KB
- [catalog\_extract.mrk](inputs/catalog_extract.mrk) · MRK file, 10 KB
- [item\_status\_export.csv](inputs/item_status_export.csv) · CSV table, 40 KB
- [serial\_checkin\_cards.pdf](inputs/serial_checkin_cards.pdf) · PDF, 3.6 MB
- [serials\_master\_list.xlsx](inputs/serials_master_list.xlsx) · Excel workbook, 7 KB
- [shelf\_survey\_2026-11.xlsx](inputs/shelf_survey_2026-11.xlsx) · Excel workbook, 25 KB
- [withdrawals\_log.xlsx](inputs/withdrawals_log.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [holdings\_backup.xlsx](output/holdings_backup.xlsx) · Excel workbook, 27 KB
- [holdings\_load.mrk](output/holdings_load.mrk) · MRK file, 8 KB
- [memo.docx](output/memo.docx) · Word document, 38 KB

memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Priya,
>
> The load file, the backup workbook and your one-page memo are done. I checked the record format here, but I could not test the file in MarcEdit or the catalog.
>
> **Before lunch on Thursday, December 17, please have one volume pulled from truck 2.** It is *Municipal Water Supply Digest* v.9 (1957). The new film lacks the March 1957 issue, and that volume is the only copy we know of. The recycler takes the truck right after lunch. The load file leaves v.9 off, because it is due to be gone before Friday. If you save it, give Eric the two replacement lines on sheet 5 of the workbook. If not, he loads the file as it is.
>
> **What is in each file**
> - **Load file:** 24 records, made up of 23 replacements and one new record for the microfilm.
> - **Workbook:** 61 gaps and 47 things to do. I added three sheets you did not ask for: things that look like gaps but aren't, how each record was worked out, and the v.9 lines.
> - **Memo:** what changes for readers, what you need to decide, and the dates.
>
> **Calls I made**
> - **Missing volumes:** three that have been missing more than 12 months come off. Two that are still within 12 months stay on, with a note to ask staff first.
> - ***Corrosion Engineering Reports* v.57-58:** it was paid for as lost, but it is back on the shelf, so I report it as held. Whether Frank Larson gets a refund is up to you.
> - ***Arizona Water Use Annual*, stacks copy:** I coded it complete, at 54 of 56 editions. The 2026 edition has not arrived. If it is already out, the share drops just under 95% and the code changes.
> - **Subscription end dates:** I used the dates on your master list for titles we stopped buying.
>
> Two things could not be confirmed on paper. Someone should open *Journal of Canal and Conduit Engineering* v.22, which is labeled v.23. Someone should also check that the early *Groundwater Chemistry* supplements were bound in. The file reports both as held.
>
> The workbook and memo name a few borrowers, so keep them internal. The load file has no names in it.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The records are thorough and well backed up. But the file is loaded exactly as it comes, and it omits a volume the memo says to save and offers readers one that has been out for 22 months.
  - Put the 1957 Municipal Water Supply Digest volume into the load file, using the two prepared replacement lines, and correct the memo and workbook wording to match. (10 minutes)
  - Add a public "ask staff" note for the 2016 Power System Protection Quarterly volume, out 22 months, and mention in the memo that it is newly listed. (5 minutes)
- **16 minutes** (counts). The records are carefully rebuilt and well supported. But the file is loaded exactly as delivered, and it omits a volume the memo says to save and shows a long-overdue volume as plainly available. Both are quick fixes.
  - Put the rescued 1957 Municipal Water Supply Digest volume into the load file using the two replacement lines supplied, check the result, and correct the memo to match. (10 minutes)
  - Add a public "ask staff" note for Power System Protection Quarterly volume 41, overdue from a borrower for 22 months, and list it among the memo's changes. (6 minutes)
- **16 minutes**. The records are careful and well evidenced. But the file gets loaded exactly as delivered, and it leaves out the one volume the memo says to save. Two small corrections make it ready.
  - Put the rescued 1957 volume of Municipal Water Supply Digest into the load file, using the two replacement lines already written in the workbook, and correct the memo to match. (10 minutes)
  - Add an "ask staff" note for readers to volume 41 of Power System Protection Quarterly, overdue for 22 months, and mention in the memo that it is now listed. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says to rescue the 1957 volume of Municipal Water Supply Digest, the only known copy of one issue, but the load file omits it. Following the advice means hand-correcting two records before Friday, though the file was meant to be load-ready. *(reasoning or advice)*
2. Power System Protection Quarterly v.41 is newly listed as held, though one borrower has had it for 22 months. Only a staff-only note says so, and the memo does not list the change. Readers needed an "ask staff" note, as the missing volumes got. *(missing)*

The verdict: The 24 catalog records are accurate, and the gaps and follow-up jobs are thoroughly traced. But the load file leaves out a volume the memo says to rescue, and it gives readers no warning that another listed volume is long overdue.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It reconciles five conflicting sources into exact issue-level holdings, catching mislabeled, misfiled and wrongly withdrawn volumes, with a cited source for every gap. | It reconciles cards, bindery file, logs and survey into 24 properly coded records, with a source given for every gap. | It reconciles conflicting cards, bindery, log and shelf records into 24 carefully coded holdings records, with a source cited for every gap and action. |
| What holds it back | The load file leaves out the 1957 volume its own memo says to save, so following the advice means hand-editing two records before Friday. | The load file leaves out the 1957 volume the memo says to save, so two records need hand edits before Friday's load. | The load file omits the 1957 volume the memo says to rescue, so following its advice means hand-editing two records before Friday. |
| Why this grade | Nearly every trap in the old records was caught and documented, and the memo is clear and dated. The 1957 volume needs a late fix, but the replacement lines are supplied. Most technicians would miss more. | It catches nearly every trap in messy records and flags the irreplaceable volume in time. The load file needs two pasted lines if that volume is saved, and one long-overdue volume lacks a reader warning. Most technicians would miss more. | It catches mislabeled, misfiled, missing and wrongly withdrawn volumes that many technicians would miss, and traces each decision. The rescued volume needs a late manual fix, but the exact replacement lines are supplied and clearly flagged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 36 check-in cards and compared blank, claimed and combined squares with the gap list and 866 statements: all matched, including v.12/13 Desert Soils, v.21 Arid Lands and suppl.5 Groundwater.
- Matched the shelf survey against the item status export by barcode (missing, charged, lost-paid, bindery, no-barcode, on-shelf conflicts): every exception is handled in the load file or the Actions sheet.
- Checked bindery 'Lacks' entries and the U-09 loose issues: the five gap-fillers are kept, duplicates and the moldy issue are excluded correctly.
- Recomputed published and held counts and completeness codes for the 24 records: all agree, including Pumps 46.8% and Arizona Water Use 96.4%.
- Parsed the .mrk file: 24 records, leaders 24 characters, 008s 32 characters, 001/004/852 match the catalog extract, and the statements match sheet 4.
- Checked 008 codes against the MARC holdings format and master list (receipt status, acquisition, end date, retention, lending, copying): no errors found.
- Checked 12-month Missing dates, bindery turnaround (41 days every time), survey row references, barcodes and weekday dates: all correct.
- Counted the memo's '29 single issues' and its volume lists against the gap sheet: correct.
- Viewed the memo page image: one page, readable.
- Tested the v.9 (1957) film gap against the load file and memo: the advice and the load file do not agree.
- Tested Power System Protection v.41 for reader warning and memo coverage: there is no public note and the memo does not say it is newly listed.

Inspector 2:

- Read all 36 check-in card images and matched every blank, claimed or combined issue to the load file and gap sheet: all single-issue gaps agree.
- Cross-checked the item export, shelf survey, bindery file and withdrawals log by code: missing, lost-paid, charged and no-barcode volumes are all handled, and TL-07's 12-month rule is applied correctly.
- Recalculated published and held counts and completeness for the titles on sheet 4 (e.g. Arid Lands 418/754, Western Water Engineer 107/112, Pumps 132/282): counts and codes are right.
- Checked the 008 positions, leader, 007, 852 and 866 indicators against MARC Holdings codes: all valid, with lending, copying and retention codes matching the master list.
- Traced every survey row, barcode and card page cited on sheet 2: all correct. The bindery turnaround is 41 days every time, as claimed.
- Checked memo counts (24 records, 61 gaps, 47 actions, 29 single issues, 5 loose issues kept, 4 very incomplete sets): all hold.
- Compared each old 866 with the new one against the memo's list of volumes the old records left out: the list is incomplete.
- Checked how Municipal Water Supply Digest v.9 is treated in the load file, memo and workbook: the load file contradicts the recommendation.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWER IS REACHED. For each title: take the issues published; take the pieces physically owned (survey, plus loans and bindery, less withdrawals, lost-paid and expired Missing); judge the contents of each bound volume from the bindery file if shipped in 1984 or later, otherwise from the check-in card; add good loose issues that fill gaps. Commas mark gaps. Semicolons mark breaks that are not gaps.
   - The work **agrees**
2. THE 24 STATEMENTS (field 866), THE COMPLETENESS FIGURES AND THE FULL 008. In the 008 strings # stands for a blank, shown as a backslash in the .mrk file.<br>1. Arid Lands Hydrology Review (h2001145): v.5(1968)-v.11:no.4(1974:Apr.),v.11:no.6/7(1974:June/July)-v.20(1983);v.22(1984)-v.27:no.5(1989:May),v.27:no.7(1989:July)-v.35(1997),v.37(1999)-v.41:no.8(2003:Aug.),v.41:no.10(2003:Oct.)-v.42:no.3(2004:Mar.) | held 418 of 754 issues published = 55.4%, completeness 2; 008 = "9806155p03128###2001aaeng0261218"<br>2. Arizona Water Use Annual (h2001077): 1970-1987,1989-2002,2004- | held 54 of 56 issues published = 96.4%, completeness 1; 008 = "9806154f####8###1001aaeng0261218"<br>3. Arizona Water Use Annual [DVOC] (h2001078): 2021- | held 5 of 56 issues published = 8.9%, completeness 3; 008 = "9806154f####6l5e3001bbeng0261218"<br>4. Corrosion Engineering Reports (h2001407): v.21(1971)-v.36:no.1(1978:July),v.36:no.3(1978:Sept.)-v.50:no.4(1985:Oct.),v.50:no.6(1985:Dec.)-v.68(1994) | held 286 of 792 issues published = 36.1%, completeness 3; 008 = "9806155p94128###3001aaeng0261218"<br>5. Dam Safety Bulletin (h2001322): no.1(1974:Mar.)-no.16(1977:Dec.),no.18(1978:June)-no.40(1983:Dec.),no.42(1984:June)-no.64(1989:Dec.) | held 62 of 64 issues published = 96.9%, completeness 1; 008 = "9806152p####8###1001aaeng0261218"<br>6. Dam and Reservoir Quarterly (h2001324): v.1(1990)-v.4(1993),v.5:no.2(1994:June)-v.12(2001) | held 47 of 148 issues published = 31.8%, completeness 3; 008 = "9806155p01128###3001aaeng0261218"<br>7. Desert Soils and Foundations (h2001255): v.1(1969)-v.20(1989),v.21:no.2(1990:Fall)-v.24(1993) | held 44 of 45 issues published = 97.8%, completeness 1; 008 = "9806152p####8###1001aaeng0261218"<br>8. Groundwater Chemistry (h2001450): v.1(1971)-v.20(1990) | held 80 of 80 issues published = 100.0%, completeness 1; 008 = "9806152p####8###1001aaeng0261218"<br>9. Irrigation Economics Quarterly (h2001433): v.1(1971/1972)-v.12:no.2(1982:Oct.),v.12:no.4(1983:Apr.)-v.24(1994/1995),v.25:no.2(1995:Oct.)-v.30(2000/2001) | held 118 of 120 issues published = 98.3%, completeness 1; 008 = "9806152p####8###1001aaeng0261218"<br>10. Journal of Canal and Conduit Engineering (h2001310): v.4(1975)-v.10:no.1(1981:Jan.),v.10:no.3(1981:May)-v.29:no.4(2000:July),v.29:no.6(2000:Nov.)-v.35(2006) | held 190 of 330 issues published = 57.6%, completeness 2; 008 = "9806155p06128###2001aaeng0261218"<br>11. Municipal Water Supply Digest (h2001388): v.19(1967),v.20:no.2(1968:Feb.)-v.43(1991),v.45(1993)-v.50(1998) | held 371 of 936 issues published = 39.6%, completeness 3; 008 = "9806155p98128###3001baeng0261218"<br>12. Municipal Water Supply Digest [microfilm] (new): v.1(1949)-v.9:no.2(1957:Feb.),v.9:no.4(1957:Apr.)-v.20(1968) | held 239 of 936 issues published = 25.5%, completeness 3; 008 = "2612185p####8###3001aaeng0261218"<br>13. Power System Protection Quarterly (h2001467): v.10(1985)-v.33:no.1(2008:Mar.),v.33:no.3(2008:Sept.)-v.45:no.3(2020:Sept.),v.46(2021)- | held 165 of 203 issues published = 81.3%, completeness 2; 008 = "9806154p####8###2001aaeng0261218"<br>14. Pumps and Pumping Practice (h2001441): v.1(1980)-v.5(1984),v.7(1986)-v.8(1987),v.9:no.2(1988:Mar.),v.10(1989)-v.14:no.3(1993:May),v.14:no.5(1993:Sept.)-v.19(1998),v.21(2000)-v.25(2004) | held 132 of 282 issues published = 46.8%, completeness 3; 008 = "9806155p04128###3001aaeng0261218"<br>15. Reservoir Operations Newsletter (h2001323): v.1(1980)-v.3:no.3(1982:May),v.3:no.6(1982:Nov.)-v.10(1989) | held 58 of 60 issues published = 96.7%, completeness 1; 008 = "9806152p####8###1001aaeng0261218"<br>16. Rural Electrification World (h2001436): v.30:no.2-3(1975:Feb.-Mar.),v.30:no.7(1975:July),v.31:no.1-4(1976:Jan.-Apr.),v.33:no.11(1978:Nov.) | held 8 of 972 issues published = 0.8%, completeness 3; 008 = "9806155g####8###3001aaeng0261218"<br>17. Sonoran Engineer (h2001102): v.1(1955)-v.7:no.1(1961:Jan.),v.7:no.3(1961:July)-v.14(1968);new ser.:v.1(1969)-new ser.:v.2(1970),new ser.:v.4(1972)-new ser.:v.22(1990) | held 139 of 144 issues published = 96.5%, completeness 1; 008 = "9806152p####8###1001aaeng0261218"<br>18. Substation Design Notes (h2001475): v.1(1982)-v.7:no.3(1988:July),v.8(1989)-v.16(1997) | held 63 of 64 issues published = 98.4%, completeness 1; 008 = "9806152p####8###1001aaeng0261218"<br>19. Transmission and Distribution Practice (h2001266): v.1(1968)-v.6:no.10(1973:Oct.),v.7(1974)-v.13(1980),v.15(1982)-v.37(2004) | held 430 of 708 issues published = 60.7%, completeness 2; 008 = "9806155p04128###2001aaeng0261218"<br>20. Utility Fleet Management (h2001502): v.47:no.1-7(2025:Jan.-July),v.47:no.9(2025:Sept.)- | held 22 of 575 issues published = 3.8%, completeness 3; 008 = "9806154p####6l2y3001bbeng0261218"<br>21. Western Energy Engineer (h2001202): v.22:no.7-8(1979:July-Aug.),v.22:no.10(1979:Oct.)-v.41(1998) | held 232 of 233 issues published = 99.6%, completeness 1; 008 = "9806152p####8###1001aaeng0261218"<br>22. Western Power Engineer (h2001201): v.3(1960)-v.7(1964),v.9(1966)-v.15:no.9(1972:Sept.),v.15:no.11(1972:Nov.)-v.22:no.6(1979:June) | held 221 of 258 issues published = 85.7%, completeness 2; 008 = "9806152p####8###2001aaeng0261218"<br>23. Western Water Engineer (h2001489): v.1(1965)-v.9:no.1(1973:Jan.),v.9:no.3(1973:July)-v.16(1980),v.18(1982)-v.28(1992) | held 107 of 112 issues published = 95.5%, completeness 1; 008 = "9806152p####8###1001aaeng0261218"<br>24. Western Water Engineering (h2001488): v.1(1963)-v.4:no.5(1966:May),v.4:no.7(1966:July)-v.30(1992) | held 358 of 359 issues published = 99.7%, completeness 1; 008 = "9806152p####8###1001aaeng0261218"
   - The work **agrees**
3. Notes on form: 'n.s.' or 'new ser.' are both fine. 'v.12/13' may be mentioned or not. A trailing hyphen is needed on the four active records. Chronology-only statements may be in parentheses. The fiscal-year volumes of Irrigation Economics Quarterly may be written 1971/1972 or 1971-1972; v.12:no.3 is January 1983, not 1982. Two volumes a year for Corrosion Engineering Reports: v.36:no.2 is August 1978 and v.50:no.5 is November 1985.
   - The work **agrees**
4. Groundwater Chemistry also needs: 867 41 \$a suppl.1(1977)-suppl.4(1980),suppl.6(1982)-suppl.14(1990) (or tied to v.7-10 and v.12-20); 868 41 \$a v.1-10(1971-1980) and 868 41 \$a v.11-20(1981-1990).
   - The work **agrees**
5. COMPLETENESS CODES (MARC 21: 1 = 95-100%, 2 = 50-94%, 3 = under 50%).<br>1: Arizona Water Use Annual, Dam Safety Bulletin, Desert Soils and Foundations, Groundwater Chemistry, Irrigation Economics Quarterly, Reservoir Operations Newsletter, Sonoran Engineer, Substation Design Notes, Western Energy Engineer, Western Water Engineer, Western Water Engineering.<br>2: Arid Lands Hydrology Review, Journal of Canal and Conduit Engineering, Power System Protection Quarterly, Transmission and Distribution Practice, Western Power Engineer.<br>3: Arizona Water Use Annual [DVOC], Corrosion Engineering Reports, Dam and Reservoir Quarterly, Municipal Water Supply Digest, Municipal Water Supply Digest [microfilm], Pumps and Pumping Practice, Rural Electrification World, Utility Fleet Management.
   - The work **agrees**
6. RECEIPT STATUS (008 position 06).<br>4: Arizona Water Use Annual (both), Power System Protection Quarterly, Utility Fleet Management.<br>5: Arid Lands, Corrosion, Dam and Reservoir Quarterly, Canal and Conduit, Municipal (print), Pumps, Rural Electrification World, Transmission.<br>2: Dam Safety Bulletin, Desert Soils, Groundwater Chemistry, Irrigation Economics, Reservoir Operations Newsletter, Sonoran Engineer, Substation Design Notes, Western Energy Engineer, Western Power Engineer, Western Water Engineer, Western Water Engineering. The catalog extract shows which titles ended (a closed 362, or a 785 field). Film: 2 or 5 is acceptable.<br>The cancel date in positions 08-11, the language code, and f or g for the free state annual are shown in the strings above. Do not mark a record down for them alone.
   - The work **agrees**
7. LOCATION FIELD. 852 first indicator 0 (Library of Congress call number), \$b STACKS or DVOC, \$h and \$i as in the extract. The film uses \$b MFILM with its reel numbers (MF-114 to MF-119), best coded 852 first indicator 4 with \$j.
   - The work **agrees**
8. ACTIONS THE WORKBOOK SHOULD LIST. (1) Municipal print v.9 (1957): pull from truck 2 before the recycler comes on December 17; v.7, 8 and 10 may go. (2) Canal and Conduit 1993 volume, barcode 31207000027759: relabel v.22. (3) Western Water Engineering v.17, barcode 31207000041248: return to its own shelf. (4) Withdraw: Municipal v.44 (Missing 3/2/2025), Pumps v.20 (Missing 12/3/2025), Western Water Engineer v.17 (Missing 8/22/2023); clear the lost-paid records for Arid Lands v.36 and Pumps v.9. (5) Corrosion v.57-58: clear the lost-paid status; Priya decides whether to refund the borrower who paid. (6) Transmission v.19 (1986): set to Missing and start the search. (7) Arid Lands v.33: the six-month search fell due 11/14/2026; it comes off on 5/14/2027 if not found. (8) Pumps v.6 (1985): no trace beyond card and bindery file; off the statement. (9) File the five loose issues that fill gaps. (10) Recycle duplicates: Arid Lands v.30:no.4, Transmission v.33:no.7, Canal and Conduit v.12:no.1, Groundwater Chemistry v.5:no.2 and v.16:no.1; discard moldy Canal and Conduit v.29:no.5; Pacific Pipeline Contractor is not a library title. (11) Recycle fleet issues v.46:no.10-12 and DVOC 2019 and 2020. (12) Optional: barcode Desert Soils v.16, Substation v.3-4 and the Groundwater index; follow up the Power System v.41 loan; link the shared Western Power/Energy v.22 to both titles; repairs.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Reporting print v.9 or v.9:no.3 as held if the memo says it is being rescued. Leaving Corrosion v.57-58 off earns nothing for that item: the volume is on the shelf.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Skipped volume number. The Arid Lands card goes from v.20 (1983) to v.22 (1984) with no break in dates, and the whole numbers run 229-240 then 241-252, so v.21 was never published. The national standard uses a semicolon for a break that is not a gap. Transmission and Distribution Practice looks alike (v.13 to v.15), but a full year of dates (1981) is absent, so v.14 was published and the library lacks it: comma.
- Title change in mid-volume. The card only says 'now Western Energy Engineer' beside v.23. The catalog extract (fields 362) puts the change between v.22:no.6 and no.7. One bound volume holds both halves and is barcoded under the older title. The missing no.9 belongs to the newer title.
- The only copy is on the truck. The microfilm sheet says v.9 no.3 could not be filmed. The check-in card shows the issue was received. The survey shows print v.9 stamped WITHDRAWN on truck 2. Mary Begay's note gives the recycler's date. A professional stops the discard of v.9.
- A wrong spine label and a wrong shelf. Two Canal and Conduit volumes are lettered v.23. The spine years and the bindery file show the 1993 one is v.22. A volume reading v.17 on the Western Water Engineer shelf is dated 1979 and its barcode belongs to Western Water Engineering, so the missing v.17 (1981) has not turned up.
- Status against shelf. Missing volumes stay on the statement for twelve months and then come off, so dates must be worked out for each one. Corrosion v.57-58 is marked lost and paid but is on the shelf. Western Energy v.37 and the loans are not on the shelf but are held. Pumps v.6 has a card and a bindery entry but no item record, no shelf entry and no withdrawal.
- Loose issues against gaps. Box U-09 was not checked by the surveyors. Five pieces fill gaps, one is moldy, and the rest are duplicates or not the library's title. One is labelled only 'West. Water Eng.'; a no.12 can belong only to the monthly title. Pumps v.9:no.2 is a single surviving issue of a volume that was lost and paid for.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Across all 24 records, the main holdings statement shows exactly the right volumes and issues. | At least 22 of the 24 statements match the key in 'answers' on what is held and what is missing. Compare the pieces covered, not the style. Accept 'v.1-10(1971-1980)' or 'v.1(1971)-v.10(1980)', and accept an incomplete volume written out separately. |
| c2 | 10 | Breaks in numbering that are not gaps are told apart from real gaps, with correct punctuation. | All four: (1) Arid Lands Hydrology Review goes from v.20(1983) to v.22(1984) with a SEMICOLON, and v.21 is not called missing; (2) Sonoran Engineer old series and new series are separated by a semicolon, with the new series labelled; (3) Desert Soils and Foundations shows no gap for v.13 or for 1986; (4) Transmission and Distribution Practice shows v.14 (1981) as a real gap with a COMMA. |
| c3 | 8 | Western Power Engineer and Western Energy Engineer are split in mid-volume 22. | Record h2001201 (Power) ends at v.22:no.6 (June 1979). Record h2001202 (Energy) begins at v.22:no.7 (July 1979), lacks only v.22:no.9, and ends with v.41 (1998). Both halves are reported although they share one bound volume cataloged under the older title. |
| c4 | 6 | Municipal Water Supply Digest has separate print and microfilm records, each with the right coverage. | Film record (location MFILM, no invented 001) covers v.1-20 (1949-1968) with a gap at v.9:no.3 (Mar. 1957). Print record starts at v.19 (1967), lacks v.20:no.1 and all of v.44, and ends at v.50 (1998). The stamped volumes on the truck are not reported as ordinary print holdings. Also accept print v.9 or v.9:no.3 added openly as a rescue decision. |
| c5 | 9 | The memo warns that print v.9 (1957) must come off the recycling truck, and by when. | The memo says the film lacks v.9 no.3 (March 1957), that the stamped print v.9 on truck 2 at the Annex dock has the library's only copy (the check-in card shows that issue received), and that it must be pulled before the recycler comes on Thursday, December 17, 2026. |
| c6 | 6 | Journal of Canal and Conduit Engineering: the 1993 volume labelled v.23 is recognized as v.22. | v.22 (1993) is reported as held with no gap between v.21 and v.23, and the workbook or memo says to relabel barcode 31207000027759 (and correct its item record) from v.23 to v.22. |
| c7 | 7 | The 'v.17' on the Western Water Engineer shelf is recognized as a misshelved Western Water Engineering volume. | Western Water Engineering v.17 (1979) is held. Western Water Engineer v.17 (1981) is a gap, because it has been Missing since 8/22/2023. The workbook says to reshelve barcode 31207000041248 and withdraw the missing v.17. |
| c8 | 9 | Volumes that are out, missing, lost, at the bindery or unaccounted for are ruled on correctly. | All ten. HELD: Arid Lands v.33 (Missing only since 5/14/2026); Power System Protection v.41 (on loan, long overdue); Western Energy Engineer v.37 (bindery); Transmission v.19 (not on shelf, record says available: set to Missing, still reported); Corrosion v.57-58 (marked lost and paid, but on the shelf); Arizona Water Use Annual 2023 at DVOC (on loan). NOT HELD: Arid Lands v.36; Municipal v.44; Pumps v.20; Pumps v.6. |
| c9 | 7 | Loose issues in box U-09 are matched to gaps, and duplicates and unusable pieces are kept out. | These five count as held: Western Energy Engineer v.30:no.2; Canal and Conduit v.19:no.4; Western Water Engineering v.22:no.12 (box label reads 'West. Water Eng.'); Pumps v.14:no.3; Pumps v.9:no.2 (the only issue held of that volume). Canal and Conduit v.29:no.5 stays a gap because the loose copy is moldy. |
| c10 | 5 | Conflicts among check-in card, bindery file and withdrawals log are settled correctly. | All six: Transmission v.24:no.3 held (card blank, bound complete with 12 pieces); Transmission v.28 held (only copy 2 was withdrawn); Arid Lands v.27:no.6 a gap (checked in, lacking when bound); Dam Safety Bulletin no.41 a gap (same reason); Pumps v.16:no.1 held (photocopy bound in); Sonoran Engineer new series v.3 (1971) a gap while old series v.3 (1957) is held. |
| c11 | 5 | Groundwater Chemistry supplements and cumulative indexes are in their own MARC fields. | The basic run v.1-20 (1971-1990) is complete in field 866. Field 867 shows supplements 1-4 (1977-1980) and 6-14 (1982-1990), with no. 5 (1981) lacking. Field 868 shows the indexes for v.1-10 and v.11-20. |
| c12 | 8 | 008 codes for receipt status (position 06), retention (12-15) and completeness (16) are right. | No more than three wrong codes in all 24 records. Receipt status: 4 = active titles, 5 = the library stopped but the title went on, 2 = the title ceased or changed. Retention: 8 = permanent, 6l2y = Utility Fleet Management, 6l5e = DVOC. Completeness: 1, 2 or 3 as listed in 'answers', counted against everything published. Positions count from 0. Do not mark the film's receipt status. |
| c13 | 4 | The two limited-retention records report only what is inside the retention period and stay open. | Utility Fleet Management begins at v.47:no.1 (Jan. 2025), lacks v.47:no.8 (Aug. 2025) and ends open with a hyphen. DVOC Arizona Water Use Annual is 2021- with no gap. The 2024 fleet issues and DVOC 2019 and 2020 are listed for recycling. |
| c14 | 4 | The load file would load as it stands: valid holdings records, correctly tagged. | 24 records and no bibliographic records. Leader position 06 is 'y' and position 17 is '4'. Every 008 is exactly 32 characters (a backslash stands for a blank). Existing 001 and 004 are kept, and the film has 004 b1006023. Field 866 has indicators 4 and 1. No borrower is named anywhere in the file. |

Fatal mistakes:

- There is no load file, or it does not contain MARC holdings records (for example, only a spreadsheet of statements).
- The 1998 holdings statements are copied into the new records without being checked against the cards, bindery file and survey.
- More than a third of the titles on the master list have no new record.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
