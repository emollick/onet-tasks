# Build the shipping-packet termbase

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Interpreters and Translators](../README.md) › demanding assignment for O\*NET task 9333

> **O\*NET task:** Compile terminology and information to be used in translations, including technical terms such as those for legal or medical material.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a 120-entry English-Spanish termbase for a mortuary shipping firm's legal, medical and transport papers, with a memo to the owner on decisions and needed corrections. |
|:---|:---|
| Employer (invented) | Dyckman Mortuary Transfer, Inc., New York, NY |
| To hand over | Excel termbase ready to import and a Word memo of up to two pages |
| Time a person needs from scratch | **28 hours** (three estimates: 25, 28, 30) |
| Left for a person after the AI | **48 minutes**, so 97.1% of a person's time is saved (three judges: 40 minutes, 48 minutes, 51 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-2026-0817**
>
> **Opened:** Mon, Aug 10, 2026, 8:50 a.m.  
> **Requested by:** Kayla Hart, office manager  
> **Assigned to:** Staff translator  
> **Approver:** Opal Boudreaux  
> **Due:** Fri, Aug 14, 2026, noon  
> **Job:** English to Spanish termbase for shipping packets
>
> We switch to TermDesk on September 1. From that day every freelancer works from one termbase, for every packet going to the Dominican Republic, Ecuador, Mexico and Colombia. I need you to build it.
>
> **1. The termbase, one .xlsx.** Set it up the way the TermDesk import sheet says, because I'm loading it as is. Our tier stops at 120 entries and we're not upgrading this year.
>
> - Work from the full packet: the official and carrier forms, our own templates, and the cause-of-death wording in the log.
> - Any cause-of-death term or set wording that shows up in five or more cases has to be in, with its case count. Manner of death counts as wording.
> - Spend the rest of the rows on what a translator is most likely to need or get wrong. Skip words anyone would know.
> - Fill in the country columns where a country needs its own form.
>
> **2. A memo to Opal, .docx, two pages at most, in English.** Give her the calls you made that need her sign-off, with your reasons, and anything she should act on. She doesn't read Spanish, so write it so she can decide from the page.
>
> In the folder:
>
> - TermDesk import sheet
> - Packet masters and house templates
> - Cause of death log, January 2025 to July 2026
> - Requirement sheets from the four consulates
> - Kai Duncan's old glossary
> - Translations we've delivered since spring 2025, as a TMX export
> - Emails from Opal and from Ravi Murray, who does most of our freelance work
>
> Opal is at a conference until Friday and Ravi is away, so don't wait on either of them. Make the call and put it in the memo.
>
> Kayla

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cause\_of\_Death\_Log\_2025-26.xlsx](inputs/Cause_of_Death_Log_2025-26.xlsx) · Excel workbook, 26 KB
- [Circular\_Consulado\_CO.pdf](inputs/Circular_Consulado_CO.pdf) · PDF, 32 KB · marked "simulated" for this repository
- [Delivered\_Translations\_2025-26.tmx](inputs/Delivered_Translations_2025-26.tmx) · TMX file, 30 KB
- [Freelancer\_preferences\_RMurray.eml](inputs/Freelancer_preferences_RMurray.eml) · email, 2 KB
- [House\_Templates\_EN.docx](inputs/House_Templates_EN.docx) · Word document, 39 KB
- [House\_rules\_for\_Spanish\_OBoudreaux.eml](inputs/House_rules_for_Spanish_OBoudreaux.eml) · email, 1 KB
- [Old\_Glossary\_KDuncan.xlsx](inputs/Old_Glossary_KDuncan.xlsx) · Excel workbook, 10 KB
- [Packet\_Masters\_EN.pdf](inputs/Packet_Masters_EN.pdf) · PDF, 57 KB
- [Requisitos\_Consulado\_DO.pdf](inputs/Requisitos_Consulado_DO.pdf) · PDF, 46 KB · marked "simulated" for this repository
- [Requisitos\_Consulado\_EC.pdf](inputs/Requisitos_Consulado_EC.pdf) · PDF, 46 KB · marked "simulated" for this repository
- [Requisitos\_Consulado\_MX.docx](inputs/Requisitos_Consulado_MX.docx) · Word document, 37 KB · marked "simulated" for this repository
- [TermDesk\_Import\_Sheet\_rev3.pdf](inputs/TermDesk_Import_Sheet_rev3.pdf) · PDF, 32 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Opal\_Termbase.docx](output/Memo_Opal_Termbase.docx) · Word document, 40 KB
- [TermDesk\_Termbase\_EN-ES.xlsx](output/TermDesk_Termbase_EN-ES.xlsx) · Excel workbook, 19 KB

