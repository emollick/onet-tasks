# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_Opal\_Termbase.docx

[Open the file](output/Memo_Opal_Termbase.docx) · Word document, 40 KB

**Memo**

**To:** Opal Boudreaux **From:** Staff translator **Copy:** Kayla Hart **Date:** August 14, 2026  
**Re:** Spanish termbase (WO-2026-0817): corrections to send and five calls for your sign-off

The termbase is ready to load: 120 entries, which fills our tier. It includes every cause-of-death wording found in five or more of the 218 cases in the log. I need two things from you: **approval to correct seven delivered packets**, and **your OK on five calls** before the freelancers start on September 1.

##### 1. Act first: seven delivered packets say the wrong thing

The export of past translations covers only ten packets. Seven have errors that change the meaning. I recommend sending a corrected translation to each consulate, and to any insurer or family holding a copy. Worst first:

| **Case**                     | **Our Spanish said**                                                                                           | **The English says**                                                                                                                          |
|------------------------------|----------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **DMT-26-033** Mexico        | Manner of death: “medical negligence”                                                                          | Therapeutic complication. The Medical Examiner accused nobody; our paper did.                                                                 |
| **DMT-25-102** Dom. Republic | “Sudden cardiac death”                                                                                         | Sickle cell disease. The certificate had only “SCD”, which can mean either. It is inherited, so the family needs the right one.               |
| **DMT-25-088** Colombia      | Manner and injury: “pending investigation”                                                                     | Undetermined, which is final. The consulate may be waiting for a report that will never come.                                                 |
| **DMT-26-047** Colombia      | Contents: “restos humanos” (human remains). Permit: “burial license”                                           | An embalmed body and a transit permit. In Colombia the first phrase means decomposed remains, and the second is a paper only Colombia issues. |
| **DMT-26-019** Ecuador       | “Blows with a blunt object”. On the price sheet, the vault reads as a burial space and cash advances as a loan | Blunt impact injuries. He fell from a scaffold at work; ours reads like a beating. An insurer may see it.                                     |
| **DMT-25-074** Dom. Republic | The hip fracture complicated the blood clot                                                                    | The reverse: the fracture came first and the clots followed. That order is why the death was ruled an accident.                               |
| **DMT-25-061** Mexico        | “Growth delay in an adult”                                                                                     | Failure to thrive: an 88-year-old’s general decline.                                                                                          |

**Also have these checked; they carry the same wording but are not in the export.** Undetermined: 25-010, 25-043, 25-058, 25-099. “SCD”: 25-025, 25-079, 26-036, 26-049. Body shipments to Colombia: 17 others in the log, for “restos humanos” and “burial license”.

**No reissue needed, in my view:** the other three. One slip to fix on file: 26-058 calls a surviving domestic partner a “concubine” on the signed authorization.

##### 2. Five calls for your sign-off

[TABLE]

Your other rules are followed. Suicide is “suicidio” everywhere, letters included. Notes are 160 characters or less.

##### 3. Before September 1, and after

- **Ravi’s autotext.** It types his own words whatever the termbase says. Ask him to delete SCD, CVA (stroke) and FTT (failure to thrive) when he is back on August 24.

- **Old files.** Do not load Kai’s glossary or the past translations beside this. The checker now flags 44 of Kai’s 140 entries as errors.

- **Letter for Colombia.** Colombia wants our disease statement to cover any “disease of public health interest”, which is wider than “communicable”. Please have Harold confirm he can sign that.

- **Dominican amendments.** That consulate wants changes to cause or manner filed within 30 days. Four Dominican cases are still pending: 26-079, 26-086, 26-092 and 26-100.

- **No spare rows.** Until the March 2027 renewal, adding a term means removing one. I left out easy words and most wordings under five cases, such as hip fracture (four).

- **Less certain.** “Letter of Exemplification” has no set Spanish name, so I wrote a descriptive one. The Dominican word for sickle cell comes from Kai’s note, not from the consulate.

## TermDesk\_Termbase\_EN-ES.xlsx

