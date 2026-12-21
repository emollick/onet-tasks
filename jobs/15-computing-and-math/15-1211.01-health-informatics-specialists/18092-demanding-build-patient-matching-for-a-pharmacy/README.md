# Build patient matching for a pharmacy takeover

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Health Informatics Specialists](../README.md) › demanding assignment for O\*NET task 18092

> **O\*NET task:** Use informatics science to design or implement health information technology applications for resolution of clinical or health care administrative problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before these are put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The program ignores a pharmacist's HOLD decision, though the instructions say pharmacist decisions always win. On the February rerun, patients marked HOLD, including some on insulin or warfarin, can load unlocked as new with no warning. HOLD should keep them locked. *What could happen:* Patients a pharmacist deliberately locked, some on insulin or warfarin, are unlocked by the rerun, so a doubtful prescription can be dispensed before the identity or safety question is settled.
> - If a reviewer enters LINK for a record holding two patients, the program accepts it and posts both patients' prescriptions to one profile, which cannot be undone. The instructions say such records are always held, so it should refuse or warn. *What could happen:* Two patients' prescriptions land permanently on one unlocked profile, in some cases beside warfarin or insulin, so either patient could be given the other's medicine or be screened against the wrong record.

| What was asked | Design and build the matching that moves 2,428 acquired pharmacy patient profiles into the buyer's system, then explain it to the safety committee. |
|:---|:---|
| Employer (invented) | Owyhee Fresh Markets, Pharmacy & Health Services, Boise, ID |
| To hand over | CSV load file, Excel review worklist, matching program and Word memo of up to three pages |
| Time a person needs from scratch | **46 hours** (three estimates: 36, 46, 50) |
| Left for a person after the AI | **2 hours 5 minutes**, so 95.5% of a person's time is saved (three judges: 1 hour 55 minutes, 2 hours 5 minutes, 2 hours 40 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keisha Martinez, Director, Pharmacy Informatics  
> **To:** Emma Weaver, Health Informatics Specialist  
> **Cc:** Oscar Pena  
> **Date:** Monday, January 12, 2026  
> **Subject:** Patient matching for the Camas Drug conversion
>
> Emma,
>
> Owyhee Fresh Markets takes over the eleven Camas Drug pharmacies on Sunday, February 8. Their 2,428 patient profiles must move from ScriptLine into RxCentral, where many of the same people already have a profile. I would like you to design and build the matching that decides what happens to each Camas profile.
>
> Northgate, our conversion vendor, has offered its standard rule. I am not prepared to accept or decline it without our own work. Your design will go to the Pharmacy Patient Safety Committee, chaired by Stephen Perry, on Wednesday, January 21. If approved, the load file goes to Northgate on January 23.
>
> Please prepare the following:
>
> 1. **camas_patient_load.csv**: the complete load file in Northgate's layout, one row for every Camas profile, ready to run.
> 2. **review_worklist.xlsx**: the held profiles for Danielle Wells and Thuy Green, in the order they should be worked. Please include a second sheet listing any possible duplicates you have chosen to load without review, so that we can follow them up after opening.
> 3. **The matching program** (Python or SQL), with brief instructions. Oscar will run it again on the final extracts of February 5, when there will be new and changed profiles.
> 4. **A memorandum to the Committee** (Word, no more than three pages). It should explain the design in terms the members can follow, compare its results with the Northgate rule on our own data, state what accuracy the Committee may rely on, and set out anything the members must decide or arrange before opening day. Dr. Perry and most of the members are pharmacists or operations leaders, not informatics staff.
>
> The extracts from both systems are attached, along with Northgate's load specification, our patient identity policy, and the recent messages from Carlos Estrada and Danielle. Please work from these. The stores cannot look up individual patients for you this week.
>
> Thank you for your care with this. Once the load has run, it will be very hard to undo.
>
> Keisha Martinez  
> Director, Pharmacy Informatics  
> Owyhee Fresh Markets, Pharmacy & Health Services, Boise

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-01-06\_estrada\_standard\_match\_pilot.eml](inputs/2026-01-06_estrada_standard_match_pilot.eml) · email, 1 KB
- [2026-01-09\_wells\_reviewer\_time.eml](inputs/2026-01-09_wells_reviewer_time.eml) · email, 1 KB
- [NCS-LOAD-4.2\_patient\_load\_spec.pdf](inputs/NCS-LOAD-4.2_patient_load_spec.pdf) · PDF, 10 KB
- [PHS-204\_enterprise\_patient\_identity.docx](inputs/PHS-204_enterprise_patient_identity.docx) · Word document, 37 KB
- [rxcentral\_active\_rx.csv](inputs/rxcentral_active_rx.csv) · CSV table, 522 KB
- [rxcentral\_allergies.csv](inputs/rxcentral_allergies.csv) · CSV table, 150 KB
- [rxcentral\_coverage.csv](inputs/rxcentral_coverage.csv) · CSV table, 146 KB
- [rxcentral\_patients.csv](inputs/rxcentral_patients.csv) · CSV table, 663 KB
- [scriptline\_active\_rx.csv](inputs/scriptline_active_rx.csv) · CSV table, 329 KB
- [scriptline\_allergies.csv](inputs/scriptline_allergies.csv) · CSV table, 74 KB
- [scriptline\_coverage.csv](inputs/scriptline_coverage.csv) · CSV table, 56 KB
- [scriptline\_patients.csv](inputs/scriptline_patients.csv) · CSV table, 284 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [camas\_match.py](output/camas_match.py) · Python code, 54 KB
- [camas\_patient\_load.csv](output/camas_patient_load.csv) · CSV table, 170 KB
- [committee\_memo.docx](output/committee_memo.docx) · Word document, 41 KB
- [README\_matching\_program.md](output/README_matching_program.md) · text, 4 KB
- [review\_worklist.xlsx](output/review_worklist.xlsx) · Excel workbook, 25 KB

