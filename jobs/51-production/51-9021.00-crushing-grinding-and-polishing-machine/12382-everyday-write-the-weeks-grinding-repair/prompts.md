# Prompts for: Write the week's grinding repair notifications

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
> Occupation: Crushing, Grinding, and Polishing Machine Setters, Operators, and Tenders. Set up, operate, or tend machines to crush, grind, or polish materials, such as coal, glass, grain, stone, food, or rubber.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Notify supervisors of needed repairs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Read work orders to determine production specifications and information.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Kansas City, MO. When: October 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: exacting.
> - Names for anyone who appears: Gabriel Huang, Anthony Elliott, Oscar Roberts, Linda Montgomery, Janice Ryan, Lauren Hollis, Ngozi Wong, Mark Moore, Hiroshi Petrov. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Crushing, Grinding, and Polishing Machine Setters, Operators, and Tenders. Set up, operate, or tend machines to crush, grind, or polish materials, such as coal, glass, grain, stone, food, or rubber.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Ticket 48861: Grinding repair notifications, week 42**
>
> | | |
> |---|---|
> | Opened | Sat 10/17/2026 11:20 |
> | Requested by | Linda Montgomery, Grinding Supervisor, Riverfront Plant |
> | Assigned to | Gabriel Huang, Lead Operator, Grinding |
> | Copy | Mark Moore, Maintenance Supervisor; Janice Ryan, Maintenance Planner |
> | Due | Mon 10/19/2026 05:30 |
>
> Gabriel,
>
> Write up the repair notifications for grinding from last week's running and this morning's stopped inspection. Cover GR-1, GR-2, GR-3, DC-4 and the drag conveyors.
>
> I take them into the 05:45 meeting Monday with Mark and Janice. Janice sets her crew for the week and the Sunday 10/25 down day from them. She has to be able to act on each page without calling you.
>
> 1. Use form OPS-GRD-014-A. Register first, then one page per defect, in the same order as the register. Every box on every form filled, apart from signatures and WO numbers. Add or remove register rows as you need.
> 2. Number them GN-42-01 and up, highest priority first. Within a priority, earliest needed-by date first, then GR-1, GR-2, GR-3.
> 3. Priorities and needed-by dates go by OPS-GRD-014, not by feel. For every priority 2, show the forecast on the form.
> 4. Short text is 40 characters. The system cuts off the rest.
> 5. Work orders already open are in the export. Do not raise those again. Changes go in Section B.
> 6. Leave out anything your operators fixed that has stayed fixed.
>
> Plan on all three grinders starting Monday 06:00 and running through to Saturday 10/24 06:00. GR-2 does not start until the magnet is dealt with. Lauren has last week's GR-2 product in hand, so leave that out of the write-up.
>
> Hand in one Word file: `GN-42_Grinding_Repair_Notifications.docx`
>
> Attached: week 42 rounds, floor log, stopped inspection, OPS-GRD-014, blank form, equipment and parts list, work order export.
>
> L. Montgomery  
> lmontgomery@tilleryboone.com
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
