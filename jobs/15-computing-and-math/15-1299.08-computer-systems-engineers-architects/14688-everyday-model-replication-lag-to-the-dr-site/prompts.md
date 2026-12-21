# Prompts for: Model replication lag to the DR site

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
> Occupation: Computer Systems Engineers/Architects. Design and develop solutions to complex applications problems, system administration issues, or network concerns. Perform systems management and integration functions.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Complete models and simulations, using manual or automated tools, to analyze or predict system performance under different operating conditions."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Investigate system component suitability for specified purposes, and make recommendations regarding component use.
> - Provide customers or installation teams guidelines for implementing secure systems.
> - Monitor system operation to detect potential problems.
> - Identify system data, hardware, or software components required to meet user needs.
> - Verify stability, interoperability, portability, security, or scalability of system architecture.
> - Research, test, or verify proper functioning of software patches and fixes.
> - Configure servers to meet functional specifications.
> - Evaluate existing systems to determine effectiveness, and suggest changes to meet organizational requirements.
> - Document design specifications, installation instructions, and other system-related information.
> - Perform security analyses of developed or packaged software components.
> - Define and analyze objectives, scope, issues, or organizational impact of information systems.
> - Establish functional or system standards to address operational requirements, quality requirements, and design constraints.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Honolulu, HI. When: January 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: brisk.
> - Names for anyone who appears: Marcus Webb, Maria Willis, Andrew Vega, Bobby Gibson, Willie Schultz, Ethan Stone, Eric Reid, Isabella Mason, Austin Harrison. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Computer Systems Engineers/Architects. Design and develop solutions to complex applications problems, system administration issues, or network concerns. Perform systems management and integration functions.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Isabella Mason  
> **To:** Eric Reid  
> **Date:** Tue, 13 Jan 2026, 7:42 AM  
> **Subject:** FW: Replication runs for the continuity plan
>
> Eric,
>
> This one's yours. Noon Thursday, please.
>
> Build the Hillsboro replication model in Excel and put Austin's five runs through it. One workbook (.xlsx), live formulas. I want to change circuit rates, compression, camera volume and outage times on an inputs sheet and see the results move.
>
> Front sheet: Austin's results table, his two answers, and a lag chart for each run. He'll read from it in the meeting, so keep it clean.
>
> Run 1 has to line up with the appliance's own December lag log before anyone trusts the other four. Show that comparison day by day.
>
> Ethan pulled the array and appliance exports yesterday. The circuit sheet is Andrew's, and the camera estimate is Maria's latest.
>
> Isabella
>
> ---------- Forwarded message ----------  
> **From:** Austin Harrison <aharrison@kalohimarine.com>  
> **To:** Isabella Mason <imason@kalohimarine.com>  
> **Date:** Mon, 12 Jan 2026, 4:18 PM  
> **Subject:** Replication runs for the continuity plan
>
> Isabella,
>
> I'm closing out section 6 of the 2026 continuity plan. I need predicted replication lag to Hillsboro for the five runs in CP-2026-03 (attached). For each one: worst lag by priority and when it happens, hours over target, peak journal use, and time to clear after an outage.
>
> Two more things:
>
> 1. The backup circuit renewal has to be signed by 30 January. What is the lowest rate step on the Palolo quote that keeps both priorities within target all through Run 4?
> 2. With the gate cameras on and both circuits down, how long do we have before the journal fills, from the worst possible start in December?
>
> Austin
>
> **Attachments:** CP-2026-03_run_conditions.docx, array_write_rates_2025-12.csv, replication_lag_daily_2025-12.csv, replicator_config_export.txt, wan_circuits.xlsx, gatecam_write_estimate_revC.xlsx, PCS-Q-26-0118_backup_circuit_renewal.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