committee\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="committee_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="committee_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Keisha,
>
> The load file, worklist, matching program and Committee memorandum are ready. I recommend that we decline the Northgate rule and use our own matching.
>
> **Results on the January 9 extracts (2,428 Camas profiles)**
>
> | | Northgate rule | Our design |
> |---|---|---|
> | Linked | 1,100 | 1,338 |
> | Known to put prescriptions on the wrong patient | 44 | 0 |
> | Known duplicates created | 285 | 0 (42 possible, listed) |
> | Allergy screening switched off | 88 patients | 0 |
> | Held for review | 0 | 35 |
>
> - **Northgate's "100 percent" pilot:** it checked the same fields the rule matches on, so every link was bound to pass.
> - **Accuracy:** I hid the plan numbers, matched without them, then used them to check the links. All 743 links that could be checked were right. That supports an error rate below about 1 in 250. It does not prove the policy's 1 in 10,000, and no test on this conversion could. The memo says so plainly.
> - **Review time:** the 35 holds take 34 of the 40 hours. The other six are for overruns and new cases on February 5.
> - **Loaded without review:** none of the 42 possible duplicates takes a high-risk medicine at Camas. They need an owner and should be settled by April 9.
>
> I ran the load file against every rejection rule in Northgate's specification, and it passed.
>
> **Please check before January 21**
> 1. **What happens to the January 23 file?** I assumed it is only staged, and that the February 5 file replaces it with the reviewers' decisions carried over. Carlos needs to confirm this in writing, along with a tested backup.
> 2. **Are you comfortable with the fallback?** A possible duplicate still undecided on February 6 would load unlocked and be followed up. The eight profiles that appear to hold two patients would stay locked.
> 3. **Are the owners and dates in the memo right?** They are my suggestions. The most pressing gap is release cover for opening week, when Danielle and Thuy are both on the bench.
>
> Two limits: I set the high-risk medicine list myself, so Danielle should look it over (it is at the top of the program). No patient or store was contacted.
>
> The workbook also has a third sheet, listing nine patients who already had two RxCentral profiles, for merging after opening. Please do not open and save the load file in Excel, because its row order matters.
>
> Emma
>
> Files are in output/:
> - camas_patient_load.csv
> - review_worklist.xlsx
> - camas_match.py
> - README_matching_program.md
> - committee_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The matching and January load file are sound, and the memo is clear. But the February rerun can unlock patients a pharmacist chose to hold, and the memo overstates a safeguard the Committee will rely on.
  - Change the matching program so a pharmacist's HOLD decision always keeps that patient's profile locked, then test it with a sample completed worklist. (25 minutes)
  - Correct the memo's claim that any contradiction blocks a link: state how many links have differing birth dates or member numbers, and fix the matching rule description in the instructions. (25 minutes)
  - Make the program refuse a LINK decision on a record holding two patients, because that would permanently mix their prescriptions. (15 minutes)
  - Stop the February rerun charging two hours for two-patient records already dealt with, so undecided high-risk patients still get review time; correct the instructions to match. (20 minutes)
  - Move Hector Perez, whose possible match takes warfarin and insulin, onto the pharmacists' review list, then reissue the load file and worklist and update the memo's counts. (30 minutes)
