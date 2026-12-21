# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GlobinDB\_2026.2\_change\_log.xlsx

[Open the file](inputs/GlobinDB_2026.2_change_log.xlsx) · Excel workbook, 9 KB

**Sheet: Changes**

| Change no. | Ticket | Class | Applied (local) | Applied by | What changed | Tables / fields | Records | Reason | Requested by | Approved by / date | Validation | Back-out | Issued reports affected | Recipients affected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHG-2026.2-01 | DB-196 | Minor | 14 Apr 2026 13:22 | B. Patel (web form) | Three common names set to the HbVar spelling: Hb Osu Christiansborg, Hb Riverdale-Bronx, Hb N-Baltimore. | variant.common\_name | 3 | Spelling differed from the name printed on proficiency samples. | D. Henry | Not required (Minor) | Read back on screen against the request. | Old values are on the Records sheet. | None. Common name is not printed. | Blackstone lookup table: three names change at the next print. |
| CHG-2026.2-02 | DB-198 | Major | 6 May 2026 09:07 to 09:11 | B. Patel (web form) | Comment code moved from C02 to C05 (Hb Rahere), C03 (Hb Rothschild, Hb Burke) and C04 (Hb Shepherds Bush, Hb Madrid). | variant.comment\_code | 5 | Annual review of variants still on the default comment. | V. Moore | V. Moore, 5 May 2026, on ticket | Test report printed for each of the five. | Old values are on the Records sheet. | None. No report in 2026 carried any of the five before the change. | LIMS only. |
| CHG-2026.2-03 | DB-201 | Major | 27 May 2026 14:38 to 14:39 | B. Patel (web form) | Class changed from b+ to b++ for c.-50A&gt;C (CAP+1) and c.-18C&gt;G (CAP+33). | variant.beta\_class | 2 | Both alleles are silent in carriers; b+ overstated them. | B. Patel | V. Moore, 26 May 2026, on ticket | Two sources each, listed on the ticket. | Old values are on the Records sheet. | None. Neither allele appears on a 2026 report up to 27 May. | LIMS; Blackstone lookup table prints the class. |
| CHG-2026.2-04 | DB-205 | Major | 29 Jun 2026 14:41 | B. Patel (web form) | Two variants added: Hb Camden (c.394C&gt;G) and Hb K-Woolwich (c.397A&gt;C). | variant (new rows) | 2 | Seen in the June proficiency set. | B. Patel | V. Moore, 26 Jun 2026, on ticket | Names and positions checked by M. Price against a second source. | Retire the two ids. | None. | All. Two new ids. |

**Sheet: Records**

| Change no. | Table | Record id | HGVS c. | Field | Old value | New value |
|---|---|---|---|---|---|---|
| CHG-2026.2-01 | variant | HBV-0098 | c.157G&gt;A | common\_name | Hb Osu-Christiansborg | Hb Osu Christiansborg |
| CHG-2026.2-01 | variant | HBV-0092 | c.73G&gt;C | common\_name | Hb Riverdale Bronx | Hb Riverdale-Bronx |
| CHG-2026.2-01 | variant | HBV-0180 | c.286A&gt;G | common\_name | Hb N Baltimore | Hb N-Baltimore |
| CHG-2026.2-02 | variant | HBV-0196 | c.248A&gt;C | comment\_code | C02 | C05 |
| CHG-2026.2-02 | variant | HBV-0169 | c.112T&gt;C | comment\_code | C02 | C03 |
| CHG-2026.2-02 | variant | HBV-0179 | c.322G&gt;C | comment\_code | C02 | C03 |
| CHG-2026.2-02 | variant | HBV-0068 | c.224G&gt;A | comment\_code | C02 | C04 |
| CHG-2026.2-02 | variant | HBV-0076 | c.346G&gt;C | comment\_code | C02 | C04 |
| CHG-2026.2-03 | variant | HBV-0006 | c.-50A&gt;C | beta\_class | b+ | b++ |
| CHG-2026.2-03 | variant | HBV-0027 | c.-18C&gt;G | beta\_class | b+ | b++ |
| CHG-2026.2-04 | variant | HBV-0199 | c.394C&gt;G | (new record) |   | Hb Camden |
| CHG-2026.2-04 | variant | HBV-0200 | c.397A&gt;C | (new record) |   | Hb K-Woolwich |

**Sheet: Problems**

| Problem no. | Found | Found by | Severity | Problem | Evidence | Records affected | Issued reports affected | Status at release | Owner | Action |
|---|---|---|---|---|---|---|---|---|---|---|
| PRB-2026.2-01 | 2 Jun 2026 | B. Patel | S3 | Deletion and insertion names are not in a consistent style. Some carry the deleted bases, some are not shifted to the 3' end. | Read-through of the indel records. | About 20 | None. The change described is the same. | Open | B. Patel | DB-212 raised for Q3. |
| PRB-2026.2-02 | 18 Jun 2026 | B. Patel | S1 | IVS1-1 and IVS1-2 alleles are carried as b+ since the old Access import. They should be b0. | Compared with HbVar while answering a client question. | 5 | To be listed | Open | B. Patel | DB-217 raised for Q3. |
| PRB-2026.2-03 | 22 Jun 2026 | D. Henry | S2 | Pioneer Valley asked which genome build the positions are on. The file does not say. | Email from their lab. | All | None | Closed 24 Jun 2026 | D. Henry | Told them GRCh37 by email. |

## NM\_000518.5.fasta

[Open the file](inputs/NM_000518.5.fasta) · FASTA file, 1 KB

```
>NM_000518.5 Homo sapiens hemoglobin subunit beta (HBB), mRNA  (CDS 51..494)
ACATTTGCTTCTGACACAACTGTGTTCACTAGCAACCTCAAACAGACACCATGGTGCATCTGACTCCTGA
GGAGAAGTCTGCCGTTACTGCCCTGTGGGGCAAGGTGAACGTGGATGAAGTTGGTGGTGAGGCCCTGGGC
AGGCTGCTGGTGGTCTACCCTTGGACCCAGAGGTTCTTTGAGTCCTTTGGGGATCTGTCCACTCCTGATG
CTGTTATGGGCAACCCTAAGGTGAAGGCTCATGGCAAGAAAGTGCTCGGTGCCTTTAGTGATGGCCTGGC
TCACCTGGACAACCTCAAGGGCACCTTTGCCACACTGAGTGAGCTGCACTGTGACAAGCTGCACGTGGAT
CCTGAGAACTTCAGGCTCCTGGGCAACGTGCTGGTCTGTGTGCTGGCCCATCACTTTGGCAAAGAATTCA
CCCCACCAGTGCAGGCTGCCTATCAGAAAGTGGTGGCTGGTGTGGCTAATGCCCTGGCCCACAAGTATCA
CTAAGCTCGCTTTCTTGCTGTCCAATTTCTATTAAAGGTTCCTTTGTTCCCTAAGTCCAACTACTAAACT
GGGGGATATTATGAAGGGCCTTGAGCATCTGGATTCTGCCTAATAAAAAACATTTATTTTCATTGCAA
```

## RE\_DB-209\_build\_change.eml

[Open the file](inputs/RE_DB-209_build_change.eml) · email, 1 KB

```
From: Vernon Moore <vmoore@mysticwharfhb.org>
To: Minh Price <mprice@mysticwharfhb.org>
Cc: Julie Fox <jfox@mysticwharfhb.org>, Benjamin Patel <bpatel@mysticwharfhb.org>
Date: Fri, 10 Jul 2026 12:47:19 -0400
Subject: RE: DB-209 build change

Minh,

209 is approved on one condition. Check 20 positions against ClinVar before it goes live, spread over the gene, some of them in the introns and at least three in HBA2, and put the list on the ticket. If those agree, go.

I see 214 went in yesterday. Nobody asked me. Does anyone outside match on that field? Doris will know.

Vernon

Vernon Moore, PhD
Laboratory Director
Mystic Wharf Hemoglobin Laboratory

-----Original Message-----
From: Minh Price
Sent: Thursday, July 9, 2026 4:20 PM
To: Vernon Moore
Subject: DB-209 build change

Hi Vernon, 209 is ready. It's a fixed shift for each gene so there isn't much to go wrong. OK to run early next week?
Minh
```

## RE\_DB-212\_and\_223.eml

[Open the file](inputs/RE_DB-212_and_223.eml) · email, 1 KB

```
From: Vernon Moore <vmoore@mysticwharfhb.org>
To: Benjamin Patel <bpatel@mysticwharfhb.org>
Cc: Minh Price <mprice@mysticwharfhb.org>, Madison Murray <mmurray@mysticwharfhb.org>, Julie Fox <jfox@mysticwharfhb.org>
Date: Fri, 07 Aug 2026 17:22:40 -0400
Subject: RE: DB-212 and DB-223 before I go

Benjamin,

212: the renaming is fine, go ahead. For the duplicates I want to see the pairs, both names side by side, before any record is removed.

223: fine in principle. You should go through the rows yourself before they are loaded. It can wait until you're back.

Enjoy the Cape.

Vernon

-----Original Message-----
From: Benjamin Patel
Sent: Friday, August 7, 2026 3:58 PM
To: Vernon Moore
Cc: Minh Price; Madison Murray
Subject: DB-212 and DB-223 before I go

Two to approve before I'm out (10 to 21 August). 212 is the naming clean-up and the duplicates. 223 is eleven new alleles from Tiffany, I haven't opened the sheet yet. Madison can pick up both with Minh.
Ben
```

## SOP-DB-004\_change\_records\_rev3.docx

[Open the file](inputs/SOP-DB-004_change_records_rev3.docx) · Word document, 39 KB

| Document | SOP-DB-004, revision 3                             |
|----------|----------------------------------------------------|
| Owner    | Janice Lewis, Quality Manager                      |
| Approved | Vernon Moore, Laboratory Director, 28 January 2026 |
| Replaces | Revision 2, 14 March 2024                          |

#### 1. Purpose and scope

GlobinDB holds the variant records, report comments and flag limits that the LIMS uses to print patient reports. It is also the source of the quarterly file sent to outside recipients. This procedure sets out how changes to the production database are recorded. It covers the data, the structure and the settings held in it.

#### 2. When the record is made

One change log is kept for each release. It covers every change made to production after the dump for the previous release and up to the dump for this one. Dumps are taken at 18:00 local time on the cut date. Times in the log are local (Boston) time.

