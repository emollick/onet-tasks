# Prompts for: Write the Track 4 derailment investigation report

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
> Occupation: Transportation Vehicle, Equipment and Systems Inspectors, Except Aviation. Inspect and monitor transportation equipment, vehicles, or systems to ensure compliance with regulations and safety standards.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare reports on investigations or inspections and actions taken."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Issue notices and recommend corrective actions when infractions or problems are found.
> - Examine carrier operating rules, employee qualification guidelines, or carrier training and testing programs for compliance with regulations or safety standards.
> - Review commercial vehicle logs, shipping papers, or driver and equipment records to detect any problems or to ensure compliance with regulations.
> - Identify emissions testing procedures and standards appropriate for the age and technology of vehicles.
> - Compare emissions findings with applicable emissions standards.
> - Investigate and make recommendations on carrier requests for waiver of federal standards.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Jonesboro, AR. When: May 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: laid-back.
> - Names for anyone who appears: Jeremy Rahman, Mei Garrett, Sandra Sanchez, Jesse Spencer, Jordan Goldberg, Homer Davis, Roger Murphy, Janice Fox, Maria Knight. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Transportation Vehicle, Equipment and Systems Inspectors, Except Aviation. Inspect and monitor transportation equipment, vehicles, or systems to ensure compliance with regulations and safety standards.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Ticket CMP-1187**  
> **Opened:** Mon 5/18/2026, 8:14 AM  
> **From:** Sandra Sanchez, Director of Safety and Compliance, Crowley's Ridge & Delta Railroad  
> **Assigned to:** Jordan Goldberg, Compliance Inspector  
> **Due:** Thu 5/21/2026  
> **Subject:** Write up the Track 4 derailment (26-07)
>
> Hey Jordan,
>
> Can you do the investigation report on last Tuesday's derailment in Nettleton Yard? One truck of a loaded rice hopper dropped in on the south curve of Track 4 while Y-1 was shoving. The track is fixed and the car has been released, so it's just the report left.
>
> Everything should be attached:
>
> - Roger's track notes and his sketch
> - Mei's inspection of the car
> - the recorder download off 2107
> - Janice's yard log with both crew statements
> - this year's yard track inspection log
> - Jeremy's work order for the repair
> - a blank Form S-22
>
> Please fill out the S-22 all the way through, attachments included, and send it back as a Word file. It goes to Maria Knight first. She's the GM and not a track person, so the front page and summary need to make sense to her. After that it sits in the incident folder, and anyone from FRA who asks will get the same copy, so the findings need the numbers behind them.
>
> A few things:
>
> - Stick to what we found, what's been done and what's still open. The yard tie program is a separate conversation and I'll have that one with Maria.
> - For the open items, Roger is checking the south curves on Tracks 3 and 5 under a loaded car on Wednesday 5/20. He's also doing the rest of the Track 4 curve, south of where Jeremy's crew stopped. I'm talking to the Y-1 crew about reporting rough track, by Friday 5/22. That's all of it.
> - Claims is handling whatever gets filed with FRA. They just need the damage total from you.
> - Leave the review line blank, I'll sign it once I've read it.
>
> Thanks!  
> Sandra
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
