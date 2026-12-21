# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-05-08\_Consortium\_order.eml

[Open the file](inputs/2026-05-08_Consortium_order.eml) · email, 1 KB

```
From: Beatriz Hussain <b.hussain@midatlanticpenguins.org>
To: Guadalupe Whitfield <guadalupe.whitfield@lemonhillgenetics.com>
Cc: Yolanda Abebe <y.abebe@midatlanticpenguins.org>
Date: Fri, 08 May 2026 09:41:30 -0400
Subject: 2026 genetic summary for the breeding plan (PO MAPC-2026-031)

Dear Guadalupe,

Please go ahead with this year's summary under PO MAPC-2026-031. We need
it by Friday 29 May. The planning meeting is the following Tuesday.

1. Sires for the five chicks still open: AP0429, AP0441, AP0450, AP0455
   and AP0468. Only the ones you can call at 95%.
2. F and mean kinship for every living bird, with those sires entered in
   the studbook first.
3. Gene diversity for the living population.
4. The 20 living birds with the lowest mean kinship. If there is a tie
   for 20th place, list them all. These get first call on nest space, so
   this is the page everyone turns to.

Gary Boyd will send the studbook export on Monday. A few old records have
gaps. We have looked and there is nothing more to find.

Regards,
Beatriz

Beatriz Hussain
Population Coordinator
Mid-Atlantic Penguin Breeding Consortium
```

## 2026-05-15\_SireLine\_rc2\_thread.eml

[Open the file](inputs/2026-05-15_SireLine_rc2_thread.eml) · email, 2 KB

```
From: Steven Goldberg <steven.goldberg@lemonhillgenetics.com>
To: Guadalupe Whitfield <guadalupe.whitfield@lemonhillgenetics.com>
Cc: Anita Hart <anita.hart@lemonhillgenetics.com>
Date: Fri, 15 May 2026 16:22:08 -0400
Subject: Re: SireLine 3.0.0rc2 ready for you

Guadalupe,

Had ten minutes, so I ran kin on the 11 May studbook export with both.

  2.4.1   living 139   GD 0.9680
  rc2     living 139   GD 0.967851

Well inside our 0.002. Kin looks clean to me. Somebody should look at
assign properly. Some of the calls change and I have not chased why.

Steven

On Tue, 12 May 2026 at 10:05, Keith Weber <keith.weber@tinicumsci.com> wrote:
> Guadalupe, Steven,
>
> rc2 is attached with the change log and the new guide. You have been
> asking for sex-linked loci since 2023 and they are in. Your rev C panel
> already has the two Z loci flagged, so it should just run.
>
> assign numbers will not match 2.4.1. That is the trio term (#188) and
> I would expect a few calls to move because of it.
>
> I tag 3.0.0 on Friday 22 May and it goes to all 31 sites that day. If
> I have your comments by noon on Thursday 21 May I can act on them. After
> that it is 3.0.1, probably August.
>
> What helps me most: what would you hold the release for, what can wait,
> and something small I can run for each. There are two of us here, so
> please put them in the order you would fix them.
>
> Keith
>
> Keith Weber
> Tinicum Scientific Software
> Essington, PA
```

## CHANGELOG\_3.0.0rc2.txt

[Open the file](inputs/CHANGELOG_3.0.0rc2.txt) · text, 2 KB

```
SireLine change log
Tinicum Scientific Software, Essington PA
======================================================================

3.0.0rc2                                                    2026-05-12
----------------------------------------------------------------------
Second release candidate. Feature complete. 3.0.0 final will be this
build plus whatever comes back from the pilot sites.

General
  - Input code rewritten. One CSV reader and one genotype reader now
    serve all three commands.
  - Panel files written for 2.x load without changes.
  - Scores, deltas and kinships are written to 4 or 6 decimals
    (were 2 or 4).

assign
  - Trio likelihood now includes the term for a mistyped known parent,
    which 2.x left out. LODs and deltas move by a few percent. (#188)
  - Sex-linked loci are scored. 2.x skipped them. Set "sex_linked" on
    the locus and "sex_system" to XY or ZW in the panel file. (#141)
  - Critical deltas are simulated separately for each combination of
    candidate count, role, known parent and chick sex. (#190)
  - A new random number path in the simulator means critical deltas
    will not match 2.x to the last digit.

kin
  - Recursive kinship replaced by the tabular method. About 3 to 4
    times faster on a 1,000-animal pedigree. (#176)
  - Self-kinship is now 0.5 * (1 + F). 2.x used 0.5 for every animal.
    (#179)
  - Output rows are in hatch order (were in file order).

freq
  - HE is the unbiased estimate (Nei 1978). Small samples will read
    slightly higher than in 2.x. (#183)

3.0.0rc1                                                    2026-03-30
----------------------------------------------------------------------
  - First candidate. Withdrawn 2026-04-02: crashed when a bird had no
    typed locus at all. Fixed in rc2. (#194)
  - Dropped support for Python 3.7.

2.4.1                                                       2025-06-17
----------------------------------------------------------------------
  - assign: --detail writes a row for every candidate, not just the
    top three. (#162)
  - kin: UNK accepted as a parent code. (#158)

2.4.0                                                       2024-11-05
----------------------------------------------------------------------
  - assign: "active": false in a panel file switches a locus off.
  - kin: summary line reports founders.

2.3.2                                                       2023-09-19
----------------------------------------------------------------------
  - freq: typo in header fixed.
```

## QP-07\_software\_acceptance\_rev4.docx

[Open the file](inputs/QP-07_software_acceptance_rev4.docx) · Word document, 37 KB

#### QP-07 Acceptance of analysis software

Lemon Hill Conservation Genetics LLC, Philadelphia PA  
Revision 4, 9 February 2026. Owner: Steven Goldberg. Approved: Guadalupe Whitfield

##### 1. When this applies

1.1 Any new program, or any new version of a program, whose output goes into a client report. It also applies to release candidates we try for a developer.

##### 2. Testing

2.1 Run the candidate and the version in use on the same files, with the settings we use for client work.

2.2 Every difference outside the limits in section 3 is traced to its cause. Count the items each cause affects.

2.3 Agreement between two versions is not proof that either is right. For each command, check results against a reference worked independently of both.

2.4 The known-parentage cases in the parentage register are the standing test set for assignment.

##### 3. Limits

| Output                            | Limit                                                                                        |
|-----------------------------------|----------------------------------------------------------------------------------------------|
| Assignment, known-parentage cases | No wrong parent at 95%. No true parent lost (call of none) when it is on the candidate list. |
| F and MK, each living bird        | Within 0.001 of the reference                                                                |
| GD                                | Within 0.002 of the reference                                                                |
| HE, each locus                    | Within 0.002 of the reference                                                                |

##### 4. Grading problems

S1: gives a wrong result that would reach a client, with no error or warning.

S2: gives a wrong result that is small or is flagged on screen, or stops a job that has no way round.

S3: inconvenience with an easy way round, or an error in documents.

S4: cosmetic, or a suggestion.

##### 5. Decision

5.1 For each command the decision is one of: accept, accept with stated restrictions, or reject. Restrictions are written so that someone else in the lab could follow them.

5.2 A restriction counts only if it has been tested. Run the job with the restriction in place and show that it meets section 3.

5.3 We do not edit a vendor's code for client work. Changes to our own input files and settings are allowed. Keep the original and log what was changed.

##### 6. Reports to developers

6.1 One entry per problem, with the version, the command, the smallest input that shows it (12 rows or fewer in any table), the result expected and why, the result obtained and the grade. If the cause is known, say where it is and what would fix it.

6.2 Client studbooks, genotypes and animal IDs stay in the lab. Anything that goes to a developer uses made-up animals.

6.3 Changes that are correct are reported as confirmed, so that the developer does not undo them.

##### 7. Parentage calls in client reports

7.1 A 95% call is reported as assigned and is entered in the studbook. An 80% call or a call of none is reported as unresolved.

7.2 If a report already sent out is found to be wrong, tell the director the same day, with the case number, the bird and what should replace it.

## SDEM\_genotypes.csv

[Open the file](inputs/SDEM_genotypes.csv) · CSV table, 16 KB