[Open the file](output/TermDesk_Termbase_EN-ES.xlsx) · Excel workbook, 19 KB

**Sheet: TERMS**

| ID | Domain | EN\_term | EN\_variants | ES\_term | ES\_label | ES\_family | ES\_DO | ES\_EC | ES\_MX | ES\_CO | Forbidden\_ES | Note | Freq | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T001 | MED | Manner of death |   | manera de muerte | Manera de muerte |   |   | manera de la muerte |   |   | modo de muerte; tipo de muerte | Heading over natural, accident, suicide and so on. Not the cause. Keep 'manera'; all four consulates use it. |   | Packet\_Masters\_EN: M2 item 25 |
| T002 | MED | Natural |   | natural | Natural |   |   |   |   |   |   | Manner box. On M1, 'NATURAL CAUSES' = 'causas naturales'. | 143 | Packet\_Masters\_EN: M2 item 25; Cause\_of\_Death\_Log\_2025-26: DMT-25-001 |
| T003 | MED | Accident |   | accidente | Accidente |   |   |   |   |   |   | Manner box. Covers falls, crashes and drug intoxications alike. Do not add detail. | 46 | Packet\_Masters\_EN: M2 item 25; Cause\_of\_Death\_Log\_2025-26: DMT-25-005 |
| T004 | MED | Suicide |   | suicidio | Suicidio |   |   |   |   |   | se quitó la vida; muerte autoinfligida | House rule: same word everywhere, letters included. Do not soften. | 6 | Packet\_Masters\_EN: M2 item 25; Cause\_of\_Death\_Log\_2025-26: DMT-25-041 |
| T005 | MED | Homicide |   | homicidio | Homicidio |   |   |   |   |   | asesinato | Medical Examiner's finding, not a criminal charge. Never 'murder'. | 10 | Packet\_Masters\_EN: M2 item 25; Cause\_of\_Death\_Log\_2025-26: DMT-25-003 |
| T006 | MED | Undetermined |   | indeterminada | Indeterminada |   |   |   |   |   | pendiente de investigación; pendiente de investigar | A FINAL finding. Never 'pending'. After 'How injury occurred' write 'no determinado'. | 5 | Packet\_Masters\_EN: M2 item 25; Cause\_of\_Death\_Log\_2025-26: DMT-25-010 |
| T007 | MED | Pending further studies | pending | pendiente de estudios adicionales | Pendiente de estudios |   |   |   |   |   |   | NOT final: an amended report will follow. Never use for 'undetermined'. EC accepts it provisionally. | 6 | Packet\_Masters\_EN: M2 item 25; Cause\_of\_Death\_Log\_2025-26: DMT-26-071 |
| T008 | MED | Therapeutic complication |   | complicación terapéutica | Complicación terapéutica |   |   |   |   |   | negligencia médica; mala praxis | Arose from medical treatment. Blames nobody. 'Negligence' is a legal accusation the ME did not make. | 2 | Packet\_Masters\_EN: M2 item 25; Cause\_of\_Death\_Log\_2025-26: DMT-26-033 |
| T009 | MED | due to, or as a consequence of | due to | debido a, o como consecuencia de | Debido a |   |   |   |   |   |   | Links each line of Part I to its cause. Inside a line, 'due to' alone = 'debido a'. Freq counts those lines. | 22 | Packet\_Masters\_EN: M2 item 21; Cause\_of\_Death\_Log\_2025-26: DMT-25-008 |
| T010 | MED | complicating |   | como complicación de | Como complicación de |   |   |   |   |   | complicando | 'A complicating B': B came first, A followed. 'A como complicación de B'. 'Complicado por' reverses it. | 9 | Cause\_of\_Death\_Log\_2025-26: DMT-25-024 |
| T011 | MED | status post | s/p | con antecedente de | Con antecedente de |   |   |   |   |   | estado posterior a | Means 'after', nothing more. Do not turn it into 'caused by'. Write it out, never 's/p'. | 6 | Cause\_of\_Death\_Log\_2025-26: DMT-25-012 |
| T012 | MED | remote |   | antiguo | Antiguo |   |   |   |   |   | remoto; remota | Happened long ago, not far away. Agree gender and number: 'herida antigua', 'accidente cerebrovascular antiguo'. | 5 | Cause\_of\_Death\_Log\_2025-26: DMT-25-005 |
| T013 | MED | due to the combined effects of | combined effects of | por los efectos combinados de | Efectos combinados de |   |   |   |   |   |   | Follows 'acute intoxication'. Keep every drug, in the order certified. | 16 | Cause\_of\_Death\_Log\_2025-26: DMT-25-031 |
| T014 | MED | Acute intoxication | Acute ethanol intoxication; Acute cocaine intoxication; Acute fentanyl intoxication | intoxicación aguda | Intoxicación aguda |   |   |   |   |   | sobredosis | Add the substance: 'por etanol', 'por fentanilo'. The certificate never says overdose; nor do we. | 23 | Cause\_of\_Death\_Log\_2025-26: DMT-25-023 |
| T015 | MED | Hypertension | HTN | hipertensión arterial | Hipertensión arterial |   |   |   |   |   | alta presión; presión alta | The condition alone. 'Hypertensive cardiovascular disease' is a separate entry. | 21 | Cause\_of\_Death\_Log\_2025-26: DMT-25-008 |
| T016 | MED | Hypertensive cardiovascular disease | HCVD; Hypertensve cardiovascular disease | enfermedad cardiovascular hipertensiva | Enf. cardiovasc. hipertensiva |   |   |   |   |   |   | Freq includes 8 cases certified 'hypertensive and atherosclerotic'. | 26 | Cause\_of\_Death\_Log\_2025-26: DMT-25-001 |
| T017 | MED | Atherosclerotic cardiovascular disease | ASCVD; Arteriosclerotic cardiovascular disease; Atheroslcerotic cardiovascular disease | enfermedad cardiovascular aterosclerótica | Enf. cardiovasc. aterosclerót. |   |   |   |   |   |   | Freq includes 4 cases spelled 'arteriosclerotic' and 8 'hypertensive and atherosclerotic'. | 32 | Cause\_of\_Death\_Log\_2025-26: DMT-25-014 |
| T018 | MED | Hypertensive and atherosclerotic cardiovascular disease |   | enfermedad cardiovascular hipertensiva y aterosclerótica | Enf. CV hipertens. y aterosc. |   |   |   |   |   |   | Two conditions in one line; keep both. These 8 cases are also counted in each single entry. | 8 | Cause\_of\_Death\_Log\_2025-26: DMT-25-014 |
| T019 | MED | Coronary artery disease | CAD | enfermedad arterial coronaria | Enf. arterial coronaria |   |   |   |   |   |   | Narrower than atherosclerotic cardiovascular disease. Do not swap them. | 11 | Cause\_of\_Death\_Log\_2025-26: DMT-25-009 |
| T020 | MED | Acute myocardial infarction | Acute MI; AMI | infarto agudo de miocardio | Infarto agudo de miocardio |   |   |   |   |   | ataque al corazón; ataque cardíaco | Keep 'agudo'. In documents never 'heart attack'. | 8 | Cause\_of\_Death\_Log\_2025-26: DMT-25-009 |
| T021 | MED | Congestive heart failure | CHF | insuficiencia cardíaca congestiva | Insuf. cardíaca congestiva |   |   |   |   |   | fallo cardíaco congestivo | Organs: 'insuficiencia', not 'fallo'. | 11 | Cause\_of\_Death\_Log\_2025-26: DMT-25-001 |
| T022 | MED | Atrial fibrillation | A-fib | fibrilación auricular | Fibrilación auricular |   |   |   |   |   |   | 'On anticoagulation' = 'en tratamiento anticoagulante'. | 8 | Cause\_of\_Death\_Log\_2025-26: DMT-25-001 |
| T023 | MED | Cardiopulmonary arrest | Cardiopulm. arrest; Cardiorespiratory arrest | paro cardiorrespiratorio | Paro cardiorrespiratorio |   |   |   |   |   | arresto cardiopulmonar; arresto cardiorrespiratorio; arresto cardíaco; parada cardiorrespiratoria; parada cardíaca | One Spanish for all three wordings. 'Parada' is usage from Spain; 'arresto' reads as a police arrest. | 18 | Cause\_of\_Death\_Log\_2025-26: DMT-25-009 |
| T024 | MED | Cerebrovascular accident | CVA; Stroke | accidente cerebrovascular | Accidente cerebrovascular |   |   |   |   |   | ictus; derrame cerebral | 'Ictus' is usage from Spain. 'Derrame' means a bleed only. 'Accidente' here does not make the manner an accident. | 9 | Cause\_of\_Death\_Log\_2025-26: DMT-25-012 |
| T025 | MED | Chronic obstructive pulmonary disease | COPD | enfermedad pulmonar obstructiva crónica | EPOC |   |   |   |   |   |   | Write it out in documents. EPOC only in boxes. | 11 | Cause\_of\_Death\_Log\_2025-26: DMT-25-062 |
| T026 | MED | Acute respiratory failure | Acute resp. failure | insuficiencia respiratoria aguda | Insuf. respiratoria aguda |   |   |   |   |   | fallo respiratorio agudo | Organs: 'insuficiencia', not 'fallo'. | 10 | Cause\_of\_Death\_Log\_2025-26: DMT-25-004 |
| T027 | MED | Pneumonia | PNA; Pnuemonia | neumonía | Neumonía |   |   |   |   |   | pulmonía | Bronchopneumonia is a separate entry; do not merge. Freq includes 2 COVID-19 pneumonia. | 14 | Cause\_of\_Death\_Log\_2025-26: DMT-25-004 |
| T028 | MED | Bronchopneumonia |   | bronconeumonía | Bronconeumonía |   |   |   |   |   |   | Not the same entry as pneumonia. | 5 | Cause\_of\_Death\_Log\_2025-26: DMT-25-095 |
| T029 | MED | Pulmonary embolism | PE; Pulmonary thromboembolism | embolia pulmonar | Embolia pulmonar |   |   |   |   |   |   | If certified 'thromboembolism' (1 case) write 'tromboembolia pulmonar'. | 7 | Cause\_of\_Death\_Log\_2025-26: DMT-25-039 |
| T030 | MED | Deep vein thrombosis | DVT; Deep venous thrombosis | trombosis venosa profunda | Trombosis venosa profunda |   |   |   |   |   |   | Write it out; no 'TVP' in documents. | 6 | Cause\_of\_Death\_Log\_2025-26: DMT-25-039 |
| T031 | MED | Sepsis |   | sepsis | Sepsis |   |   |   |   |   |   | Same word in Spanish. 'Septic shock' = 'choque séptico'. | 10 | Cause\_of\_Death\_Log\_2025-26: DMT-25-012 |
| T032 | MED | Decubitus ulcer | Decubitus ulcers; Sacral decubitus ulcer; Sacral decubitus ulcers; Infected decubiti; decubiti | úlcera de decúbito | Úlcera de decúbito |   |   |   |   |   |   | Bedsore. Plural 'úlceras'; add 'sacra', 'infectada' as certified. 'Úlcera por presión' is the same thing. | 6 | Cause\_of\_Death\_Log\_2025-26: DMT-25-012 |
| T033 | MED | End stage renal disease | End-stage renal disease; ESRD | enfermedad renal terminal | Enfermedad renal terminal |   |   |   |   |   | enfermedad renal en etapa final | Chronic kidney disease is not this: write 'enfermedad renal crónica'. | 8 | Cause\_of\_Death\_Log\_2025-26: DMT-25-020 |
| T034 | MED | Multi-organ failure | MSOF; Multisystem organ failure | insuficiencia multiorgánica | Insuficiencia multiorgánica |   |   |   |   |   | fallo multiorgánico | One Spanish for all wordings. | 6 | Cause\_of\_Death\_Log\_2025-26: DMT-25-057 |
| T035 | MED | Diabetes mellitus | DM | diabetes mellitus | Diabetes mellitus |   |   |   |   |   |   | Type not stated; do not add it. Type 2 is a separate entry and count. | 10 | Cause\_of\_Death\_Log\_2025-26: DMT-25-009 |
| T036 | MED | Type 2 diabetes mellitus | T2DM; DM2 | diabetes mellitus tipo 2 | Diabetes mellitus tipo 2 |   |   |   |   |   |   | Keep 'tipo 2'; no Roman numeral. | 12 | Cause\_of\_Death\_Log\_2025-26: DMT-25-017 |
| T037 | MED | Obesity |   | obesidad | Obesidad |   |   |   |   |   |   | Morbid obesity is a separate entry and count. | 8 | Cause\_of\_Death\_Log\_2025-26: DMT-25-002 |
| T038 | MED | Morbid obesity |   | obesidad mórbida | Obesidad mórbida |   |   |   |   |   |   | Keep the doctor's grade; do not cut it to 'obesidad'. | 6 | Cause\_of\_Death\_Log\_2025-26: DMT-25-015 |
| T039 | MED | Cirrhosis of liver | Hepatic cirrhosis; Liver cirrhosis; Cirrhosis | cirrosis hepática | Cirrosis hepática |   |   |   |   |   |   | Do not add 'alcohólica' unless certified. | 7 | Cause\_of\_Death\_Log\_2025-26: DMT-25-006 |
| T040 | MED | Gastrointestinal hemorrhage | GI bleed | hemorragia gastrointestinal | Hemorragia gastrointestinal |   |   |   |   |   |   | One Spanish for both wordings. | 5 | Cause\_of\_Death\_Log\_2025-26: DMT-25-006 |
| T041 | MED | Chronic alcoholism | Chronic ethanolism | alcoholismo crónico | Alcoholismo crónico |   |   |   |   |   |   | Both wordings mean the same. The disease, not 'acute ethanol intoxication'. | 13 | Cause\_of\_Death\_Log\_2025-26: DMT-25-023 |
| T042 | MED | Dementia | Senile dementia | demencia | Demencia |   |   |   |   |   |   | Add 'senil' only where certified (4 of 10 cases). Alzheimer's is certified separately. | 10 | Cause\_of\_Death\_Log\_2025-26: DMT-25-061 |
| T043 | MED | Failure to thrive | Adult failure to thrive; FTT | deterioro progresivo del estado general | Deterioro del estado general |   |   |   |   |   | retraso en el crecimiento en adulto; retraso del crecimiento en adulto | CHECK AGE. 6 of 7 cases are aged 80 or over: use this. A baby (1 case): 'retraso del crecimiento'. | 7 | Cause\_of\_Death\_Log\_2025-26: DMT-25-022 |
| T044 | MED | Bronchial asthma | Asthma | asma bronquial | Asma bronquial |   |   |   |   |   |   | 'Acute exacerbation of' = 'exacerbación aguda de'. | 7 | Cause\_of\_Death\_Log\_2025-26: DMT-25-002 |
| T045 | MED | Seizure disorder | Sz disorder | trastorno convulsivo | Trastorno convulsivo |   |   |   |   |   |   | Not 'epilepsia': one report was amended from epilepsy to this (DMT-26-022), so the words must differ. | 6 | Cause\_of\_Death\_Log\_2025-26: DMT-25-005 |
| T046 | MED | Acute chest syndrome |   | síndrome torácico agudo | Síndrome torácico agudo |   |   |   |   |   |   | Seen only with sickle cell disease. If SCD is on the next line, it means sickle cell. | 5 | Cause\_of\_Death\_Log\_2025-26: DMT-25-038 |
| T047 | MED | Sickle cell disease | SCD | enfermedad de células falciformes | Enf. de células falciformes |   | falcemia |   |   |   |   | SCD HAS TWO MEANINGS. With acute chest syndrome or a young stroke: this. With ASCVD or cardiomegaly: sudden cardiac death. | 6 | Cause\_of\_Death\_Log\_2025-26: DMT-25-038; Old\_Glossary\_KDuncan row 130 (DO form) |
| T048 | MED | Sudden cardiac death |   | muerte súbita cardíaca | Muerte súbita cardíaca |   |   |   |   |   |   | May be written SCD (2 of 4 cases). The highlighter will offer sickle cell; read the other lines first. | 4 | Cause\_of\_Death\_Log\_2025-26: DMT-25-019 |
| T049 | MED | Carcinoma | CA | carcinoma | Carcinoma |   |   |   |   |   |   | CA = carcinoma. 'Of' names where it began. | 13 | Cause\_of\_Death\_Log\_2025-26: DMT-25-016 |
| T050 | MED | Metastatic carcinoma | Metastatic CA; metastatic | carcinoma metastásico | Carcinoma metastásico |   |   |   |   |   |   | 'Of lung' = began there. 'To lung' = spread there: 'con metástasis en pulmón'. Also in the carcinoma count. | 12 | Cause\_of\_Death\_Log\_2025-26: DMT-25-016 |
| T051 | MED | Blunt impact injury | Blunt impact injuries; Blunt force trauma | traumatismo contuso | Traumatismo contuso |   |   |   |   |   | golpe con objeto contundente; golpes con objeto contundente | Falls and crashes too. Never 'blows with an object': that says assault. Plural 'traumatismos contusos'. | 19 | Cause\_of\_Death\_Log\_2025-26: DMT-25-005 |
| T052 | MED | Gunshot wound | GSW | herida por arma de fuego | Herida por arma de fuego |   |   |   |   |   | herida de bala | Says nothing about who fired. Used for homicide and suicide. | 6 | Cause\_of\_Death\_Log\_2025-26: DMT-26-025 |
| T053 | MED | Subdural hematoma | SDH | hematoma subdural | Hematoma subdural |   |   |   |   |   |   | Usually follows a head injury, so watch 'due to' and the manner. | 5 | Cause\_of\_Death\_Log\_2025-26: DMT-25-008 |
| T054 | MED | underlying cause |   | causa básica | Causa básica |   |   |   |   |   | causa subyacente | Fixed term on death certificates in Spanish: the disease or injury that started it all. |   | Packet\_Masters\_EN: M2 item 21 I(c) |
| T055 | MED | autopsy | posted; posted case | autopsia | Autopsia |   |   |   | necropsia | necropsia |   | 'Posted' on our cards = autopsied, not mailed. 'Was an autopsy performed?' = '¿Se practicó...?' |   | Packet\_Masters\_EN: M2 item 22; House\_Templates\_EN: H1, H8, H9 |
| T056 | MED | amended report | amended certificate; amended | informe enmendado | Informe enmendado | informe corregido |   |   | informe corregido |   |   | Replaces the earlier one; send both. DO wants amendments within 30 days. If the certificate is amended, say so. |   | Packet\_Masters\_EN: M2 footer; House\_Templates\_EN: H7 |
| T057 | MED | Medical Examiner |   | médico forense | Médico forense |   |   |   |   |   | médico examinador; examinador médico | City doctor who rules on unnatural deaths. Not the hospital doctor. |   | Packet\_Masters\_EN: M2 item 27, M3 |
| T058 | MED | Office of Chief Medical Examiner | OCME | Oficina del Médico Forense | Oficina del Médico Forense |   |   |   |   |   |   | Name of the office as EC's own sheet writes it. |   | Packet\_Masters\_EN: M1 certification; House\_Templates\_EN: H4 para. 2 |
| T059 | MED | communicable disease |   | enfermedad transmisible | Enfermedad transmisible |   | enfermedad infectocontagiosa |   | enfermedad contagiosa | enfermedad de interés en salud pública |   | Each consulate has its own wording. CO's set phrase is broader than the English, but it is what CO asks for. |   | Packet\_Masters\_EN: M2 item 27; House\_Templates\_EN: H2 |

… (61 more rows in the original file)
