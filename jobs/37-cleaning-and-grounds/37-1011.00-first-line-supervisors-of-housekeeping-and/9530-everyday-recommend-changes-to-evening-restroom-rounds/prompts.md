# Prompts for: Recommend changes to evening restroom rounds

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
> Occupation: First-Line Supervisors of Housekeeping and Janitorial Workers. Directly supervise and coordinate work activities of cleaning personnel in hotels, hospitals, offices, and other establishments.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Recommend changes that could improve service and increase operational efficiency."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Select the most suitable cleaning materials for different types of linens, furniture, flooring, and surfaces.
> - Advise managers, desk clerks, or admitting personnel of rooms ready for occupancy.
> - Plan and prepare employee work schedules.
> - Forecast necessary levels of staffing and stock at different times to facilitate effective scheduling and ordering.
> - Maintain required records of work hours, budgets, payrolls, and other information.
> - Recommend or arrange for additional services, such as painting, repair work, renovations, and the replacement of furnishings and equipment.
> - Select and order or purchase new equipment, supplies, or furnishings.
> - Prepare reports on activity, personnel, and information, such as occupancy, hours worked, facility usage, work performed, and departmental expenses.
> - Perform financial tasks, such as estimating costs and preparing and managing budgets.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Los Angeles, CA. When: September 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: laid-back.
> - Names for anyone who appears: Crystal Khoury, Aaron Allen, Delia Jones, Lucas Jenkins, Floyd Gilbert, Hiroshi Drummond, Nancy West, Noah Simpson, Michelle Santiago. Email addresses use the employer's own invented domain.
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

> You work in this occupation: First-Line Supervisors of Housekeeping and Janitorial Workers. Directly supervise and coordinate work activities of cleaning personnel in hotels, hospitals, offices, and other establishments.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Crystal Khoury <ckhoury@calderparkcasino.com>  
> **To:** Hiroshi Drummond <hdrummond@calderparkcasino.com>  
> **Date:** Wed, Sep 9, 2026, 2:12 PM  
> **Subject:** Fwd: swing restrooms again
>
> Hey Hiroshi,
>
> See Nancy's note below. She's not wrong. I don't think it's the crew, I think it's how we've got the rounds set up. That sheet is from 2023 and we've never really touched it.
>
> Can you put together what you'd change on swing? Two things:
>
> 1. Your recommendations, about two pages, in Word. It goes to Nancy and then the ops meeting on Wednesday 9/16, so write it for people who don't know our routes. What's going on, what you'd change, and how we'll know it's working.
> 2. The new round sheet to go with it, in Excel. All three routes, stop by stop with times, one version for Sun–Thu and one for Fri/Sat, ready for me to print and post.
>
> Same three restroom porters, same 3:00 to 11:30 shift, and no money for equipment this year. Moving stops between routes, how often we hit them, when people take breaks, all fair game as long as it fits the service standard. We'd start Monday 9/21.
>
> August door counts, scans and calls are attached, plus the current sheet, the standard, the restroom list with walk times, the key plan and Michelle's huddle notes.
>
> Monday's fine for this. Thanks!
>
> Crystal
>
> ---------- Forwarded message ---------  
> **From:** Nancy West, VP Guest Services  
> **To:** Crystal Khoury  
> **Date:** Wed, Sep 9, 2026, 11:40 AM  
> **Subject:** swing restrooms again
>
> Hi Crystal,
>
> Restrooms came up again with the hosts. Cal Games and the Food Court are a mess after dinner, and somebody always seems to be mopping at 9 o'clock. Then I walk by the executive offices at 8 at night and there's a porter cleaning a restroom nobody's using.
>
> I'm not asking you to add people. I just want it to make sense. What can you change? I'd love to have something for ops on the 16th.
>
> Nancy
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
