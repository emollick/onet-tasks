# Prompts for: Reset min/max levels for consigned aircraft parts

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
> Occupation: Logistics Engineers. Design or analyze operational solutions for projects such as transportation optimization, network modeling, process and methods analysis, cost containment, capacity enhancement, routing and shipment optimization, or information management.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Analyze or interpret logistics data involving customer service, forecasting, procurement, manufacturing, inventory, transportation, or warehousing."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Identify cost-reduction or process-improvement logistic opportunities.
> - Prepare logistic strategies or conceptual designs for production facilities.
> - Develop logistic metrics, internal analysis tools, or key performance indicators for business units.
> - Identify or develop business rules or standard operating procedures to streamline operating processes.
> - Apply logistics modeling techniques to address issues, such as operational process improvement or facility design or layout.
> - Design plant distribution centers.
> - Review contractual commitments, customer specifications, or related information to determine logistics or support requirements.
> - Evaluate the use of inventory tracking technology, Web-based warehousing software, or intelligent conveyor systems to maximize plant or distribution center efficiency.
> - Propose logistics solutions for customers.
> - Develop or maintain cost estimates, forecasts, or cost models.
> - Prepare or validate documentation on automated logistics or maintenance-data reporting or management information systems.
> - Provide logistical facility or capacity planning analyses for distribution or transportation functions.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Miami, FL. When: August 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: laid-back.
> - Names for anyone who appears: Nathan Aguilar, Jacqueline Hamilton, Dmitri Santiago, Wayne Kealoha, Latoya Holmes, Victoria Jordan, Virginia Khoury, Diana Silva, Olga Fontenot. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Logistics Engineers. Design or analyze operational solutions for projects such as transportation optimization, network modeling, process and methods analysis, cost containment, capacity enhancement, routing and shipment optimization, or information management.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Wayne Kealoha, Line Station Stores, Palmas Regional Airways (SJU)  
> **To:** Olga Fontenot, Logistics Engineering, ofontenot@biscayneaerosupport.com  
> **Cc:** Jacqueline Hamilton, jhamilton@biscayneaerosupport.com  
> **Date:** Tuesday, August 4, 2026  
> **Subject:** New min/max for the San Juan bins
>
> Hey Olga,
>
> Hope Miami's treating you well. Time to redo the min/max on the consigned bins here in San Juan. It's supposed to be quarterly, but nobody has touched the levels since September 2024 and it shows. We flew eight ATRs back then and we've had eleven since March. We keep running dry on oil and sealant, and meanwhile I've got filters collecting dust.
>
> Can you work up new levels for September through November? I've attached the bin list, two years of our issue log, the last year of replenishment orders, fleet hours with the plan, and the stocking guide we all signed up to.
>
> Two things back, please:
>
> 1. An Excel workbook with every part on the bin list. For each one I'd like the demand and lead time you used, the new min and max, and the old ones alongside. Where a min moves by five or more either way, put a few words next to it on why, so I have something to tell Nathan Aguilar's crew in the hangar. Jacqueline will want to know what this does to the value on the shelf, so add the total at max, old versus new.
> 2. The load file as a CSV, same layout as the September 2024 one (attached). Effective 09/01/2026, review code SEP26.
>
> Friday the 14th would be great. That gives me time to look it over before we load it.
>
> Thanks a bunch,  
> Wayne
>
> Attachments:
> - SJU_bin_list_2026-07-31.xlsx
> - SJU_issue_log_Aug24-Jul26.xlsx
> - SJU_replenishment_orders_Aug25-Jul26.csv
> - ATR_fleet_hours.xlsx
> - SJU_stocking_guide_RevC.pdf
> - SJU_minmax_load_SEP24.csv
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