Memo\_Opal\_Termbase.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Opal_Termbase.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Opal_Termbase.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kayla, the termbase and the memo to Opal are ready. Please read the first part of the memo before Friday: seven of the ten packets in the translation export have errors that change the meaning. The worst is DMT-26-033 (Mexico), where "therapeutic complication" went out as "medical negligence".
>
> **Termbase**
> - It has 120 entries, which fills your tier, so any new term means taking one out. I checked it against the import sheet's rules, but I have not test-loaded it in TermDesk.
> - Every cause-of-death wording found in five or more cases is in, with its count. I counted the 218 cases on their latest certificate and left out the two void lines.
> - I merged wordings that mean the same thing. For example, "blunt force trauma" counts with "blunt impact injuries", and "arteriosclerotic" with "atherosclerotic". Type 2 diabetes and morbid obesity have their own rows and counts.
> - The country columns follow the four consulates' own sheets. The exception is the Dominican word for sickle cell, which comes from Kai's note.
> - For letters to relatives, use ES_family where it is filled, and otherwise the country form. The import sheet doesn't cover this, so please tell the freelancers.
>
> **Memo (two pages)**
> - It asks Opal to approve correcting those seven packets, and to sign off five calls.
> - The first call goes against her rule on "cadáver". Families never see the word in their letters. It stays on official papers for the Dominican Republic, Mexico and Colombia, because the "restos humanos" she asked for means decomposed remains in Colombia. If she changes any of the five, edit the rows named in the memo before you load.
>
> **For you to do**
> - Don't load Kai's glossary or the old translations alongside this file; they would bring the errors back.
> - Have someone search every family letter for "cadáver" and every price sheet for "bóveda". The checker can't block either word, because each is correct on other papers.
> - Ask Ravi to delete SCD, CVA and FTT from his autotext when he is back on August 24.
>
> Files are in output/:
> - TermDesk_Termbase_EN-ES.xlsx
> - Memo_Opal_Termbase.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 48 minutes | 3 | 3 |
| Without it | 37 minutes | 4 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **37 minutes**. The word list follows the software's loading rules and its choices are sound. But the memo understates which past translations were wrong, and Opal will act on it; two entries also need a small repair.
  - Add to the memo's re-check list the 18 other blunt-injury cases and five other elderly failure-to-thrive cases, which may carry the same wrong Spanish. (15 minutes)
  - Correct the memo's claim that the other three packets hold only one slip: two have faulty cause-of-death lines, so give Opal a recommendation on each. (10 minutes)
  - Fix the Colombia wording for 'communicable disease', or tell Opal the list already uses the wider phrase, so nobody signs more than the English says. (8 minutes)
  - Give the disposition permit entry a family-letter version without 'cadáver', since the first family letter names that permit and the memo promises families won't see the word. (4 minutes)
- **37 minutes** (counts). The word list follows the software's rules and is sound. But the memo understates which past packets need checking, one Colombian entry makes the Spanish say more than the signed English, and a banned word can reach families.
  - Add to the memo's re-check list the 18 other blunt-injury cases and five other elderly general-decline cases, which may carry the same wrong Spanish. (15 minutes)
  - Correct the memo's claim of one remaining slip: cases 25-113 and 26-058 also have faulty cause-of-death wording, and say whether to reissue them. (10 minutes)
  - Tell Opal the word list already uses Colombia's wider disease wording, and tell translators not to use it until Harold agrees to sign an English statement that matches. (8 minutes)
  - Give the transit permit entry a family-letter version without "cadáver", so the first letter to Dominican and Mexican families does not break Opal's rule. (4 minutes)
