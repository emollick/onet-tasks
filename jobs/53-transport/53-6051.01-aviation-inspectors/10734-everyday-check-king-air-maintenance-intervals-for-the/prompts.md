# Prompts for: Check King Air maintenance intervals for the year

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
> Occupation: Aviation Inspectors. Inspect aircraft, maintenance procedures, air navigational aids, air traffic controls, and communications equipment to ensure conformance with Federal safety regulations.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Examine maintenance records and flight logs to determine if service and maintenance checks and overhauls were performed at prescribed intervals."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Approve or deny issuance of certificates of airworthiness.
> - Prepare and maintain detailed repair, inspection, investigation, and certification records and reports.
> - Recommend replacement, repair, or modification of aircraft equipment.
> - Recommend changes in rules, policies, standards, and regulations, based on knowledge of operating conditions, aircraft improvements, and other factors.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Columbia, SC. When: April 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as notes typed up after a meeting, with this as the action item. Tone: harried, written between meetings.
> - Names for anyone who appears: Nancy Kealoha, Stephanie Oliver, Gloria Greene, Randy Novak, Beverly Ellis, Ashley Singh, Gary Burns, Astrid Guerrero, Piotr Spencer. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Aviation Inspectors. Inspect aircraft, maintenance procedures, air navigational aids, air traffic controls, and communications equipment to ensure conformance with Federal safety regulations.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Notes, aviation compliance standup, Thu 4/9/2026**  
> Present: N. Kealoha, S. Oliver, R. Novak, G. Burns, G. Greene
>
> South Carolina FSDO is in for the AirCare base inspection Wed 4/22. They've asked about N217BR (the King Air), so our own records check has to be finished first.
>
> **ACTION: N217BR 12-month interval check (you)**
>
> Sorry, typing this between meetings.
>
> - Period is 4/1/2025 to 3/31/2026. Go through the flight log and the logbook entries and tell me whether every AAIP Section 4 inspection, check and overhaul was done when it was due.
> - Start from last year's closing positions. I verified those, no need to go behind them.
> - I need one Excel workbook:
>   1. Interval check. Every Section 4 item, each position, every time it was done in the period: when it was due, when it was done, how far early or late, in or out of limits, record reference. Then where each one stands at close on 3/31 and when it's next due. Next year starts from this sheet, so it has to be complete.
>   2. Findings. Anything missed, late or overdue, most serious first, with the requirement, the evidence, and the flights flown while it was out. Randy has to answer each one, so be exact on hours and dates.
>   3. Randy's due list against your numbers. Just the lines that are wrong and what they should say.
> - Gloria pulled every logbook entry for the period. She's sure that's all of it, so if it isn't in there, treat it as not recorded.
> - ADs and life-limited parts are out. Beverly has those.
>
> Need it by end of day Thu 4/16 so Randy and Stephanie get a couple of days with it. If something is past limits right now, put it at the very top. The airplane is on the line this week.
>
> Thanks, running to the next one.
>
> Nancy Kealoha  
> Director, Aviation Safety and Compliance  
> Broad River Health System, Columbia, SC  
> nancy.kealoha@broadriverhealthsc.org
>
> Files:
> - N217BR_flight_log_Apr2025-Mar2026.xlsx
> - N217BR_maintenance_records_Apr2025-Mar2026.pdf
> - AAIP_Section_4_Time_Limits_Rev7.pdf
> - N217BR_closing_positions_2025-03-31.xlsx
> - N217BR_due_list_2026-03-31.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