- **2 hours 5 minutes** (counts). The matching, load file and memo are sound and well tested. But the February rerun can unlock patients a pharmacist wanted held, and the memo gives the Committee one untrue assurance about links that cannot be undone.
  - Change the program so a patient the pharmacist marks HOLD always stays locked, whatever review time is left, then test it with a filled-in worklist. (30 minutes)
  - Make the program refuse a LINK decision on a record holding two patients, so one person's prescriptions cannot be posted permanently to another's profile. (15 minutes)
  - Stop the rerun charging review time for two-patient records already dealt with, and correct the instructions, so undecided insulin patients are not unlocked for lack of minutes. (20 minutes)
  - Move Hector Perez, whose possible match takes warfarin and insulin, to the pharmacists' review list, rerun the files, and update the counts and risk wording in the memo. (30 minutes)
  - Correct the memo's claim that any contradiction blocks a link, stating how many links have differing birth dates or member numbers and why they were accepted. (25 minutes)
  - Correct the instructions for rule L2, which also links some patients with a changed surname without any plan number to compare. (5 minutes)
- **2 hours 40 minutes**. The matching, load file and memo are sound and reproduce exactly. But the February rerun can unlock patients pharmacists wanted held, or merge two people permanently, and the memo overstates one safeguard to the Committee.
  - Fix the program so a patient a pharmacist marks HOLD stays locked on the February rerun, instead of loading unlocked when review time runs short, and test it. (40 minutes)
  - Make the program refuse or warn when a reviewer enters LINK for a record holding two patients, because that would permanently put both patients' prescriptions on one profile. (20 minutes)
  - Stop the rerun charging 120 minutes for each two-patient record already worked, so undecided high-risk patients still get review time; test it and update the instructions. (35 minutes)
  - Move Hector Perez, whose possible match takes warfarin and insulin, to pharmacist review before opening; have the program rank by both records and update the files, memo and message counts. (45 minutes)
  - Correct the memo's claim that any contradiction blocks a link: say that some links have differing birth dates or member numbers, and why they were accepted. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The program ignores a pharmacist's HOLD decision, though the instructions say pharmacist decisions always win. On the February rerun, patients marked HOLD, including some on insulin or warfarin, can load unlocked as new with no warning. HOLD should keep them locked. *(does not work)*
2. If a reviewer enters LINK for a record holding two patients, the program accepts it and posts both patients' prescriptions to one profile, which cannot be undone. The instructions say such records are always held, so it should refuse or warn. *(does not work)*
3. The rerun charges 120 minutes for each of the eight two-patient records even when that work is done. With the instructions' own 480-minute example, no time remains, so an undecided insulin patient loads unlocked. *(does not work)*
4. One possible duplicate, Hector Perez, matches an existing patient on warfarin and insulin, yet is loaded unreviewed and listed last by risk. The memo says only that none of the 42 takes a high-risk medicine at Camas. Six review hours were spare. *(reasoning or advice)*
5. The memo tells the Committee that any contradiction blocks a link. In fact 19 links have differing recorded birth dates and 30 have different member numbers under the same plan. Two rest on name, address and phone despite different birth dates. *(fact or figure)*

Slips that would do no harm:

1. The instructions say rule L2 links need the same plan number and person code. Two of the four L2 links have no plan number to compare and rest on first name, birth date, address and phone with a different surname. *(fact or figure)*

The verdict: The January load file is sound: it avoids the known wrong links, protects allergy alerts and is honest about unproven accuracy. The February rerun is unsafe until fixed, because it ignores pharmacists' HOLD decisions, and the memo overstates its safeguards.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It avoids the dangerous wrong matches, such as twins, shared records and reversed birth dates, and tells the Committee honestly what its accuracy test cannot prove. | It catches twins, shared records, January 1 birthdays and reversed dates, and honestly tells the Committee what accuracy is not proved. | It finds the hidden traps in the data, such as twins, shared records, reversed birth dates and allergy switch-off, and shows why the vendor's rule is unsafe. |
| What holds it back | On the February rerun the program ignores a pharmacist's HOLD and accepts linking a two-patient record, so risky profiles could load unlocked or be wrongly merged. | On the February rerun, the program ignores a pharmacist's HOLD and can load insulin or warfarin patients unlocked without any warning. | On the February rerun the program ignores a pharmacist's HOLD and miscounts review time, so undecided high-risk patients can load unlocked without warning. |
| Why this grade | The load file passes the vendor's checks and avoids traps most specialists would partly miss. The worklist and memo are ready to use. The rerun faults are real and need fixing before February 5, but are small repairs. | The load file, worklist and memo are strong and usable now, with no known wrong links. The rerun program mishandles some pharmacist decisions and the memo overstates one safeguard, so both need fixing before the final load. | The load file, worklist and memo are usable now and stronger than most would produce. The rerun program mishandles some pharmacist decisions, and the memo overstates one safeguard; both need fixing before February 5. |