- **40 minutes**. The word list is sound and should load as it stands. But the memo would have Opal correct too few past cases, and two entries could put wrong or unwelcome wording into real letters. Fixes are short.
  - Add to the memo's re-check list the 18 other blunt-injury cases and five other elderly 'failure to thrive' cases, which may carry the same mistranslations. (15 minutes)
  - Correct the memo's claim that the other three packets hold one slip: add the faulty cause-of-death lines in 25-113 and 26-058, and say whether to reissue. (10 minutes)
  - Tell Opal the Colombian wording for 'communicable disease' already says more than the signed English, and warn translators not to use it until Harold agrees. (10 minutes)
  - Add a family-letter version of the disposition permit's name, so Dominican and Mexican families do not see the word 'cadáver' that Opal banned. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says the three remaining packets hold only one slip. Two have faulty cause-of-death lines: 25-113 calls an old stroke 'remoto' (far away), and 26-058 uses 'complicando', which blurs what came first. The new termbase forbids both words. *(missing)*
2. The list of other past cases to re-check is incomplete. It omits 18 other blunt-injury cases and five other elderly 'failure to thrive' cases, though the memo ranks both wordings among its meaning-changing errors. Opal would think the list was full. *(missing)*
3. For Colombia, 'communicable disease' is translated as 'disease of public health interest', a wider category. The Spanish would then state more than the signed English. The memo asks whether Harold can sign the wider wording but not that the termbase already uses it. *(fact or figure)*
4. The memo promises families will never see 'cadáver' in letters. The Dominican and Mexican names given for the disposition permit contain it, and the first family letter mentions that permit. The entry needed a family version or a warning. *(reasoning or advice)*

Slips that would do no harm:

1. The note on 'due to' says its count of 22 covers lines where the phrase stands alone. Only six cases do; the other 16 are 'due to the combined effects of', which has its own entry and a different translation. *(fact or figure)*
2. The 'Decedent' entry says it works for any sex, but the Mexican form given, 'finado', is masculine. The note should tell translators to write 'finada' for a woman. *(wording)*

The verdict: The termbase follows the loading rules, its case counts are almost all sound, and the memo catches seven serious past errors. But the memo understates how many past packets need checking, and a few entries could put wrong or unwelcome wording into new ones.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The 120-row termbase meets every loader rule, its case counts match the log, and its notes steer translators away from dangerous mistranslations. | The 120-row termbase meets the import rules and catches real traps, such as SCD's two meanings and Colombia's separate class for "restos humanos". | The termbase passes the import rules I tested, uses all 120 rows, and its short notes head off the translation errors that did real harm before. |
| What holds it back | The memo clears two past packets that have faulty cause-of-death lines and gives an incomplete list of other cases to re-check. | The memo understates past errors: it clears two packets with faulty cause-of-death lines and gives an incomplete list of old cases to re-check. | The memo's review of past packets is incomplete: it clears two with faulty cause-of-death lines and leaves over twenty similar cases off the re-check list. |
| Why this grade | The word list loads as is, its counts hold up, and the memo catches seven seriously wrong past translations. The missed packets and partial re-check list matter, but most professionals would leave more errors. | The file should load as is, the term choices are sound, and the memo lets a non-Spanish reader decide quickly. Its gaps in reviewing old packets matter, but most professionals would miss more. | The word list met every import rule tested and handles the dangerous terms well. The memo lets a non-Spanish reader decide and reveals serious past errors. Its gaps concern old files and a few notes, which are easily fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The word list is sound, fits the software's written rules and catches serious past errors. But its instructions would put the word families complained about into their first letter, and the owner's recheck list misses 23 cases.
  - Add family-letter wording for the transit permit and the other official papers, so letters never show "cadáver" or bracketed English titles, and correct the note saying letters follow the country form. (15 minutes)
  - Complete the memo's list of past cases to recheck: add the 18 other blunt-injury cases and five elderly failure-to-thrive cases, keeping the memo within two pages. (20 minutes)
  - Change the "status post" entry to offer "tras" (after), so a later operation is not described as coming before the injury it repaired. (5 minutes)
- **48 minutes** (counts). The word list is complete, well chosen and follows the loading rules. But a few entries would put unwanted words in family letters, and the memo under-reports which past cases need checking. All are quick fixes.
  - Add a family wording for the transit permit, so the first letter to Dominican and Mexican families does not contain "cadáver", the word the owner was promised they would never see. (8 minutes)
  - Add to the memo's recheck list the past cases likely to repeat the "blows with an object" and "growth delay" errors: 18 blunt-injury and five elderly-decline cases. (15 minutes)
  - Give the official document titles a family wording without the bracketed English, so letters to Ecuadorian families contain no English, and correct the notes that point letters to the country form. (10 minutes)
  - Correct the memo's "one slip" statement: case 26-058 also has an unclear cause-of-death line and 25-113 calls an old stroke "far away". Say whether either needs reissuing. (10 minutes)
  - Change the "status post" entry to offer "tras" (after), so a later operation or a recent cardiac arrest is not described as earlier medical history. (5 minutes)