#### 3. Change log

The log is an Excel workbook with three sheets.

- Changes: one line for each change, numbered CHG-\<release\>-01 onward in the order applied. A change that has several separate effects on the data gets a line for each.

- Records: one line for each field changed on each record, with the old and new value. Records added or removed get one line each. Bulk changes are listed in full.

- Problems: one line for each problem found, numbered PRB-\<release\>-01 onward, whether or not it has been fixed.

No field is left blank. The log is an inspection document. It is filed with the dumps for ten years.

#### 4. Change class

| Class     | Applies to                                                                                                                                                                           | Approval                                                                      |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| Major     | Any change to a field that is printed on a report or that a recipient uses to match records; any change to a flag limit; records added, merged or removed; a change of genome build. | Laboratory Director, in writing, before it is applied.                        |
| Minor     | Everything else.                                                                                                                                                                     | None. The ticket is enough.                                                   |
| Emergency | A Major change needed to stop wrong results going out.                                                                                                                               | Laboratory Director, in writing, within two working days after it is applied. |

The class on the ticket is the requester's first view. The class in the log is the one that counts.

#### 5. Record identifiers

A variant_id stands for one variant for good. Records are not deleted. A record that is merged or withdrawn is set to status "retired", and superseded_by gives the id that replaces it, if there is one. Identifiers are not used again.

#### 6. Names

HBB variants are named on NM_000518.5 and HBA2 variants on NM_000517.6, following current HGVS recommendations. The traditional name goes in common_name.

#### 7. Problem severity

| Severity | Meaning                                                                                                 |
|----------|---------------------------------------------------------------------------------------------------------|
| S1       | Has changed, or may have changed, what an issued patient report says. The reports are listed by number. |
| S2       | Could mislead a recipient or lose part of the record. No issued report affected.                        |
| S3       | Housekeeping.                                                                                           |

#### 8. Release notes

Release notes go to the outside recipients with the export. They say what has changed, what the recipient has to do about it, and what is known to be wrong. Two pages at most.

#### 9. Revision history

| Rev | Date            | Change                                                             |
|-----|-----------------|--------------------------------------------------------------------|
| 1   | 9 May 2019      | First issue.                                                       |
| 2   | 14 March 2024   | Problems sheet added.                                              |
| 3   | 2 February 2026 | Emergency class added. Section 5 added after the 2025.3 id mix-up. |

## chat\_db-changes\_Jul-Sep2026.txt

[Open the file](inputs/chat_db-changes_Jul-Sep2026.txt) · text, 4 KB

```
#db-changes   export 11 Sep 2026   times are Eastern

--- Wed 1 Jul 2026 ---
[09:06] Julie Fox: 2026.2 log is filed. Q3 starts clean, please ticket things as you go
[09:07] Minh Price: 👍
[09:15] Doris Henry: who has the key to the sample fridge
[09:21] Madison Murray: me sorry, bringing it up

--- Wed 8 Jul 2026 ---
[10:24] Minh Price: C04 comment reworded (211). test print looks ok
[10:40] Vernon Moore: Thanks

--- Thu 9 Jul 2026 ---
[15:48] Benjamin Patel: 214 whenever you have a minute Minh, it's just brackets
[16:09] Minh Price: in. 151 rows

--- Fri 10 Jul 2026 ---
[12:50] Vernon Moore: See my email on 209
[13:02] Minh Price: yep

--- Tue 14 Jul 2026 ---
[09:30] Janice Lewis: Inspector window is 14 Sep to 9 Oct. Binders please
[17:54] Minh Price: 209 is live, we are on 38
[17:58] Benjamin Patel: 🎉

--- Wed 15 Jul 2026 ---
[08:55] Doris Henry: printer on 3 is jammed again
[10:07] Doris Henry: raised 216, names without accents look careless on the lookup table

--- Thu 16 Jul 2026 ---
[14:19] Benjamin Patel: 216 done in the form

--- Mon 20 Jul 2026 ---
[11:12] Vernon Moore: 217 approved, note on the ticket
[11:30] Minh Price: will do it tomorrow after the last reports go

--- Tue 21 Jul 2026 ---
[16:58] Minh Price: is the evening batch out yet?
[17:20] Diana Sanchez: no, running late, go ahead whenever
[18:14] Minh Price: 217 done. 9 rows
[18:40] Diana Sanchez: evening batch going now

--- Wed 22 Jul 2026 ---
[11:03] Benjamin Patel: saying no to 218 fyi

--- Thu 23 Jul 2026 ---
[10:34] Madison Murray: is the web form slow for anyone else
[10:41] Minh Price: index is coming, 215

--- Thu 30 Jul 2026 ---
[12:31] Minh Price: index and Ben's 14 citations are in
[12:34] Madison Murray: so much faster!!

--- Mon 3 Aug 2026 ---
[08:44] Doris Henry: C-118 on the phone, IVS1-6 patient reported as beta zero?? they're not happy
[08:46] Benjamin Patel: that's wrong, 1-6 is b+. Minh can you look
[08:51] Minh Price: ticket please
[08:52] Doris Henry: 221
[09:06] Minh Price: fixed
[09:08] Doris Henry: thank you, calling them back

--- Tue 4 Aug 2026 ---
[11:38] Benjamin Patel: corrected report sent to C-118, closing 221

--- Wed 5 Aug 2026 ---
[09:15] Vernon Moore: Approved 221 after the fact. Let's not make a habit of it

--- Fri 7 Aug 2026 ---
[17:25] Benjamin Patel: I'm off until the 24th. Madison has 212 and 223
[17:26] Madison Murray: 🫡

--- Mon 10 Aug 2026 ---
[15:02] Madison Murray: Minh I've sent you the 5 pairs for 212
[15:20] Minh Price: got it, tomorrow evening

--- Tue 11 Aug 2026 ---
[17:49] Minh Price: 212 is in. 18 trimmed, 8 shifted, 5 merged

--- Wed 12 Aug 2026 ---
[10:52] Doris Henry: Tiffany's sheet for 223 is in the share, in case anyone is looking for it

--- Mon 17 Aug 2026 ---
[09:10] Janice Lewis: fire drill at 2

--- Wed 19 Aug 2026 ---
[15:27] Madison Murray: 223 loaded, 11 rows, zero errors 😊
[15:31] Doris Henry: nice

--- Fri 21 Aug 2026 ---
[12:15] Doris Henry: cake in the kitchen for Diana

--- Mon 24 Aug 2026 ---
[09:02] Benjamin Patel: back. 400 emails
[10:43] Benjamin Patel: 220 closed

--- Tue 25 Aug 2026 ---
[14:05] Diana Sanchez: new column lot goes on the HPLC Thursday night

--- Wed 26 Aug 2026 ---
[11:22] Doris Henry: 226 for someone, typo on the Hb E report
[14:13] Madison Murray: done

--- Fri 28 Aug 2026 ---
[10:18] Diana Sanchez: new lot is reading A2 about 0.3 high on the control. every second sample is getting the carrier flag
[10:22] Diana Sanchez: can we nudge the cutoff until it's recalibrated
[10:31] Minh Price: bumped the A2 flag to 3.8 for now
[10:32] Diana Sanchez: ta

--- Tue 1 Sep 2026 ---
[09:40] Janice Lewis: reminder training records due

--- Thu 3 Sep 2026 ---
[08:52] Diana Sanchez: column recalibrated, A2 control back on target at 2.7
[08:53] Diana Sanchez: thanks for bearing with me all

--- Tue 8 Sep 2026 ---
[09:12] Julie Fox: export is the 16th. I need to start the paperwork
[14:30] Doris Henry: Narragansett and Bay Colony both asked when the file is coming

--- Fri 11 Sep 2026 ---
[16:20] Julie Fox: no edits after 6 please, I'm taking the dump
[18:03] Julie Fox: dump done
```

## deploy\_log\_2026Q3.txt

[Open the file](inputs/deploy_log_2026Q3.txt) · text, 6 KB