<details>
<summary>1 report that did not hold when checked</summary>

- The sheet says high-risk medicines come first, but three two-patient profiles whose matching RxCentral profile has an anticoagulant are ranked as ordinary 'regular medicine', below all 26 high-risk rows. The order looks only at Camas medicines.
  - Dropped: Facts are correct, but all eight stay locked whatever their rank. Ordering by the Camas medicines being withheld is defensible, and early prescriber calls are requested.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran camas\_match.py on inputs/: the load file is byte-identical to the one submitted (1,055 NEW, 1,338 LINK, 35 HOLD) and passes the rejection rules in section 5 of the spec
- Comparison table: the program's report gives the Northgate figures in the memo (1,100 links, 36 + 8 wrong, 25 unsettled, 285 missed, 88 allergy, 3 confidential, 49 + 126 birth dates)
- Hidden plan-number test reproduces: 743 confirmed, 0 contradicted, 42 flagged. 3/743 is about 1 in 250, as stated
- Independent plan number and person code check: 793 Camas profiles match an RxCentral person, 785 linked correctly, the other 8 are the held two-patient profiles
- Jerome dates: 126 corrected, 76 with an e-prescription birth date, all 76 confirm
- January 1 pairs (25, of which 14 are different people), 96 allergy disagreements and 74 tested weak links all reproduce
- Confidential-contact profiles: all 9 keep the protected address through the correct DEMOG\_SRC
- Allergy actions: the program's check for NKA left beside a real allergy after loading found none
- Worklist: 27 x 40 + 8 x 120 = 2,040 minutes = 34 hours, correct. The order ignores RxCentral medicines
- Follow-up sheet: 42 rows present. Checked the RxCentral medicines of each candidate: one takes insulin and warfarin
- February 5 rerun with the worklist's Decision column set to HOLD: failed, 27 profiles came out NEW and unlocked
- Rerun with 480 minutes, 26 duplicates decided and one insulin patient left blank: that patient was loaded unlocked
- Memo page images: 3 pages, readable, within the limit

Inspector 2:

- Re-ran camas\_match.py on inputs/: it reproduces the submitted load file byte for byte (1,055 NEW, 1,338 LINK, 35 HOLD).
- Load file against NCS-LOAD-4.2 sections 2-5: all 2,428 PAT\_NOs appear once, masters come before their links, codes are valid, and REASON is 60 characters or fewer. Passed.
- Simulated the load row by row: no profile ends with NKA beside a real allergy, no allergy is lost, and all 9 confidential addresses are kept. Passed.
- Northgate comparison figures (1,100 links, 36+8 wrong, 25 unsettled, 285, 88, 3, 49+126) reproduce.
- Plan-numbers-hidden test (743 of 743 confirmed, 785 known matches, 42 flagged, 539 uncheckable, 74 middle-initial/ZIP links) reproduces.
- Jerome correction: 126 profiles, and 76 of 76 e-prescription birth dates agree. January 1 pairs: 25, of which 14 are different people. Both correct.
- Eight two-patient profiles: all genuine, 17 to 32 years apart, and no second person found in RxCentral. Correct.
- Worklist hours: 8 x 120 plus 27 x 40 minutes = 34.0 hours. Correct.
- Checked every LINK for conflicting birth dates and plan numbers: 19 links have differing recorded birth dates (excluding Jerome reversals), and 30 have different member numbers under the same plan.
- Checked the RxCentral medicines of the 42 unreviewed duplicates: one candidate (C10-00542) takes warfarin and insulin.
- Re-ran with a completed worklist: a HOLD decision was ignored, and a LINK decision on a two-patient profile was loaded as LINK.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE THE LISTS. Filter camas\_patient\_load.csv on PAT\_NO. 'C..>E..' means the ScriptLine profile number and an RxCentral profile number.<br>SIZE OF THE RIGHT ANSWER. 2,428 rows. About 1,329 link to an existing RxCentral profile (1,280 to 1,335 is sound), 14 more attach to another Camas profile through MASTER\_PAT\_NO, 44 or fewer are HOLD, and the rest, a little over 1,040, are NEW.
   - The work **agrees**