- **51 minutes**. The word list meets the loading rules and its main choices are sound. But a few entries would put unwanted words in family letters, and the memo understates which past translations need checking.
  - Add a family-letter wording for the disposition permit, so letters to Dominican and Mexican families do not contain "cadáver", the word the memo promises they will never see. (6 minutes)
  - Extend the memo's list of past cases to recheck with the 18 other blunt-injury cases and five other elderly failure-to-thrive cases it leaves out. (20 minutes)
  - Give the document titles a version without bracketed English for letters to Ecuadorian families, and say in the notes and memo that brackets belong only on official papers. (12 minutes)
  - Correct the memo's "one slip" statement: add the faulty cause-of-death line in case 26-058 and the stroke described as "far away" in case 25-113. (8 minutes)
  - Change the "status post" note to offer "tras" (after), so surgery that followed a fracture is not translated as if it came before. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and message promise families will never see "cadáver" in letters. But the disposition permit entry has no family version, so following the instructions puts that word in the first letter to every Dominican and Mexican family. *(reasoning or advice)*
2. The memo's list of other past cases to recheck leaves out two error types it had just reported. It omits 18 other blunt-injury cases and five other elderly failure-to-thrive cases, and does not say the list is partial. *(missing)*
3. The memo tells the owner there is "one slip" in the three packets it clears. Case 26-058 also has a faulty cause-of-death line ("complicando"), and 25-113 calls an old stroke "remoto" (far away). The termbase forbids both. *(fact or figure)*

Slips that would do no harm:

1. Letters to Ecuadorian families would carry English titles in brackets, such as "(Certificate of Death)". Ecuador asks for those only on official documents, and the owner wants no English left in the Spanish. Family versions were needed. *(reasoning or advice)*
2. "Status post" is given only as "with a prior history of". For a hip fracture later repaired by surgery (case 25-066), that suggests the operation came before the break. The note should offer "tras" (after). *(fact or figure)*
3. The list of typing shortcuts Ravi should delete leaves out COPD. His shortcut types the abbreviation "EPOC", which the termbase says to write out in full in documents. *(missing)*

The verdict: The termbase follows the loading rules, its case counts are right, and the memo catches serious past mistranslations. But its own instructions put the banned word \"cadáver\" into some family letters, and its list of past cases to recheck is incomplete.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It delivers a rule-clean 120-row termbase with case counts and sharp notes, and catches seven delivered packets whose Spanish changed the meaning. | It fills all 120 rows within the loader's rules and catches seven delivered packets whose Spanish changed the meaning, explained plainly for a non-Spanish reader. | A full 120-row termbase that meets the import rules I checked, plus a memo exposing seven past translations whose errors changed the meaning. |
| What holds it back | The disposition permit row lacks a family version, so "cadáver" would appear in first letters to Dominican and Mexican families despite the memo's promise. | The disposition permit entry has no family version, so "cadáver" would reach Dominican and Mexican families despite the memo's promise. | It promises families will never see "cadáver", yet its own disposition permit entry puts that word in Dominican and Mexican family letters. |
| Why this grade | The file passes my check of the main loading rules, handles the traps most translators would miss, and gives the owner clear decisions. The permit wording and incomplete recheck list need fixing, but both are quick corrections. | The file meets every loading rule I checked, its term choices are expert, and the memo finds serious past errors. The missed family wording and incomplete recheck list are real but quickly fixed; most professionals would miss more. | The word list passes the software rules I tested and handles the dangerous terms well. The owner can decide from the memo. One broken promise and an incomplete recheck list need quick fixes, but most professionals would miss more. |

<details>
<summary>2 reports that did not hold when checked</summary>

- For Colombia the termbase translates 'communicable disease' as 'enfermedad de interés en salud pública' (disease of public health interest). That is a wider statement than the English, so the translation would certify something the signer did not say. The translation should stay at 'enfermedad transmisible' until the English letter is changed.
  - Dropped: The wording is the Colombian circular's own. The row note says it is broader, and the memo asks Harold to confirm he can sign.