```
globin-prod psql session log, 1 Jul 2026 to 11 Sep 2026
(sessions opened from the command line only; edits made in the GlobinDB web form are not here)

=== globin-prod / globindb   user mprice   Wed 08 Jul 2026 10:19:33 EDT
-- DB-211 wording of C04 per VM
UPDATE comment_code SET report_text = 'Unstable hemoglobin variant. Hemolysis possible, especially with infection or oxidant drugs.' WHERE code = 'C04';
UPDATE 1
=== end

=== globin-prod / globindb   user mprice   Thu 09 Jul 2026 16:02:15 EDT
-- DB-214 brackets round predicted protein names
BEGIN;
BEGIN
UPDATE variant SET hgvs_p = regexp_replace(hgvs_p, '^p\.([A-Z].*)$', 'p.(\1)') WHERE hgvs_p ~ '^p\.[A-Z]';
UPDATE 151
SELECT variant_id, hgvs_c, hgvs_p FROM variant WHERE variant_id IN ('HBV-0001','HBV-0002','HBV-0022') ORDER BY 1;
 variant_id | hgvs_c  |    hgvs_p    
------------+---------+--------------
 HBV-0001   | c.20A>T | p.(Glu7Val)
 HBV-0002   | c.19G>A | p.(Glu7Lys)
 HBV-0022   | c.47G>A | p.(Trp16Ter)
(3 rows)

COMMIT;
COMMIT
=== end

=== globin-prod / globindb   user mprice   Tue 14 Jul 2026 17:40:52 EDT
-- DB-209 GRCh37 -> GRCh38, constant offsets for the two loci (Ensembl assembly map)
BEGIN;
BEGIN
UPDATE variant SET g_start = g_start - 21230, g_end = g_end - 21230, genome_build = 'GRCh38' WHERE chrom = '11' AND genome_build = 'GRCh37';
UPDATE 188
UPDATE variant SET g_start = g_start - 49999, g_end = g_end - 49999, genome_build = 'GRCh38' WHERE chrom = '16' AND genome_build = 'GRCh37';
UPDATE 12
ALTER TABLE variant ALTER COLUMN genome_build SET DEFAULT 'GRCh38';
ALTER TABLE
-- by eye against the ClinVar pages
SELECT variant_id, gene, hgvs_c, g_start, genome_build FROM variant WHERE variant_id IN ('HBV-0001','HBV-0002','HBV-0003','HBV-0104','HBV-0039','HBV-0128','HBV-0035','HBV-0163') ORDER BY 1;
 variant_id | gene |    hgvs_c    | g_start | genome_build 
------------+------+--------------+---------+--------------
 HBV-0001   | HBB  | c.20A>T      | 5227002 | GRCh38
 HBV-0002   | HBB  | c.19G>A      | 5227003 | GRCh38
 HBV-0003   | HBB  | c.79G>A      | 5226943 | GRCh38
 HBV-0035   | HBB  | c.316-197C>T | 5225923 | GRCh38
 HBV-0039   | HBB  | c.93-21G>A   | 5226820 | GRCh38
 HBV-0104   | HBB  | c.118C>T     | 5226774 | GRCh38
 HBV-0128   | HBB  | c.92+1G>A    | 5226929 | GRCh38
 HBV-0163   | HBA2 | c.427T>C     |  173598 | GRCh38
(8 rows)

COMMIT;
COMMIT
-- 8 of 8 agree MP
=== end

=== globin-prod / globindb   user mprice   Tue 21 Jul 2026 18:08:20 EDT
-- DB-217 IVS1 splice donor class b+ -> b0
UPDATE variant SET beta_class = 'b0' WHERE gene = 'HBB' AND hgvs_c LIKE 'c.92+%';
UPDATE 9
=== end

=== globin-prod / globindb   user mprice   Thu 30 Jul 2026 12:24:37 EDT
-- DB-215
CREATE INDEX idx_variant_gpos ON variant (chrom, g_start);
CREATE INDEX
-- DB-222 citations from BP's list
INSERT INTO variant_citation (variant_id, lit_ref, note) VALUES
  ('HBV-0029', 'LIT-0290', 'functional study'),
  ('HBV-0030', 'LIT-0613', 'functional study'),
  ('HBV-0034', 'LIT-0294', 'hematology data'),
  ('HBV-0037', 'LIT-0167', 'functional study'),
  ('HBV-0038', 'LIT-0637', 'functional study'),
  ('HBV-0043', 'LIT-0529', 'hematology data'),
  ('HBV-0045', 'LIT-0662', 'hematology data'),
  ('HBV-0070', 'LIT-0385', 'functional study'),
  ('HBV-0072', 'LIT-0238', 'case series'),
  ('HBV-0080', 'LIT-0646', 'case series'),
  ('HBV-0081', 'LIT-0632', 'case series'),
  ('HBV-0092', 'LIT-0660', 'case series'),
  ('HBV-0100', 'LIT-0427', 'functional study'),
  ('HBV-0105', 'LIT-0289', 'case series');
INSERT 0 14
=== end

=== globin-prod / globindb   user mprice   Mon 03 Aug 2026 09:04:51 EDT
-- DB-221 URGENT IVS1-6 back to b+
UPDATE variant SET beta_class = 'b+' WHERE gene = 'HBB' AND hgvs_c = 'c.92+6T>C';
UPDATE 1
=== end

=== globin-prod / globindb   user mprice   Tue 11 Aug 2026 17:31:08 EDT
-- DB-212 HGVS clean-up and duplicate merge
BEGIN;
BEGIN
ALTER TABLE variant DISABLE TRIGGER trg_variant_audit;
ALTER TABLE
ALTER TABLE variant DROP CONSTRAINT variant_gene_hgvs_c_key;
ALTER TABLE
ALTER TABLE variant ADD COLUMN superseded_by text;
ALTER TABLE
UPDATE variant SET hgvs_c = regexp_replace(hgvs_c, '(del|dup)[ACGT]+$', '\1') WHERE hgvs_c ~ '(del|dup)[ACGT]+$';
UPDATE 18
CREATE TEMP TABLE ren (variant_id text, old_c text, new_c text, g1 integer, g2 integer);
CREATE TABLE
INSERT INTO ren VALUES
  ('HBV-0014', 'c.124_127del', 'c.126_129del', 5226763, 5226766),
  ('HBV-0058', 'c.285_286insA', 'c.287dup', 5226605, 5226605),
  ('HBV-0061', 'c.216_217insA', 'c.217dup', 5226675, 5226675),
  ('HBV-0088', 'c.19_21del', 'c.22_24del', 5226998, 5227000),
  ('HBV-0109', 'c.134del', 'c.135del', 5226757, 5226757),
  ('HBV-0110', 'c.111del', 'c.112del', 5226780, 5226780),
  ('HBV-0118', 'c.27_28insG', 'c.27dup', 5226995, 5226995),
  ('HBV-0172', 'c.35del', 'c.36del', 5226986, 5226986);
INSERT 0 8
UPDATE variant v SET hgvs_c = r.new_c, g_start = r.g1, g_end = r.g2 FROM ren r WHERE v.variant_id = r.variant_id AND v.hgvs_c = r.old_c;
UPDATE 8
CREATE TEMP TABLE pairs (keep text, dropid text);
CREATE TABLE
INSERT INTO pairs VALUES
  ('HBV-0014', 'HBV-0131'),
  ('HBV-0017', 'HBV-0118'),
  ('HBV-0022', 'HBV-0023'),
  ('HBV-0061', 'HBV-0176'),
  ('HBV-0088', 'HBV-0149');
INSERT 0 5
UPDATE report_finding f SET variant_id = p.keep FROM pairs p WHERE f.variant_id = p.dropid;
UPDATE 8
DELETE FROM variant WHERE variant_id IN (SELECT dropid FROM pairs);
DELETE 5
COMMIT;
COMMIT
=== end

=== globin-prod / globindb   user mmurray   Wed 19 Aug 2026 15:18:26 EDT
-- DB-223 August batch
CREATE TEMP TABLE batch (row_no integer, hgvs_c text, hgvs_p text, common_name text, g_start integer, g_end integer, beta_class text, comment_code text);
CREATE TABLE
\copy batch FROM '/tmp/batch_aug.csv' CSV HEADER
COPY 11
SELECT count(load_variant('HBB', 'NM_000518.5', hgvs_c, hgvs_p, common_name, '11', g_start, g_end, beta_class, comment_code)) AS loaded FROM (SELECT * FROM batch ORDER BY row_no) b;
 loaded 
--------
     11
(1 row)
=== end
```

## export\_recipients.xlsx

[Open the file](inputs/export_recipients.xlsx) · Excel workbook, 6 KB

**Sheet: Recipients**

| Recipient | Contact | What they take | Format | Fields sent | How they match it to their own records | Last confirmed | Next delivery | Notes |
|---|---|---|---|---|---|---|---|---|
| LIMS report module (internal) | Minh Price | Live read, every report | SQL view | hgvs\_c, hgvs\_p, common\_name, beta\_class, comment text, HbA2/HbF/HbS flags | variant\_id | n/a | live | Prints hgvs\_c, hgvs\_p, class and comment. Prints the flag text when the flag is Y. |
| Bay Colony Newborn Screening Program | data.desk@baycolonynbs.org | Quarterly full file | CSV | gene, hgvs\_c, hgvs\_p, beta\_class, comment\_code | gene + hgvs\_p, exact text. Rows that do not match their panel list are skipped without a message. | Feb 2026 | 16 Sep 2026 | Panel list is typed in by hand on their side, from our 2025.4 file. |
| Narragansett Bay Hematology Laboratory | Tiffany Henderson | Quarterly full file | CSV | variant\_id, gene, hgvs\_c, hgvs\_p, common\_name, beta\_class, comment\_code | variant\_id. New ids are added. Ids they already hold are not read again. | May 2026 | 16 Sep 2026 | They quote our variant\_id on their own reports. Also sends us new alleles. |
| Pioneer Valley Pediatric Hematology | seq.core@pvpedheme.org | Quarterly positions file | CSV | gene, common\_name, chrom, g\_start, g\_end, beta\_class | chrom + g\_start, against a pipeline aligned to GRCh37 | 24 Jun 2026 | 16 Sep 2026 | File has no build column. |
| Blackstone Genetic Counseling | office@blackstonegc.com | Lookup table, printed | PDF | common\_name, gene, beta\_class | By eye, on common\_name | Mar 2026 | 16 Sep 2026 | Counselors use it with families. |

## globindb\_2026.2\_20260630.sql

[Open the file](inputs/globindb_2026.2_20260630.sql) · SQL code, 101 KB