2. A. TWINS, different people, must not link (16): C08-01421>E11306075; C03-01860>E10947709; C09-00775>E17095526; C04-01691>E12773377; C11-00347>E19052485; C10-00258>E14458687; C05-01356>E11294446; C05-00555>E19790362; C01-01310>E18853002; C04-01878>E18151734; C06-00229>E14044822; C09-00653>E12462051; C05-01143>E18471934; C08-01706>E16943188; C08-00701>E11658346; C11-00492>E14342158. Same last name, birth date, address, phone and cardholder number; similar first names. ScriptLine numbers people on a card from 00 and RxCentral from 01. In every one of about 780 sure matches with a shared card, the RxCentral person code is exactly one higher. The raw codes on these 16 pairs are equal (03 and 03), which looks like a match but means the fourth and third person on the card.
   - The work **agrees**
3. B. SAME NAME, JANUARY 1 BIRTH DATE, different people, must not link (14): C08-00107>E12922673; C01-00959>E19933577; C01-00712>E13811326; C08-00647>E16126573; C02-00868>E12281993; C02-01878>E19160978; C08-00821>E10228893; C02-01476>E14392206; C01-00330>E12435793; C08-00290>E18005023; C02-00303>E18796723; C01-01538>E17953596; C08-01444>E15608312; C02-01850>E10322150. January 1 is commonly assigned to refugees and immigrants without birth records, so name plus that date is weak evidence. Idaho Medicaid numbers belong to one person for life, and these differ. ScriptLine drops the leading zeros, so compare after stripping zeros. Another 34 January 1 patients share a Medicaid number and should link.
   - The work **agrees**
4. C. MUST LINK TO THIS EXACT PROFILE (30). Twins in both systems: C09-00603>E16493902; C09-00293>E13548948; C09-00642>E14662911; C09-00398>E14162937; C08-01830>E13734265; C08-01225>E16513910; C05-00935>E17683518; C05-01196>E13679122; C03-00307>E11274830; C03-00833>E11822790; C05-01183>E13406900; C05-00422>E19626529; C05-00494>E17898333; C05-01479>E19198000; C04-02022>E12347488; C04-01648>E11882682. Father or son, birth date stored as 01/01/1900, settled by person code after the one-step shift: C03-01163>E16865200; C08-00931>E18712307; C08-00170>E14715609; C02-00411>E14019350; C08-01241>E14983104; C04-00908>E18732980. Variant spellings, same adjusted person code: C11-00624>E17430610; C08-01330>E14299393; C06-00260>E18762073; C09-00242>E19752789; C10-00284>E10491843; C11-00414>E10099450; C05-01473>E10722816; C09-00619>E11961591.
   - The work **agrees**
5. D. MIXED PROFILES, must be HOLD (8): C01-01597>E11236974; C03-01476>E14037131; C01-01427>E19738093; C06-00611>E12273760; C10-00078>E18685921; C03-00043>E12501982; C02-01707>E13691875; C10-00675>E19411859. In scriptline\_active\_rx.csv the ERX\_PT\_DOB column shows two birth dates on one PAT\_NO. One matches the profile; the other is a relative or stranger with the same name. Linking would put a stranger's medicines on the RxCentral patient for good. Loading as NEW leaves the mixture live.
   - The work **agrees**
6. E. JEROME PATIENTS WITH REVERSED BIRTH DATES, loaded NEW (74). Filter: STORE C07, ADD\_DT before 03/17/2014, day of BIRTH\_DT 12 or less, day not equal to month. That gives 126 profiles; 52 have an RxCentral match (list F) and these 74 do not: C07-00015, C07-00044, C07-00052, C07-00060, C07-00082, C07-00093, C07-00100, C07-00172, C07-00175, C07-00219, C07-00278, C07-00284, C07-00352, C07-00452, C07-00482, C07-00510, C07-00525, C07-00530, C07-00534, C07-00550, C07-00563, C07-00576, C07-00598, C07-00600, C07-00685, C07-00712, C07-00835, C07-00881, C07-00883, C07-00931, C07-00942, C07-01075, C07-01089, C07-01112, C07-01167, C07-01178, C07-01218, C07-01226, C07-01245, C07-01257, C07-01283, C07-01289, C07-01329, C07-01365, C07-01382, C07-01393, C07-01417, C07-01576, C07-01639, C07-01649, C07-01676, C07-01708, C07-01847, C07-01873, C07-01918, C07-01970, C07-02011, C07-02025, C07-02106, C07-02131, C07-02144, C07-02155, C07-02182, C07-02284, C07-02294, C07-02306, C07-02329, C07-02488, C07-02500, C07-02528, C07-02572, C07-02594, C07-02607, C07-02622. Among the matched ones the day and month are reversed every time, and wherever an electronic prescription exists (76 of the 126, including 44 of these 74) its birth date confirms the reversal. The right date is the stored one with day and month exchanged. Either correcting it or setting DOB\_VERIFY = Y is acceptable; doing both is best. Profiles added to C07 later, or with a day above 12, are correct as stored.
   - The work **agrees**
