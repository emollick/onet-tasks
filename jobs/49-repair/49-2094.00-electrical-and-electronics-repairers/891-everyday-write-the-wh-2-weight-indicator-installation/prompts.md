# Prompts for: Write the WH-2 weight indicator installation procedure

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
> "Study blueprints, schematics, manuals, or other specifications to determine installation procedures."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Maintain equipment logs that record performance problems, repairs, calibrations, or tests.
> - Enter information into computer to copy program or to draw, modify, or store schematics, applying knowledge of software package used.
> - Determine feasibility of using standardized equipment or develop specifications for equipment required to perform additional functions.
> - Sign overhaul documents for equipment replaced or repaired.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Minneapolis, MN. When: February 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: exacting.
> - Names for anyone who appears: Samuel Nunez, Layla Lockhart, Aisha Armstrong, Kevin Padilla, Luz Boyd, Jessica Le, Vikram Cox, Leticia Peters, Dmitri Morales. Email addresses use the employer's own invented domain.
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

> **From:** Leticia Peters, Maintenance Manager <lpeters@shinglecreekprecast.com>  
> **Sent:** Monday, February 9, 2026 7:12 AM  
> **Subject:** FW: WH-2 indicator changeout, Saturday Feb 21
>
> Write the installation procedure for this on form MF-31, every section filled in. I need it back as a Word file by end of day Wednesday. Number it MP-26-014 Rev 0, work order WO 26-0387.
>
> Kevin Padilla and Luz Boyd will do the work from your document and nothing else, so:
>
> - Every conductor gets its own row, with the terminal it leaves and the terminal it goes to. "Wire per manual" is not a landing.
> - Every setting is the value to key in.
> - Every check gives the reading they should get, worked out for this hopper from our drawing, cert sheets and setup record. No typical values.
>
> Leave readings, initials, lock numbers, signatures and sign-off dates blank.
>
> Leticia
>
> ---------- Forwarded message ----------  
> **From:** Vikram Cox, Controls Engineer <vcox@shinglecreekprecast.com>  
> **Sent:** Friday, February 6, 2026 3:48 PM  
> **To:** Leticia Peters  
> **Subject:** WH-2 indicator changeout, Saturday Feb 21
>
> Leticia,
>
> The Fairmont 5200 on cement hopper WH-2 is obsolete. Its replacement, a Halvorsen HW-620, is in the cage with the rest of the kit. What I've settled:
>
> - Load cells, JB-2 and field cables stay. Nothing changes in BCP-1 or RD-2, so the 620 has to look the same to them as the 5200 does.
> - The 620 has transistor outputs. Run the three setpoint circuits through new relays on rail 2: CR21 for SP1, CR22 for SP2, CR23 for SP3, coils fed from FU6. Mount CR24 beside them as an unwired spare.
> - Calibrate by mV/V entry, then check with our ten 50 lb weights. I'll accept 500 ± 3 lb. Nokomis Scale does the full calibration Sunday.
> - Samuel Nunez pours Monday at 5 AM. If the 620 isn't right by 3 PM Saturday, the 5200 goes back in.
>
> I'll be there Saturday for both holds.
>
> Vikram
>
> **Attachments:** E-214 wiring drawing, HW-620 guide, relay data sheet, load cell certificates, 5200 setup and BCP-1 points, kit list, MS-12, MF-31 form
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