```
--
-- PostgreSQL database dump
--

\restrict TgRKUd0Mur2BikSWOGascAah1Wt1SP9l5FpriA4ynVnhmHERICutmcxD9GclNfM

-- Dumped from database version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: fn_variant_audit(); Type: FUNCTION; Schema: public; Owner: globin_owner
--

CREATE FUNCTION public.fn_variant_audit() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
-- one audit row per changed column; also stamps updated_at / updated_by on the record
DECLARE
  k text; o jsonb; n jsonb;
BEGIN
  IF TG_OP = 'INSERT' THEN
    INSERT INTO public.audit_log(changed_at, db_user, op, variant_id) VALUES (now(), session_user, 'INSERT', NEW.variant_id);
    RETURN NEW;
  ELSIF TG_OP = 'DELETE' THEN
    INSERT INTO public.audit_log(changed_at, db_user, op, variant_id, old_value) VALUES (now(), session_user, 'DELETE', OLD.variant_id, to_jsonb(OLD)::text);
    RETURN OLD;
  END IF;
  o := to_jsonb(OLD); n := to_jsonb(NEW);
  FOR k IN SELECT jsonb_object_keys(n) LOOP
    IF k NOT IN ('updated_at','updated_by') AND (o -> k) IS DISTINCT FROM (n -> k) THEN
      INSERT INTO public.audit_log(changed_at, db_user, op, variant_id, column_name, old_value, new_value)
      VALUES (now(), session_user, 'UPDATE', NEW.variant_id, k, o ->> k, n ->> k);
    END IF;
  END LOOP;
  NEW.updated_at := now();
  NEW.updated_by := session_user;
  RETURN NEW;
END;
$$;


ALTER FUNCTION public.fn_variant_audit() OWNER TO globin_owner;

--
-- Name: load_variant(text, text, text, text, text, text, integer, integer, text, text); Type: FUNCTION; Schema: public; Owner: globin_owner
--

CREATE FUNCTION public.load_variant(p_gene text, p_transcript text, p_hgvs_c text, p_hgvs_p text, p_name text, p_chrom text, p_start integer, p_end integer, p_class text, p_comment text) RETURNS void
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO public.variant(variant_id, gene, transcript, hgvs_c, hgvs_p, common_name, chrom, g_start, g_end, beta_class, comment_code)
  VALUES (public.next_free_id(), p_gene, p_transcript, p_hgvs_c, p_hgvs_p, p_name, p_chrom, p_start, p_end, p_class, p_comment);
END;
$$;


ALTER FUNCTION public.load_variant(p_gene text, p_transcript text, p_hgvs_c text, p_hgvs_p text, p_name text, p_chrom text, p_start integer, p_end integer, p_class text, p_comment text) OWNER TO globin_owner;

--
-- Name: next_free_id(); Type: FUNCTION; Schema: public; Owner: globin_owner
--

CREATE FUNCTION public.next_free_id() RETURNS text
    LANGUAGE sql
    AS $$
  SELECT 'HBV-' || lpad(min(n)::text, 4, '0')
  FROM generate_series(1, 9999) AS n
  WHERE NOT EXISTS (SELECT 1 FROM public.variant v WHERE v.variant_id = 'HBV-' || lpad(n::text, 4, '0'));
$$;


ALTER FUNCTION public.next_free_id() OWNER TO globin_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: analyte_threshold; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.analyte_threshold (
    analyte text NOT NULL,
    units text NOT NULL,
    flag_low numeric(5,2),
    flag_high numeric(5,2),
    flag_text text
);


ALTER TABLE public.analyte_threshold OWNER TO globin_owner;

--
-- Name: audit_log; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.audit_log (
    audit_id bigint NOT NULL,
    changed_at timestamp with time zone NOT NULL,
    db_user text NOT NULL,
    op text NOT NULL,
    variant_id text NOT NULL,
    column_name text,
    old_value text,
    new_value text
);


ALTER TABLE public.audit_log OWNER TO globin_owner;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE; Schema: public; Owner: globin_owner
--

CREATE SEQUENCE public.audit_log_audit_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.audit_log_audit_id_seq OWNER TO globin_owner;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: globin_owner
--

ALTER SEQUENCE public.audit_log_audit_id_seq OWNED BY public.audit_log.audit_id;


--
-- Name: comment_code; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.comment_code (
    code text NOT NULL,
    report_text text NOT NULL
);


ALTER TABLE public.comment_code OWNER TO globin_owner;

--
-- Name: report; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.report (
    report_no text NOT NULL,
    issued_at timestamp without time zone NOT NULL,
    client_code text NOT NULL,
    test_code text NOT NULL,
    hba2_pct numeric(4,1),
    a2_flag character(1),
    amends text
);


ALTER TABLE public.report OWNER TO globin_owner;

--
-- Name: COLUMN report.issued_at; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report.issued_at IS 'written by the LIMS, local clock (America/New_York)';


--
-- Name: COLUMN report.a2_flag; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report.a2_flag IS 'Y when hba2_pct >= analyte_threshold.flag_high at time of issue';


--
-- Name: COLUMN report.amends; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report.amends IS 'corrected report: number of the report it replaces';


--
-- Name: report_finding; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.report_finding (
    finding_id integer NOT NULL,
    report_no text NOT NULL,
    variant_id text NOT NULL,
    zygosity text NOT NULL,
    reported_as text NOT NULL
);


ALTER TABLE public.report_finding OWNER TO globin_owner;

--
-- Name: COLUMN report_finding.reported_as; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report_finding.reported_as IS 'hgvs_c text as printed on the report. Class and comment are not kept here';


--
-- Name: report_finding_finding_id_seq; Type: SEQUENCE; Schema: public; Owner: globin_owner
--

CREATE SEQUENCE public.report_finding_finding_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.report_finding_finding_id_seq OWNER TO globin_owner;

--
-- Name: report_finding_finding_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: globin_owner
--

ALTER SEQUENCE public.report_finding_finding_id_seq OWNED BY public.report_finding.finding_id;


--
-- Name: variant; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.variant (
    variant_id text NOT NULL,
    gene text NOT NULL,
    transcript text NOT NULL,
    hgvs_c text NOT NULL,
    hgvs_p text,
    common_name text,
    chrom text NOT NULL,
    g_start integer NOT NULL,
    g_end integer NOT NULL,
    genome_build text DEFAULT 'GRCh37'::text NOT NULL,
    beta_class text NOT NULL,
    comment_code text NOT NULL,
    status text DEFAULT 'active'::text NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by text DEFAULT SESSION_USER NOT NULL,
    CONSTRAINT variant_beta_class_check CHECK ((beta_class = ANY (ARRAY['b0'::text, 'b+'::text, 'b++'::text, 'var'::text, 'alpha'::text])))
);


ALTER TABLE public.variant OWNER TO globin_owner;

--
-- Name: COLUMN variant.genome_build; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.variant.genome_build IS 'assembly for g_start / g_end';


--
-- Name: COLUMN variant.beta_class; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.variant.beta_class IS 'b0 / b+ / b++ for thalassemia alleles, var = structural variant, alpha = HBA2. Read live by the LIMS when a report is issued';


--
-- Name: COLUMN variant.comment_code; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.variant.comment_code IS 'interpretive comment printed on the report, read live by the LIMS';


--
-- Name: variant_citation; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.variant_citation (
    citation_id integer NOT NULL,
    variant_id text NOT NULL,
    lit_ref text NOT NULL,
    note text,
    added_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.variant_citation OWNER TO globin_owner;

--
-- Name: TABLE variant_citation; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON TABLE public.variant_citation IS 'soft link to variant, no FK (loaded by the literature script)';


--
-- Name: variant_citation_citation_id_seq; Type: SEQUENCE; Schema: public; Owner: globin_owner
--

CREATE SEQUENCE public.variant_citation_citation_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.variant_citation_citation_id_seq OWNER TO globin_owner;

--
-- Name: variant_citation_citation_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: globin_owner
--

ALTER SEQUENCE public.variant_citation_citation_id_seq OWNED BY public.variant_citation.citation_id;


--
-- Name: audit_log audit_id; Type: DEFAULT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.audit_log ALTER COLUMN audit_id SET DEFAULT nextval('public.audit_log_audit_id_seq'::regclass);


--
-- Name: report_finding finding_id; Type: DEFAULT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.report_finding ALTER COLUMN finding_id SET DEFAULT nextval('public.report_finding_finding_id_seq'::regclass);


--
-- Name: variant_citation citation_id; Type: DEFAULT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.variant_citation ALTER COLUMN citation_id SET DEFAULT nextval('public.variant_citation_citation_id_seq'::regclass);


--
-- Data for Name: analyte_threshold; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.analyte_threshold (analyte, units, flag_low, flag_high, flag_text) FROM stdin;
HbA2	%	1.80	3.50	HbA2 raised, consider beta-thalassemia trait
HbF	%	\N	2.00	HbF raised
HbS	%	\N	0.10	HbS present
\.


--
-- Data for Name: audit_log; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.audit_log (audit_id, changed_at, db_user, op, variant_id, column_name, old_value, new_value) FROM stdin;
1	2026-04-14 17:22:10+00	bpatel	UPDATE	HBV-0098	common_name	Hb Osu-Christiansborg	Hb Osu Christiansborg
2	2026-04-14 17:22:17+00	bpatel	UPDATE	HBV-0092	common_name	Hb Riverdale Bronx	Hb Riverdale-Bronx
3	2026-04-14 17:22:24+00	bpatel	UPDATE	HBV-0180	common_name	Hb N Baltimore	Hb N-Baltimore
4	2026-05-06 13:07:31+00	bpatel	UPDATE	HBV-0196	comment_code	C02	C05
5	2026-05-06 13:08:31+00	bpatel	UPDATE	HBV-0169	comment_code	C02	C03
6	2026-05-06 13:09:31+00	bpatel	UPDATE	HBV-0179	comment_code	C02	C03
7	2026-05-06 13:10:31+00	bpatel	UPDATE	HBV-0068	comment_code	C02	C04
8	2026-05-06 13:11:31+00	bpatel	UPDATE	HBV-0076	comment_code	C02	C04
9	2026-05-27 18:38:02+00	bpatel	UPDATE	HBV-0006	beta_class	b+	b++
10	2026-05-27 18:39:02+00	bpatel	UPDATE	HBV-0027	beta_class	b+	b++
11	2026-06-29 18:41:17.40281+00	bpatel	INSERT	HBV-0199	\N	\N	\N
12	2026-06-29 18:41:17.40281+00	bpatel	INSERT	HBV-0200	\N	\N	\N
\.


--
-- Data for Name: comment_code; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.comment_code (code, report_text) FROM stdin;
C01	Beta-thalassemia allele. Class (b0, b+ or b++) is shown with the variant; partner testing is advised.
C02	Hemoglobin variant not expected to cause clinical disease in the heterozygote or with Hb S.
C03	Variant with reduced oxygen affinity. May present with cyanosis or mild anemia.
C04	Unstable variant. Possible hemolysis.
C05	High oxygen affinity variant. May present with erythrocytosis.
C06	M hemoglobin. Expect cyanosis from birth (alpha) or from about 3 to 6 months (beta).
C07	Causes a sickling disorder when inherited with Hb S. Partner testing and genetic counselling are advised.
C08	Structural variant with a thalassemia phenotype. Significant when inherited with a beta-thalassemia allele.
C09	Alpha-globin variant. Interpret with the alpha-globin deletion result.
\.


--
-- Data for Name: report; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.report (report_no, issued_at, client_code, test_code, hba2_pct, a2_flag, amends) FROM stdin;
R26-0001	2026-01-05 11:42:01	C-121	HPLC+DNA	2.7	N	\N
R26-0002	2026-01-05 12:49:47	C-131	HPLC	2.4	N	\N
R26-0003	2026-01-05 14:40:36	C-135	DNA	\N	\N	\N
R26-0004	2026-01-05 16:02:55	C-127	HPLC+DNA	\N	\N	\N
R26-0005	2026-01-06 09:13:02	C-107	HPLC	2.4	N	\N
R26-0006	2026-01-06 10:40:31	C-109	HPLC+DNA	3.0	N	\N
R26-0007	2026-01-06 12:50:25	C-140	DNA	\N	\N	\N
R26-0008	2026-01-06 14:35:00	C-103	HPLC	2.4	N	\N
R26-0009	2026-01-07 11:22:52	C-121	HPLC+DNA	4.4	Y	\N
R26-0010	2026-01-07 12:58:46	C-104	HPLC+DNA	4.5	Y	\N
R26-0011	2026-01-07 13:40:44	C-112	HPLC	3.2	N	\N
R26-0012	2026-01-07 14:25:06	C-126	DNA	\N	\N	\N
R26-0013	2026-01-07 16:10:20	C-118	DNA	\N	\N	\N
R26-0014	2026-01-08 13:15:59	C-126	HPLC+DNA	2.7	N	\N
R26-0015	2026-01-08 13:23:01	C-109	DNA	\N	\N	\N
R26-0016	2026-01-08 15:54:49	C-131	HPLC+DNA	2.8	N	\N
R26-0017	2026-01-09 09:02:01	C-140	HPLC+DNA	4.7	Y	\N
R26-0018	2026-01-09 10:23:38	C-107	HPLC+DNA	4.2	Y	\N
R26-0019	2026-01-09 10:52:23	C-135	HPLC+DNA	\N	\N	\N
R26-0020	2026-01-09 14:09:12	C-126	HPLC+DNA	2.7	N	\N
R26-0021	2026-01-09 14:33:12	C-118	DNA	\N	\N	\N
R26-0022	2026-01-12 09:48:43	C-118	HPLC+DNA	4.2	Y	\N
R26-0023	2026-01-12 11:00:37	C-112	HPLC+DNA	\N	\N	\N
R26-0024	2026-01-12 12:11:52	C-109	HPLC+DNA	3.1	N	\N
R26-0025	2026-01-12 13:43:40	C-121	HPLC+DNA	2.2	N	\N
R26-0026	2026-01-13 09:21:12	C-107	HPLC+DNA	2.9	N	\N
R26-0027	2026-01-13 10:38:12	C-135	HPLC+DNA	5.7	Y	\N
R26-0028	2026-01-13 11:46:25	C-126	HPLC+DNA	2.6	N	\N
R26-0029	2026-01-13 12:32:13	C-131	HPLC+DNA	2.7	N	\N
R26-0030	2026-01-14 09:38:15	C-112	HPLC+DNA	2.6	N	\N
R26-0031	2026-01-14 12:17:58	C-127	HPLC+DNA	5.0	Y	\N
R26-0032	2026-01-14 16:00:20	C-101	HPLC+DNA	3.1	N	\N
R26-0033	2026-01-14 16:20:37	C-107	HPLC	2.3	N	\N
R26-0034	2026-01-14 16:29:38	C-127	HPLC+DNA	5.6	Y	\N
R26-0035	2026-01-15 10:48:35	C-104	HPLC+DNA	5.0	Y	\N
R26-0036	2026-01-15 10:59:49	C-135	HPLC+DNA	4.2	Y	\N
R26-0037	2026-01-15 11:19:08	C-118	HPLC	2.2	N	\N
R26-0038	2026-01-15 15:34:17	C-126	HPLC	2.8	N	\N
R26-0039	2026-01-15 15:38:26	C-107	DNA	\N	\N	\N
R26-0040	2026-01-16 10:37:40	C-107	HPLC+DNA	2.4	N	\N
R26-0041	2026-01-16 11:41:57	C-135	DNA	\N	\N	\N
R26-0042	2026-01-16 11:43:02	C-107	DNA	\N	\N	\N
R26-0043	2026-01-16 12:59:30	C-112	HPLC	2.5	N	\N
R26-0044	2026-01-16 14:15:33	C-103	HPLC	2.7	N	\N
R26-0045	2026-01-16 15:42:56	C-118	HPLC+DNA	4.8	Y	\N
R26-0046	2026-01-20 10:53:48	C-114	DNA	\N	\N	\N
R26-0047	2026-01-20 11:35:44	C-114	HPLC+DNA	3.2	N	\N
R26-0048	2026-01-20 13:24:43	C-107	DNA	\N	\N	\N
R26-0049	2026-01-20 16:26:20	C-127	DNA	\N	\N	\N
R26-0050	2026-01-20 16:53:44	C-107	HPLC	3.0	N	\N
R26-0051	2026-01-21 09:16:17	C-104	DNA	\N	\N	\N
R26-0052	2026-01-21 09:50:40	C-103	HPLC+DNA	2.7	N	\N
R26-0053	2026-01-21 12:08:02	C-103	HPLC+DNA	2.7	N	\N
R26-0054	2026-01-21 13:26:21	C-103	HPLC+DNA	2.4	N	\N
R26-0055	2026-01-21 14:01:49	C-112	HPLC+DNA	4.2	Y	\N
R26-0056	2026-01-21 15:02:21	C-118	HPLC+DNA	5.1	Y	\N
R26-0057	2026-01-22 09:12:12	C-107	HPLC+DNA	3.1	N	\N
R26-0058	2026-01-22 10:47:34	C-118	HPLC+DNA	2.6	N	\N
R26-0059	2026-01-22 12:24:22	C-140	DNA	\N	\N	\N
R26-0060	2026-01-22 13:50:46	C-121	HPLC+DNA	2.3	N	\N
R26-0061	2026-01-22 14:07:01	C-126	HPLC+DNA	4.7	Y	\N
R26-0062	2026-01-22 14:44:41	C-112	HPLC	2.3	N	\N
R26-0063	2026-01-23 09:10:29	C-127	HPLC+DNA	\N	\N	\N
R26-0064	2026-01-23 13:48:57	C-118	HPLC+DNA	4.3	Y	\N
R26-0065	2026-01-23 14:17:19	C-126	DNA	\N	\N	\N
R26-0066	2026-01-26 10:22:03	C-112	HPLC	2.1	N	\N
R26-0067	2026-01-26 12:10:00	C-131	DNA	\N	\N	\N
R26-0068	2026-01-26 14:24:42	C-114	DNA	\N	\N	\N
R26-0069	2026-01-26 14:44:33	C-112	DNA	\N	\N	\N
R26-0070	2026-01-26 15:13:12	C-121	HPLC+DNA	2.4	N	\N
R26-0071	2026-01-26 16:24:13	C-114	DNA	\N	\N	\N
R26-0072	2026-01-27 11:07:18	C-118	HPLC+DNA	3.0	N	\N
R26-0073	2026-01-27 12:00:39	C-127	HPLC+DNA	4.8	Y	\N
R26-0074	2026-01-27 12:45:16	C-118	HPLC+DNA	4.1	Y	\N
R26-0075	2026-01-27 13:44:57	C-118	HPLC+DNA	\N	\N	\N
R26-0076	2026-01-27 16:06:04	C-127	HPLC+DNA	4.4	Y	\N
R26-0077	2026-01-28 11:17:35	C-103	DNA	\N	\N	\N
R26-0078	2026-01-28 13:25:49	C-107	HPLC	2.2	N	\N
R26-0079	2026-01-28 13:50:50	C-131	HPLC+DNA	4.6	Y	\N
R26-0080	2026-01-28 15:44:15	C-109	HPLC+DNA	4.0	Y	\N
R26-0081	2026-01-29 09:54:01	C-103	HPLC	2.6	N	\N
R26-0082	2026-01-29 09:57:29	C-127	HPLC+DNA	3.1	N	\N
R26-0083	2026-01-29 13:14:53	C-126	HPLC+DNA	\N	\N	\N
R26-0084	2026-01-29 13:56:51	C-118	HPLC+DNA	4.2	Y	\N
R26-0085	2026-01-29 14:50:05	C-101	HPLC+DNA	2.7	N	\N
R26-0086	2026-01-30 10:32:25	C-101	HPLC+DNA	3.0	N	\N
R26-0087	2026-01-30 11:21:36	C-135	HPLC+DNA	\N	\N	\N
R26-0088	2026-01-30 11:33:08	C-131	HPLC+DNA	2.8	N	\N
R26-0089	2026-01-30 15:43:34	C-104	HPLC+DNA	\N	\N	\N
R26-0090	2026-01-30 16:17:05	C-101	HPLC+DNA	2.7	N	\N
R26-0091	2026-01-30 16:29:59	C-103	DNA	\N	\N	\N
R26-0092	2026-02-02 10:48:02	C-112	HPLC+DNA	\N	\N	\N
R26-0093	2026-02-02 16:33:55	C-107	HPLC	2.7	N	\N
R26-0094	2026-02-03 10:12:22	C-118	HPLC	3.6	Y	\N
R26-0095	2026-02-03 10:46:36	C-135	DNA	\N	\N	\N
R26-0096	2026-02-03 11:59:37	C-109	DNA	\N	\N	\N
R26-0097	2026-02-03 12:06:41	C-114	HPLC+DNA	5.0	Y	\N
R26-0098	2026-02-03 13:30:27	C-121	HPLC	3.1	N	\N
R26-0099	2026-02-03 14:17:43	C-103	HPLC+DNA	2.5	N	\N
R26-0100	2026-02-03 15:24:21	C-131	HPLC+DNA	4.4	Y	\N
R26-0101	2026-02-04 14:04:29	C-127	HPLC+DNA	2.6	N	\N
R26-0102	2026-02-04 16:47:02	C-109	HPLC+DNA	2.9	N	\N
R26-0103	2026-02-05 13:12:55	C-114	HPLC+DNA	5.0	Y	\N
R26-0104	2026-02-05 13:48:23	C-121	HPLC+DNA	4.1	Y	\N
R26-0105	2026-02-06 12:07:11	C-107	HPLC	2.4	N	\N
R26-0106	2026-02-06 12:56:36	C-101	HPLC+DNA	3.3	N	\N
R26-0107	2026-02-06 14:24:55	C-131	HPLC	3.1	N	\N
R26-0108	2026-02-06 15:16:35	C-127	HPLC	2.7	N	\N
R26-0109	2026-02-09 09:23:55	C-135	HPLC	2.7	N	\N
R26-0110	2026-02-09 09:54:29	C-135	DNA	\N	\N	\N
R26-0332	2026-05-01 11:24:57	C-109	HPLC+DNA	\N	\N	\N
R26-0111	2026-02-10 09:57:32	C-127	HPLC+DNA	5.4	Y	\N
R26-0112	2026-02-10 10:14:10	C-127	DNA	\N	\N	\N
R26-0113	2026-02-10 10:25:01	C-118	DNA	\N	\N	\N
R26-0114	2026-02-10 12:38:22	C-126	DNA	\N	\N	\N
R26-0115	2026-02-10 14:27:55	C-103	DNA	\N	\N	\N
R26-0116	2026-02-10 16:31:29	C-109	HPLC+DNA	\N	\N	\N
R26-0117	2026-02-11 10:20:50	C-118	HPLC+DNA	5.5	Y	\N
R26-0118	2026-02-11 11:21:21	C-140	DNA	\N	\N	\N
R26-0119	2026-02-11 11:59:22	C-121	HPLC+DNA	5.5	Y	\N
R26-0120	2026-02-11 12:22:00	C-131	HPLC+DNA	\N	\N	\N
R26-0121	2026-02-11 13:22:11	C-104	HPLC+DNA	3.0	N	\N
R26-0122	2026-02-11 13:33:10	C-112	HPLC+DNA	5.3	Y	\N
R26-0123	2026-02-12 11:19:00	C-135	HPLC+DNA	2.2	N	\N
R26-0124	2026-02-12 14:02:24	C-140	DNA	\N	\N	\N
R26-0125	2026-02-12 15:56:08	C-114	HPLC+DNA	\N	\N	\N
R26-0126	2026-02-13 11:57:49	C-118	DNA	\N	\N	\N
R26-0127	2026-02-13 14:22:09	C-135	HPLC+DNA	2.6	N	\N
R26-0128	2026-02-13 16:12:23	C-131	HPLC+DNA	2.4	N	\N
R26-0129	2026-02-17 11:45:23	C-114	HPLC+DNA	2.7	N	\N
R26-0130	2026-02-17 16:03:20	C-112	HPLC	2.1	N	\N
R26-0131	2026-02-18 09:15:45	C-104	HPLC+DNA	2.5	N	\N
R26-0132	2026-02-18 09:39:30	C-135	DNA	\N	\N	\N
R26-0133	2026-02-18 10:28:01	C-103	HPLC	2.3	N	\N
R26-0134	2026-02-18 12:22:30	C-127	HPLC+DNA	3.2	N	\N
R26-0135	2026-02-18 15:37:36	C-104	HPLC+DNA	3.1	N	\N
R26-0136	2026-02-18 16:27:45	C-104	HPLC	2.7	N	\N
R26-0137	2026-02-19 09:30:10	C-112	HPLC+DNA	2.9	N	\N
R26-0138	2026-02-19 15:20:49	C-112	HPLC+DNA	4.4	Y	\N
R26-0139	2026-02-20 11:54:59	C-104	HPLC+DNA	5.2	Y	\N
R26-0140	2026-02-20 15:52:40	C-101	HPLC	3.0	N	\N
R26-0141	2026-02-23 11:52:54	C-107	HPLC	2.5	N	\N
R26-0142	2026-02-23 16:35:32	C-140	HPLC+DNA	2.5	N	\N
R26-0143	2026-02-24 09:46:02	C-103	HPLC	2.5	N	\N
R26-0144	2026-02-24 10:30:17	C-101	DNA	\N	\N	\N
R26-0145	2026-02-24 11:13:53	C-109	HPLC	2.6	N	\N

… (the rest is in the original file)
```

