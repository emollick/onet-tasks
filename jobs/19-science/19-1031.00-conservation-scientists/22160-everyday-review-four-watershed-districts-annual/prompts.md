# Prompts for: Review four watershed districts' annual reports

[Back to the assignment](README.md) · [all prompts of the study](../../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You write work assignments that are just like the real work of an occupation. You know how work in each occupation is really done: what people are handed, what they hand back, and what an ordinary week of it looks like. You build each assignment as a small folder of files.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Conservation Scientists. Manage, improve, and protect natural resources to maximize their use without damaging the environment. May conduct soil surveys and develop plans to eliminate soil erosion or to protect rangelands. May instruct farmers, agricultural production managers, or ranchers in best ways to use crop rotation, contour plowing, or terracing to conserve soil and water; in the number and kind of livestock and forage plants best suited to particular ranges; and in range and farm improvements, such as fencing and reservoirs for stock watering.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Review annual reports of counties, conservation districts, or watershed management organizations, certifying compliance with mandated reporting requirements."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Plan soil management or conservation practices, such as crop rotation, reforestation, permanent vegetation, contour plowing, or terracing, to maintain soil or conserve water.
> - Compute design specifications for implementation of conservation practices, using survey or field information, technical guides or engineering manuals.
> - Gather information from geographic information systems (GIS) databases or applications to formulate land use recommendations.
> - Compute cost estimates of different conservation practices, based on needs of land users, maintenance requirements, or life expectancy of practices.
> - Enter local soil, water, or other environmental data into adaptive or Web-based decision tools to identify appropriate analyses or techniques.
> - Analyze results of investigations to determine measures needed to maintain or restore proper soil management.
> - Respond to complaints or questions on wetland jurisdiction, providing information or clarification.
> - Compile or interpret biodata to determine extent or type of wetlands or to aid in program formulation.
> - Review or approve amendments to comprehensive local water plans or conservation district plans.
> - Review proposed wetland restoration easements or provide technical recommendations.
> - Develop soil maps.
> - Identify or recommend integrated weed and pest management (IPM) strategies, such as resistant plants, cultural or behavioral controls, soil amendments, insects, natural enemies, barriers, or pesticides.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Tupelo, MS. When: September 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: plain and specific.
> - Names for anyone who appears: Wayne Sanchez, Layla Carpenter, Deborah Anderson, Brenda Patterson, Roy Bradley, Cheryl Choi, Abebe Sanders, Gloria Peters, Olivia Hunt. Email addresses use the employer's own invented domain.
> - Invent organization names that sound like real ones in that trade and place.
>
> **What kind of work**
>
> Make it an ordinary piece of this job's real work: the kind that comes up every week or every month, and that a good, experienced professional working with normal care is expected to do well. Think first of three or four different pieces of work that this line covers in practice, and take one that people in the job would recognize at once as typical.
>
> - **Size.** Give it the size this work really has. Some of it takes an hour, much of it takes half a day, and some takes a day or two.
> - **Product.** Ask for the finished thing this work really produces, at full professional size: the drawing, the program, the schedule, the score, the lesson, the contract, the reconciled ledger. Do not ask for a sample or an outline of it, or for a report about it unless a report is what this work produces. Ask for one thing, or for the few things that normally go out together. Leave out the extra memo or summary unless this person would really want one.
> - **Skill.** It must call for the knowledge of this occupation, not generic office work.
> - **Texture.** Real files have odd cases, abbreviations and old entries, and so may yours, because that is how such files come about. But set no traps. Nothing is there to catch the worker out, nothing is missing that this person would obviously have sent, and the request is not vague on purpose.
> - **Sound.** Everything the work depends on is in the files or is standard knowledge in the occupation. The request can be met, and the files agree with it and with each other. Work out the main answers yourself, with code or careful reasoning, to be sure of that.
>
> **What to build**
>
> **assignment/brief.md** is the request, exactly as the worker would receive it, in 80 to 350 words. It says what is wanted, who it is for and what to hand over, with the file type. It reads as if that person typed it. It does not explain the trade to the worker, describe how the work will be judged, or mention tests, AI or O\*NET.
>
> **assignment/inputs/** holds one to eight files with everything the worker needs, in the formats this job really uses (.xlsx, .csv, .docx, .pdf, .eml, .txt, .png, .dxf, .json and so on). Make them with scripts. Real documents are specific: reference numbers, dates, enough rows or pages to feel like the real thing. Keep the total under 3 MB. If the work needs no source material, supply at least the one document such a request would come with.
>
> **key/card.json** is a private record of the assignment, in this shape:  
> {  
>   "title": "imperative title of 3 to 8 words, such as 'Reconcile the March operating account'",  
>   "summary": "one sentence, under 30 words, telling a general reader what the worker was asked to do",  
>   "employer": "the organization and place, such as 'Harlan Creek Dental Group, Boise, ID'",  
>   "deliverable": "what is handed over, such as 'Excel workbook' or 'Floor plan drawing and parts list'",  
>   "expert_hours": 3.0,  
>   "answers": ["each main answer that can be checked, with its value and how it follows from the files"]  
> }  
> expert_hours is your honest estimate of the hours an experienced professional would normally spend. Give three to eight answers, or fewer where the work is mostly a matter of craft.
>
> Put scratch scripts in scratch/. Nothing from key/ or scratch/ may show up in assignment/, including in file properties, comments, hidden sheets or file names.
>
> **Before you finish**
>
> Open each input file and read it as the worker would. Read the brief once more and check that someone who sees only the brief and the inputs could do all of it. Check that card.json parses. Then reply with the single word done.

## 2. The AI that did the work

Claude Opus 5.6, effort "high". The request and its files were all it got.

System prompt:

> You work in this occupation: Conservation Scientists. Manage, improve, and protect natural resources to maximize their use without damaging the environment. May conduct soil surveys and develop plans to eliminate soil erosion or to protect rangelands. May instruct farmers, agricultural production managers, or ranchers in best ways to use crop rotation, contour plowing, or terracing to conserve soil and water; in the number and kind of livestock and forage plants best suited to particular ranges; and in range and farm improvements, such as fencing and reservoirs for stock watering.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Deborah Anderson, District Programs Manager, Tombigbee Headwaters Joint Water Management District  
> **To:** districtreviews@blacklandridge-env.com (Blackland Ridge Environmental, Tupelo)  
> **Date:** Monday, September 21, 2026  
> **Subject:** FY2026 annual reports from four watershed districts: review and letters
>
> Good morning,
>
> All four watershed districts have now filed their FY2026 annual reports: Oka Tuska Creek, Sand Bluff Creek, Bethel Creek and Twenty Oaks Creek. Please review them under our on-call contract and tell me which ones we can certify.
>
> Check each report against Reporting Standard 4 and against our own records. The records workbook has the filing log, last year's closing balances, our assistance payments, the approved work plans, the structure inventory, the monitoring stations and the active practice register.
>
> Please send me:
>
> 1. The completed review form (Excel). Fill in every item on all four district sheets, the figures at the bottom of each sheet, and the Summary sheet. Give the report page for each finding so I can look it up. Leave the reviewer name, title and date lines blank. Your project manager will sign there.
> 2. A determination letter to the chair of each district (Word, one file per district), ready for me to sign. Last year's letter to Sand Bluff is attached. Please follow its layout. Date the letters September 28, 2026, and copy each secretary-treasurer.
>
> The letters need to say what happens to the October 15 payment. Where something has to be fixed, put in the actual numbers, structures or contracts so the district knows what to send back without calling me.
>
> I need everything by noon on Friday, September 25. The letters go out the following Monday.
>
> Thank you,
>
> Deborah Anderson  
> District Programs Manager  
> Tombigbee Headwaters Joint Water Management District  
> 310 South Gaither Street, Fulton, MS 38843  
> 662-555-0142
>
> Attachments: Reporting Standard 4 (PDF), review form (Excel), district records (Excel), four annual reports (PDF), sample letter (Word)
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
