# Prompts for: Post the weekly corrugator production record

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
> Occupation: Production, Planning, and Expediting Clerks. Coordinate and expedite the flow of work and materials within or between departments of an establishment according to production schedule. Duties include reviewing and distributing production, work, and shipment schedules; conferring with department supervisors to determine progress of work and completion dates; and compiling reports on progress of work, inventory levels, costs, and production problems.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Record production data, including volume produced, consumption of raw materials, or quality control measures."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Distribute production schedules or work orders to departments.
> - Review documents, such as production schedules, work orders, or staffing tables, to determine personnel or materials requirements or material priorities.
> - Arrange for delivery, assembly, or distribution of supplies or parts to expedite flow of materials and meet production schedules.
> - Plan production commitments or timetables for business units, specific programs, or jobs, using sales forecasts.
> - Compile information, such as production rates and progress, materials inventories, materials used, or customer information, so that status reports can be completed.
> - Compile and prepare documentation related to production sequences, transportation, personnel schedules, or purchase, maintenance, or repair orders.
> - Calculate figures, such as required amounts of labor or materials, manufacturing costs, or wages, using pricing schedules, adding machines, calculators, or computers.
> - Contact suppliers to verify shipment details.
> - Establish and prepare product construction directions and locations and information on required tools, materials, equipment, numbers of workers needed, and cost projections.
> - Maintain files, such as maintenance records, bills of lading, or cost reports.
> - Provide documentation and information to account for delays, difficulties, or changes to cost estimates.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Salt Lake City, UT. When: August 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: exacting.
> - Names for anyone who appears: Gregory White, Justin Morales, Ethan Richards, Aisha Foster, Elizabeth Nguyen, Julie McDonald, Yolanda Howell, Earl Price, Martha Hunter. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Production, Planning, and Expediting Clerks. Coordinate and expedite the flow of work and materials within or between departments of an establishment according to production schedule. Duties include reviewing and distributing production, work, and shipment schedules; conferring with department supervisors to determine progress of work and completion dates; and compiling reports on progress of work, inventory levels, costs, and production problems.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Elizabeth Nguyen <e.nguyen@stansburycontainer.com>  
> **To:** Yolanda Howell <y.howell@stansburycontainer.com>  
> **Date:** Monday, August 17, 2026, 8:12 AM  
> **Subject:** FW: Corrugator record, week ending 8/15
>
> Yolanda,
>
> Martha's note is below. Please post last week, all ten shifts, into the August workbook and build the WE 0815 page. PR-14 is the rule for every line.
>
> I need two things back by noon tomorrow:
>
> 1. The August workbook (.xlsx) with the week posted to all six logs and the WE 0815 page added behind WE 0808. Same layout, live formulas.
> 2. The WE 0815 page as a one-page PDF. I sign that copy.
>
> Footage and downtime must tie to every shift report. I will check them line by line. Do not round anything before the totals. Leave week ending 8/8 exactly as it stands; it is signed.
>
> The remarks are to be specific: run number, roll number, pounds or feet, and what happened. "See shift report" is not a remark.
>
> Attached:
>
> - Corrugator_Production_Record_2026-08.xlsx
> - Shift_Reports_WE_2026-08-15.pdf
> - Rollstock_Scan_Export_WE_2026-08-15.csv
> - Starch_Kitchen_Log_WE_2026-08-15.xlsx
> - QC_Board_Tests_WE_2026-08-15.xlsx
> - PR-14_Posting_Procedure.docx
>
> Elizabeth Nguyen  
> Production Office Supervisor, Plant 14
>
> ---------- Forwarded message ----------  
> **From:** Martha Hunter <m.hunter@stansburycontainer.com>  
> **To:** Elizabeth Nguyen <e.nguyen@stansburycontainer.com>  
> **Date:** Monday, August 17, 2026, 7:34 AM  
> **Subject:** Corrugator record, week ending 8/15
>
> Elizabeth,
>
> I need the corrugator record for week ending 8/15 posted, checked and signed by end of day Tuesday. I relieve paper and starch inventory from it on Wednesday morning, so the pounds have to be the pounds. If an item is out of tolerance, I want the reason on the page and not a phone call later.
>
> Martha Hunter  
> Plant Controller, Plant 14
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