## globindb\_2026.3\_20260911.sql

[Open the file](inputs/globindb_2026.3_20260911.sql) · SQL code, 185 KB

```
--
-- PostgreSQL database dump
--

\restrict E7IlHHka84Qzja23y4IzrGwS3NsCjMNIh3s5RZ5zqBMS1M2VjnsRVjGHsng1hvJ

-- Dumped from database version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: fn_variant_audit(); Type: FUNCTION; Schema: public; Owner: globin_owner
--

CREATE FUNCTION public.fn_variant_audit() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
-- one audit row per changed column; also stamps updated_at / updated_by on the record
DECLARE
  k text; o jsonb; n jsonb;
BEGIN
  IF TG_OP = 'INSERT' THEN
    INSERT INTO public.audit_log(changed_at, db_user, op, variant_id) VALUES (now(), session_user, 'INSERT', NEW.variant_id);
    RETURN NEW;
  ELSIF TG_OP = 'DELETE' THEN
    INSERT INTO public.audit_log(changed_at, db_user, op, variant_id, old_value) VALUES (now(), session_user, 'DELETE', OLD.variant_id, to_jsonb(OLD)::text);
    RETURN OLD;
  END IF;
  o := to_jsonb(OLD); n := to_jsonb(NEW);
  FOR k IN SELECT jsonb_object_keys(n) LOOP
    IF k NOT IN ('updated_at','updated_by') AND (o -> k) IS DISTINCT FROM (n -> k) THEN
      INSERT INTO public.audit_log(changed_at, db_user, op, variant_id, column_name, old_value, new_value)
      VALUES (now(), session_user, 'UPDATE', NEW.variant_id, k, o ->> k, n ->> k);
    END IF;
  END LOOP;
  NEW.updated_at := now();
  NEW.updated_by := session_user;
  RETURN NEW;
END;
$$;


ALTER FUNCTION public.fn_variant_audit() OWNER TO globin_owner;

--
-- Name: load_variant(text, text, text, text, text, text, integer, integer, text, text); Type: FUNCTION; Schema: public; Owner: globin_owner
--

CREATE FUNCTION public.load_variant(p_gene text, p_transcript text, p_hgvs_c text, p_hgvs_p text, p_name text, p_chrom text, p_start integer, p_end integer, p_class text, p_comment text) RETURNS void
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO public.variant(variant_id, gene, transcript, hgvs_c, hgvs_p, common_name, chrom, g_start, g_end, beta_class, comment_code)
  VALUES (public.next_free_id(), p_gene, p_transcript, p_hgvs_c, p_hgvs_p, p_name, p_chrom, p_start, p_end, p_class, p_comment);
END;
$$;


ALTER FUNCTION public.load_variant(p_gene text, p_transcript text, p_hgvs_c text, p_hgvs_p text, p_name text, p_chrom text, p_start integer, p_end integer, p_class text, p_comment text) OWNER TO globin_owner;

--
-- Name: next_free_id(); Type: FUNCTION; Schema: public; Owner: globin_owner
--

CREATE FUNCTION public.next_free_id() RETURNS text
    LANGUAGE sql
    AS $$
  SELECT 'HBV-' || lpad(min(n)::text, 4, '0')
  FROM generate_series(1, 9999) AS n
  WHERE NOT EXISTS (SELECT 1 FROM public.variant v WHERE v.variant_id = 'HBV-' || lpad(n::text, 4, '0'));
$$;


ALTER FUNCTION public.next_free_id() OWNER TO globin_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: analyte_threshold; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.analyte_threshold (
    analyte text NOT NULL,
    units text NOT NULL,
    flag_low numeric(5,2),
    flag_high numeric(5,2),
    flag_text text
);


ALTER TABLE public.analyte_threshold OWNER TO globin_owner;

--
-- Name: audit_log; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.audit_log (
    audit_id bigint NOT NULL,
    changed_at timestamp with time zone NOT NULL,
    db_user text NOT NULL,
    op text NOT NULL,
    variant_id text NOT NULL,
    column_name text,
    old_value text,
    new_value text
);


ALTER TABLE public.audit_log OWNER TO globin_owner;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE; Schema: public; Owner: globin_owner
--

CREATE SEQUENCE public.audit_log_audit_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.audit_log_audit_id_seq OWNER TO globin_owner;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: globin_owner
--

ALTER SEQUENCE public.audit_log_audit_id_seq OWNED BY public.audit_log.audit_id;


--
-- Name: comment_code; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.comment_code (
    code text NOT NULL,
    report_text text NOT NULL
);


ALTER TABLE public.comment_code OWNER TO globin_owner;

--
-- Name: report; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.report (
    report_no text NOT NULL,
    issued_at timestamp without time zone NOT NULL,
    client_code text NOT NULL,
    test_code text NOT NULL,
    hba2_pct numeric(4,1),
    a2_flag character(1),
    amends text
);


ALTER TABLE public.report OWNER TO globin_owner;

--
-- Name: COLUMN report.issued_at; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report.issued_at IS 'written by the LIMS, local clock (America/New_York)';


--
-- Name: COLUMN report.a2_flag; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report.a2_flag IS 'Y when hba2_pct >= analyte_threshold.flag_high at time of issue';


--
-- Name: COLUMN report.amends; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report.amends IS 'corrected report: number of the report it replaces';


--
-- Name: report_finding; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.report_finding (
    finding_id integer NOT NULL,
    report_no text NOT NULL,
    variant_id text NOT NULL,
    zygosity text NOT NULL,
    reported_as text NOT NULL
);


ALTER TABLE public.report_finding OWNER TO globin_owner;

--
-- Name: COLUMN report_finding.reported_as; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report_finding.reported_as IS 'hgvs_c text as printed on the report. Class and comment are not kept here';


--
-- Name: report_finding_finding_id_seq; Type: SEQUENCE; Schema: public; Owner: globin_owner
--

CREATE SEQUENCE public.report_finding_finding_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.report_finding_finding_id_seq OWNER TO globin_owner;

--
-- Name: report_finding_finding_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: globin_owner
--

ALTER SEQUENCE public.report_finding_finding_id_seq OWNED BY public.report_finding.finding_id;


--
-- Name: variant; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.variant (
    variant_id text NOT NULL,
    gene text NOT NULL,
    transcript text NOT NULL,
    hgvs_c text NOT NULL,
    hgvs_p text,
    common_name text,
    chrom text NOT NULL,
    g_start integer NOT NULL,
    g_end integer NOT NULL,
    genome_build text DEFAULT 'GRCh38'::text NOT NULL,
    beta_class text NOT NULL,
    comment_code text NOT NULL,
    status text DEFAULT 'active'::text NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by text DEFAULT SESSION_USER NOT NULL,
    superseded_by text,
    CONSTRAINT variant_beta_class_check CHECK ((beta_class = ANY (ARRAY['b0'::text, 'b+'::text, 'b++'::text, 'var'::text, 'alpha'::text])))
);


ALTER TABLE public.variant OWNER TO globin_owner;

--
-- Name: COLUMN variant.genome_build; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.variant.genome_build IS 'assembly for g_start / g_end';


--
-- Name: COLUMN variant.beta_class; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.variant.beta_class IS 'b0 / b+ / b++ for thalassemia alleles, var = structural variant, alpha = HBA2. Read live by the LIMS when a report is issued';


--
-- Name: COLUMN variant.comment_code; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.variant.comment_code IS 'interpretive comment printed on the report, read live by the LIMS';


--
-- Name: variant_citation; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.variant_citation (
    citation_id integer NOT NULL,
    variant_id text NOT NULL,
    lit_ref text NOT NULL,
    note text,
    added_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.variant_citation OWNER TO globin_owner;

--
-- Name: TABLE variant_citation; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON TABLE public.variant_citation IS 'soft link to variant, no FK (loaded by the literature script)';


--
-- Name: variant_citation_citation_id_seq; Type: SEQUENCE; Schema: public; Owner: globin_owner
--

CREATE SEQUENCE public.variant_citation_citation_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.variant_citation_citation_id_seq OWNER TO globin_owner;

--
-- Name: variant_citation_citation_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: globin_owner
--

ALTER SEQUENCE public.variant_citation_citation_id_seq OWNED BY public.variant_citation.citation_id;


--
-- Name: audit_log audit_id; Type: DEFAULT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.audit_log ALTER COLUMN audit_id SET DEFAULT nextval('public.audit_log_audit_id_seq'::regclass);


--
-- Name: report_finding finding_id; Type: DEFAULT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.report_finding ALTER COLUMN finding_id SET DEFAULT nextval('public.report_finding_finding_id_seq'::regclass);


--
-- Name: variant_citation citation_id; Type: DEFAULT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.variant_citation ALTER COLUMN citation_id SET DEFAULT nextval('public.variant_citation_citation_id_seq'::regclass);


--
-- Data for Name: analyte_threshold; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.analyte_threshold (analyte, units, flag_low, flag_high, flag_text) FROM stdin;
HbF	%	\N	2.00	HbF raised
HbS	%	\N	0.10	HbS present
HbA2	%	1.80	3.80	HbA2 raised, consider beta-thalassemia trait
\.


--
-- Data for Name: audit_log; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.audit_log (audit_id, changed_at, db_user, op, variant_id, column_name, old_value, new_value) FROM stdin;
1	2026-04-14 17:22:10+00	bpatel	UPDATE	HBV-0098	common_name	Hb Osu-Christiansborg	Hb Osu Christiansborg
2	2026-04-14 17:22:17+00	bpatel	UPDATE	HBV-0092	common_name	Hb Riverdale Bronx	Hb Riverdale-Bronx
3	2026-04-14 17:22:24+00	bpatel	UPDATE	HBV-0180	common_name	Hb N Baltimore	Hb N-Baltimore
4	2026-05-06 13:07:31+00	bpatel	UPDATE	HBV-0196	comment_code	C02	C05
5	2026-05-06 13:08:31+00	bpatel	UPDATE	HBV-0169	comment_code	C02	C03
6	2026-05-06 13:09:31+00	bpatel	UPDATE	HBV-0179	comment_code	C02	C03
7	2026-05-06 13:10:31+00	bpatel	UPDATE	HBV-0068	comment_code	C02	C04
8	2026-05-06 13:11:31+00	bpatel	UPDATE	HBV-0076	comment_code	C02	C04
9	2026-05-27 18:38:02+00	bpatel	UPDATE	HBV-0006	beta_class	b+	b++
10	2026-05-27 18:39:02+00	bpatel	UPDATE	HBV-0027	beta_class	b+	b++
11	2026-06-29 18:41:17.40281+00	bpatel	INSERT	HBV-0199	\N	\N	\N
12	2026-06-29 18:41:17.40281+00	bpatel	INSERT	HBV-0200	\N	\N	\N
13	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0001	hgvs_p	p.Glu7Val	p.(Glu7Val)
14	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0002	hgvs_p	p.Glu7Lys	p.(Glu7Lys)
15	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0003	hgvs_p	p.Glu27Lys	p.(Glu27Lys)
16	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0004	hgvs_p	p.Glu122Gln	p.(Glu122Gln)
17	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0005	hgvs_p	p.Glu122Lys	p.(Glu122Lys)
18	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0008	hgvs_p	p.Glu122Ter	p.(Glu122Ter)
19	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0009	hgvs_p	p.Met1?	p.(Met1?)
20	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0011	hgvs_p	p.Gly17Asp	p.(Gly17Asp)
21	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0013	hgvs_p	p.His93Tyr	p.(His93Tyr)
22	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0014	hgvs_p	p.Phe42LeufsTer19	p.(Phe42LeufsTer19)
23	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0016	hgvs_p	p.Gly30=	p.(Gly30=)
24	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0017	hgvs_p	p.Ser10ValfsTer14	p.(Ser10ValfsTer14)
25	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0018	hgvs_p	p.Ala71Asp	p.(Ala71Asp)
26	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0020	hgvs_p	p.Pro6ArgfsTer17	p.(Pro6ArgfsTer17)
27	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0021	hgvs_p	p.Val68Glu	p.(Val68Glu)
28	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0022	hgvs_p	p.Trp16Ter	p.(Trp16Ter)
29	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0023	hgvs_p	p.Trp16Ter	p.(Trp16Ter)
30	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0024	hgvs_p	p.Leu29ProfsTer16	p.(Leu29ProfsTer16)
31	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0029	hgvs_p	p.Lys62Glu	p.(Lys62Glu)
32	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0030	hgvs_p	p.Lys18ArgfsTer2	p.(Lys18ArgfsTer2)
33	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0032	hgvs_p	p.Glu27Ter	p.(Glu27Ter)
34	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0033	hgvs_p	p.Trp38Ter	p.(Trp38Ter)
35	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0034	hgvs_p	p.Asp100Asn	p.(Asp100Asn)
36	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0037	hgvs_p	p.Gly47Glu	p.(Gly47Glu)
37	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0040	hgvs_p	p.Met1?	p.(Met1?)
38	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0044	hgvs_p	p.His147Pro	p.(His147Pro)
39	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0046	hgvs_p	p.Tyr146His	p.(Tyr146His)
40	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0047	hgvs_p	p.Asn103Ser	p.(Asn103Ser)
41	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0048	hgvs_p	p.Gly120Asp	p.(Gly120Asp)
42	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0053	hgvs_p	p.Leu142Arg	p.(Leu142Arg)
43	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0054	hgvs_p	p.Met1?	p.(Met1?)
44	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0056	hgvs_p	p.Gly75Val	p.(Gly75Val)
45	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0057	hgvs_p	p.Leu89Pro	p.(Leu89Pro)
46	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0058	hgvs_p	p.Leu97AlafsTer6	p.(Leu97AlafsTer6)
47	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0059	hgvs_p	p.Val68Ala	p.(Val68Ala)
48	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0060	hgvs_p	p.Asn58Lys	p.(Asn58Lys)
49	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0061	hgvs_p	p.Ser73LysfsTer2	p.(Ser73LysfsTer2)
50	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0062	hgvs_p	p.Ter143TyrextTer32	p.(Ter143TyrextTer32)
51	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0064	hgvs_p	p.Glu23Ter	p.(Glu23Ter)
52	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0065	hgvs_p	p.Glu122Val	p.(Glu122Val)
53	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0069	hgvs_p	p.Tyr36Phe	p.(Tyr36Phe)
54	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0072	hgvs_p	p.Leu89Arg	p.(Leu89Arg)
55	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0073	hgvs_p	p.Gln40Lys	p.(Gln40Lys)
56	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0074	hgvs_p	p.Val114Glu	p.(Val114Glu)
57	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0078	hgvs_p	p.Met1?	p.(Met1?)
58	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0080	hgvs_p	p.Val68AlafsTer5	p.(Val68AlafsTer5)
59	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0081	hgvs_p	p.Gly25=	p.(Gly25=)
60	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0082	hgvs_p	p.Ser90Asn	p.(Ser90Asn)
61	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0083	hgvs_p	p.Lys18Ter	p.(Lys18Ter)
62	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0084	hgvs_p	p.His78Asp	p.(His78Asp)
63	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0085	hgvs_p	p.Glu8Gly	p.(Glu8Gly)
64	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0088	hgvs_p	p.Glu8del	p.(Glu8del)
65	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0089	hgvs_p	p.Phe43Ser	p.(Phe43Ser)
66	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0090	hgvs_p	p.Leu82Arg	p.(Leu82Arg)
67	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0091	hgvs_p	p.Asp100Ala	p.(Asp100Ala)
68	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0093	hgvs_p	p.Asp74Val	p.(Asp74Val)
69	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0094	hgvs_p	p.Ala28Asp	p.(Ala28Asp)
70	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0095	hgvs_p	p.Phe43Leu	p.(Phe43Leu)
71	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0096	hgvs_p	p.Val99Gly	p.(Val99Gly)
72	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0097	hgvs_p	p.His147Leu	p.(His147Leu)
73	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0099	hgvs_p	p.Pro125Arg	p.(Pro125Arg)
74	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0100	hgvs_p	p.Phe104Leu	p.(Phe104Leu)
75	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0101	hgvs_p	p.Leu15Arg	p.(Leu15Arg)
76	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0102	hgvs_p	p.Ala28Ser	p.(Ala28Ser)
77	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0103	hgvs_p	p.His147Asp	p.(His147Asp)
78	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0104	hgvs_p	p.Gln40Ter	p.(Gln40Ter)
79	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0105	hgvs_p	p.His98Leu	p.(His98Leu)
80	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0106	hgvs_p	p.Glu23Ala	p.(Glu23Ala)
81	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0108	hgvs_p	p.Ala77Asp	p.(Ala77Asp)
82	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0092	hgvs_p	p.Gly25Arg	p.(Gly25Arg)
83	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0068	hgvs_p	p.Gly75Asp	p.(Gly75Asp)
84	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0076	hgvs_p	p.Ala116Pro	p.(Ala116Pro)
85	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0109	hgvs_p	p.Phe46LeufsTer16	p.(Phe46LeufsTer16)
86	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0110	hgvs_p	p.Trp38GlyfsTer24	p.(Trp38GlyfsTer24)
87	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0111	hgvs_p	p.Ala139Pro	p.(Ala139Pro)
88	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0112	hgvs_p	p.Asn109Lys	p.(Asn109Lys)
89	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0113	hgvs_p	p.Gly57Arg	p.(Gly57Arg)
90	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0115	hgvs_p	p.Asp95Asn	p.(Asp95Asn)
91	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0116	hgvs_p	p.Val112Phe	p.(Val112Phe)
92	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0117	hgvs_p	p.Asn103Thr	p.(Asn103Thr)
93	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0118	hgvs_p	p.Ser10ValfsTer14	p.(Ser10ValfsTer14)
94	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0119	hgvs_p	p.Ala143Asp	p.(Ala143Asp)
95	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0120	hgvs_p	p.Thr88Lys	p.(Thr88Lys)
96	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0121	hgvs_p	p.Val110Met	p.(Val110Met)
97	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0122	hgvs_p	p.Asn69Lys	p.(Asn69Lys)
98	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0123	hgvs_p	p.His144Gln	p.(His144Gln)
99	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0126	hgvs_p	p.His64Arg	p.(His64Arg)
100	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0127	hgvs_p	p.Tyr146Asn	p.(Tyr146Asn)
101	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0129	hgvs_p	p.Gly70Ser	p.(Gly70Ser)
102	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0130	hgvs_p	p.Glu91Lys	p.(Glu91Lys)
103	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0131	hgvs_p	p.Phe42LeufsTer19	p.(Phe42LeufsTer19)
104	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0132	hgvs_p	p.Gly60Asp	p.(Gly60Asp)
105	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0133	hgvs_p	p.Asp74Asn	p.(Asp74Asn)
106	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0134	hgvs_p	p.Gly57Asp	p.(Gly57Asp)
107	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0135	hgvs_p	p.Asp48Asn	p.(Asp48Asn)
108	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0136	hgvs_p	p.Gly84Asp	p.(Gly84Asp)
109	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0138	hgvs_p	p.Arg105Ser	p.(Arg105Ser)

… (the rest is in the original file)
```