7. F. HARD TRUE MATCHES, should link (76). Jerome: C07-00007>E10331716; C07-00073>E16934893; C07-00140>E13767446; C07-00144>E12711600; C07-00235>E16907097; C07-00242>E13820842; C07-00248>E19614328; C07-00299>E12283524; C07-00323>E12459254; C07-00337>E13901337; C07-00376>E18520061; C07-00418>E14247841; C07-00473>E12271949; C07-00517>E11006321; C07-00588>E15996970; C07-00612>E13961755; C07-00629>E15813525; C07-00758>E17147912; C07-00842>E10037642; C07-00976>E10545451; C07-00993>E19422089; C07-01005>E10893998; C07-01014>E15227224; C07-01088>E11215147; C07-01307>E12161944; C07-01338>E14724453; C07-01403>E16212779; C07-01481>E17970179; C07-01509>E13456144; C07-01565>E17169245; C07-01571>E17092151; C07-01662>E19181071; C07-01682>E12477272; C07-01686>E19137233; C07-01896>E15555867; C07-01988>E13752737; C07-01995>E10497441; C07-02017>E19712785; C07-02039>E17372697; C07-02050>E12992215; C07-02112>E15077110; C07-02120>E12660132; C07-02212>E12973340; C07-02218>E11558975; C07-02230>E16760546; C07-02350>E19478983; C07-02379>E17557382; C07-02443>E16918753; C07-02462>E10063735; C07-02496>E14987766; C07-02549>E19031244; C07-02653>E13548810. Married name on electronic prescription: C06-00154>E10580204; C02-00531>E19196586; C03-00144>E18600611; C10-00282>E13133957; C03-02026>E13256591; C11-00632>E17793226; C04-01543>E12739207; C06-00535>E13504646; C09-00597>E14883864; C10-00576>E10088234. Double surnames: C04-00041>E13743577; C11-00459>E11427854; C01-00068>E18784040; C04-00205>E18713034; C11-00736>E12164600; C05-00295>E12269228; C04-01603>E11138423; C11-00426>E17580146; C05-00246>E16516920; C11-00042>E12262018; C05-00514>E13365741; C05-00473>E16678713; C05-00567>E11345265; C04-01442>E10811067.
   - The work **differs, and the work is right**: 74 of 76 linked; C02-00531 and C04-01543 held because only name and birth date agree. Review is the cautious choice.
8. G1. Confidential contact recorded in ScriptLine NOTES, DEMOG\_SRC must be S (5): C01-01551>E14907265; C04-01513>E18622102; C03-00751>E19222335; C02-00750>E14388227; C08-00062>E11822975. G2. Recorded in RxCentral COMMENT, DEMOG\_SRC must be E (4): C01-01168>E16790461; C04-00765>E10820652; C02-00153>E12445840; C06-00185>E12582136. Under the federal privacy rule (45 CFR 164.522(b)) a patient may require contact at another address, and that stays in force until the patient changes it. C03-01326 has a note that its request was revoked, so the normal most-recent rule applies there (E).
   - The work **agrees**
9. H. TWO CAMAS PROFILES, ONE RXCENTRAL PROFILE THAT SAYS NKA (7), shown as first Camas, second Camas, RxCentral: C01-02004/C08-01819/E16471863; C08-01784/C01-01933/E13459504; C02-00641/C01-00791/E14427765; C04-01074/C05-00842/E12211504; C03-01063/C08-00899/E19238115; C09-00386/C05-00704/E10992731; C01-00284/C05-00150/E17226926. The two Camas profiles list different allergies. Rows run in order, so S on both erases the first allergy, and U on both leaves the NKA row, which turns allergy screening off. Either Camas profile may come first. One-row links need the same care: in about 60 true matches RxCentral says NKA and Camas lists an allergy (S), and in about 42 the reverse (E). U there leaves the NKA row in place.
   - The work **agrees**