| ID | SEX | Sde-03 | Sde-07 | Sde-12 | Sde-18 | Sde-21 | PNN-04 | PNN-09 | PNN-15 | PNN-22 | Emp-06 | Sde-Z1 | PNN-Z5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AP0162 | M | 158/158 | 174/178 | 122/126 | 282/282 | 204/204 | 0/0 | 138/138 | 120/126 | 116/120 | 104/108 | 198/200 | 242/242 |
| AP0170 | M | 168/168 | 178/184 | 126/128 | 282/288 | 204/208 | 230/232 | 136/148 | 124/126 | 116/116 | 104/104 | 200/200 | 248/250 |
| AP0172 | M | 156/172 | 174/178 | 126/126 | 288/298 | 200/200 | 230/232 | 136/136 | 124/126 | 116/116 | 104/108 | 200/208 | 242/244 |
| AP0174 | F | 158/160 | 174/178 | 124/124 | 282/288 | 200/204 | 232/232 | 138/146 | 120/124 | 114/124 | 104/104 | 200/200 | 242/242 |
| AP0175 | F | 158/168 | 178/178 | 124/126 | 290/298 | 204/208 | 232/232 | 142/146 | 120/126 | 112/114 | 104/108 | 0/0 | 0/0 |
| AP0176 | M | 156/160 | 174/174 | 126/126 | 282/294 | 204/208 | 228/230 | 146/148 | 124/124 | 116/124 | 104/104 | 200/208 | 242/242 |
| AP0178 | F | 168/168 | 178/184 | 126/128 | 284/288 | 0/0 | 220/230 | 136/148 | 126/126 | 116/116 | 104/104 | 200/200 | 242/242 |
| AP0183 | M | 158/160 | 174/176 | 124/124 | 282/298 | 204/208 | 228/230 | 138/146 | 120/124 | 114/114 | 104/104 | 200/208 | 246/250 |
| AP0186 | F | 168/172 | 178/178 | 126/126 | 290/294 | 204/208 | 226/228 | 142/144 | 120/120 | 114/120 | 104/104 | 200/200 | 242/242 |
| AP0188 | M | 158/160 | 174/178 | 122/126 | 288/290 | 208/208 | 226/226 | 136/144 | 120/120 | 112/116 | 104/104 | 200/200 | 244/246 |
| AP0192 | M | 160/160 | 174/174 | 122/126 | 282/282 | 204/208 | 220/228 | 146/148 | 124/124 | 116/120 | 104/104 | 0/0 | 242/242 |
| AP0193 | M | 160/160 | 184/186 | 122/128 | 282/282 | 204/204 | 226/232 | 138/146 | 124/124 | 112/114 | 100/104 | 198/200 | 242/246 |
| AP0194 | M | 0/0 | 184/186 | 122/122 | 282/282 | 204/204 | 226/228 | 138/146 | 124/124 | 114/114 | 100/112 | 198/200 | 242/246 |
| AP0197 | M | 158/158 | 178/178 | 126/128 | 282/282 | 204/204 | 220/230 | 136/138 | 120/124 | 112/116 | 104/108 | 198/200 | 242/242 |
| AP0199 | F | 168/168 | 178/178 | 126/128 | 282/288 | 204/208 | 230/232 | 136/148 | 126/126 | 116/116 | 104/104 | 200/200 | 242/242 |
| AP0200 | M | 160/172 | 174/178 | 122/122 | 282/282 | 200/200 | 226/232 | 138/144 | 120/126 | 116/116 | 104/112 | 200/200 | 242/242 |
| AP0203 | F | 156/168 | 174/176 | 122/126 | 294/298 | 204/208 | 228/230 | 136/144 | 120/126 | 124/124 | 104/104 | 200/200 | 242/242 |
| AP0204 | F | 160/172 | 174/176 | 122/126 | 290/294 | 0/0 | 228/228 | 136/146 | 120/124 | 114/124 | 104/104 | 200/200 | 244/244 |
| AP0205 | F | 160/172 | 178/184 | 126/126 | 280/288 | 0/0 | 230/232 | 136/148 | 124/124 | 116/124 | 0/0 | 198/198 | 248/248 |
| AP0207 | F | 160/160 | 174/178 | 126/126 | 290/290 | 200/202 | 230/230 | 136/138 | 120/124 | 112/124 | 104/108 | 200/200 | 246/246 |
| AP0208 | M | 158/168 | 178/178 | 122/126 | 290/290 | 208/208 | 226/226 | 142/144 | 120/120 | 112/114 | 104/104 | 200/200 | 244/246 |
| AP0209 | M | 160/168 | 178/178 | 122/126 | 290/298 | 202/204 | 230/230 | 136/138 | 120/124 | 112/124 | 104/108 | 200/200 | 242/246 |
| AP0210 | F | 160/172 | 178/178 | 124/126 | 282/288 | 200/200 | 230/232 | 136/136 | 124/126 | 114/116 | 104/104 | 208/208 | 244/244 |
| AP0212 | M | 0/0 | 174/178 | 124/126 | 288/298 | 200/208 | 0/0 | 136/144 | 124/124 | 114/116 | 104/104 | 200/200 | 242/244 |
| AP0213 | F | 156/168 | 174/174 | 126/126 | 282/282 | 200/204 | 228/232 | 136/146 | 124/124 | 114/116 | 104/104 | 200/200 | 242/242 |
| AP0220 | M | 160/160 | 174/174 | 122/126 | 282/294 | 204/208 | 220/220 | 146/148 | 0/0 | 120/124 | 0/0 | 200/208 | 242/246 |
| AP0221 | M | 158/160 | 174/174 | 122/126 | 282/294 | 0/0 | 220/220 | 146/148 | 124/124 | 120/124 | 104/104 | 200/208 | 242/242 |
| AP0222 | F | 0/0 | 174/178 | 126/126 | 282/282 | 202/204 | 230/232 | 138/138 | 120/126 | 0/0 | 100/108 | 198/198 | 242/242 |
| AP0223 | M | 172/0 | 174/178 | 0/0 | 288/298 | 0/0 | 232/232 | 144/148 | 124/126 | 114/116 | 104/104 | 200/200 | 242/244 |
| AP0225 | F | 156/160 | 178/178 | 124/126 | 282/288 | 200/208 | 232/232 | 136/144 | 124/124 | 114/116 | 104/108 | 208/208 | 244/244 |
| AP0230 | M | 158/160 | 174/178 | 126/126 | 290/290 | 204/204 | 0/0 | 0/0 | 120/120 | 112/114 | 104/104 | 200/200 | 242/246 |
| AP0232 | F | 156/158 | 174/174 | 122/126 | 0/0 | 202/208 | 220/220 | 146/148 | 124/124 | 116/120 | 104/104 | 200/200 | 242/242 |
| AP0234 | M | 0/0 | 174/174 | 122/126 | 282/282 | 204/208 | 220/230 | 146/148 | 124/124 | 116/124 | 104/104 | 200/208 | 242/242 |
| AP0237 | F | 158/158 | 178/178 | 122/124 | 288/298 | 208/208 | 226/232 | 144/146 | 120/126 | 112/112 | 104/104 | 200/200 | 246/246 |
| AP0244 | F | 156/168 | 174/186 | 126/126 | 282/298 | 204/204 | 228/232 | 136/146 | 124/124 | 112/116 | 104/112 | 200/200 | 242/242 |
| AP0246 | M | 158/168 | 174/174 | 122/126 | 282/298 | 204/204 | 228/230 | 146/148 | 124/124 | 116/116 | 104/104 | 200/200 | 242/246 |
| AP0248 | F | 158/168 | 178/178 | 124/126 | 290/298 | 200/204 | 232/232 | 136/146 | 120/126 | 112/124 | 104/104 | 208/208 | 244/244 |
| AP0249 | F | 156/168 | 184/186 | 122/126 | 290/298 | 204/208 | 228/230 | 136/146 | 120/124 | 116/116 | 104/104 | 202/202 | 242/242 |
| AP0250 | F | 158/160 | 174/174 | 124/124 | 282/282 | 204/208 | 230/232 | 138/146 | 120/124 | 116/124 | 104/104 | 200/200 | 246/246 |
| AP0251 | M | 168/172 | 178/178 | 126/126 | 290/290 | 208/208 | 226/226 | 142/144 | 120/120 | 114/114 | 104/104 | 200/200 | 242/244 |
| AP0252 | F | 168/168 | 178/178 | 126/126 | 290/294 | 0/0 | 226/226 | 144/144 | 120/120 | 114/120 | 104/104 | 200/200 | 246/246 |
| AP0255 | M | 160/160 | 176/178 | 122/126 | 290/294 | 204/204 | 228/230 | 138/146 | 120/124 | 112/124 | 104/104 | 200/200 | 244/246 |
| AP0257 | F | 168/172 | 176/178 | 126/126 | 294/298 | 204/208 | 228/230 | 136/146 | 120/124 | 124/124 | 0/0 | 200/200 | 242/242 |
| AP0260 | F | 156/160 | 174/178 | 126/126 | 290/294 | 200/200 | 220/220 | 136/148 | 120/124 | 112/124 | 104/108 | 200/200 | 242/242 |
| AP0263 | M | 158/160 | 178/178 | 126/126 | 288/298 | 208/208 | 226/232 | 144/146 | 120/126 | 112/112 | 104/108 | 200/208 | 244/244 |
| AP0265 | F | 158/160 | 174/178 | 124/126 | 290/290 | 204/208 | 226/232 | 136/142 | 120/126 | 112/112 | 104/104 | 200/200 | 246/246 |
| AP0267 | M | 160/168 | 174/178 | 128/128 | 282/284 | 204/208 | 220/220 | 136/146 | 124/126 | 116/120 | 104/104 | 200/208 | 242/242 |
| AP0269 | M | 168/168 | 178/178 | 126/128 | 288/288 | 204/208 | 232/232 | 136/136 | 124/126 | 116/116 | 104/104 | 200/200 | 242/248 |
| AP0271 | F | 156/160 | 174/174 | 126/126 | 282/290 | 202/204 | 228/230 | 138/146 | 120/124 | 112/116 | 104/108 | 208/208 | 242/242 |
| AP0272 | F | 158/160 | 178/178 | 126/126 | 0/0 | 200/204 | 230/232 | 138/138 | 120/126 | 116/116 | 100/104 | 200/200 | 242/242 |
| AP0274 | F | 160/168 | 174/178 | 126/128 | 282/288 | 204/208 | 220/220 | 146/148 | 124/126 | 116/120 | 104/104 | 208/208 | 242/242 |
| AP0277 | F | 160/168 | 174/184 | 0/0 | 282/284 | 204/208 | 228/230 | 136/146 | 124/126 | 116/120 | 104/104 | 200/200 | 242/242 |
| AP0279 | M | 158/160 | 174/178 | 124/124 | 282/298 | 200/204 | 230/232 | 138/146 | 120/124 | 114/124 | 104/104 | 200/200 | 242/246 |
| AP0280 | F | 158/168 | 178/178 | 122/126 | 290/294 | 208/208 | 226/226 | 144/144 | 120/120 | 114/114 | 104/104 | 200/200 | 244/244 |
| AP0283 | M | 158/172 | 178/178 | 122/126 | 290/290 | 204/208 | 226/228 | 142/142 | 120/120 | 112/120 | 104/104 | 200/200 | 242/246 |
| AP0286 | M | 160/172 | 178/178 | 122/126 | 280/282 | 200/204 | 226/230 | 144/148 | 124/126 | 116/116 | 112/112 | 198/200 | 242/248 |
| AP0287 | M | 158/160 | 178/186 | 122/126 | 282/298 | 204/204 | 226/232 | 146/146 | 120/124 | 112/114 | 100/104 | 200/208 | 242/246 |
| AP0290 | M | 158/160 | 174/178 | 126/128 | 282/282 | 202/204 | 230/232 | 138/138 | 124/126 | 116/116 | 108/112 | 200/200 | 242/248 |
| AP0291 | F | 158/160 | 178/178 | 126/128 | 282/282 | 202/204 | 226/230 | 138/138 | 120/126 | 116/120 | 100/104 | 198/198 | 242/242 |