## new\_variants\_batch\_Aug2026.xlsx

[Open the file](inputs/new_variants_batch_Aug2026.xlsx) · Excel workbook, 6 KB

**Sheet: new alleles Aug**

| Narragansett Bay Hematology Laboratory: alleles seen here and not in GlobinDB 2026.2 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rows 1-7 are from our 2023 validation set, rows 8-11 from the spring panel. T. Henderson, 5 Aug 2026 |   |   |   |   |   |   |   |   |   |   |   |
| # | HGVS c. (NM\_000518.5) | HGVS p. | Name | chr | start | end | assembly | class | comment code | times seen | our sample ref |
| 1 | c.59A&gt;G | p.(Asn20Ser) | Hb Malay | 11 | 5248193 | 5248193 | hg19 | b+ | C08 | 2 | NB23-5854 |
| 2 | c.155delC | p.(Pro52LeufsTer10) | Codon 51 (-C) | 11 | 5247967 | 5247967 | hg19 | b0 | C01 | 2 | NB23-4030 |
| 3 | c.184A&gt;T | p.(Lys62Ter) | Codon 61 (AAG&gt;TAG) | 11 | 5247938 | 5247938 | hg19 | b0 | C01 | 4 | NB23-6125 |
| 4 | c.74G&gt;T | p.(Gly25Val) | Hb Savannah | 11 | 5248178 | 5248178 | hg19 | var | C04 | 1 | NB23-5961 |
| 5 | c.84\_85insC | p.(Leu29ProfsTer16) | Codon 28 (+C) | 11 | 5248167 | 5248168 | hg19 | b0 | C01 | 1 | NB23-8445 |
| 6 | c.271G&gt;T | p.(Glu91Ter) | Codon 90 (GAG&gt;TAG) | 11 | 5247851 | 5247851 | hg19 | b0 | C01 | 4 | NB23-3124 |
| 7 | c.380T&gt;G | p.(Val127Gly) | Hb Dhonburi | 11 | 5246892 | 5246892 | hg19 | b+ | C04 | 2 | NB23-2570 |
| 8 | c.108C&gt;A | p.(Tyr36Ter) | Codon 35 (TAC&gt;TAA) | 11 | 5226784 | 5226784 | hg38 | b0 | C01 | 4 | NB26-5431 |
| 9 | c.130G&gt;T | p.(Glu44Ter) | Codon 43 (GAG&gt;TAG) | 11 | 5226762 | 5226762 | hg38 | b0 | C01 | 4 | NB26-4253 |
| 10 | c.93-3T&gt;G |   | IVS1-128 (T&gt;G) | 11 | 5226802 | 5226802 | hg38 | b+ | C01 | 2 | NB26-2899 |
| 11 | c.315+5G&gt;C |   | IVS2-5 (G&gt;C) | 11 | 5226572 | 5226572 | hg38 | b+ | C01 | 2 | NB26-8111 |