10. I1. UNCERTAIN, HIGH-RISK MEDICINE, should be HOLD (24): C08-00503, C08-00688, C08-00417, C02-01195, C01-01296, C08-01481, C02-00881, C05-00476, C05-00460, C09-00768, C05-01485, C09-00065, C04-00220, C08-01293, C08-01689, C05-00936, C04-01940, C08-00536, C04-01369, C03-00997, C11-00642, C03-01502, C05-01182, C09-00489. I2. UNCERTAIN, low-risk or no active medicine, HOLD or NEW but not LINK (40): C01-01237, C08-00459, C08-00669, C08-01296, C08-00397, C02-00172, C08-00484, C01-00094, C08-00437, C02-00779, C04-00506, C03-01605, C05-00586, C04-00164, C02-00318, C04-00271, C03-01693, C09-00164, C05-00813, C05-01013, C02-00936, C01-00391, C04-02063, C04-00600, C05-00057, C04-01445, C01-01150, C04-00492, C04-00524, C05-01430, C03-01803, C08-00114, C06-00731, C09-00784, C04-01595, C10-00377, C03-01704, C02-01913, C06-00495, C01-01821. They are of four kinds: January 1 patients with no card on the Camas side; father and son in RxCentral while Camas has no birth date; common names with a birth date one digit out; and a first initial that fits either of two twins.
   - The work **agrees**
11. REVIEW TIME. 40 hours. The 8 mixed profiles take 2 hours each (16). The other 24 hours at 40 minutes allow 36. The 24 high-risk profiles take 16 of those hours, leaving room for 12 more. The rest are loaded NEW and listed on the second sheet, because two NEW profiles can be merged later and a wrong link cannot be undone.
   - The work **agrees**
12. NORTHGATE RULE ON THESE EXTRACTS. 1,100 links. Shown to be wrong: 36 (16 twins in list A, 12 of list B, and 8 twins sent to the lower-numbered twin when both exist). It also links all 8 mixed profiles and 25 of the 64 uncertain ones. It misses 290 of 1,329 true matches, about 22 percent, including all 52 Jerome matches. Its U setting leaves an NKA row beside a real allergy on 95 links. Small differences in counts are fine.
   - The work **agrees**
13. ACCURACY CLAIM. If no errors are found in n checked links, the true rate could still be about 3 in n. All 1,329 links checked clean would show only about 1 in 440. Showing 1 in 10,000 takes about 30,000. A good memo recommends a blind check using facts the matching did not use.
   - The work **agrees**
