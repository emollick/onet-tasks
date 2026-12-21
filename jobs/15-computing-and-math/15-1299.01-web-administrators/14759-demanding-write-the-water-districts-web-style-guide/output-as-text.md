# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Checker\_rules.csv

[Open the file](output/Checker_rules.csv) · CSV table, 9 KB

| rule\_id | find | match | case\_sensitive | lang | page\_types | except | suggest | severity | message |
|---|---|---|---|---|---|---|---|---|---|
| R001 | \\bclick\\s+here\\b\|\\bhaga\\s+clic\\s+aqu(?:í\|i) | regex | no | all | page\|news\|policy\|board |   |   | block | Say where the link goes, for example: Apply for a rebate. Guide section 6. |
| R002 | \\bclick\\s+here\\b\|\\bhaga\\s+clic\\s+aqu(?:í\|i) | regex | no | all | outage\|alert |   |   | warn | Say where the link goes, for example: Map of affected streets. Guide section 6. |
| R003 | \\A\\s\*(?:here\|read more\|learn more\|more\|more info\|pdf\|link\|aqu(?:í\|i)\|leer m(?:á\|a)s)\\s\*\[.!\]\*\\s\*\\z | regex | no | all |   |   |   | warn | This link text does not say where it goes. Name the page, form or document. Guide section 6. |
| R004 | \\b\[\\w-\]+\\.(?:jpe?g\|png\|gif\|heic)\\b | regex | no | all | page\|news\|policy\|board |   |   | block | This is a file name. Say what the picture shows. Guide section 6. |
| R005 | \\b(?:DSC\|IMG\|PXL)\_?\\d{3,}\\b | regex | no | all | page\|news\|policy\|board |   |   | block | This is a camera file name. Say what the picture shows. Guide section 6. |
| R006 | \\b\[\\w-\]+\\.(?:jpe?g\|png\|gif\|heic)\\b\|\\b(?:DSC\|IMG\|PXL)\_?\\d{3,}\\b | regex | no | all | outage\|alert |   |   | warn | This is a file name. Say what the picture shows. Guide section 6. |
| R007 | \\A\\s\*(?:image\|photo\|picture\|flyer\|graphic\|imagen\|foto)\\s\*\\z | regex | no | all |   |   |   | warn | Say what the picture shows, not that it is a picture. Guide section 6. |
| R008 | \\\[(?:\[A-Z\]\|Á)\[^\\\[\\\]\\r\\n\]{1,60}\\\] | regex | yes | all |   |   |   | warn | This blank is not filled in. Fill it or delete it before you publish. |
| R009 | a shutdown | word | yes | en |   |   | an outage | warn | For work or a break, write outage or: your water will be off. Guide section 3. |
| R010 | shutdown | word | yes | en |   |   | outage | warn | For work or a break, write outage or: your water will be off. Guide section 3. |
| R011 | shutdowns | word | yes | en |   |   | outages | warn | For work or a break, write outage or: your water will be off. Guide section 3. |
| R012 | \\bshut\[\\s-\]?downs?\\b | regex | no | en |   |   |   | warn | For work or a break, write outage or: your water will be off. Guide section 3. |
| R013 | water shutoff | word | yes | en | page\|news\|outage\|alert | water shutoff for nonpayment | water outage | warn | Shutoff is only for an unpaid bill. For work or a break, write water outage. Guide section 3. |
| R014 | \\bshut-?offs?\\b | regex | no | en | outage\|alert | shutoff for nonpayment\|shutoffs for nonpayment\|shutoff valve\|shutoff valves |   | warn | Shutoff is only for an unpaid bill. For work or a break, write water outage. Guide section 3. |
| R015 | \\bshut-?offs?\\b | regex | no | en | page\|news | shutoff for nonpayment\|shutoffs for nonpayment\|shutoff valve\|shutoff valves\|shut-off valve\|shut-off nozzle |   | note | Is this about an unpaid bill? If not, write outage, or stop service for a move. Guide section 3. |
| R016 | \\b(?:service\\s+interruptions?\|interrupt(?:ing\|ed\|s)?\\s+(?:water\\s+)?service)\\b | regex | no | en |   |   |   | warn | This sounds like a collections letter. Write: your water will be off. Guide section 3. |
| R017 | \\bdiscontinu(?:e\|es\|ed\|ing\|ation)\\b | regex | no | en |   | Policy on Discontinuation of Residential Water Service for Nonpayment |   | warn | Write shut off, or shutoff for nonpayment. Use Discontinuation only in the policy's full name. |
| R018 | \\bdisconnect(?:s\|ed\|ing\|ion)?\\b\|\\btermination\\s+of\\s+service\\b | regex | no | en |   |   |   | note | For an unpaid bill, write shut off, or shutoff for nonpayment. Guide section 3. |
| R019 | Corte de agua | word | yes | es | page\|news\|outage\|alert |   | Sin agua | warn | Corte is only for an unpaid bill. For work or a break, write Sin agua. Guide section 9. |
| R020 | \\bcortes?\\b\|\\bcortar\\s+(?:el\|su)\\s+(?:agua\|servicio)\\b | regex | no | es | page\|news\|outage\|alert | corte por falta de pago\|cortes por falta de pago\|corte de servicio por falta de pago |   | warn | Corte is only for an unpaid bill. For work or a break, write sin agua. Guide section 9. |
| R021 | precautionary boil water advisory | word | yes | en |   |   | boil water notice | warn | Write boil water notice. People read precautionary and advisory as optional. Guide section 8. |
| R022 | boil water advisory | word | yes | en |   |   | boil water notice | warn | Write boil water notice. People read advisory as optional. Guide section 8. |
| R023 | Boil water advisory | word | yes | en |   |   | Boil water notice | warn | Write Boil water notice. People read advisory as optional. Guide section 8. |
| R024 | \\b(?:precautionary\\s+)?boil\[\\s-\]+water\\s+(?:advisor(?:y\|ies)\|alert\|order)\\b\|\\bprecautionary\\b | regex | no | en |   |   |   | warn | Write boil water notice. People read precautionary and advisory as optional. Guide section 8. |
| R025 | \\b(?:water\\s+quality\|do\\s+not\\s+drink\|do\\s+not\\s+use)\\s+(?:advisor(?:y\|ies)\|alert)\\b | regex | no | en |   |   |   | warn | Name the notice: boil water, do not drink or do not use. Water Quality tells you which one. |
| R026 | advisory | word | no | en | page\|news\|outage\|alert |   |   | note | If this means boil water, do not drink or do not use, write that notice's name. Guide section 8. |
| R027 | \\bnitrat(?:e\|o)s?\\b | regex | no | all | alert |   |   | warn | Never tell people to boil water for nitrate. It does not help. Use a do not drink notice. Section 8. |
| R028 | aviso de agua hervida | word | yes | es |   |   | aviso de hervir el agua | warn | Agua hervida is water already boiled. Write aviso de hervir el agua. Guide section 9. |
| R029 | \\baviso\\s+de\\s+agua\\s+hervida\\b | regex | no | es |   |   |   | warn | Agua hervida is water already boiled. Write aviso de hervir el agua. Guide section 9. |
| R030 | rate adjustment | word | yes | en |   |   | rate increase | warn | Write rate increase. It matches the mailed hearing notice and what people search for. |
| R031 | rate adjustments | word | yes | en |   |   | rate increases | warn | Write rate increases. It matches the mailed hearing notice and what people search for. |
| R032 | \\brate\\s+adjustments?\\b\|\\bproposed\\s+adjustments?\\b | regex | no | en |   |   |   | warn | Write rate increase. It matches the mailed hearing notice and what people search for. |
| R033 | \\bajustes?\\s+(?:de\|a\\s+las)\\s+tarifas?\\b | regex | no | es |   |   |   | warn | Write aumento de tarifas. Customers do not search for ajuste de tarifas. Guide section 9. |
| R034 | CCF | word | yes | all | page\|news\|policy\|board |   | HCF | block | The bill says HCF. Better still, write gallons or units. 1 unit = 748 gallons. Guide section 3. |
| R035 | HCF | word | yes | all | page\|news\|policy\|board |   |   | note | Use HCF only to explain the bill. Give gallons first. 1 unit (HCF) = 748 gallons. |
| R036 | \\b(?:doctor\|physician)(?:'\|’)?s?\\s+(?:letter\|note)\\b | regex | no | en | page\|news\|policy\|board | A doctor's letter alone does not stop a shutoff\|A doctor’s letter alone does not stop a shutoff |   | warn | A doctor's letter alone does not stop a shutoff. Name all 3 conditions or link to the nonpayment page. |
| R037 | \\b12(?::00)?\\s?\[ap\]\\.?\\s?m\\b\\.?\|\\b12(?::00)?\\s+(?:midnight\|noon)\\b | regex | no | all |   |   |   | warn | Write midnight or noon. For midnight, name both days: night of August 18 to 19. Guide section 5. |
| R038 | (?&lt;!\[\\d/\])(?:0?\[1-9\]\|1\[0-2\])/(?:0?\[1-9\]\|\[12\]\\d\|3\[01\])(?:/\\d{2,4})?(?!\[\\d/\])(?!\\s?(?:\\"\|”\|-?\\s?inch)) | regex | no | all |   |   |   | warn | Write the day and month in words: Tuesday, August 18. Guide section 5. |
| R039 | \\b\\d{1,2}(?::\\d{2})?\\s?(?:am\|pm\|a\\.\\s?m\\.\|p\\.\\s?m\\.) | regex | yes | en |   |   |   | note | Write times like this: 9 AM, 9:30 PM. Guide section 5. |
| R040 | \\b\\d{3}\\.\\d{3}\\.\\d{4}\\b\|\\(\\d{3}\\)\\s?\\d{3}-\\d{4}\\b | regex | no | all |   | (619) 555-0110 |   | note | Use hyphens, and make the number a link so a phone can dial it: 619-555-0140. |
| R041 | \\b\[A-Z\]{4,}(?:\[ -\]+\[A-Z\]{2,})+\\b | regex | yes | all |   |   |   | warn | No words in all capitals. Text we must publish exactly goes in a Verbatim block. Guide section 10. |
| R042 | !{2,}\|\\\${2,} | regex | no | all |   |   |   | warn | Customers told us this reads like spam. Use plain punctuation. Guide section 4. |
| R043 | \[\\x{2600}-\\x{27BF}\\x{1F000}-\\x{1FAFF}\] | regex | no | all |   |   |   | warn | No emojis. One emoji cuts a text alert off at 35 characters. Guide section 7. |
| R044 | ‘\|’ | regex | no | all | alert |   | ' | warn | In the Summary box, a curly apostrophe cuts the text off at 35 characters. Press Apply. |
| R045 | “\|” | regex | no | all | alert |   | " | warn | In the Summary box, a curly quotation mark cuts the text off at 35 characters. Press Apply. |
| R046 | –\|— | regex | no | all | alert |   | - | warn | In the Summary box, a long dash cuts the text off at 35 characters. Press Apply, or write to. |
| R047 | (?s)\\A(?:(?!á\|í\|ó\|ú\|Á\|Í\|Ó\|Ú).)\*\\K(?:á\|í\|ó\|ú\|Á\|Í\|Ó\|Ú) | regex | yes | all | alert |   |   | warn | In Summary, á í ó ú cut the text at 35. Reword, never drop accents. In Details they are fine. |
| R048 | \\b(?:autopago\|fecha\\s+debida\|infantes?\|esprinkler\|grifos?\|recibos?\|canilla\|gotera\|liqueo\|rentero\|casero\|crew\|acera\|yarda\|doctor\\s+primario\|flushee\|discontinuaci(?:ó\|o)n)\\b | regex | no | es |   |   |   | warn | Not our word, or not what it means. See the bilingual glossary or ask Jennifer Munoz. |
| R049 | \\bthis\\s+page\\s+is\\s+being\\s+translated\\b\|\\bplease\\s+check\\s+back\\s+soon\\b\|\\b(?:read\|learn)\\s+more\\b\|\\bcall\\s+today\\b | regex | no | es |   |   |   | warn | This is English on a Spanish page. Translate it or take it out. Guide section 9. |
| R050 | utilize | word | yes | en |   |   | use | note | Use is shorter and means the same thing. |
| R051 | Utilize | word | yes | en |   |   | Use | note | Use is shorter and means the same thing. |
| R052 | prior to | word | yes | en |   |   | before | note | Before is shorter and means the same thing. |
| R053 | in order to | word | yes | en |   |   | to | note | To is enough. |
| R054 | approximately | word | yes | en |   |   | about | note | About is shorter and means the same thing. |

## Cleanup\_list.xlsx

[Open the file](output/Cleanup_list.xlsx) · Excel workbook, 20 KB

**Sheet: Cleanup by page**

| Cleanup list: the 68 live pages in the August 7 export |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| x means the page breaks that rule. Do not change the words in a title until the address is locked. The link and button color is fixed once for the whole site, so it is not listed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Pages that break the rule |   |   |   |   | 28 | 15 | 6 | 2 | 3 | 6 | 12 | 11 |
| Page | Order | Department | Title now | Suggested title (blank = change capitals only, or no change) | Why it is first | Language | Views, 90 days | Link text that does not say where it goes | Wrong word for water being off | “Advisory” or “agua hervida” for a water quality notice | “Adjustment” for the 2027 rate increase | CCF, or HCF where gallons or units belong | Dates in numerals, or midnight written as 12 | Picture with no description or a useless one | Title typed again as Heading 1 |
| 1001 | 1 First | Public Affairs | Home |   | Most visited page | English | 61240 |   | x |   |   |   |   |   |   |
| 1004 | 1 First | Customer Service | Pay Your Water Bill Online | Pay my bill | Second most visited page | English | 48820 | x |   |   |   |   |   |   | x |
| 1008 | 1 First | Finance | Rates &amp; Fees | Rates &amp; fees (keep the &amp;, so the address stays the same) | CCF on the rates page | English | 22175 | x |   |   |   | x |   |   |   |
| 1021 | 1 First | Operations | Planned Shutdowns | Planned water outages | Add the line for past-due customers | English | 13660 | x | x |   |   |   |   |   | x |
| 1009 | 1 First | Finance | Proposed 2027 Rate Adjustments | Proposed 2027 rate increases | Match the mailed hearing notice before September 23 | English | 9830 | x |   |   | x |   |   |   |   |
| 1077 | 1 First | Customer Service | Discontinuation of Residential Water Service for Nonpayment | Water shutoff for nonpayment | Use model page 2, after the General Counsel approves | English | 7480 | x | x |   |   |   |   |   | x |
| 1022 | 1 First | Operations | What To Do During A Water Shutoff | What to do when your water is off | Planned work and nonpayment are mixed | English | 7215 |   | x |   |   |   |   | x |   |
| 1201 | 1 First | Public Affairs | Inicio |   | Corte for planned work | Spanish | 6120 |   | x |   |   |   |   |   |   |
| 1031 | 1 First | Water Quality | Boil Water Advisory | Boil water notices (when none is in effect) | Use model page 3 | English | 4960 | x |   | x |   |   |   | x | x |
| 1221 | 1 First | Operations | Cortes Programados | Interrupciones planificadas del servicio de agua | Corte for planned work | Spanish | 2410 | x | x |   |   |   |   |   |   |
| 1034 | 1 First | Water Quality | Do Not Drink Notices |   | Sends do not drink readers to the boil water page | English | 1480 | x |   | x |   |   |   |   |   |
| 1231 | 1 First | Water Quality | Aviso de Agua Hervida | Avisos de hervir el agua (when none is in effect) | Unfinished Spanish boil water page, on 24,000 door hangers | Spanish | 1020 |   |   | x |   |   |   |   |   |
| 1209 | 1 First | Finance | Propuesta de Ajuste de Tarifas 2027 | Aumento de tarifas propuesto para 2027 | Match the mailed hearing notice before September 23 | Spanish | 720 |   |   |   | x |   |   |   |   |
| 1142 | 1 First | Operations | SHUTDOWN NOTICE: 12-Inch Valve Replacement, Rincón Alto (Zone 5) | Water off: Rincón Alto, night of August 18 to 19 | Post Friday, August 14 | English | 410 | x | x |   |   |   | x | x | x |
| 1124 | Archive | Operations | Emergency Shutoff: Cañada Vista, February 3 |   |   | English | 2110 |   | x |   |   |   |   |   |   |
| 1136 | Archive | Operations | Service Interruption Notice: Reservoir 3 Inlet Tie-In, Alta Mesa |   |   | English | 1630 |   | x |   |   |   | x |   |   |
| 1139 | Archive | Operations | Water Shutoff – Lomita Ranch – July 22 |   |   | English | 1290 |   | x |   |   |   |   |   |   |
| 1133 | Archive | Operations | Water Shut-Off, Mirador, May 19 |   |   | English | 1180 | x | x |   |   |   | x |   | x |
| 1130 | Archive | Operations | Temporary Water Outage: Palo Verde Terrace, April 9 |   |   | English | 870 |   |   |   |   |   |   |   |   |
| 1011 | 2 Next | Customer Service | Start Stop Service | Start or stop service |   | English | 17320 | x | x |   |   |   |   |   |   |
| 1006 | 2 Next | Customer Service | Understanding Your Bill |   |   | English | 15410 | x |   |   |   |   |   | x |   |
| 1078 | 2 Next | Customer Service | High Bill? Common Reasons |   |   | English | 9120 |   |   |   |   | x |   |   |   |
| 1051 | 2 Next | Conservation | Rebates |   |   | English | 8120 | x |   |   |   |   |   |   | x |
| 1127 | 2 Next | Operations | Main Break: Mirador Avenue, March 14 |   |   | English | 6840 | x |   | x |   |   |   | x |   |
| 1082 | 2 Next | Customer Service | Payment Plans |   |   | English | 5660 |   | x |   |   |   |   |   |   |
| 1063 | 2 Next | Human Resources | Careers |   |   | English | 5230 | x |   |   |   |   |   |   |   |
| 1204 | 2 Next | Customer Service | Pague su Factura |   |   | Spanish | 5230 | x |   |   |   |   |   |   |   |
| 1014 | 2 Next | Operations | Find Your Shutoff Valve |   |   | English | 5120 |   |   |   |   |   |   | x |   |
| 1061 | 2 Next | Public Affairs | Sign Up For Text Alerts |   |   | English | 4210 | x |   |   |   |   |   |   |   |
| 1039 | 2 Next | Water Quality | PFAS and Your Water |   |   | English | 3890 | x |   |   |   |   |   |   |   |
| 1016 | 2 Next | Customer Service | Leak Adjustment |   |   | English | 3710 | x |   |   |   |   |   |   | x |
| 1052 | 2 Next | Conservation | Turf Removal Rebate: How To Apply And What To Expect | Turf removal rebate: how to apply |   | English | 3340 | x |   |   |   |   |   |   |   |
| 1068 | 2 Next | Engineering | New Meter Project |   |   | English | 3120 |   | x |   |   | x |   | x | x |
| 1041 | 2 Next | Operations | Backflow Testing |   |   | English | 2980 | x | x |   |   |   |   |   |   |
| 1035 | 2 Next | Water Quality | Nitrate In Well 7: What Customers In Palo Verde Terrace Should Know | Nitrate in Well 7, November 2025 |   | English | 2260 |   |   | x |   |   |   |   |   |
| 1054 | 2 Next | Conservation | Free Home Water Checkup |   |   | English | 2050 | x |   |   |   |   |   | x | x |
| 1206 | 2 Next | Customer Service | Entienda su Factura |   |   | Spanish | 1480 |   |   |   |   |   |   | x |   |
| 1064 | 2 Next | Engineering | Bids and RFPs |   |   | English | 1460 |   |   |   |   |   | x |   |   |
| 1046 | 2 Next | Board Secretary | Your Board of Directors |   |   | English | 1390 | x |   |   |   |   |   | x |   |
| 1080 | 2 Next | Customer Service | Renters |   |   | English | 1240 | x |   |   |   |   |   |   |   |
| 1032 | 2 Next | Water Quality | After A Boil Water Advisory | After a boil water notice |   | English | 1105 |   |   | x |   |   |   |   |   |
| 1057 | 2 Next | Conservation | School Programs |   |   | English | 890 | x |   |   |   |   |   |   |   |
| 1066 | 2 Next | Board Secretary | District Transparency |   |   | English | 740 | x |   |   |   |   |   |   |   |
| 1102 | 2 Next | Conservation | It's Fix A Leak Week! Win A Free Showerhead! |   |   | English | 720 | x |   |   |   |   |   | x | x |
| 1108 | 2 Next | Public Affairs | Holiday Office Closures 2026 |   |   | English | 560 |   |   |   |   |   | x |   |   |
| 1105 | 2 Next | Conservation | Rain Barrel Workshop September 12 |   |   | English | 390 |   |   |   |   |   | x | x |   |
| 1104 | 2 Next | Finance | District Earns Distinguished Budget Presentation Award | Our budget wins an award for the ninth year |   | English | 150 | x |   |   |   |   |   |   |   |
| 1060 | 3 Last | Public Affairs | Contact Us |   |   | English | 12940 |   |   |   |   |   |   |   |   |
| 1013 | 3 Last | Operations | Report A Leak |   |   | English | 8840 |   |   |   |   |   |   |   |   |
| 1053 | 3 Last | Conservation | Watering Schedule |   |   | English | 6780 |   |   |   |   |   |   |   |   |
| 1037 | 3 Last | Water Quality | Water Quality Report |   |   | English | 5380 |   |   |   |   |   |   |   |   |
| 1038 | 3 Last | Water Quality | Cloudy, Brown or Smelly Water |   |   | English | 4415 |   |   |   |   |   |   |   |   |
| 1044 | 3 Last | Board Secretary | Board Meetings |   |   | English | 4020 |   |   |   |   |   |   |   |   |
| 1107 | 3 Last | Customer Service | Scam Alert: We Never Ask For Gift Cards |   |   | English | 2470 |   |   |   |   |   |   |   |   |
| 1277 | 3 Last | Customer Service | Corte de Servicio por Falta de Pago | Corte por falta de pago |   | Spanish | 1860 |   |   |   |   |   |   |   |   |
| 1115 | 3 Last | Operations | Hydrant Flushing Program |   |   | English | 1520 |   |   |   |   |   |   |   |   |

… (12 more rows and more columns in the original file)

**Sheet: Lock these addresses**

| Lock these addresses before anyone edits a title |   |   |   |   |   |
|---|---|---|---|---|---|
| Settings &gt; Advanced &gt; Lock address. Web administrator only, one page at a time. Do the printed addresses first, then pages that get a new title, then every other live page. |   |   |   |   |   |
| Order | Address | Page | Printed on (item, quantity) | What to do | Done |
| 1 | /pay-my-bill | None | PW-01 Monthly bill, stub: preprinted stock, 310000 | BROKEN. Ask IT to redirect it to /pay-your-water-bill-online. Allow 5 business days. |   |
| 1 | /understanding-your-bill | 1006 | PW-02 Monthly bill, back: same stock as PW-01 | Lock |   |
| 1 | /rates-fees | 1008 | PW-03 Monthly bill, back: same stock as PW-01 | Lock |   |
| 1 | /discontinuation-of-residential-water-service-for-nonpayment | 1077 | PW-04 Past due notice: 9400 | Lock |   |
| 1 | /planned-shutdowns | 1021 | PW-05 Planned work door hanger: 6200 | Lock |   |
| 1 | /boil-water-advisory | 1031 | PW-06 Boil water door hanger (red), English side: 24000 | Lock |   |
| 1 | /es/aviso-de-agua-hervida | 1231 | PW-07 Boil water door hanger (red), Spanish side: same piece as PW-06 | Lock |   |
| 1 | /start-stop-service | 1011 | PW-08 New customer folder: 1800 | Lock |   |
| 1 | /find-your-shutoff-valve | 1014 | PW-09 New customer folder: same piece as PW-08 | Lock |   |
| 1 | /proposed-2027-rate-adjustments | 1009 | PW-10 July-Sept bill insert and mailed hearing notice: mailed 7/31, 24300 | Lock |   |
| 1 | /report-a-leak | 1013 | PW-11 Truck door decals (41 trucks): installed | Lock |   |
| 1 | /rebates | 1051 | PW-12 Conservation yard sign: 350 | Lock |   |
| 1 | /demonstration-garden | 1055 | PW-13 Garden entrance sign: installed | Lock |   |
| 1 | /backflow-testing | 1041 | PW-14 Backflow test letter: letterhead, printed on demand | Lock |   |
| 1 | /customer-assistance-program | 1018 | PW-15 Assistance program flyer: 2100 | Lock |   |
| 1 | /es/pague-su-factura | 1204 | PW-16 Monthly bill, back (Spanish panel): same stock as PW-01 | Lock |   |
| 1 | /water-quality-report | 1037 | PW-17 Water quality report postcard: mailed June | Lock |   |
| 1 | /pay-your-water-bill-online | 1004 | Not printed. The redirect above depends on it. | Lock |   |
| 2 | /what-to-do-during-a-water-shutoff | 1022 | Not printed | Lock before the title changes |   |
| 2 | /after-a-boil-water-advisory | 1032 | Not printed | Lock before the title changes |   |
| 2 | /nitrate-in-well-7-what-customers-in-palo-verde-terrace-should-know | 1035 | Not printed | Lock before the title changes |   |
| 2 | /turf-removal-rebate-how-to-apply-and-what-to-expect | 1052 | Not printed | Lock before the title changes |   |
| 2 | /district-earns-distinguished-budget-presentation-award | 1104 | Not printed | Lock before the title changes |   |
| 2 | /shutdown-notice-12-inch-valve-replacement-rincon-alto-zone-5 | 1142 | Not printed | Lock before the title changes |   |
| 2 | /es/propuesta-de-ajuste-de-tarifas-2027 | 1209 | Not printed | Lock before the title changes |   |
| 2 | /es/cortes-programados | 1221 | Not printed | Lock before the title changes |   |
| 2 | /es/corte-de-servicio-por-falta-de-pago | 1277 | Not printed | Lock before the title changes |   |
| 3 | /contact-us | 1060 | Not printed | Lock |   |
| 3 | /high-bill-common-reasons | 1078 | Not printed | Lock |   |
| 3 | /main-break-mirador-avenue-march-14 | 1127 | Not printed | Lock |   |
| 3 | /watering-schedule | 1053 | Not printed | Lock |   |
| 3 | /payment-plans | 1082 | Not printed | Lock |   |
| 3 | /careers | 1063 | Not printed | Lock |   |
| 3 | /cloudy-brown-or-smelly-water | 1038 | Not printed | Lock |   |
| 3 | /sign-up-for-text-alerts | 1061 | Not printed | Lock |   |
| 3 | /board-meetings | 1044 | Not printed | Lock |   |
| 3 | /pfas-and-your-water | 1039 | Not printed | Lock |   |
| 3 | /leak-adjustment | 1016 | Not printed | Lock |   |
| 3 | /new-meter-project | 1068 | Not printed | Lock |   |
| 3 | /scam-alert-we-never-ask-for-gift-cards | 1107 | Not printed | Lock |   |
| 3 | /free-home-water-checkup | 1054 | Not printed | Lock |   |
| 3 | /hydrant-flushing-program | 1115 | Not printed | Lock |   |
| 3 | /do-not-drink-notices | 1034 | Not printed | Lock |   |
| 3 | /es/entienda-su-factura | 1206 | Not printed | Lock |   |
| 3 | /bids-and-rfps | 1064 | Not printed | Lock |   |
| 3 | /your-board-of-directors | 1046 | Not printed | Lock |   |
| 3 | /summer-watering-days-are-back | 1103 | Not printed | Lock |   |
| 3 | /es/programa-de-asistencia-al-cliente | 1218 | Not printed | Lock |   |
| 3 | /renters | 1080 | Not printed | Lock |   |
| 3 | /es/reporte-una-fuga | 1213 | Not printed | Lock |   |
| 3 | /filling-a-swimming-pool | 1070 | Not printed | Lock |   |
| 3 | /school-programs | 1057 | Not printed | Lock |   |
| 3 | /es/reciba-alertas-por-mensaje-de-texto | 1261 | Not printed | Lock |   |
| 3 | /district-transparency | 1066 | Not printed | Lock |   |
| 3 | /its-fix-a-leak-week-win-a-free-showerhead | 1102 | Not printed | Lock |   |
| 3 | /meeting-archive | 1045 | Not printed | Lock |   |
| 3 | /es/reembolsos | 1251 | Not printed | Lock |   |

… (5 more rows in the original file)

## Note\_to\_Layla.docx

[Open the file](output/Note_to_Layla.docx) · Word document, 41 KB

**To:** Layla Nunez **From:** Web Administrator **Date:** August 13, 2026 **Re:** Website style guide

The guide, the three model pages and the rules file are ready. **Nothing in them needs a Board vote.** The General Manager can approve every change from the Brand Standards (Resolution 2019-08, section 3). Nothing has been posted, locked or sent yet.

#### Two things first

- **Rincón Alto can go up tomorrow if three people say yes.** Curtis confirms the work is the night of Tuesday, August 18 going into Wednesday, August 19, the streets and the rain date. The old page could be read as Monday night. Jennifer clears the Spanish. William agrees to the new style for this page. Curtis should also check that the door hanger names the right night. It is due 72 hours ahead, so by the end of Saturday.

- **The 26th is also the regular Board meeting.** If “the directors” means the Board, clear it with William and give it as information, with no vote. On August 5 he asked for nothing new to the Board before September 23.

#### What I picked

| **Question**                                          | **My answer**                                                                                                                 | **Why**                                                                                                                                                                                                                                                                                | **Still has to say yes**                            |
|-------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| **Water off.** Samir: shutoff. Curtis: shutdown       | “Water outage” for planned work and breaks. “Shutoff” only “for nonpayment.” Spanish: sin agua, and corte only for nonpayment | “Water shutoff” is the top search, but it splits: 526 clicks to planned work, 488 to nonpayment. “Water outage” never led to nonpayment. In the phone log, 21 customers took planned or emergency work for an unpaid bill. Two paid when they owed nothing.                            | William, with the guide. Tell Samir and Curtis      |
| **Rates.** William: “adjustment”                      | “Rate increase”                                                                                                               | The mailed notice says “Proposed Increases,” and Albert says the site must match it. Tier 1 drops 8 cents a unit, but the meter charge rises \$2.70. So every bill with a 3/4-inch meter goes up at least \$2.06 a month. Searches: 618 for “rate increase,” 11 for “rate adjustment.” | William. Albert for page 1009                       |
| **Aqua links.** William: keep them                    | Loma Blue, underlined. Buttons: charcoal on gold                                                                              | The Board’s accessibility resolution (2025-14) needs a contrast of 4.5 to 1 and overrides the brand book. Aqua on white is 3.7. White on gold is 2.0. Loma Blue is 7.4. Aqua stays in the logo and tints.                                                                              | William, for the new colors. Aqua links cannot stay |
| **Boil water.** Terrence: “advisory” for low pressure | “Boil water notice” every time. State the cause in a sentence                                                                 | In March, six customers thought “precautionary” or “advisory” meant optional or not for them. People search for “notice” nearly four times as often.                                                                                                                                   | Terrence                                            |
| **One water quality template.** Terrence              | No. Three notices, each with its own name and text                                                                            | They tell people to do different things. Last November we headed a nitrate text “Boil water advisory,” and three customers boiled tap water for a baby.                                                                                                                                | Terrence, for all three texts and page 1031         |
| **Cut-off texts.** Jennifer: hold English to 125      | 125 in both languages, with no á í ó ú, curly marks, long dashes or emojis. Never drop an accent; pick another word           | Her number is right, but length is not the main cause. One such character cuts the whole text from 160 to 70, and our name and link use 35 of that. That explains 18 of the 25 cut-off texts (of 46 sent). Seven were over 125. This needs no \$31,000 contract.                       | Jennifer, for the Spanish                           |
| **12 AM and capitals.** Curtis: keep both             | “Midnight,” with both days named. No capitals                                                                                 | Eight customers asked which night it was, or got it wrong, after “12 AM” notices in December and June. Capitals did not stop “is it optional?” calls in March.                                                                                                                         | William                                             |
| **Title Case, emojis.** Tyler                         | First word and names only. No emojis. One playful line on rebate and class pages                                              | A customer thought the rebate page was spam. Tyler’s June text had a curly apostrophe and an emoji, and 8,340 people got only the first 70 characters.                                                                                                                                 | William                                             |
| **HCF, doctor’s letter.** Samir                       | As he asked. Gallons first, never CCF. All three conditions, spelled out                                                      | The bill prints HCF until February 2027. Two disputes came from a summary that said a letter is enough.                                                                                                                                                                                | Albert, for page 1077                               |
| **Checker.** Mike: block everything                   | 4 rules block, 39 warn, 11 only note                                                                                          | A block has no override, even for a duty officer at 2 AM. No rule blocks an outage page or an alert.                                                                                                                                                                                   | Mike                                                |

The last table in the guide’s rules section lists all 13 changes from the Brand Standards. William can approve them in one email. I need every yes in the last column by August 26.

#### What cleanup looks like

We have 68 live pages. **47 break at least one of the first 12 rules in this table.** Another 18 need only small fixes: title capitals, phone links or plainer words. Three need nothing. A page can break more than one rule.

| **Rule**                                   | **Pages** | **Rule**                                                       | **Pages** |
|--------------------------------------------|-----------|----------------------------------------------------------------|-----------|
| Link says “click here,” “here” or similar  | 28        | Finished outage still showing as live                          | 5         |
| Wrong word for water being off             | 15        | Heading in all capitals                                        | 4         |
| Picture with a useless description or none | 12        | CCF, or HCF in place of gallons                                | 3         |
| Title typed again in the body              | 11        | “Adjustment” for the rate increase                             | 2         |
| Title too long for the home page card (48) | 7         | English left on a Spanish page                                 | 2         |
| “Advisory” (or agua hervida) for a notice  | 6         | **Not in the 47:** title not in sentence case                  | 57        |
| Numeral dates, or “12” for midnight        | 6         | **Not in the 47:** link color too pale (one setting fixes all) | 48        |

By department: Operations 12 of the 47, Customer Service 10, Water Quality 6, Conservation 6, all others 13. The extra file, Cleanup_list, names every page, its problems and the order to fix them.

#### Before people start editing on August 31

1.  **Now: fix the address on the bill.** lomasecawater.org/pay-my-bill, printed with a QR code on 310,000 bills, has been dead since about April 21, when the page was renamed. Mike needs 5 business days for a redirect.

2.  **This week: two safety pages.** The Spanish boil water page (1231), on 24,000 door hangers, is unfinished. The do not drink page (1034) sends people to the boil water page. Jennifer and Terrence.

3.  **By August 28: lock the addresses.** Changing a title’s words breaks its address. I lock the other 16 printed addresses first, then the rest. No one changes a title’s words until then.

4.  **After William says yes: turn things on.** I change the link and button colors. Mike loads the rules. He should not load them sooner, because they enforce choices William has not approved. If William says no on rates, Mike takes out R030 to R033. After he loads the file, he should test one Spanish text alert, because some rules look for accented letters.

5.  **By August 28: save the boil water pages as drafts** and walk the six duty officers through them.

#### What I could not settle

Samir’s log is a selection, so the counts show a pattern, not a total. I could not see the pictures or PDFs, so Curtis and Terrence should check that the old flyers held nothing the new pages lack. The boil water page still needs a County phone number for restaurants, from Terrence. The CMS reference says only duty officers publish alerts, but the log shows other staff did too. Mike should check who has that access. Albert should say if the Meeting Archive page (1045) needs the accommodation statement.

## Web\_style\_guide.docx

[Open the file](output/Web_style_guide.docx) · Word document, 61 KB

Check these before you press Publish. The numbers on the right tell you where to read more.

| **1**  | **Start with what the reader needs.** What is happening, when, where and what to do. Reasons go last.                                                             | Section 1 |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| **2**  | **Make the first 48 characters of the title work on their own.** Cards cut off the rest. Capitalize the first word and names only.                                | Section 2 |
| **3**  | **Do not change the words in a live page’s title** until the web administrator has locked its address. Printed links and QR codes stop working.                   | Section 2 |
| **4**  | **Planned work or a break is a “water outage.”** An unpaid bill is a “shutoff for nonpayment.” Never shutdown or service interruption.                            | Section 3 |
| **5**  | **Write Tuesday, August 18, not 8/18.** Write midnight or noon, not 12 AM or 12 PM. For overnight work, name both days.                                           | Section 5 |
| **6**  | **Make every link say where it goes.** “Apply for a rebate,” never “click here.”                                                                                  | Section 6 |
| **7**  | **Describe every picture** in the alternative text box. Never put a notice only in a picture.                                                                     | Section 6 |
| **8**  | **Keep a text alert’s Summary to 125 characters.** The counter turns red too late. One á, í, ó, ú, curly quotation mark, long dash or emoji cuts the limit to 35. | Section 7 |
| **9**  | **Boil water, do not drink and do not use are three different notices.** Water Quality tells you which one. For nitrate, never say boil.                          | Section 8 |
| **10** | **Spell Spanish correctly, accents included.** If an accent makes a text too long, choose other words. Never use “corte” for planned work.                        | Section 9 |

| **Say this**                                                               | **Not this**                                |
|----------------------------------------------------------------------------|---------------------------------------------|
| Your water will be off. Water outage.                                      | Shutdown, shutoff, service interruption     |
| Shutoff for nonpayment                                                     | Discontinuation, disconnection, termination |
| Boil water notice                                                          | Precautionary advisory, boil water advisory |
| Rate increase                                                              | Rate adjustment                             |
| Gallons, then units. HCF only to explain the bill.                         | CCF, consumption                            |
| Sin agua (planned work or a break). Corte por falta de pago (unpaid bill). | Corte or corte programado for planned work  |

**Stuck?** Web administrator: [*webadmin@lomasecawater.org*](mailto:webadmin@lomasecawater.org). Spanish: Jennifer Munoz. Water quality notices: Terrence Luna.

#### Find what you need

You do not have to read this guide from front to back. Find your job in the table and read those sections.

| **I need to…**                         | **Read**                                                                                                                                                              | **Copy from**                                                                |
|----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| Post planned work or a break           | [*Section 3*](#our-words), page 4; [*section 5*](#dates-times-numbers-and-phones), page 6; [*section 7*](#text-alerts), page 7                                        | [*Model page 1*](#model-page-1.-planned-outage-rincón-alto), page 12         |
| Post a water quality notice            | [*Section 8*](#water-quality-notices), page 9; [*section 7*](#text-alerts), page 7                                                                                    | [*Model page 3*](#model-page-3.-boil-water-notice-ready-to-fill-in), page 17 |
| Write about bills, payments or rates   | [*Section 3*](#our-words), page 4                                                                                                                                     | [*Model page 2*](#model-page-2.-shutoff-for-nonpayment), page 15             |
| Write about rebates, classes or events | [*Section 4*](#plain-words-and-tone), page 5; [*section 6*](#links-pictures-documents-and-color), page 6                                                              | [*Examples in section 4*](#plain-words-and-tone), page 5                     |
| Post an agenda, a job or a bid         | [*Section 5*](#dates-times-numbers-and-phones), page 6; [*section 6*](#links-pictures-documents-and-color), page 6; [*section 10*](#text-you-may-not-change), page 10 | [*Examples in section 6*](#links-pictures-documents-and-color), page 6       |
| Send a text alert                      | [*Section 7*](#text-alerts), page 7                                                                                                                                   | Ready-made texts in section 7                                                |
| Change a page that is already live     | [*Section 2*](#titles-headings-and-addresses), page 3                                                                                                                 |                                                                              |
| Put something in Spanish               | [*Section 9*](#spanish), page 9                                                                                                                                       | Ready-made texts in section 7                                                |

You will also see reminders from the content checker when you press Publish. [*Section 11*](#what-the-checker-does-and-what-only-you-can-check) explains them. Where this guide and the 2019 Brand Standards differ, follow this guide. [*The last table before the model pages*](#where-this-guide-differs-from-the-2019-brand-standards) lists the differences.

#### 1. Start with what the reader needs

People come to our site to pay, to find out if their water is off or to find out if it is safe. They read the first two lines. Put the answer there.

Use this order:

1.  What is happening, or what the reader can do

2.  When and where

3.  What to do, in steps

4.  Costs, limits and exceptions

5.  Who to call

6.  Why it is happening and any project details

| **Before**                                                                                                                                                                                  | **After**                                                                                                                                                                                                                         |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The District is pleased to offer a variety of convenient payment options for our valued customers.                                                                                          | Pay online, by phone, by mail or in person.                                                                                                                                                                                       |
| In order to continue providing safe and reliable service, the District is proposing an adjustment to its rate structure to better align revenues with the cost of service.                  | We are proposing to raise water rates on January 1, 2027. The Tier 1 price would go down 8 cents a unit. The other prices and the monthly meter charge would go up. The public hearing is Wednesday, September 23, 2026, at 6 PM. |
| The District will be interrupting service to approximately 210 customers in Alta Mesa (Zone 1) on June 30 at 12:00 AM through 5:00 AM in order to accommodate the Reservoir 3 inlet tie-in. | Your water will be off from midnight to 5 AM on Tuesday, June 30. That is Monday night. Store water before you go to bed on Monday.                                                                                               |

- Keep paragraphs to three sentences or fewer.

- Use a bulleted list for three or more things. Use a numbered list for steps.

- Put one subject on a page. Link to the rest.

#### 2. Titles, headings and addresses

##### Titles

- **Put the facts in the first 48 characters.** The home page shows titles on cards that stop at 48, even in the middle of a word.

- **Capitalize the first word and names only.** Names include Rincón Alto, Board of Directors and Customer Assistance Program.

- **Use words customers search for.** They type “water outage,” “rate increase” and “boil water notice.”

| **Kind of page**     | **Pattern**                                         | **Example**                                      |
|----------------------|-----------------------------------------------------|--------------------------------------------------|
| Water outage         | Water off: \[place\], \[date\]                      | Water off: Palo Verde Terrace, September 9       |
| Overnight outage     | Water off: \[place\], night of \[date\] to \[date\] | Water off: Rincón Alto, night of August 18 to 19 |
| Standing information | What the reader wants to do or know                 | How to apply for a turf rebate                   |
| News                 | What changed and when                               | Rain barrel workshop, Saturday, September 12     |

If a long place name pushes you over 48, shorten the month: Sept, not September.

##### Headings

- Do not type the title again in the body. The site prints it at the top for you.

- Start with Heading 2. Use Heading 3 only under a Heading 2. Do not use Heading 1.

- Use the style menu. Bold text is not a heading, and people who use screen readers cannot jump to it.

##### Addresses

The site builds a page’s address from the words in its title. Change the words and the old address stops working, with no warning. That has already happened to lomasecawater.org/pay-my-bill, which is printed on every bill.

- Changing only the capitals in a title is safe. The address stays the same.

- Before you change any word in a live title, write to the web administrator. Wait until you hear the address is locked.

- On a new page, settle the title before your first save.

##### Old pages

Archive an outage page the day after the water is back on. Customers cannot tell an old notice from a new one.

#### 3. Our words

| **What you mean**                        | **Write**                                                                                                          | **Do not write**                            |
|------------------------------------------|--------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| Water is off for planned work or a break | water outage, planned water outage, your water will be off. In titles: Water off                                   | shutdown, shutoff, service interruption     |
| Water is off because a bill was not paid | shutoff for nonpayment (the thing); shut off (the action)                                                          | discontinuation, disconnection, termination |
| The name of our nonpayment policy        | Policy on Discontinuation of Residential Water Service for Nonpayment. Use the name only to point to the document. | Any shorter version in capitals             |
| A customer is moving                     | start service, stop service                                                                                        | shutoff                                     |
| The valve at a home                      | shutoff valve                                                                                                      | cutoff valve                                |
| A water quality notice                   | boil water notice, do not drink notice, do not use notice                                                          | advisory, precautionary, alert              |
| Water prices are going up                | rate increase, proposed rate increase. If one price goes down, say which.                                          | rate adjustment                             |
| How much water                           | gallons first, then units. 1 unit = 748 gallons.                                                                   | CCF, consumption, commodity charge          |
| What the bill prints                     | HCF, only to explain the bill: “Your bill shows units as HCF.”                                                     | HCF anywhere else                           |
| What customers pay us                    | fee, charge, price                                                                                                 | investment                                  |
| The District                             | we. Use “the District” if “we” is not clear. In texts: Loma Seca Water                                             | LSMWD                                       |
| The reader                               | you, customer                                                                                                      | ratepayer, user, consumer                   |
| Other terms                              | website, water-wise plants, recycled water, leak adjustment                                                        | web site, drought-tolerant, reclaimed water |

**Why not “shutoff” for everything?** It is what people type most, but they mean two things. From February to July, 526 searches for “water shutoff” led to planned work and 488 led to nonpayment. Customers who got a text about a “shutoff” or “shutdown” for planned work thought they had missed a bill. Two of them paid us when they owed nothing.

**Help people who land on the wrong page.** Keep these lines on the two pages:

- On planned outages: “Is your bill past due? See [*Water shutoff for nonpayment*](https://www.lomasecawater.org/discontinuation-of-residential-water-service-for-nonpayment).”

- On nonpayment: “Is your bill paid? Your water may be off for planned work or a break. See [*Planned water outages*](https://www.lomasecawater.org/planned-shutdowns).”

| **A doctor’s letter alone does not stop a shutoff.** Three things must all be true: a certification from a primary care provider, proof that the customer cannot pay and an agreement to pay over time. Do not sum this up in your own words. Link to the nonpayment page. [*Model page 2*](#model-page-2.-shutoff-for-nonpayment) has the wording. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 4. Plain words and tone

Write the way a good rep talks on the phone. Say “you” and “we.” Keep most sentences under 20 words.

| **Instead of**                      | **Write**                                 |
|-------------------------------------|-------------------------------------------|
| utilize                             | use                                       |
| prior to, subsequent to             | before, after                             |
| in order to                         | to                                        |
| approximately                       | about                                     |
| a minimum of 72 hours               | at least 72 hours                         |
| shall                               | must (a rule) or will (a promise)         |
| upon restoration of service         | when your water is back on                |
| We apologize for any inconvenience. | Nothing. Use the space to say what to do. |

**Friendly is good. Hype is not.** A customer opened our rebate page and called to check that it was not spam. On rebate, class and school pages you may use one playful line and one exclamation point, after the facts. On outage, water quality, billing and rate pages use neither. Use no emojis on the site or in texts. Save them for social media.

| **Before**                                                           | **After**                                                                                                         |
|----------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| Psst… want free money? Check out our AWESOME rebates!                | Get \$35 for a rain barrel, \$85 for a washer or \$3 a square foot for replacing your lawn. Apply before you buy. |
| You must apply BEFORE you buy. Rebates are first come, first served! | Apply before you buy. First come, first served.                                                                   |
| Ready to kiss your thirsty lawn goodbye?                             | Keep it. Put it under the amount and the first step.                                                              |

**No words in all capitals.** In March we sent “PRECAUTIONARY BOIL WATER ADVISORY” in capitals, and people still called to ask if it was optional. Clear words did what capitals could not. The only exception is text we must publish exactly. See [*section 10*](#text-you-may-not-change).

#### 5. Dates, times, numbers and phones

| **What**                       | **Write**                                                                                              | **Do not write**                |
|--------------------------------|--------------------------------------------------------------------------------------------------------|---------------------------------|
| Date                           | Tuesday, August 18. Add the year if the page will still be up next year.                               | 8/18, 8-18-26, Tues 18th        |
| Time                           | 9 AM, 9:30 PM                                                                                          | 9am, 9 a.m., 9:00 AM            |
| Range                          | Monday to Friday, 8 AM to 5 PM                                                                         | Mon–Fri 8–5                     |
| The middle of the day or night | noon, midnight                                                                                         | 12 PM, 12 AM, 12 midnight       |
| Overnight                      | midnight to 6 AM on Wednesday, August 19. That is Tuesday night.                                       | Tuesday 8/18 at 12 midnight     |
| Numbers                        | one to nine in words, 10 and up in numerals. Always numerals with a unit: 5 minutes, 2 days, \$85, 50% | two (2), five minutes           |
| Lists in a sentence            | drinking, cooking and flushing (no comma before “and”)                                                 | drinking, cooking, and flushing |
| Phone                          | 619-555-0140, as a link that dials                                                                     | 619.555.0140, (619) 555-0140    |

**Midnight is where we lose people.** In June we told Alta Mesa “June 30 at 12:00 AM.” Customers stored water on the night of the 30th, a day late. So name both days and tell people which evening to store water.

**Type the date, time and place in the body.** The Start, End and Area boxes on an outage page run the map and the countdown. They do not print on the page.

#### 6. Links, pictures, documents and color

The Board has adopted accessibility rules for everything we publish (WCAG 2.1, Level AA). These are the parts you control.

##### Links

A blind customer told us his screen reader reads our links as “click here, click here, click here.” Link the words that name the page, form or document.

| **Before**                                       | **After**                                                                             |
|--------------------------------------------------|---------------------------------------------------------------------------------------|
| To utilize our online portal, click here.        | [*Pay your bill online*](https://pay.lomasecawater.org)                               |
| For a map of upcoming water shutoffs click here. | [*Map of planned outages (PDF)*](https://www.lomasecawater.org/docs/shutdown-map.pdf) |
| List of approved testers: PDF                    | [*Approved backflow testers (PDF)*](https://www.lomasecawater.org/docs/testers.pdf)   |
| here - FY 2027 Budget                            | [*FY 2027 budget (PDF, 4.1 MB)*](https://www.lomasecawater.org/docs/budget-fy27.pdf)  |

- Say when a link opens a PDF. Add the size if it is over 1 MB.

- To make a phone number dial, type tel:+1 and the ten digits in the link address box: tel:+16195550140.

##### Pictures

- Fill in the alternative text box every time. In one sentence, say what the reader would learn from the picture.

- Good: “Front yard before and after: patchy lawn replaced by sage, yarrow and a gravel path.” Not good: “image,” “flyer” or “IMG_2231.jpg.”

- If the picture is only there to look nice, tick Decorative.

- Never post a flyer or door hanger as a picture unless every word is also on the page.

##### Documents and tables

- If people need the facts to act, put them on the page. Do not make them open a PDF on a phone.

- Use a table only for facts in rows and columns. Tick “First row is a header.”

##### Color

Leave text in Charcoal. It can be read on every callout color we have. Links and buttons get their color from the site settings, so do not color them yourself.

| **Text color**                  | **Where you can use it**                      |
|---------------------------------|-----------------------------------------------|
| Charcoal                        | Anywhere                                      |
| Loma Blue                       | White and the light callouts. Not on Sun Gold |
| Canyon Green, Signal Red, Slate | White only                                    |
| Seca Aqua                       | Never for text. It is too pale to read        |

Do not put links in a Sun Gold callout. Never use color alone to say something, such as “zones in red are affected.”

#### 7. Text alerts

What you type in the Summary box goes to thousands of phones and to the red banner on every page. You cannot call it back. Duty officers and the web administrator publish alerts.

##### What fits

| **We add**          | **You write**   | **We add**                    | **Total** |
|---------------------|-----------------|-------------------------------|-----------|
| “Loma Seca Water: ” | Your Summary    | A space and a link to Details | One text  |
| 17 characters       | **125 at most** | 18 characters                 | 160       |

- **Stop at 125.** The counter does not count what we add. It turns red at 160, which is too late.

- **These cut the limit from 125 to 35:** á í ó ú (capital or small), curly quotation marks and apostrophes, long dashes, the three-dot character (…) and emojis. One is enough.

- **These are safe:** é ñ ü ¿ ¡, straight quotation marks and the hyphen.

- **Never fix a text by dropping an accent.** Año without its tilde is a different word. Choose another word instead.

Anything that does not fit is not sent. Of the 46 texts we sent from July 2025 to early August 2026, 25 arrived cut off. Eighteen had one of these characters and seven were too long.

Type the Summary or copy it from this guide. Do not paste it from an email. Word and email programs put in curly quotation marks and long dashes for you.

##### Words that help in Spanish texts

| **Instead of**            | **Write**                                                     |
|---------------------------|---------------------------------------------------------------|
| Rincón Alto               | la Zona 5, or street names with no accent. In English: Zone 5 |
| interrupción del servicio | sin agua                                                      |
| sábado 22 de agosto       | 22 de agosto. The other days and all the months are safe.     |
| reparación                | obras, trabajos, por una rotura                               |
| agua fría                 | no la caliente                                                |
| mediodía                  | desde las 8 a. m., unas 4 horas                               |
| más información           | Nothing. The link is added for you.                           |

##### Ready-made texts

Fill in the yellow blanks and nothing else. With our area names and a normal date and time, each one fits. For Rincón Alto, write “Zone 5” in English and “la Zona 5” in Spanish.

| **Use for**                   | **English**                                                                                                     | **Spanish**                                                                                                 |
|-------------------------------|-----------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| **Planned work**              | Water off \[DAY, DATE\], \[TIME\] to \[TIME\], in part of \[AREA\]. Store water the night before. Street list:  | Sin agua el \[FECHA\], de \[HORA\] a \[HORA\], en parte de \[ÁREA\]. Guarde agua antes. Calles:             |
| **Break**                     | Water off now in part of \[AREA\]. Crews are fixing a break. We expect it back about \[TIME\]. Street list:     | Sin agua ahora en parte de \[ÁREA\] por una rotura. Esperamos que regrese a las \[HORA\] Calles:            |
| **Water is back on**          | Water is back on in \[AREA\]. Run the bathtub cold tap for 5 minutes before you use the water. More steps:      | Ya hay agua en \[ÁREA\]. Antes de usarla, abra la llave de la tina 5 minutos, no la caliente. Otros pasos:  |
| **Back on, but still boil**   | Water is back on in \[AREA\], but keep boiling it. We will text you when the boil water notice ends.            | Ya hay agua en \[ÁREA\], pero siga hirviendo el agua hasta que le avisemos.                                 |
| **Boil water notice**         | Boil tap water in \[AREA\] for 1 minute before drinking or cooking. Boil water notice since \[DATE\], \[TIME\]  | Hierva el agua en \[ÁREA\] 1 minuto antes de beber o cocinar. Aviso desde el \[FECHA\], \[HORA\]            |
| **Boil water notice is over** | The boil water notice is over in \[AREA\]. Before you use the water, follow these steps:                        | Ya no tiene que hervir el agua en \[ÁREA\]. Antes de usarla, siga estos pasos:                              |
| **Do not drink notice**       | Do not drink tap water in \[AREA\]. Do not boil it: that does not help. Drink and cook with bottled water only. | No beba el agua de la llave en \[ÁREA\]. No la hierva: no ayuda. Use agua embotellada para beber y cocinar. |
| **Do not use notice**         | Do not use tap water in \[AREA\] for anything until we text you. Use bottled water.                             | No use el agua de la llave en \[ÁREA\] para nada hasta que le avisemos. Use agua embotellada.               |

Dates and times look like this: Tue, Sept 15 and 9 AM in English, 15 de septiembre and 9 a. m. in Spanish. In the Spanish “Break” text, \[HORA\] already ends with a period. A text that ends in a colon leads into the link. For overnight work, copy the text on [*Model page 1*](#model-page-1.-planned-outage-rincón-alto).

##### Before you press Publish

- The counter says 125 or less.

- No blanks are left and the area is right.

- The Details box holds the full notice. Never leave it empty. The link in the text goes there.

- The Spanish alert is ready to publish right after the English one. Each language is a separate alert.

#### 8. Water quality notices

There are three notices. Each one tells people to do something different, so there is no shared template. Water Quality and the State Division of Drinking Water decide which one to issue. You never choose it yourself.

| **Notice**              | **What people must do**                                                                                                              | **Can they boil it?**                                       |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|
| **Boil water notice**   | Boil tap water for 1 minute, or use bottled water, to drink and prepare food.                                                        | Yes                                                         |
| **Do not drink notice** | Use bottled water to drink, cook, make ice, brush teeth and make baby formula. Other uses are fine unless the notice says otherwise. | **No.** Boiling does not remove nitrate or other chemicals. |
| **Do not use notice**   | Do not use tap water for anything until we say so.                                                                                   | **No**                                                      |

- **Ask Water Quality for the name of the notice before you open the site.** Use that name in the title, the text and the page.

- **For nitrate, never use the word “boil” except to say “do not boil.”** In November 2025 our first text about nitrate was headed “Boil water advisory.” At least three customers boiled tap water for a baby.

- **Do not write “advisory” or “precautionary.”** In March customers read those words as “optional.” If the cause is a main break or low pressure, say that in a sentence.

- **Say if it is on now.** Put the place, the start date and the time near the top.

[*Model page 3*](#model-page-3.-boil-water-notice-ready-to-fill-in) is the boil water page with blanks. For a do not drink or do not use notice, use the ready-made text in section 7 and get the page wording from Water Quality.

#### 9. Spanish

- **Use Jennifer Munoz’s glossary.** Send her the Spanish before you post it. In an emergency, use the ready-made texts and tell her afterward.

- **Corte means a shutoff for nonpayment.** For planned work or a break, write sin agua or interrupción planificada del servicio de agua.

- **Use usted,** as in llame, guarde, no beba.

- **Keep every accent,** on capitals too.

- **Keep each page in one language.** No English links or buttons on a Spanish page. No “this page is being translated.” If it is not ready, do not publish it.

- **Link to the matching page, not the Spanish home page.** Start the line with Español or English, then link the title of the matching page. Mark it with Format \> Language.

- **Change both.** When you change a page that has a Spanish version, tell Jennifer the same day.

| **English**                            | **Spanish**                                       | **Not**                                              |
|----------------------------------------|---------------------------------------------------|------------------------------------------------------|
| boil water notice                      | aviso de hervir el agua                           | aviso de agua hervida (that water is already boiled) |
| do not drink, do not use               | no beba el agua, no use el agua                   |                                                      |
| water is back on                       | ya hay agua, ya regresó el agua                   |                                                      |
| shutoff for nonpayment                 | corte por falta de pago                           | discontinuación                                      |
| rate increase                          | aumento de tarifas                                | ajuste de tarifas, incremento tarifario              |
| bill                                   | factura                                           | recibo (a receipt)                                   |
| tap water                              | agua de la llave                                  | agua del grifo                                       |
| Tuesday, August 18, 2026, 9 AM to 3 PM | martes 18 de agosto de 2026, de 9 a. m. a 3 p. m. | 18/8, 9am                                            |

#### 10. Text you may not change

The General Counsel requires three pieces of text exactly as written, capitals and all. Use Insert \> Verbatim. Set the block’s language. Use one block for each language.

[TABLE]

Verbatim does not work in titles or in the Summary box.

#### 11. What the checker does, and what only you can check

The checker reads your page when you press Publish. It looks for about 50 patterns in your title, text, links, picture descriptions and Summary.

| **You see** | **What it means**                                                                                                                                                                                         |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Note**    | A suggestion. Fix it if you have time.                                                                                                                                                                    |
| **Warning** | Probably wrong. Read it, then fix it or go ahead.                                                                                                                                                         |
| **Block**   | Publish stays off until you fix it. Only three things are blocked: “click here” (haga clic aquí), file names used as picture descriptions and CCF. Nothing is ever blocked on an outage page or an alert. |

If there is an Apply button, reread the sentence after you press it. The checker cannot see these, so you have to:

- Is the date right, and does it match the Start and End boxes?

- Does each picture have alternative text?

- Are headings in order, with no Heading 1?

- Is the Summary 125 characters or less?

- Do all the links work?

- Does the Spanish page say the same thing?

#### Where this guide differs from the 2019 Brand Standards

The Brand Standards still apply to everything else, including the logo, the palette, Lato, “customer,” no serial comma and the AM and PM style.

| **Subject**         | **Brand Standards, 2019**             | **This guide**                                |
|---------------------|---------------------------------------|-----------------------------------------------|
| Links               | Seca Aqua, not underlined             | Loma Blue, underlined                         |
| Buttons             | White on Sun Gold                     | Charcoal on Sun Gold                          |
| Headlines           | Title Case                            | First word and names only                     |
| Emergency headlines | All capitals in Signal Red            | Normal capitals in the usual title color      |
| Opening line        | Begin with the District               | Begin with what the reader needs              |
| Closing line        | Click Here, Call Today, Learn More    | A link that names where it goes               |
| Prices              | Rate adjustment; investment, not cost | Rate increase; fee, charge or price           |
| Midnight and noon   | 12 AM, 12 PM                          | midnight, noon                                |
| Ranges              | En dash (9 AM–3 PM)                   | to (9 AM to 3 PM)                             |
| Phone numbers       | 619.555.0140                          | 619-555-0140                                  |
| Quotation marks     | Curly everywhere                      | Either kind on pages. Straight in text alerts |
| Dashes              | Em dash for a break in thought        | Avoid on pages. Never in text alerts          |
| The word            | web site                              | website                                       |

Links and buttons change because the old colors are too pale to meet the Board’s accessibility rules (Resolution 2025-14). Nothing is added to the palette.

#### Model page 1. Planned outage: Rincón Alto

| **In the CMS** | **Enter this**                                                                                               |
|----------------|--------------------------------------------------------------------------------------------------------------|
| **Page**       | 1142, type outage                                                                                            |
| **Title**      | Water off: Rincón Alto, night of August 18 to 19                                                             |
| **Address**    | Lock it first, then change the title. It stays /shutdown-notice-12-inch-valve-replacement-rincon-alto-zone-5 |
| **Start**      | Wednesday, August 19, 2026, 12:00 AM (already set)                                                           |
| **End**        | Wednesday, August 19, 2026, 6:00 AM (already set)                                                            |
| **Area**       | Rincón Alto                                                                                                  |
| **Picture**    | Take the door hanger picture off. Everything on this page is in words.                                       |

**Body.** Paste everything beside the blue bar.

> Your water will be off from midnight to 6 AM on Wednesday, August 19. That is Tuesday night going into Wednesday morning. **Store water before you go to bed on Tuesday, August 18.**
>
> This is planned work. It has nothing to do with your bill.

##### Is my address affected?

> The water will be off for about 340 customers in part of Rincón Alto (Zone 5):

- Cresta Verde Drive, 2100 to 2498

- Alondra Way, all addresses

- Calle Serena, 800 to 1100

- Via Mirlo, all addresses

- Rincón Court, all addresses

> Your water **stays on** if you are in the 2500 block of Cresta Verde Drive or at Rincón Alto Elementary School.
>
> [*Map of affected streets (PDF)*](https://www.lomasecawater.org/docs/zone5-map.pdf)

##### Before midnight on Tuesday

- Fill containers with enough water for drinking, cooking and flushing.


… (the rest is in the original file)