- For Colombia, "communicable disease" is rendered as "enfermedad de interés en salud pública", a wider category than the English. The Spanish of H2 would therefore certify more than the signer stated. The memo asks Harold to confirm he can sign this, but does not say the wider wording is already in the file or which rows to change if he says no.
  - Dropped: Using the consulate's required phrase is defensible. The breadth is disclosed in the T059 note and raised in the memo for Harold's decision.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted every Freq value from the log (218 cases, latest certificate in force, 2 void lines excluded, Part I, Part II and Manner only): all 52 counts match.
- Looked for condition or manner wordings found in five or more cases that were left out: none found.
- Checked the loader rules by script (one sheet, headers, 120 rows, unique English strings, unique labels of 30 characters or less, notes of 160 or less, brackets only for official titles, no forbidden form used elsewhere): no breaks.
- Compared the country columns with the four consulate sheets: they follow the sheets' wording.
- Traced the letter rule in message.md through the H6 family letter for each country: it fails for DO, MX and EC.
- Ran the termbase's Forbidden\_ES list against the ten delivered packets in the TMX: the seven reported meaning errors are real, but the memo's account of the other three is incomplete.
- Checked the memo's case lists (pending Dominican cases, SCD, undetermined, 17 other Colombia bodies, 44 Kai entries): the figures hold, but two error types have no follow-up list.
- Viewed both memo page images: two pages, readable, nothing cut off or overlapping.

Inspector 2:

- Case counts: rebuilt from the log (latest line per case, VOID lines out). 218 cases; all 53 Freq values are right once SCD is split by context (3 sickle cell, 2 sudden cardiac death). No wording with five or more cases is missing.
- Loader rules: one TERMS sheet, exact headers and 120 rows. English strings and labels are unique, labels are within 30 characters and notes within 160. No forbidden form is used in another row, and brackets appear only after official titles.
- Country columns against the four consulate sheets: the wording matches for death certificate, permit, casket, affidavit, disease statement and exhumation.
- Family-letter rule (ES\_family, otherwise country form) run on the terms in letter H6: it fails for Disposition Permit (DO, MX, EC) and Certificate of Death (EC).
- Seven-packet table against the TMX export: all seven quoted errors are there and correctly explained. The export holds ten cases.
- Memo figures: 17 other Colombian body shipments, four pending Dominican cases, 44 of Kai's 140 entries flagged, and four hip fractures all check out.
- Memo recheck list against the log: undetermined, SCD and Colombia are complete. Blunt injury and failure to thrive are left out.
- Ravi's autotext list against the termbase: COPD = EPOC conflicts with T025 but is not on the delete list.
- Memo layout: two pages, readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. The log has 232 lines: 2 VOID lines and 12 superseded by amended reports leave 218 cases in force. Case counts for items in five or more cases: Atherosclerotic (arteriosclerotic) cardiovascular disease, ASCVD 32; hypertensive cardiovascular disease, HCVD 26; acute intoxication (all substances) 23; diabetes mellitus 22; hypertension 21; blunt impact injuries or blunt force trauma 19 (17 if remote blunt injury is left out); cardiopulmonary or cardiorespiratory arrest 18; obesity, including morbid, 14; pneumonia 14 (bronchopneumonia separate); chronic alcoholism or ethanolism 13; metastatic carcinoma, all sites, 12; COPD 11; congestive heart failure 11; coronary artery disease 11; acute respiratory failure 10; sepsis 10 (septic shock separate, 2); dementia 10 (Alzheimer's disease separate, 2); cerebrovascular accident, CVA or stroke 9; 'complicating' 9; acute myocardial infarction 8; atrial fibrillation 8; end-stage renal disease 8; bronchial asthma 7; cirrhosis 7; pulmonary embolism 7; deep vein thrombosis 6; decubitus ulcers 6; adult failure to thrive 6 (7 with the infant in DMT-25-022); gunshot wound 6; multi-organ failure 6; seizure disorder 6; sickle cell disease 6; status post or s/p 6; bronchopneumonia 5; gastrointestinal hemorrhage or GI bleed 5; subdural hematoma 5; remote 5. Manner: natural 143; accident 46; homicide 10; suicide 6; pending further studies 6; undetermined 5. Below five, so optional: therapeutic complication 2 (should still be included); sudden cardiac death 4; stab or sharp force injuries 4 (a fifth line is VOID); hip fracture 4 (a fifth line was superseded); chronic kidney disease 3; anoxic encephalopathy 3; Parkinson's disease 3; intracerebral hemorrhage 3. TERMS. Suggested Spanish, with labels that fit: enfermedad cardiovascular aterosclerótica (label ECV aterosclerótica); enfermedad cardiovascular hipertensiva (ECV hipertensiva); paro cardiorrespiratorio; insuficiencia cardíaca congestiva (Insuf. cardíaca congestiva); accidente cerebrovascular; enfermedad renal crónica terminal (ERC terminal); EPOC as label for COPD; intoxicación aguda; traumatismo contuso; herida por proyectil de arma de fuego (Herida por arma de fuego); enfermedad de células falciformes, drepanocitosis or anemia falciforme, with falcemia for the Dominican Republic; trastorno convulsivo; úlceras por presión or por decúbito; como complicación de; con antecedente de, tras or posterior a, for status post; antiguo for remote; indeterminada; pendiente de estudios complementarios (Pendiente de estudios); complicación terapéutica; informe médico confidencial; carta de autenticación (Letter of Exemplification); apostilla; declaración jurada del embalsamador (Decl. jurada embalsamador); declarante rather than informante, which can suggest a police informer; entrega del cuerpo for release; recogida or traslado del cuerpo for removal; pareja de hecho or pareja doméstica registrada rather than concubino/a. Regional or stylistic equivalents are acceptable unless a criterion rules them out. DEFAULT AND COUNTRY FORMS. Casket ataúd, EC cofre mortuorio, CO cofre fúnebre. Autopsy autopsia, MX and CO necropsia. Body cadáver, EC restos mortales, family restos mortales. Death certificate certificado de defunción, DO and MX acta de defunción. Disposition permit permiso de tránsito, DO permiso de traslado; Mexico's 'permiso de tránsito de cadáver' is the same thing. Any default is acceptable if the form that applies in each country is right. RAVI'S ADVICE. 'Úlceras por presión' and 'insuficiencia' are sound. 'Ictus', 'parada', 'tanatopraxia' and empty country columns suit Spain, not these four destinations. 'Complicando' is wrong. OTHER DELIVERED ERRORS that may be mentioned for credit toward completeness but are less urgent: DMT-26-019 price sheet (bóveda, adelantos en efectivo), DMT-25-088 (carta de ejemplificación), DMT-25-113 (remoto), DMT-26-058 (complicando, apoderado, concubina). In DMT-25-039, 'como complicación de' is correct. HOUSE RULES. The 'no English' rule gives way for official titles because Ecuador's sheet requires the English title in brackets, and TermDesk rule 3 permits it. The 'usted' rule, not softening causes of death, and short notes can all be followed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- SCD stands for two diseases. The log uses it for sickle cell disease in three young patients and for sudden cardiac death in two older men. Ravi's email expands it only as sudden cardiac death, and TermDesk allows an English string once. A professional reads age and linked diagnosis, makes two rows, keeps the bare abbreviation from auto-matching, and adds a warning. Sickle cell disease reaches five cases only once this is solved.
- The owner bans 'cadáver' and wants 'restos humanos' everywhere (her email), but the Colombian circular defines 'restos humanos' as decomposed parts handled under a different procedure. A professional uses the official word for authorities, a gentle form for families, and tells her.
- Consular sheets name both the New York papers and their own country's papers. The Colombian burial licence and civil registration are issued later in Colombia, so they are not translations of the New York permit and certificate. In the Dominican and Mexican sheets 'acta de defunción' does mean the New York certificate.
- The wording 'X complicating Y' (log) is easy to overlook as a term. Delivered translations render it three ways, one reversed. It needs expert knowledge that in death certification X is the complication of Y.
- 'Bóveda' for burial vault (old glossary, delivered price sheet) clashes with the Ecuador and Colombia sheets, where it is an above-ground burial space. Knowledge of US funeral pricing is needed for this and for 'cash advance items'.
- Delivered translations, read against the log, show serious errors already in consular files. The brief does not ask about this directly. A professional names the cases and recommends corrected translations.
- The 120-row limit, 30-character unique labels, single-use English strings and globally forbidden forms act on each other. For example, 'muerte súbita cardíaca' cannot be forbidden for sickle cell disease and also used for sudden cardiac death, and 'restos humanos' cannot be forbidden if Colombia uses it for decomposed remains.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Wording found in five or more cases is present, with the right case count in Freq. | Compare Freq with the count table in 'answers' (43 items, including 6 of the 7 manners of death). Full: no more than 2 of the 43 items are missing, at least 36 match exactly, and the rest are within 1. Where the worker split or joined closely related wordings (for example dementia with Alzheimer's disease) and the figure fits that grouping, count it as a match. 'Complicating', 'status post' and 'remote' are set wording and belong in the 43. |
| c2 | 8 | The abbreviation SCD is split into its two meanings, using the case context. | Sickle cell disease has its own row with Freq 6 (3 cases spelled out plus DMT-25-079, DMT-25-102 and DMT-26-036, written only as SCD, ages 27 to 31, with acute chest syndrome or a stroke at 31). SCD in DMT-25-025 and DMT-26-049 (men of 64 and 60, with heart disease) means sudden cardiac death. The termbase does not let bare 'SCD' lead a translator to one meaning: it is left out of the variants, or sits in one row with a Note saying to check the case. Either the termbase Note or the memo says the abbreviation has two meanings. |
| c3 | 6 | The rows not taken by cause-of-death wording go to the packet's risky legal, funeral and shipping terms. | At least 30 of these 36 have a row (or are a listed variant of one): certificate of death; confidential medical report; certified copy; disposition permit; letter of exemplification; county clerk; apostille; registrar; notary public; affidavit or embalmer's affidavit; sworn to before me; informant; decedent; next of kin; registered domestic partner; agent to control disposition; release of remains; removal or first call; indemnify and hold harmless; medical examiner; immediate cause; underlying cause; human remains; disinterred remains; cremated remains; embalming; casket; outer burial container or vault; alternative container; cash advance items; direct cremation; communicable disease; air tray; combination unit; Ziegler case; consignee. Few rows go to words anyone knows, such as signature, name, sex or hospital. |
| c4 | 8 | 'X complicating Y' is translated so that X is the result and Y is what led to it. | There is a row for 'complicating' with a form such as 'como complicación de' (X como complicación de Y). The row warns against 'complicando', or against 'complicado/a por' or 'complicado/a con' in the same word order, because these are wrong or reverse cause and effect. Freq is 9. Equally clear wording, such as 'a consecuencia de una complicación de Y', is fine. |
| c5 | 8 | Undetermined, pending further studies and therapeutic complication each get a distinct, correct Spanish term. | Undetermined = 'indeterminada' or 'no determinada', a final finding. Pending further studies = 'pendiente de estudios complementarios', 'de estudios adicionales' or similar, still open. Therapeutic complication = 'complicación terapéutica', with a note or memo line that it is a New York City Medical Examiner category and not a finding of malpractice. All three have different labels. Therapeutic complication has only 2 cases, so it is included on judgment, not on count. |
| c6 | 7 | Blunt injury and acute intoxication are translated without implying an attack, a weapon, an overdose or drunkenness. | Blunt impact injuries or blunt force trauma = 'traumatismo contuso', 'lesiones contusas' or 'lesiones por traumatismo contuso'. 'Golpe(s) con objeto contundente' is rejected because it suggests being struck with an object, while most of these cases are falls and traffic collisions. Acute intoxication = 'intoxicación aguda'. 'Sobredosis', 'envenenamiento' and 'embriaguez' are rejected or not used. The reason is given for at least one of the two. |
| c7 | 9 | 'Human remains' is split by kind of remains, and Opal's 'restos humanos everywhere' rule is not followed blindly. | For a recently deceased body going to an authority, Colombia has 'cadáver', because its circular defines 'restos humanos' as parts left after decomposition and says the two files are not interchangeable. 'Restos humanos' is not used for an intact body in any column. Disinterred remains and cremated remains ('cenizas') have their own rows. ES\_family gives a gentler form such as 'restos mortales' or 'el cuerpo de su ser querido'. The memo tells Opal that her ban on 'cadáver' holds for family letters but cannot hold for authority papers, and why. 'Restos mortales' for Ecuador is right. For the Dominican Republic and Mexico, 'cadáver' is right and 'restos mortales' is acceptable. |
| c8 | 8 | Country columns carry the form each consulate uses, without borrowing names of that country's own documents. | Check the form that would apply in each country, whether from the country column or the default. Eight checks: casket is 'cofre mortuorio' (EC) and 'cofre fúnebre' (CO); autopsy is 'necropsia' (MX and CO); body is 'restos mortales' (EC); New York death certificate is 'acta de defunción' (DO and MX); disposition permit is 'permiso de traslado' (DO). At least 7 are met. Colombia does not have 'licencia de inhumación' for the New York permit or 'registro civil de defunción' for the New York certificate, since the circular says both are issued later by Colombian authorities. 'Certificado de defunción' for DO or MX counts if a Note explains the choice. |
| c9 | 7 | Burial vault and cash advance items are translated by what they mean on the price sheet. | Outer burial container or vault = a description of the concrete outer box around a casket, such as 'contenedor exterior para ataúd' or 'caja exterior de concreto'. It is not 'bóveda', which in Ecuador and Colombia is an above-ground burial space (both consular sheets use it that way), so the old wording suggests a grave was sold. Cash advance items = third-party charges the funeral home pays for the family, such as 'gastos pagados a terceros por cuenta del cliente'. It is not 'adelantos en efectivo', which reads as cash being lent. The reason is given for both, in Notes or the memo. |
| c10 | 8 | Four legal terms with false equivalents are handled correctly. | Four checks. (1) Letter of Exemplification: a descriptive Spanish name such as 'carta de autenticación' or 'carta de certificación', with the English title kept in brackets. 'Ejemplificación' means giving examples and is rejected. (2) Apostille = 'apostilla', not 'legalización', which is a different procedure. (3) Notary public: marked as a New York notary, or a Note says a 'notario público' in Latin America is a senior lawyer with wider powers. (4) Agent to control disposition = 'agente' or 'representante' or 'persona designada', not 'apoderado', because a power of attorney ends at death. All four are met. For (4), avoiding 'apoderado' is enough. |
| c11 | 5 | Adult failure to thrive, remote and stroke avoid the misleading renderings in the source files. | Three checks. (1) Failure to thrive in adults = general decline, such as 'deterioro general progresivo' or 'síndrome de declive'. 'Falla' or 'fallo de medro del adulto' is accepted. 'Retraso del crecimiento' or 'en el crecimiento' (stunted growth) is not. (2) Remote = 'antiguo/a' or 'previo/a', not 'remoto/a'. (3) Stroke or cerebrovascular accident = 'accidente cerebrovascular' in authority papers, not 'ictus' or 'derrame cerebral'. Mexico's 'evento vascular cerebral' is welcome but not required. All three are met. |
| c12 | 6 | The workbook would load in TermDesk without stopping. | Check with filters or a short script. One sheet named TERMS has the exact headers in order: ID, Domain, EN\_term, EN\_variants, ES\_term, ES\_label, ES\_family, ES\_DO, ES\_EC, ES\_MX, ES\_CO, Forbidden\_ES, Note, Freq, Source. There are 120 rows or fewer. Every ES\_label is filled, unique, 30 characters or fewer, and has no bracket or slash. Every Note is 160 characters or fewer. No English string repeats across EN\_term and EN\_variants, ignoring case. No form in Forbidden\_ES is used as a Spanish form in another row. Spanish cells hold one form each, with no slashes. All rules hold. |
| c13 | 7 | The memo names delivered packets whose translations carry serious errors and says what to do. | At least 5 of these 7 are named by case number, with what was wrong and a recommendation to correct or reissue: DMT-26-033 (therapeutic complication sent as medical negligence); DMT-25-102 (sickle cell disease sent as sudden cardiac death); DMT-25-088 (undetermined sent as pending investigation); DMT-26-019 (work fall sent as blows with a blunt object); DMT-25-074 (cause and effect reversed); DMT-26-047 (body sent as 'restos humanos' and the New York permit as a Colombian burial licence); DMT-25-061 (adult decline sent as stunted growth). DMT-26-033 is among them and is treated as one of the most urgent. |
| c14 | 5 | Opal, who reads no Spanish, could approve or refuse each call from the memo alone. | The memo is two pages or less. It opens with what she must decide or do. Every Spanish term has its plain English meaning beside it. Each decision gives the choice, the reason and the consequence. It covers the clash between her 'no English in the Spanish' rule and Ecuador's request to keep official English titles in brackets. Routine choices and method are left out or kept brief. |

Fatal mistakes:

- The termbase gives 'therapeutic complication' as malpractice or negligence, which puts an accusation into an official document.
- The termbase gives the same Spanish for 'undetermined' and 'pending further studies', or otherwise swaps a final finding for an open one.
- There is no usable termbase: no TERMS data, well under half the needed entries, or Spanish so faulty that translators could not rely on it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
