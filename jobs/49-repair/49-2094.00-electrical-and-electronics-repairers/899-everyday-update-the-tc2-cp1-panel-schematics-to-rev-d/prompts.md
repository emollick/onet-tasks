# Prompts for: Update the TC2-CP1 panel schematics to Rev D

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
> Occupation: Electrical and Electronics Repairers, Commercial and Industrial Equipment. Repair, test, adjust, or install electronic equipment, such as industrial controls, transmitters, and antennas.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Enter information into computer to copy program or to draw, modify, or store schematics, applying knowledge of software package used."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Maintain equipment logs that record performance problems, repairs, calibrations, or tests.
> - Study blueprints, schematics, manuals, or other specifications to determine installation procedures.
> - Determine feasibility of using standardized equipment or develop specifications for equipment required to perform additional functions.
> - Sign overhaul documents for equipment replaced or repaired.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Las Vegas, NV. When: February 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: plain and specific.
> - Names for anyone who appears: Beverly Howell, Jason Ortiz, Jennifer Robinson, Alice Hernandez, Dana Carr, Sophia Santiago, Priya Cruz, Julie Shaw, Caleb Mitchell. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Electrical and Electronics Repairers, Commercial and Industrial Equipment. Repair, test, adjust, or install electronic equipment, such as industrial controls, transmitters, and antennas.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **HALVORSEN AIRPORT SERVICES, INC. - LAS VEGAS STATION**
>
> **MEMO**
>
> **To:** Jason Ortiz, Electronics Technician  
> **From:** Beverly Howell, Controls Supervisor  
> **Cc:** Dana Carr, Site Engineering  
> **Date:** February 10, 2026  
> **Subject:** Panel TC2-CP1 drawings, Rev D
>
> Jason,
>
> Caleb finished the TC2-CP1 work last week under WO 26-01873 and turned in his redlines. I need the panel drawings brought up to Rev D so they match what is in the panel.
>
> You have:
>
> - The five Rev C sheets, BHS-TC2-E01 through E05, as DXF
> - Caleb's redlines dated 2/5/26 (scan, all five sheets)
> - The work order completion, with parts in and out, the VFD3 settings and the PLC tag changes
> - Our drawing standard, LV-ENG-014
>
> Pick up everything on the redlines and the work order. Caleb did not mark the bill of material or the terminal strips, so work those out from the work order and the other sheets. He also did not mark the cross-references, and those need to be right on every sheet. Where VFD3 appears, draw it the way VFD4 is drawn now.
>
> Date the revision 02/12/2026 and put your initials in the BY column. Leave CHK and APP blank. I check the set first, then it goes to Dana for approval.
>
> Send me:
>
> 1. The five Rev D sheets as DXF, one file per sheet
> 2. One PDF plot of the full set, 11 x 17
>
> Name the files per the standard. The night crew will be working from the plot in the panel door when they change the output module, so it has to be readable at that size.
>
> I need it by end of day Thursday, February 12.
>
> Beverly
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
