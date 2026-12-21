# Prompts for: Refile Run 270 flight plans for replacement aircraft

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
> Occupation: Airline Pilots, Copilots, and Flight Engineers. Pilot and navigate the flight of fixed-wing aircraft, usually on scheduled air carrier routes, for the transport of passengers and cargo. Requires Federal Air Transport certificate and rating for specific aircraft type used. Includes regional, national, and international airline pilots and flight instructors of airline pilots.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "File instrument flight plans with air traffic control to ensure that flights are coordinated with other air traffic."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Check passenger and cargo distributions and fuel amounts to ensure that weight and balance specifications are met.
> - Order changes in fuel supplies, loads, routes, or schedules to ensure safety of flights.
> - Choose routes, altitudes, and speeds that will provide the fastest, safest, and smoothest flights.
> - Record in log books information, such as flight times, distances flown, and fuel consumption.
> - Plan and formulate flight activities and test schedules and prepare flight evaluation reports.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Kansas City, MO. When: August 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: warm.
> - Names for anyone who appears: Deborah Ray, Ingrid Wells, Keith Little, Ruben Haddad, Lisa Fox, Susan Torres, Richard Morgan, Randy Hoffman, Noah Holmes. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Airline Pilots, Copilots, and Flight Engineers. Pilot and navigate the flight of fixed-wing aircraft, usually on scheduled air carrier routes, for the transport of passengers and cargo. Requires Federal Air Transport certificate and rating for specific aircraft type used. Includes regional, national, and international airline pilots and flight instructors of airline pilots.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Deborah Ray <dray@kawpointair.com>  
> **To:** Duty Pilot <dutypilot@kawpointair.com>  
> **Date:** Tuesday, August 18, 2026, 1:14 PM  
> **Subject:** Fwd: Run 270 tonight, 266KP in for 519KP
>
> Hello,
>
> Thank you so much for covering the desk today. I know you were hoping for a quiet one.
>
> As Lisa says below, 266KP is flying Run 270 tonight, so all seven flight plans need working up fresh. Both crews are in rest, so this one is yours. By 4:30, please send Lisa and me:
>
> 1. A completed 7233-4 for each leg, KWP271 through KWP277, in leg order in one PDF. The blank is attached.
> 2. A plain text file (.txt) with the seven FPL messages, ready for Lisa to paste into the portal.
>
> Both captains have agreed the routes, altitudes, times and fuel, so take those as they stand. The alternates are yours to decide from the TAFs. Section 7 has our house conventions, and last Tuesday's messages for 519KP show the layout the portal likes.
>
> Thanks again. I really appreciate it.
>
> Deborah  
> Chief Pilot, Kaw Point Air Cargo
>
> ---------- Forwarded message ----------  
> **From:** Lisa Fox <lfox@kawpointair.com>  
> **To:** Deborah Ray <dray@kawpointair.com>  
> **Cc:** Susan Torres <storres@kawpointair.com>  
> **Date:** Tuesday, August 18, 2026, 12:58 PM  
> **Subject:** Run 270 tonight, 266KP in for 519KP
>
> Hi Deborah,
>
> Maintenance found a bleed air leak on 519KP this morning, and Susan doesn't expect her back before Thursday. 266KP is ready to go.
>
> The run sheet is redone for the King Air. The Tulsa courier is running late, so 273 and 274 have each moved back 15 minutes. Ruben is riding along on the second half.
>
> 266KP hasn't flown the 270 since her avionics work in June, so nobody has worked out her new equipment codes yet. Susan sent over the data sheet. The weather package has the 18Z TAFs.
>
> Lisa  
> Flight Following
>
> **Attachments:** Run_Sheet_270_18AUG26_Rev2_N266KP.xlsx, N266KP_Aircraft_Data_Sheet_MX-31.pdf, GOM_Section_7_Filing_Flight_Plans_Rev14.docx, WX_Package_Run270_18AUG26_1748Z.txt, Filed_Run270_11AUG26_N519KP.txt, FAA_7233-4_blank_fillable.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