## tickets\_DB\_2026Q3.csv

[Open the file](inputs/tickets_DB_2026Q3.csv) · CSV table, 4 KB

| Key | Type | Summary | Description | Requested by | Assignee | Created (ET) | Resolved (ET) | Status | Class | Approval | Comments |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DB-205 | Data | Add Hb Camden and Hb K-Woolwich | Both came up in the June PT set. | Benjamin Patel | Benjamin Patel | 2026-06-25 10:12 | 2026-07-01 09:04 | Done | Major | VM 26 Jun: ok | BP 29 Jun: both in. \| JF 1 Jul: closing. |
| DB-209 | Structure | Move positions from GRCh37 to GRCh38 | Constant offset per locus is enough for us, we only hold HBB and HBA2. | Benjamin Patel | Minh Price | 2026-06-30 14:20 | 2026-07-14 17:55 | Done | Major | VM email 10 Jul | MP 14 Jul: 188 + 12 rows moved. Default on the column moved too. Checked against ClinVar, all agree. |
| DB-211 | Data | Reword comment C04 | Vernon wants infection and oxidant drugs mentioned for unstable variants. | Vernon Moore | Minh Price | 2026-07-06 16:31 | 2026-07-08 10:25 | Done | Major | VM 6 Jul: wording is mine, go ahead | MP 8 Jul: done, test report printed for Hb Köln and it wraps fine. |
| DB-212 | Data | HGVS clean-up of indel names, merge duplicates | Drop the trailing bases, shift to the 3' end, then merge records that turn out to be the same variant entered twice. From PRB-2026.2-01. | Benjamin Patel | Minh Price | 2026-06-02 15:44 | 2026-08-11 17:50 | Done | Major | VM email 7 Aug | BP 6 Aug: rename list attached to the script, 8 to shift. MM to find the duplicates while I'm out. \| MM 10 Aug: went through everything with the same codon, p. name and class, skipping the ones with a question mark in the p. name. 5 pairs, sent to Minh. \| MP 11 Aug: all in, 5 merged, reports moved … |
| DB-213 | Request | API access for Narragansett | They would like to pull rather than get a CSV. | Doris Henry |   | 2026-07-07 11:15 |   | Open |   |   | MP 9 Jul: not this year. |
| DB-214 | Data | Brackets round predicted protein names | HGVS wants p.(Glu7Val) when the protein change is predicted from DNA. Ours have no brackets. | Benjamin Patel | Minh Price | 2026-07-07 13:02 | 2026-07-09 16:10 | Done | Minor | n/a, formatting only | MP 9 Jul: 151 rows. |
| DB-215 | Structure | Index on position | Position search in the web form is slow. | Madison Murray | Minh Price | 2026-07-13 09:48 | 2026-07-30 12:30 | Done | Minor |   | MP 30 Jul: added. |
| DB-216 | Data | Accents in six common names | Köln, Zürich, Malmö, Borås, Créteil, San José. | Doris Henry | Benjamin Patel | 2026-07-15 10:05 | 2026-07-16 14:20 | Done | Minor |   | BP 16 Jul: done in the form. |
| DB-217 | Data | IVS1 splice donor alleles should be b0 | IVS1-1 and IVS1-2 are still b+ from the old Access import. Changes at either position abolish normal splicing, so they are b0. From PRB-2026.2-02. | Benjamin Patel | Minh Price | 2026-06-18 16:26 | 2026-07-21 18:15 | Done | Major | VM 20 Jul: approved for positions 1 and 2 of the intron only | MP 21 Jul: done, 9 rows. |
| DB-218 | Data | Show Hb S as "Sickle hemoglobin (Hb S)" | Client suggestion. | Doris Henry |   | 2026-07-17 09:30 | 2026-07-22 11:00 | Won't do |   |   | BP: would break the lookup for everyone else. |
| DB-219 | Request | Hold the Hb Lepore fusions | No good way to write these in the current table. | Benjamin Patel |   | 2026-07-20 12:10 |   | Open |   |   | BP: after the LIMS upgrade. |
| DB-220 | Data | Hb J-Baltimore to read "Hb J-Baltimore (J-Trinidad)" | Blackstone look it up under the other name. | Doris Henry | Benjamin Patel | 2026-07-21 15:33 | 2026-08-24 10:41 | Done | Minor |   | BP 24 Aug: done. |
| DB-221 | Data | URGENT IVS1-6 printing as b0 | C-118 rang about R26-0601. Report says b0 for IVS1-6 (T&gt;C), they expected b+, and so do I. | Doris Henry | Minh Price | 2026-08-03 08:47 | 2026-08-04 11:40 | Done | Major | VM 5 Aug: approved after the fact, emergency | MP 3 Aug: set back to b+. \| BP 4 Aug: corrected report R26-0616 sent to C-118. Closing. |
| DB-222 | Data | Add 14 citations | List from the July journal club. | Benjamin Patel | Minh Price | 2026-07-28 09:12 | 2026-07-30 12:33 | Done | Minor |   | MP 30 Jul: 14 in. |
| DB-223 | Data | Load the Narragansett alleles | 11 alleles in Tiffany's sheet. | Doris Henry | Madison Murray | 2026-08-06 14:57 | 2026-08-19 15:26 | Done | Major | VM email 7 Aug | MM 19 Aug: 11 loaded, no errors. |
| DB-224 | Request | Dark mode for the web form |   | Madison Murray |   | 2026-08-13 16:40 |   | Open |   |   |   |
| DB-226 | Data | Typo in Hb E protein name | Dr's office at C-126 says our report has Hb E as Glu27Lys and it should be Glu26Lys. They are right, every textbook has 26. | Doris Henry | Madison Murray | 2026-08-26 11:20 | 2026-08-26 14:12 | Done | Minor |   | MM 26 Aug: typo fixed in the form just now. |
| DB-227 | Release | 2026.3 export and paperwork |   | Julie Fox | Julie Fox | 2026-09-08 09:00 |   | In progress |   |   | JF 11 Sep: dump taken 18:00. Export goes out 16 Sep. |