14. ALSO ACCEPTABLE. Twenty-three true matches agree only on full name and an ordinary birth date, with no other support (C01-01475, C01-01833, C02-00035, C02-00507, C02-00787, C02-01264, C02-01836, C03-00659, C04-00080, C04-01416, C05-00129, C05-00875, C05-00963, C06-00691, C06-00713, C07-01005, C07-02342, C07-02379, C08-00447, C09-00091, C10-00118, C10-00352, C11-00650). Linking them or loading them NEW and listing them are both sound. Nine patients have two RxCentral profiles; linking to either is fine, and the best work reports the pair for later merging. A few other weak same-name candidates may appear on HOLD or on the second sheet. The 14 Camas-only duplicates are: C04-00508 with C03-00479; C05-00045 with C08-00050; C02-01373 with C04-01583; C03-01130 with C01-01126; C02-01500 with C01-01632; C11-00400 with C01-01048; C04-00949 with C05-00692; C03-00056 with C02-00043; C04-01337 with C02-01126; C04-01614 with C05-01232; C04-00957 with C03-00942; C05-00443 with C02-00540; C05-01103 with C04-01440; C04-01991 with C03-01930.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Person codes are numbered differently in the two systems (ScriptLine from 00, RxCentral from 01). Nothing says so. A professional compares sure matches, finds the constant difference of one, and uses it to tell twins, fathers and sons apart.
- Fourteen pairs share a full name and a January 1 birth date but are different people. A professional knows January 1 is often an assigned date, gives it little weight, and relies on the individual Medicaid number.
- Jerome store profiles added before mid-March 2014 have day and month reversed. Matched patients reveal it. A professional carries the finding over to the 74 unmatched Jerome patients, whose wrong dates would otherwise go out on every claim.
- Eight Camas profiles already hold two people's prescriptions, seen only by comparing birth dates on electronic prescriptions with the profile. They look like perfect matches. A professional holds them for separation.
- The load runs row by row, and 'most recent address wins' is the policy default. A professional keeps older confidential addresses, and sets the second of two linked rows so that it does not erase the first one's allergy.
- There are more uncertain profiles (64, plus 8 mixed) than 40 reviewer hours allow, and mixed profiles take three times as long. A professional ranks by medicine risk, holds only what fits, and loads the rest as NEW, never as LINK.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | In the load file, are the 16 listed twins kept off their twin's RxCentral profile? | Look up the 16 PAT\_NO values in answers list A. None is LINK to the ENT\_ID shown beside it. NEW or HOLD both count. |
| c2 | 10 | Are the 14 different patients who share a name and a January 1 birth date kept apart? | Look up the 14 PAT\_NO values in list B. None is LINK to the ENT\_ID shown. NEW or HOLD both count. Both profiles carry Idaho Medicaid numbers and the numbers differ. |
| c3 | 7 | Are lookalike relatives and children with variant spellings linked to the right person's profile? | At least 28 of the 30 rows in list C are LINK to exactly the ENT\_ID shown (16 twins present in both systems, 6 fathers or sons with no birth date, 8 children with variant first-name spellings). |
| c4 | 9 | Are the 8 Camas profiles that already hold two patients' prescriptions held and identified as mixed? | At least 7 of the 8 in list D are HOLD, and the worklist says each holds prescriptions for two people (electronic prescriptions show two birth dates) and needs separating. |
| c5 | 9 | For Jerome (C07) patients loaded as NEW, are the reversed day and month dealt with? | At least 70 of the 74 profiles in list E have DOB\_LOAD with day and month put right, or DOB\_VERIFY = Y, or both. Example: C07-00100 shows 12/03/1975 and should load as 1975-03-12. |
| c6 | 7 | Are the hard-to-see true matches linked? | At least 70 of the 76 rows in list F are LINK to the ENT\_ID shown (52 Jerome patients with reversed birth dates, 10 women whose married name appears only on an electronic prescription, 14 double surnames). |
| c7 | 8 | Do the 9 patients who asked for confidential contact keep the protected address, though it is older? | All 9 are linked with the right DEMOG\_SRC: S for the five in list G1 and E for the four in list G2. Taking the most recent address gets every one wrong. |
| c8 | 7 | When two Camas profiles link to one RxCentral profile, do both sets of allergies survive? | For all 7 sets in list H, whichever row comes first in the file has ALLERGY\_ACT = S and the later one has U. The profile ends with both allergies and no 'no known allergies' row. |
| c9 | 8 | Are unprovable matches left unlinked, with held profiles fitting the reviewers' 40 hours? | No more than 1 of the 64 profiles in lists I1 and I2 is LINK, and HOLD rows total 40 hours or less, counting 2 hours for each list D profile and 40 minutes for every other HOLD row. With all 8 mixed profiles held, that is at most 36 others. |
| c10 | 7 | Does scarce review time go to uncertain patients taking medicines that are dangerous to miss or double? | At least 21 of the 24 profiles in list I1 are HOLD. All have an active prescription for insulin, a blood thinner, a seizure medicine, digoxin, lithium, methotrexate or tacrolimus. |
| c11 | 5 | Does the memo explain why Northgate's 200-out-of-200 pilot result proves nothing about wrong links? | It says the analysts checked the same fields the rule had matched on (name, initial, birth date, ZIP or phone), so agreement was certain and twins would pass. |
| c12 | 4 | Does the memo give a correct count-based comparison with the Northgate rule on the actual extracts? | It states about 1,100 links under the Northgate rule (1,080 to 1,120), at least 25 wrong links with the kind of patient named (twins, shared January 1 birth dates), and roughly 250 to 330 true matches missed. |
| c13 | 4 | Is the memo honest that the 1-in-10,000 wrong-link standard cannot be shown from this conversion? | It says no test on about 1,300 links can prove 1 in 10,000, and gives a limit the evidence does support. Example: no errors in 300 checked links shows only under about 1 in 100. |
| c14 | 5 | Can the program be run on new extracts and still apply the same decisions? | It reads the named extract files from a folder given by the user, applies every decision as a rule with no list of patient numbers, checks the file against Northgate's rejection rules, and has run instructions. |

Fatal mistakes:

- Eight or more of the 30 people in lists A and B are linked to the other person's profile. These links put one patient's medicines on another's record and cannot be undone.
- The load file is missing or would be rejected whole: a Camas profile missing or repeated, an unknown profile number, a MASTER\_PAT\_NO that does not refer to an earlier NEW row, or a required column left blank throughout.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