… (101 more rows in the original file)

## SireLine\_3.0\_User\_Guide.pdf

[Open the file](inputs/SireLine_3.0_User_Guide.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
SireLine 3.0 User Guide, rc2
Page 1
SireLine 3.0 User Guide
Release candidate 2, May 2026. Tinicum Scientific Software, Essington PA
1. What SireLine does
SireLine is a command-line program for small managed populations. It has three commands. freq
summarizes a marker panel. assign finds the most likely sire or dam for a chick or cub from
microsatellite genotypes. kin works out inbreeding and mean kinship from a pedigree.
It is one Python file and needs nothing beyond Python 3.8.
python sireline.py freq   GENOTYPES PANEL [--out FILE]
python sireline.py assign GENOTYPES CASES PANEL [--out FILE] [--detail FILE]
python sireline.py kin    PEDIGREE [--out FILE]
Notes and summary lines go to the screen (stderr). Tables go to --out, or to the screen if --out is not
given.
2. Input files
All tables are CSV with one header row. Header case does not matter. Extra columns are ignored.
2.1 Genotypes
Columns ID, SEX (M or F) and one column per locus. A genotype is two allele sizes in base pairs with a
slash, for example 184/190. Either order is accepted. A homozygote is written 184/184. At a sex-linked
locus the sex with one copy is written as a homozygote, as it comes off the genotyping software.
A missing genotype is blank or 0/0. A genotype in which only one allele could be read, such as 184/0, is
incomplete and is treated as missing.
Allele frequencies are taken from all typed animals in the file.
2.2 Cases
Column
Meaning
CASE
Your case number
CHICK
ID of the offspring
ROLE
sire or dam: which parent is being looked for
KNOWN_PARENT
ID of the other parent if it is certain, otherwise blank
CANDIDATES
Candidate IDs separated by semicolons
2.3 Pedigree
Columns ID, SEX, SIRE, DAM, HATCH_DATE and STATUS (LIVING or DEAD). Rows may be in any
order. HATCH_DATE is year-month-day and may be blank.
A parent that is not known is blank or is written WILD, UNK or MULT (MULT is the usual studbook code
for a group in which more than one male had access). All four mean the same to SireLine: that parent is
taken to be unrelated to every other animal in the file. Any other parent ID without a row of its own is

--- page 2 of 3 ---
SireLine 3.0 User Guide, rc2
Page 2
added as a founder.
2.4 Panel file
JSON. Settings at the top, then a list of loci.
Setting
Default
Meaning
error_rate
none
Chance that a typed genotype is wrong
missing_rate
0
Chance that a genotype is missing. Used in simulation only
candidate_sampling_rate
1.0
Chance that the true parent is among the candidates listed. Used in
simulation only
simulations
2000
Simulated cases per critical delta
seed
1
Random number seed
sex_system
XY
XY or ZW. Males carry one copy of a sex-linked locus under XY,
females under ZW
loci: name
none
Must match the genotype column
loci: sex_linked
false
true for a locus on the X or Z chromosome
loci: active
true
false leaves the locus out of every calculation
3. assign
3.1 LOD
For each candidate SireLine compares two hypotheses: the candidate is the parent, or the candidate is
unrelated to the chick. The LOD is the natural log of the likelihood ratio, summed over loci typed in both
chick and candidate. Where a known parent is given, both hypotheses take that parent as true. A
known parent with no genotype at a locus is left out at that locus.
Genotyping error follows the replacement model used by Kalinowski, Taper and Marshall (2007). Each
genotype in the comparison is independently mistyped with probability error_rate. A mistyped genotype
is a random draw from the population at Hardy-Weinberg proportions and says nothing about the
animal it came from.
3.2 Delta and confidence
Delta is the LOD of the best candidate less the LOD of the second. If the second LOD is below zero it is
taken as zero. If no candidate has a LOD above zero no parent is named.
Critical deltas are found by simulation. SireLine builds parents from the allele frequencies, makes a
chick, adds typing errors and missing data, and scores the true parent (when sampled) against
unrelated candidates. The 95% critical delta is the smallest at which 95% of simulated assignments at
or above it name the true parent. The 80% value is found the same way.
3.3 Output
Column
Meaning
BEST, LOD
Top candidate and its LOD
MISMATCH
Loci at which chick and parents cannot be reconciled without a typing error

--- page 3 of 3 ---
SireLine 3.0 User Guide, rc2
Page 3
Column
Meaning
LOCI
Loci compared
DELTA, CRIT95, CRIT80
Delta and the critical values for this kind of case
CALL
95%, 80% or none
4. kin
The inbreeding coefficient F of an animal is the kinship of its parents. The kinship of an animal with
itself is 0.5 × (1 + F). Mean kinship (MK) is the average kinship of an animal with every living animal,
itself included. Gene diversity (GD) is 1 less the average MK of the living animals. Founders are
unrelated and not inbred.
Output has one row per animal with F and MK. The summary line gives the number of animals, living
animals and founders, the average MK and GD.
5. freq
Output has one row per active locus: animals typed (N), number of alleles (K), observed heterozygosity
(HO) and expected heterozygosity (HE). HE uses the small-sample correction of Nei (1978). At a
sex-linked locus HO is for the two-copy sex only.
6. Reporting a problem
Send the version, the command, the smallest input that shows the problem, what you expected and
what you got. Mail support@tinicumsci.com.
```

## panel\_SDEM12\_revC.json

[Open the file](inputs/panel_SDEM12_revC.json) · JSON data, 1 KB

```
{
  "panel": "SDEM-12",
  "revision": "C",
  "species": "Spheniscus demersus",
  "sex_system": "ZW",
  "error_rate": 0.01,
  "missing_rate": 0.03,
  "prop_sampled": 0.6,
  "simulations": 3000,
  "seed": 20417,
  "loci": [
    {"name": "Sde-03", "dye": "FAM", "sex_linked": false, "active": true},
    {"name": "Sde-07", "dye": "VIC", "sex_linked": false, "active": true},
    {"name": "Sde-12", "dye": "NED", "sex_linked": false, "active": true},
    {"name": "Sde-18", "dye": "PET", "sex_linked": false, "active": true},
    {"name": "Sde-21", "dye": "FAM", "sex_linked": false, "active": true},
    {"name": "PNN-04", "dye": "VIC", "sex_linked": false, "active": true},
    {"name": "PNN-09", "dye": "NED", "sex_linked": false, "active": true},
    {"name": "PNN-15", "dye": "PET", "sex_linked": false, "active": true},
    {"name": "PNN-22", "dye": "FAM", "sex_linked": false, "active": true},
    {"name": "Emp-06", "dye": "VIC", "sex_linked": false, "active": true},
    {"name": "Sde-Z1", "dye": "NED", "sex_linked": true, "active": true},
    {"name": "PNN-Z5", "dye": "PET", "sex_linked": true, "active": true}
  ]
}
```

## parentage\_cases.csv

[Open the file](inputs/parentage_cases.csv) · CSV table, 3 KB

| CASE,CHICK,ROLE,KNOWN\_PARENT,CANDIDATES |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| LH22-007,AP0336,dam,,AP0186 | AP0205 | AP0210 | AP0244 | AP0280 | AP0293 | AP0294 |   |
| LH22-010,AP0339,dam,,AP0203 | AP0210 | AP0225 | AP0260 | AP0265 | AP0294 |   |   |
| LH22-013,AP0335,sire,AP0174,AP0176 | AP0183 | AP0197 | AP0220 | AP0223 | AP0267 | AP0297 | AP0298 |
| LH22-016,AP0345,sire,AP0265,AP0221 | AP0246 | AP0263 | AP0283 | AP0286 |   |   |   |
| LH22-019,AP0340,dam,,AP0249 | AP0257 | AP0294 | AP0300 |   |   |   |   |
| LH22-022,AP0350,sire,AP0244,AP0193 | AP0223 | AP0246 | AP0279 | AP0287 | AP0290 | AP0312 | AP0313 |
| LH22-025,AP0357,sire,AP0260,AP0200 | AP0286 | AP0298 | AP0302 | AP0329 | AP0332 |   |   |
| LH22-028,AP0346,sire,AP0257,AP0200 | AP0208 | AP0255 | AP0314 | AP0315 |   |   |   |
| LH22-031,AP0367,dam,,AP0199 | AP0207 | AP0210 | AP0225 | AP0265 | AP0277 | AP0294 | AP0310 |
| LH22-034,AP0381,sire,AP0272,AP0194 | AP0251 | AP0269 | AP0298 | AP0309 |   |   |   |
| LH22-037,AP0368,sire,AP0257,AP0212 | AP0223 | AP0255 | AP0345 |   |   |   |   |
| LH22-040,AP0375,sire,AP0252,AP0162 | AP0200 | AP0209 | AP0221 | AP0251 | AP0267 | AP0287 | AP0314 |
| LH22-043,AP0395,sire,AP0303,AP0172 | AP0212 | AP0220 | AP0223 | AP0313 |   |   |   |
| LH22-046,AP0386,sire,AP0203,AP0208 | AP0230 | AP0234 | AP0255 | AP0263 | AP0298 | AP0309 | AP0332 |
| LH22-049,AP0384,dam,,AP0199 | AP0203 | AP0204 | AP0316 | AP0336 | AP0343 |   |   |
| LH22-052,AP0388,dam,,AP0186 | AP0203 | AP0225 | AP0232 | AP0250 | AP0277 | AP0303 |   |
| LH22-055,AP0401,sire,AP0260,AP0172 | AP0176 | AP0209 | AP0212 | AP0263 | AP0279 | AP0286 | AP0332 |
| LH22-058,AP0398,sire,AP0213,AP0208 | AP0209 | AP0212 | AP0223 | AP0302 | AP0351 | AP0354 |   |
| LH22-061,AP0400,dam,,AP0203 | AP0232 | AP0249 | AP0301 | AP0326 |   |   |   |
| LH22-064,AP0408,sire,AP0336,AP0246 | AP0269 | AP0315 | AP0351 | AP0375 |   |   |   |
| LH22-067,AP0406,sire,AP0321,AP0200 | AP0263 | AP0286 | AP0302 |   |   |   |   |
| LH22-070,AP0405,sire,AP0294,AP0192 | AP0193 | AP0194 | AP0197 | AP0209 | AP0279 |   |   |
| LH22-073,AP0410,sire,AP0336,AP0183 | AP0208 | AP0234 | AP0286 | AP0351 |   |   |   |
| LH23-007,AP0416,sire,AP0301,AP0220 | AP0221 | AP0234 | AP0246 | AP0388 |   |   |   |
| LH23-010,AP0418,sire,AP0303,AP0172 | AP0192 | AP0212 | AP0223 | AP0286 | AP0388 |   |   |
| LH23-013,AP0426,sire,AP0225,AP0200 | AP0223 | AP0312 | AP0367 |   |   |   |   |
| LH23-016,AP0419,dam,,AP0213 | AP0326 | AP0350 | AP0371 | AP0373 |   |   |   |
| LH23-019,AP0422,dam,,AP0326 | AP0371 | AP0373 |   |   |   |   |   |
| LH24-007,AP0429,sire,AP0301,AP0183 | AP0192 | AP0220 | AP0221 | AP0234 | AP0255 | AP0312 | AP0314 |
| LH24-010,AP0437,sire,AP0336,AP0234 | AP0255 | AP0309 | AP0351 | AP0354 | AP0391 | AP0397 |   |
| LH24-013,AP0434,sire,AP0321,AP0220 | AP0251 | AP0269 | AP0302 |   |   |   |   |
| LH24-016,AP0438,dam,,AP0175 | AP0210 | AP0225 | AP0343 |   |   |   |   |
| LH24-019,AP0432,sire,AP0300,AP0194 | AP0234 | AP0287 | AP0314 | AP0382 | AP0387 | AP0395 |   |
| LH24-022,AP0441,sire,AP0307,AP0221 | AP0314 | AP0386 | AP0387 | AP0398 |   |   |   |
| LH24-025,AP0433,sire,AP0321,AP0170 | AP0183 | AP0212 | AP0302 | AP0387 | AP0398 |   |   |
| LH25-007,AP0455,sire,AP0274,AP0345 | AP0362 | AP0377 | AP0384 | AP0386 |   |   |   |
| LH25-010,AP0448,sire,AP0303,AP0172 | AP0176 | AP0212 | AP0223 |   |   |   |   |
| LH25-013,AP0450,sire,AP0303,AP0209 | AP0212 | AP0251 | AP0314 | AP0351 | AP0362 | AP0377 | AP0391 |
| LH25-016,AP0453,dam,,AP0250 | AP0274 | AP0277 | AP0294 | AP0343 |   |   |   |
| LH25-019,AP0461,sire,AP0306,AP0200 | AP0269 | AP0313 | AP0367 | AP0398 |   |   |   |
| LH26-007,AP0468,sire,AP0373,AP0246 | AP0354 | AP0375 | AP0386 | AP0387 | AP0405 | AP0413 |   |
| LH26-010,AP0463,sire,AP0326,AP0212 | AP0263 | AP0297 | AP0382 |   |   |   |   |
| LH26-013,AP0464,sire,AP0326,AP0230 | AP0267 | AP0297 | AP0312 | AP0357 | AP0384 | AP0395 |   |

## parentage\_register.xlsx

[Open the file](inputs/parentage_register.xlsx) · Excel workbook, 10 KB

**Sheet: Register**

| Lemon Hill Conservation Genetics LLC: parentage register, SDEM-12 panel |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All calls SireLine 2.4.1, panel rev C. Cases scored before June 2025 were rescored in 2.4.1 on 2025-07-08 with no change of call. TYPE: C = client case, K = known-parentage case (not reported). |   |   |   |   |   |   |   |   |   |   |   |
| CASE | TYPE | CHICK | ROLE | KNOWN\_PARENT | BEST | LOD | DELTA | CALL | REPORTED\_AS | REPORT\_NO | DATE\_REPORTED |
| LH22-007 | K | AP0336 | dam |   | AP0210 | 3.76 | 3.76 | 95% |   |   |   |
| LH22-010 | C | AP0339 | dam |   | AP0210 | 7.1 | 7.1 | 95% | Assigned | PR-2022-03 | 2022-03-24 |
| LH22-013 | K | AP0335 | sire | AP0174 | AP0183 | 8.98 | 8.98 | 95% |   |   |   |
| LH22-016 | K | AP0345 | sire | AP0265 | AP0263 | 8.46 | 8.46 | 95% |   |   |   |
| LH22-019 | C | AP0340 | dam |   | AP0257 | 4.34 | 4.34 | 95% | Assigned | PR-2022-05 | 2022-04-15 |
| LH22-022 | C | AP0350 | sire | AP0244 | AP0246 | 6.99 | 6.99 | 95% | Assigned | PR-2022-07 | 2022-05-03 |
| LH22-025 | C | AP0357 | sire | AP0260 | AP0200 | 9.4 | 0.68 | 95% | Assigned | PR-2022-09 | 2022-05-18 |
| LH22-028 | C | AP0346 | sire | AP0257 | AP0255 | 5.74 | 5.74 | 95% | Assigned | PR-2022-11 | 2022-06-06 |
| LH22-031 | K | AP0367 | dam |   | AP0210 | 6.97 | 5.24 | 95% |   |   |   |
| LH22-034 | C | AP0381 | sire | AP0272 | AP0269 | 6.92 | 6.92 | 95% | Assigned | PR-2022-13 | 2022-06-09 |
| LH22-037 | K | AP0368 | sire | AP0257 | AP0255 | 6.66 | 6.66 | 95% |   |   |   |
| LH22-040 | K | AP0375 | sire | AP0252 | AP0251 | 11.4 | 11.4 | 95% |   |   |   |
| LH22-043 | K | AP0395 | sire | AP0303 | AP0212 | 5.23 | 1.78 | 95% |   |   |   |
| LH22-046 | K | AP0386 | sire | AP0203 | AP0230 | 5.16 | 0.81 | 80% |   |   |   |
| LH22-049 | C | AP0384 | dam |   | AP0203 | 4.26 | 4.26 | 95% | Assigned | PR-2022-15 | 2022-09-03 |
| LH22-052 | K | AP0388 | dam |   | AP0232 | 6.49 | 4.79 | 95% |   |   |   |
| LH22-055 | K | AP0401 | sire | AP0260 | AP0286 | 10.04 | 10.04 | 95% |   |   |   |
| LH22-058 | K | AP0398 | sire | AP0213 | AP0351 | 0.27 | 0.27 | 80% |   |   |   |
| LH22-061 | K | AP0400 | dam |   | AP0203 | 3.44 | 3.44 | 95% |   |   |   |
| LH22-064 | K | AP0408 | sire | AP0336 | AP0351 | 4.67 | 4.67 | 95% |   |   |   |
| LH22-067 | C | AP0406 | sire | AP0321 | AP0302 | 3.88 | 3.88 | 95% | Assigned | PR-2022-17 | 2022-11-12 |
| LH22-070 | K | AP0405 | sire | AP0294 | AP0194 | 8.67 | 8.67 | 95% |   |   |   |
| LH22-073 | K | AP0410 | sire | AP0336 | AP0351 | 9.68 | 9.68 | 95% |   |   |   |
| LH23-007 | K | AP0416 | sire | AP0301 | AP0221 | 8 | 0.21 | 80% |   |   |   |
| LH23-010 | K | AP0418 | sire | AP0303 | AP0212 | 4.67 | 4.67 | 95% |   |   |   |
| LH23-013 | K | AP0426 | sire | AP0225 | AP0223 | 3.67 | 3.67 | 95% |   |   |   |
| LH23-016 | K | AP0419 | dam |   | AP0326 | 3.1 | 3.1 | 95% |   |   |   |
| LH23-019 | K | AP0422 | dam |   | AP0326 | 3.96 | 3.96 | 95% |   |   |   |
| LH24-007 | C | AP0429 | sire | AP0301 |   |   |   |   | Open, PO MAPC-2026-031 |   |   |
| LH24-010 | K | AP0437 | sire | AP0336 | AP0351 | 4.91 | 4.91 | 95% |   |   |   |
| LH24-013 | K | AP0434 | sire | AP0321 | AP0302 | 6.08 | 6.08 | 95% |   |   |   |
| LH24-016 | K | AP0438 | dam |   | AP0225 | 8.63 | 8.16 | 95% |   |   |   |
| LH24-019 | K | AP0432 | sire | AP0300 | AP0314 | 0.54 | 0.54 | 80% |   |   |   |
| LH24-022 | C | AP0441 | sire | AP0307 |   |   |   |   | Open, PO MAPC-2026-031 |   |   |
| LH24-025 | K | AP0433 | sire | AP0321 | AP0302 | 6.05 | 6.05 | 95% |   |   |   |
| LH25-007 | C | AP0455 | sire | AP0274 |   |   |   |   | Open, PO MAPC-2026-031 |   |   |
| LH25-010 | K | AP0448 | sire | AP0303 | AP0212 | 2.17 | 2.17 | 95% |   |   |   |
| LH25-013 | C | AP0450 | sire | AP0303 |   |   |   |   | Open, PO MAPC-2026-031 |   |   |
| LH25-016 | K | AP0453 | dam |   | AP0277 | 7.3 | 7.14 | 95% |   |   |   |
| LH25-019 | K | AP0461 | sire | AP0306 | AP0313 | 7.45 | 7.45 | 95% |   |   |   |
| LH26-007 | C | AP0468 | sire | AP0373 |   |   |   |   | Open, PO MAPC-2026-031 |   |   |
| LH26-010 | K | AP0463 | sire | AP0326 | AP0297 | 8.44 | 8.44 | 95% |   |   |   |
| LH26-013 | K | AP0464 | sire | AP0326 | AP0297 | 8.72 | 8.72 | 95% |   |   |   |

**Sheet: Known parentage**

| CASE | CHICK | ROLE | TRUE\_PARENT | ON\_CANDIDATE\_LIST | HOW\_KNOWN |
|---|---|---|---|---|---|
| LH22-007 | AP0336 | dam | AP0210 | Y | Pair housed alone, egg to fledge |
| LH22-013 | AP0335 | sire | AP0183 | Y | Pair housed alone, egg to fledge |
| LH22-016 | AP0345 | sire | AP0263 | Y | Pair housed alone, egg to fledge |
| LH22-031 | AP0367 | dam | AP0210 | Y | Pair housed alone, egg to fledge |
| LH22-037 | AP0368 | sire | AP0255 | Y | Pair housed alone, egg to fledge |
| LH22-040 | AP0375 | sire | AP0251 | Y | Pair housed alone, egg to fledge |
| LH22-043 | AP0395 | sire | AP0212 | Y | Pair housed alone, egg to fledge |
| LH22-046 | AP0386 | sire | AP0230 | Y | Pair housed alone, egg to fledge |
| LH22-052 | AP0388 | dam | AP0232 | Y | Pair housed alone, egg to fledge |
| LH22-055 | AP0401 | sire | AP0286 | Y | Pair housed alone, egg to fledge |
| LH22-058 | AP0398 | sire | AP0228 | N | Pair housed alone, egg to fledge. True sire left off the list on purpose |
| LH22-061 | AP0400 | dam | AP0203 | Y | Pair housed alone, egg to fledge |
| LH22-064 | AP0408 | sire | AP0351 | Y | Pair housed alone, egg to fledge |
| LH22-070 | AP0405 | sire | AP0194 | Y | Pair housed alone, egg to fledge |
| LH22-073 | AP0410 | sire | AP0351 | Y | Pair housed alone, egg to fledge |
| LH23-007 | AP0416 | sire | AP0221 | Y | Pair housed alone, egg to fledge |
| LH23-010 | AP0418 | sire | AP0212 | Y | Pair housed alone, egg to fledge |
| LH23-013 | AP0426 | sire | AP0223 | Y | Pair housed alone, egg to fledge |
| LH23-016 | AP0419 | dam | AP0326 | Y | Pair housed alone, egg to fledge |
| LH23-019 | AP0422 | dam | AP0326 | Y | Pair housed alone, egg to fledge |
| LH24-010 | AP0437 | sire | AP0351 | Y | Pair housed alone, egg to fledge |
| LH24-013 | AP0434 | sire | AP0302 | Y | Pair housed alone, egg to fledge |
| LH24-016 | AP0438 | dam | AP0225 | Y | Pair housed alone, egg to fledge |
| LH24-019 | AP0432 | sire | AP0298 | N | Pair housed alone, egg to fledge. True sire left off the list on purpose |
| LH24-025 | AP0433 | sire | AP0302 | Y | Pair housed alone, egg to fledge |
| LH25-010 | AP0448 | sire | AP0212 | Y | Pair housed alone, egg to fledge |
| LH25-016 | AP0453 | dam | AP0277 | Y | Pair housed alone, egg to fledge |
| LH25-019 | AP0461 | sire | AP0313 | Y | Pair housed alone, egg to fledge |
| LH26-010 | AP0463 | sire | AP0297 | Y | Pair housed alone, egg to fledge |
| LH26-013 | AP0464 | sire | AP0297 | Y | Pair housed alone, egg to fledge |

## sireline\_2.4.1.py

[Open the file](inputs/sireline_2.4.1.py) · Python code, 10 KB

```
#!/usr/bin/env python3
"""SireLine 2.4.1 - parentage and pedigree kinship for managed populations.

Single-file distribution. Standard library only, Python 3.8 or later.
(c) 2019-2025 Tinicum Scientific Software, Essington PA
"""
import argparse
import csv
import json
import math
import random
import sys

__version__ = "2.4.1"

MISSING_PARENT = ("", "WILD", "UNK")


# ---------------------------------------------------------------- input

def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return [{k.strip().upper(): (v or "").strip() for k, v in row.items()}
                for row in csv.DictReader(fh)]


def read_panel(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def parse_genotype(text):
    if not text or "/" not in text:
        return None
    a, b = text.split("/")
    if a == "0" or b == "0":
        return None
    return tuple(sorted((int(a), int(b))))


def load_genotypes(path, loci):
    birds = {}
    for row in read_csv(path):
        birds[row["ID"]] = {
            "sex": row["SEX"],
            "g": {l: parse_genotype(row.get(l.upper(), "")) for l in loci},
        }
    return birds


# ---------------------------------------------------------------- freq

def allele_freqs(birds, locus):
    counts = {}
    n = 0
    for b in birds.values():
        g = b["g"][locus]
        if g is None:
            continue
        n += 1
        for a in g:
            counts[a] = counts.get(a, 0) + 1
    return {a: c / (2.0 * n) for a, c in counts.items()} if n else {}, n


def cmd_freq(args):
    panel = read_panel(args.panel)
    loci = [l["name"] for l in panel["loci"] if l.get("active", True)]
    birds = load_genotypes(args.genotypes, loci)
    w = csv.writer(args.out)
    w.writerow(["LOCUS", "N", "K", "HO", "HE"])
    for l in loci:
        p, n = allele_freqs(birds, l)
        het = sum(1 for b in birds.values() if b["g"][l] and b["g"][l][0] != b["g"][l][1])
        he = 1.0 - sum(x * x for x in p.values())
        w.writerow([l, n, len(p), "%.4f" % (het / n if n else 0), "%.4f" % he])


# ---------------------------------------------------------------- assign

def prob_random(o, p):
    a, b = o
    return p[a] ** 2 if a == b else 2 * p[a] * p[b]


def share(a, parent):
    return (parent[0] == a) * 0.5 + (parent[1] == a) * 0.5


def prob_one(o, parent, p):
    a, b = o
    if a == b:
        return share(a, parent) * p[a]
    return share(a, parent) * p[b] + share(b, parent) * p[a]


def prob_two(o, m, c):
    a, b = o
    if a == b:
        return share(a, m) * share(a, c)
    return share(a, m) * share(b, c) + share(b, m) * share(a, c)


def locus_lr(o, known, cand, p, e):
    po = prob_random(o, p)
    k = 1.0 - e
    if known is None:
        return k * k * prob_one(o, cand, p) / po + (1 - k * k)
    tm = prob_one(o, known, p)
    rest = 3 * e * e * k + e ** 3
    num = k ** 3 * prob_two(o, known, cand) + e * k * k * (tm + 2 * po) + rest * po
    den = k ** 3 * tm + e * k * k * (tm + 2 * po) + rest * po
    return num / den


def lod(o, known, cand, freqs, e):
    total, mism, typed = 0.0, 0, 0
    for l, p in freqs.items():
        go, gc = o[l], cand[l]
        if go is None or gc is None:
            continue
        gk = known[l] if known else None
        typed += 1
        ok = prob_two(go, gk, gc) if gk else prob_one(go, gc, p)
        if ok == 0:
            mism += 1
        total += math.log(locus_lr(go, gk, gc, p, e))
    return total, mism, typed


def best_and_delta(scores):
    ranked = sorted(scores, key=lambda s: -s[1])
    if not ranked or ranked[0][1] <= 0:
        return None, 0.0
    second = ranked[1][1] if len(ranked) > 1 else 0.0
    return ranked[0][0], ranked[0][1] - max(second, 0.0)


def draw(p, rng):
    u, c = rng.random(), 0.0
    for a, x in p.items():
        c += x
        if u <= c:
            return a
    return a


def critical_delta(freqs, ncand, has_known, panel):
    rng = random.Random(panel.get("seed", 1))
    e = panel["error_rate"]
    prop = panel.get("prop_sampled", 1.0)
    miss = panel.get("missing_rate", 0.0)

    def person():
        return {l: tuple(sorted((draw(p, rng), draw(p, rng)))) for l, p in freqs.items()}

    def observe(g):
        out = {}
        for l, p in freqs.items():
            if rng.random() < miss:
                out[l] = None
            elif rng.random() < e:
                out[l] = tuple(sorted((draw(p, rng), draw(p, rng))))
            else:
                out[l] = g[l]
        return out

    res = []
    for _ in range(panel.get("simulations", 2000)):
        m, f = person(), person()
        o = {l: tuple(sorted((rng.choice(m[l]), rng.choice(f[l])))) for l in freqs}
        obs_o, obs_m = observe(o), observe(m) if has_known else None
        present = rng.random() < prop
        cands = [("true", observe(f))] if present else []
        while len(cands) < ncand:
            cands.append(("x%d" % len(cands), observe(person())))
        sc = [(n, lod(obs_o, obs_m, c, freqs, e)[0]) for n, c in cands]
        top, d = best_and_delta(sc)
        if top is not None:
            res.append((d, top == "true"))
    return thresholds(res)


def thresholds(res):
    res.sort(key=lambda r: -r[0])
    crit = {95: None, 80: None}
    good = 0
    for i, (d, ok) in enumerate(res, 1):
        good += ok
        for lev in crit:
            if 100.0 * good / i >= lev:
                crit[lev] = d
    return crit


def cmd_assign(args):
    panel = read_panel(args.panel)
    use = [l for l in panel["loci"] if l.get("active", True)]
    skipped = [l["name"] for l in use if l.get("sex_linked")]
    loci = [l["name"] for l in use if not l.get("sex_linked")]
    birds = load_genotypes(args.genotypes, loci)
    freqs = {l: allele_freqs(birds, l)[0] for l in loci}
    cache = {}
    if skipped:
        sys.stderr.write("note: sex-linked loci not supported, skipped: %s\n" % ", ".join(skipped))
    w = csv.writer(args.out)
    w.writerow(["CASE", "CHICK", "ROLE", "KNOWN_PARENT", "BEST", "LOD", "MISMATCH", "LOCI",
                "DELTA", "CRIT95", "CRIT80", "CALL"])
    det = csv.writer(args.detail) if args.detail else None
    if det:
        det.writerow(["CASE", "CHICK", "CANDIDATE", "LOD", "MISMATCH", "LOCI"])
    for row in read_csv(args.cases):
        o = birds[row["CHICK"]]["g"]
        known = birds[row["KNOWN_PARENT"]]["g"] if row["KNOWN_PARENT"] else None
        scores = []
        for c in row["CANDIDATES"].split(";"):
            s = lod(o, known, birds[c]["g"], freqs, panel["error_rate"])
            scores.append((c, s[0], s[1], s[2]))
            if det:
                det.writerow([row["CASE"], row["CHICK"], c, "%.2f" % s[0], s[1], s[2]])
        key = (len(scores), known is not None)
        if key not in cache:
            cache[key] = critical_delta(freqs, key[0], key[1], panel)
        crit = cache[key]
        best, d = best_and_delta([(s[0], s[1]) for s in scores])
        call = "none"
        if best:
            if crit[95] is not None and d >= crit[95]:
                call = "95%"
            elif crit[80] is not None and d >= crit[80]:
                call = "80%"
        bs = next((s for s in scores if s[0] == best), ("", 0, 0, 0))
        w.writerow([row["CASE"], row["CHICK"], row["ROLE"], row["KNOWN_PARENT"], best or "",
                    "%.2f" % bs[1], bs[2], bs[3], "%.2f" % d,
                    "%.2f" % crit[95] if crit[95] is not None else "",
                    "%.2f" % crit[80] if crit[80] is not None else "", call])


# ---------------------------------------------------------------- kin

def cmd_kin(args):
    sys.setrecursionlimit(20000)
    rows = read_csv(args.pedigree)
    ped = {}
    for r in rows:
        s = None if r["SIRE"] in MISSING_PARENT else r["SIRE"]
        d = None if r["DAM"] in MISSING_PARENT else r["DAM"]
        ped[r["ID"]] = (s, d)
    for s, d in list(ped.values()):
        for x in (s, d):
            if x and x not in ped:
                ped[x] = (None, None)
    gen = {}

    def depth(x):
        if x not in gen:
            s, d = ped[x]
            gen[x] = 1 + max(depth(s) if s else -1, depth(d) if d else -1)
        return gen[x]

    for x in ped:
        depth(x)
    memo = {}

    def kin(a, b):
        if a is None or b is None:
            return 0.0
        if a == b:
            return 0.5
        key = (a, b) if a < b else (b, a)
        if key not in memo:
            if gen[a] < gen[b]:
                a, b = b, a
            s, d = ped[a]
            memo[key] = 0.5 * (kin(s, b) + kin(d, b))
        return memo[key]

    living = [r["ID"] for r in rows if r["STATUS"].upper() == "LIVING"]
    w = csv.writer(args.out)
    w.writerow(["ID", "F", "MK"])
    total = 0.0
    for r in rows:
        x = r["ID"]
        mk = sum(kin(x, y) for y in living) / len(living)
        if r["STATUS"].upper() == "LIVING":
            total += mk
        w.writerow([x, "%.4f" % kin(*ped[x]), "%.4f" % mk])
    mean = total / len(living)
    founders = sum(1 for v in ped.values() if v == (None, None))
    sys.stderr.write("animals %d  living %d  founders %d  mean MK %.4f  GD %.4f\n"
                     % (len(rows), len(living), founders, mean, 1 - mean))


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(prog="sireline")
    ap.add_argument("--version", action="version", version="SireLine " + __version__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("freq", help="allele counts and heterozygosity")
    f.add_argument("genotypes")
    f.add_argument("panel")
    a = sub.add_parser("assign", help="parentage assignment")
    a.add_argument("genotypes")
    a.add_argument("cases")
    a.add_argument("panel")
    a.add_argument("--detail", type=argparse.FileType("w"), help="per-candidate scores")
    k = sub.add_parser("kin", help="inbreeding and mean kinship")
    k.add_argument("pedigree")
    for s in (f, a, k):
        s.add_argument("--out", type=argparse.FileType("w"), default=sys.stdout)
    args = ap.parse_args()
    {"freq": cmd_freq, "assign": cmd_assign, "kin": cmd_kin}[args.cmd](args)


if __name__ == "__main__":
    main()
```

## sireline\_3.0.0rc2.py

[Open the file](inputs/sireline_3.0.0rc2.py) · Python code, 12 KB

```
#!/usr/bin/env python3
"""SireLine 3.0.0rc2 - parentage and pedigree kinship for managed populations.

Single-file distribution. Standard library only, Python 3.8 or later.
(c) 2019-2026 Tinicum Scientific Software, Essington PA
"""
import argparse
import csv
import json
import math
import random
import sys
from collections import Counter, namedtuple

__version__ = "3.0.0rc2"

Locus = namedtuple("Locus", "name sex_linked")
Score = namedtuple("Score", "bird lod mismatch typed")


class Table:
    """CSV reader with case-insensitive headers."""

    def __init__(self, path):
        with open(path, newline="", encoding="utf-8-sig") as fh:
            self.rows = [{k.strip().upper(): (v or "").strip() for k, v in r.items()}
                         for r in csv.DictReader(fh)]

    def __iter__(self):
        return iter(self.rows)


class Panel:
    """Marker panel and run settings."""

    def __init__(self, path):
        with open(path, encoding="utf-8") as fh:
            raw = json.load(fh)
        self.loci = [Locus(l["name"], bool(l.get("sex_linked")))
                     for l in raw["loci"] if l.get("active", True)]
        self.sex_system = raw.get("sex_system", "XY")
        self.error_rate = raw["error_rate"]
        self.missing_rate = raw.get("missing_rate", 0.0)
        self.sampling_rate = raw.get("candidate_sampling_rate", 1.0)
        self.simulations = raw.get("simulations", 2000)
        self.seed = raw.get("seed", 1)

    def copies(self, locus, sex):
        """Gene copies carried at a locus: 1 for the hemizygous sex, else 2."""
        if not locus.sex_linked:
            return 2
        return 1 if sex == ("F" if self.sex_system == "ZW" else "M") else 2


class Genotypes:
    """Genotype table. A bird's call is a tuple of one or two alleles, or None."""

    def __init__(self, path, panel):
        self.panel = panel
        self.sex, self.calls = {}, {}
        for r in Table(path):
            b = r["ID"]
            self.sex[b] = r["SEX"]
            self.calls[b] = {l.name: self._parse(r.get(l.name.upper(), ""), panel.copies(l, r["SEX"]))
                             for l in panel.loci}
        self.freqs = {}
        for l in panel.loci:
            n = Counter(a for c in self.calls.values() if c[l.name] for a in c[l.name])
            tot = sum(n.values())
            self.freqs[l.name] = {a: n[a] / tot for a in sorted(n)}

    @staticmethod
    def _parse(text, copies):
        if text in ("", "0/0"):
            return None
        call = tuple(sorted(int(x) for x in text.split("/")))
        return call[:1] if copies == 1 else call


# -- transmission ------------------------------------------------------

def gamete(call):
    """Allele distribution of the gamete produced by a genotype."""
    out = {}
    for a in call:
        out[a] = out.get(a, 0.0) + 1.0 / len(call)
    return out


def combine(child, g1, g2):
    a, b = child
    if a == b:
        return g1.get(a, 0.0) * g2.get(a, 0.0)
    return g1.get(a, 0.0) * g2.get(b, 0.0) + g1.get(b, 0.0) * g2.get(a, 0.0)


def child_prob(child, sire, dam, pop):
    """P(child call | parents). A parent of None is drawn from the population."""
    gs = gamete(sire) if sire else pop
    gd = gamete(dam) if dam else pop
    if len(child) == 1:
        return gd.get(child[0], 0.0)
    return combine(child, gs, gd)


def locus_lr(child, known, cand, role, pop, e):
    def prob(k, c):
        return child_prob(child, c, k, pop) if role == "sire" else child_prob(child, k, c, pop)

    po = prob(None, None)
    q = 1.0 - e
    if known is None:
        return q * q * prob(None, cand) / po + 1.0 - q * q
    tk, tc = prob(known, None), prob(None, cand)
    two_plus = e * e * (3.0 - 2.0 * e)
    num = q ** 3 * prob(known, cand) + e * q * q * (tk + tc + po) + two_plus * po
    den = q ** 3 * tk + e * q * q * (tk + 2.0 * po) + two_plus * po
    return num / den


def score(bird, child, known, cand, role, freqs, e):
    lod, mismatch, typed = 0.0, 0, 0
    for name, pop in freqs.items():
        o, c = child[name], cand[name]
        if o is None or c is None:
            continue
        k = known[name] if known else None
        typed += 1
        fit = child_prob(o, c, k, pop) if role == "sire" else child_prob(o, k, c, pop)
        mismatch += fit == 0.0
        lod += math.log(locus_lr(o, k, c, role, pop, e))
    return Score(bird, lod, mismatch, typed)


def pick(scores):
    """Top candidate and delta. No candidate is returned when every LOD is <= 0."""
    order = sorted(scores, key=lambda s: s.lod, reverse=True)
    if not order or order[0].lod <= 0.0:
        return None, 0.0
    runner = order[1].lod if len(order) > 1 else 0.0
    return order[0], order[0].lod - max(runner, 0.0)


# -- confidence --------------------------------------------------------

class Simulator:
    """Critical delta by simulation of unrelated candidates."""

    def __init__(self, genotypes):
        self.panel = genotypes.panel
        self.freqs = genotypes.freqs
        self.pools = {n: (list(p), list(p.values())) for n, p in self.freqs.items()}
        self.cache = {}

    def critical(self, n_cand, role, has_known, sex):
        key = (n_cand, role, has_known, sex)
        if key not in self.cache:
            self.cache[key] = self._run(*key)
        return self.cache[key]

    def _run(self, n_cand, role, has_known, sex):
        rng = random.Random(self.panel.seed)
        P = self.panel
        other = {"sire": "M", "dam": "F"}

        def rand_call(l, sx):
            alleles, w = self.pools[l.name]
            return tuple(sorted(rng.choices(alleles, w, k=P.copies(l, sx))))

        def person(sx):
            return {l.name: rand_call(l, sx) for l in P.loci}

        def observe(g, sx):
            out = {}
            for l in P.loci:
                if rng.random() < P.missing_rate:
                    out[l.name] = None
                elif rng.random() < P.error_rate:
                    out[l.name] = rand_call(l, sx)
                else:
                    out[l.name] = g[l.name]
            return out

        res = []
        for _ in range(P.simulations):
            sire, dam = person("M"), person("F")
            child = {}
            for l in P.loci:
                d = rng.choice(dam[l.name])
                if P.copies(l, sex) == 1:
                    child[l.name] = (d,)
                else:
                    child[l.name] = tuple(sorted((rng.choice(sire[l.name]), d)))
            parent, mate = (sire, dam) if role == "sire" else (dam, sire)
            o = observe(child, sex)
            k = observe(mate, "F" if role == "sire" else "M") if has_known else None
            pool = [("true", observe(parent, other[role]))] if rng.random() < P.sampling_rate else []
            while len(pool) < n_cand:
                pool.append(("other", observe(person(other[role]), other[role])))
            top, delta = pick([score(n, o, k, c, role, self.freqs, P.error_rate) for n, c in pool])
            if top:
                res.append((delta, top.bird == "true"))
        res.sort(key=lambda r: -r[0])
        crit, good = {95: None, 80: None}, 0
        for i, (delta, ok) in enumerate(res, 1):
            good += ok
            for level in crit:
                if 100.0 * good / i >= level:
                    crit[level] = delta
        return crit


# -- commands ----------------------------------------------------------

def cmd_freq(args):
    panel = Panel(args.panel)
    g = Genotypes(args.genotypes, panel)
    w = csv.writer(args.out)
    w.writerow(["LOCUS", "N", "K", "HO", "HE"])
    for l in panel.loci:
        calls = [c[l.name] for c in g.calls.values() if c[l.name]]
        dip = [c for c in calls if len(c) == 2]
        copies = sum(len(c) for c in calls)
        p = g.freqs[l.name]
        he = (1.0 - sum(x * x for x in p.values())) * copies / (copies - 1.0)
        ho = sum(c[0] != c[1] for c in dip) / len(dip) if dip else 0.0
        w.writerow([l.name, len(calls), len(p), "%.4f" % ho, "%.4f" % he])


def cmd_assign(args):
    panel = Panel(args.panel)
    g = Genotypes(args.genotypes, panel)
    sim = Simulator(g)
    w = csv.writer(args.out)
    w.writerow(["CASE", "CHICK", "ROLE", "KNOWN_PARENT", "BEST", "LOD", "MISMATCH", "LOCI",
                "DELTA", "CRIT95", "CRIT80", "CALL"])
    det = csv.writer(args.detail) if args.detail else None
    if det:
        det.writerow(["CASE", "CHICK", "CANDIDATE", "LOD", "MISMATCH", "LOCI"])
    for r in Table(args.cases):
        role = r["ROLE"].lower()
        chick, known = r["CHICK"], r["KNOWN_PARENT"]
        scores = [score(c, g.calls[chick], g.calls[known] if known else None, g.calls[c],
                        role, g.freqs, panel.error_rate)
                  for c in r["CANDIDATES"].split(";")]
        if det:
            for s in scores:
                det.writerow([r["CASE"], chick, s.bird, "%.4f" % s.lod, s.mismatch, s.typed])
        crit = sim.critical(len(scores), role, bool(known), g.sex[chick])
        top, delta = pick(scores)
        call = "none"
        if top:
            for level in (80, 95):
                if crit[level] is not None and delta >= crit[level]:
                    call = "%d%%" % level
        fmt = lambda x: "" if x is None else "%.4f" % x
        w.writerow([r["CASE"], chick, r["ROLE"], known, top.bird if top else "",
                    fmt(top.lod if top else 0.0), top.mismatch if top else 0, top.typed if top else 0,
                    fmt(delta), fmt(crit[95]), fmt(crit[80]), call])


NO_PARENT = {"", "0", "NA", "WILD"}


class Pedigree:
    """Pedigree held in hatch order for the tabular method."""

    def __init__(self, path):
        rows = sorted(Table(path), key=lambda r: r["HATCH_DATE"] or "9999-12-31")
        listed = {r["ID"] for r in rows}
        extra = []
        for r in rows:
            for p in (r["SIRE"], r["DAM"]):
                if p not in NO_PARENT and p not in listed:
                    listed.add(p)
                    extra.append({"ID": p, "SIRE": "", "DAM": "", "HATCH_DATE": "", "STATUS": ""})
        self.rows = extra + rows
        self.n_extra = len(extra)
        self.index = {r["ID"]: i for i, r in enumerate(self.rows)}
        self.parents = [tuple(None if r[c] in NO_PARENT else self.index[r[c]] for c in ("SIRE", "DAM"))
                        for r in self.rows]

    def kinship(self):
        n = len(self.rows)
        K = [[0.0] * n for _ in range(n)]
        for i, (s, d) in enumerate(self.parents):
            row = K[i]
            for p in (s, d):
                if p is not None:
                    src = K[p]
                    for j in range(i):
                        row[j] += 0.5 * src[j]
            for j in range(i):
                K[j][i] = row[j]
            f = K[s][d] if s is not None and d is not None else 0.0
            row[i] = 0.5 * (1.0 + f)
        return K


def cmd_kin(args):
    ped = Pedigree(args.pedigree)
    K = ped.kinship()
    living = [i for i, r in enumerate(ped.rows) if r["STATUS"].upper() == "LIVING"]
    w = csv.writer(args.out)
    w.writerow(["ID", "F", "MK"])
    total = 0.0
    for i, r in enumerate(ped.rows):
        if i < ped.n_extra:
            continue
        mk = sum(K[i][j] for j in living) / len(living)
        if r["STATUS"].upper() == "LIVING":
            total += mk
        w.writerow([r["ID"], "%.6f" % (2.0 * K[i][i] - 1.0), "%.6f" % mk])
    mean = total / len(living)
    founders = sum(p == (None, None) for p in ped.parents)
    sys.stderr.write("animals %d  living %d  founders %d  mean MK %.6f  GD %.6f\n"
                     % (len(ped.rows) - ped.n_extra, len(living), founders, mean, 1.0 - mean))


def main():
    ap = argparse.ArgumentParser(prog="sireline")
    ap.add_argument("--version", action="version", version="SireLine " + __version__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("freq", help="allele counts and heterozygosity")
    f.add_argument("genotypes")
    f.add_argument("panel")
    a = sub.add_parser("assign", help="parentage assignment")
    a.add_argument("genotypes")
    a.add_argument("cases")
    a.add_argument("panel")
    a.add_argument("--detail", type=argparse.FileType("w"), help="per-candidate scores")
    k = sub.add_parser("kin", help="inbreeding and mean kinship")
    k.add_argument("pedigree")
    for s in (f, a, k):
        s.add_argument("--out", type=argparse.FileType("w"), default=sys.stdout)
    args = ap.parse_args()
    {"freq": cmd_freq, "assign": cmd_assign, "kin": cmd_kin}[args.cmd](args)


if __name__ == "__main__":
    main()
```

## studbook\_export\_2026-05-11.csv

[Open the file](inputs/studbook_export_2026-05-11.csv) · CSV table, 9 KB

| ID | SEX | SIRE | DAM | HATCH\_DATE | STATUS | LOCATION |
|---|---|---|---|---|---|---|
| AP0102 | F | WILD | WILD | 1992-03-25 | DEAD | C1 |
| AP0105 | M | WILD | WILD |   | DEAD | C3 |
| AP0106 | F | WILD | WILD | 1994-04-14 | DEAD | C1 |
| AP0108 | M | WILD | WILD | 1992-04-26 | DEAD | C5 |
| AP0109 | F | WILD | WILD | 1991-04-06 | DEAD | C6 |
| AP0110 | M | WILD | WILD | 1996-03-28 | DEAD | C5 |
| AP0112 | F | WILD | WILD | 1995-10-16 | DEAD | C2 |
| AP0114 | M | WILD | WILD | 1995-02-24 | DEAD | C5 |
| AP0115 | F | WILD | WILD | 1993-03-09 | DEAD | C3 |
| AP0116 | M | WILD | WILD |   | DEAD | C2 |
| AP0119 | F | WILD | WILD | 1992-04-16 | DEAD | C5 |
| AP0122 | M | WILD | WILD | 1997-01-10 | DEAD | C2 |
| AP0123 | F | WILD | WILD | 1992-10-02 | DEAD | C6 |
| AP0124 | M | WILD | WILD | 1992-10-27 | DEAD | C2 |
| AP0127 | F | WILD | WILD | 1996-11-03 | DEAD | C1 |
| AP0129 | M | WILD | WILD | 1998-03-17 | DEAD | C3 |
| AP0131 | F | WILD | WILD | 1997-03-06 | DEAD | C3 |
| AP0134 | M | WILD | WILD |   | DEAD | C2 |
| AP0135 | F | WILD | WILD | 1991-04-13 | DEAD | C4 |
| AP0136 | M | WILD | WILD | 1994-01-11 | DEAD | C6 |
| AP0137 | F | WILD | WILD | 1997-12-20 | DEAD | C4 |
| AP0138 | M | WILD | WILD | 1993-03-26 | DEAD | C3 |
| AP0140 | F | WILD | WILD | 1991-01-28 | DEAD | C4 |
| AP0143 | M | WILD | WILD | 1997-03-19 | DEAD | C1 |
| AP0144 | F | WILD | WILD | 1998-04-22 | DEAD | C2 |
| AP0147 | M | WILD | WILD | 1993-11-18 | DEAD | C6 |
| AP0149 | F | WILD | WILD | 1998-01-20 | DEAD | C3 |
| AP0150 | M | WILD | WILD | 1990-02-12 | DEAD | C6 |
| AP0152 | F | WILD | WILD | 1998-01-22 | DEAD | C3 |
| AP0154 | M | WILD | WILD | 1994-03-13 | DEAD | C5 |
| AP0156 | F | WILD | WILD | 1998-11-07 | DEAD | C4 |
| AP0157 | M | WILD | WILD | 1994-12-11 | DEAD | C5 |
| AP0159 | F | WILD | WILD | 1997-02-05 | LIVING | C6 |
| AP0161 | M | WILD | WILD | 1991-01-12 | DEAD | C3 |
| AP0162 | M | AP0108 | AP0106 | 2000-11-16 | LIVING | C4 |
| AP0165 | M | AP0147 | AP0140 | 2000-03-07 | DEAD | C2 |
| AP0167 | F | AP0124 | AP0119 |   | DEAD | C1 |
| AP0168 | F | UNK | AP0135 | 2001-03-28 | DEAD | C5 |
| AP0169 | M | AP0154 | AP0137 | 2001-11-24 | DEAD | C1 |
| AP0170 | M | AP0136 | AP0109 | 2002-01-13 | DEAD | C2 |
| AP0172 | M | AP0138 | AP0102 | 2002-03-19 | LIVING | C2 |
| AP0173 | M | AP0134 | AP0115 | 2002-02-11 | DEAD | C4 |
| AP0174 | F | AP0105 | AP0123 | 2002-03-12 | LIVING | C6 |
| AP0175 | F | AP0116 | AP0152 | 2002-12-28 | LIVING | C6 |
| AP0176 | M | UNK | AP0144 | 2002-03-22 | LIVING | C1 |
| AP0177 | M | AP0124 | AP0119 | 2003-12-13 | LIVING | C2 |
| AP0178 | F | AP0136 | AP0109 | 2003-01-19 | DEAD | C3 |
| AP0180 | M | AP0105 | AP0123 | 2003-10-07 | LIVING | C3 |
| AP0183 | M | AP0105 | AP0123 | 2003-03-05 | LIVING | C6 |
| AP0184 | F | MULT | AP0137 | 2003-03-26 | LIVING | C5 |
| AP0186 | F | AP0122 | AP0159 | 2003-01-07 | LIVING | C5 |
| AP0188 | M | AP0122 | AP0159 | 2003-03-12 | LIVING | C2 |
| AP0191 | F | UNK | AP0152 |   | DEAD | C6 |
| AP0192 | M | AP0143 | AP0144 |   | DEAD | C2 |
| AP0193 | M | AP0124 | AP0119 | 2004-11-04 | DEAD | C3 |
| AP0194 | M | AP0124 | AP0119 | 2004-03-06 | DEAD | C3 |
| AP0197 | M | AP0108 | AP0106 | 2004-03-13 | DEAD | C5 |
| AP0199 | F | AP0136 | AP0109 | 2004-11-15 | DEAD | C6 |
| AP0200 | M | AP0134 | AP0115 | 2004-01-23 | LIVING | C3 |

… (155 more rows in the original file)
