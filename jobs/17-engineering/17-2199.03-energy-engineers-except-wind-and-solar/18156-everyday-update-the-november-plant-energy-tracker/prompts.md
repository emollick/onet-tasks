# Prompts for: Update the November plant energy tracker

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
> Occupation: Energy Engineers, Except Wind and Solar. Design, develop, or evaluate energy-related projects or programs to reduce energy costs or improve energy efficiency during the designing, building, or remodeling stages of construction. May specialize in electrical systems; heating, ventilation, and air-conditioning (HVAC) systems; green buildings; lighting; air quality; or energy procurement.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Monitor and analyze energy consumption."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Identify and recommend energy savings strategies to achieve more energy-efficient operation.
> - Prepare energy-related project reports or related documentation.
> - Analyze, interpret, or create graphical representations of energy data, using engineering software.
> - Verify energy bills and meter readings.
> - Review architectural, mechanical, or electrical plans or specifications to evaluate energy efficiency.
> - Recommend best fuel for specific sites or circumstances.
> - Research renewable or alternative energy systems or technologies, such as solar thermal or photovoltaic energy.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Detroit, MI. When: December 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as notes typed up after a meeting, with this as the action item. Tone: harried, written between meetings.
> - Names for anyone who appears: Keisha Rivera, Sandra Green, Tiffany OBrien, Walter Evans, Yasmin Perez, Beverly Peters, Jin Nunez, Brittany Miller, Mei Dominguez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Energy Engineers, Except Wind and Solar. Design, develop, or evaluate energy-related projects or programs to reduce energy costs or improve energy efficiency during the designing, building, or remodeling stages of construction. May specialize in electrical systems; heating, ventilation, and air-conditioning (HVAC) systems; green buildings; lighting; air quality; or energy procurement.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Energy huddle, Thu 12/10/26, 7:30. Notes by Sandra Green, typed between this and the budget call, sorry**
>
> In the room: me, Walter Evans, Keisha Rivera, Tiffany OBrien, Jin Nunez
>
> - November's closed. Keisha's production log is final. They ran Sun 11/29 to catch up after Thanksgiving.
> - Walter says it was a rough month for breakdowns. His work order list is in the folder.
> - Tiffany: rates on the Rates tab still good.
> - Dryers 5 and 6: been in since Sep 1 and the dryer line still compares them to the old units, so it's read LOW every single day for two months. Nobody's looking at it any more. Needs to be reset.
> - Mei wants November in front of her Tues 12/15. She reads the Plant KPI comment and the Exceptions tab, that's about it.
>
> **ACTION: Jin, by end of day Mon 12/14**
>
> Bring the energy tracker up to date through Nov 30:
>
> 1. New baseline for the dryers (G-2). Fit it on all the operating days from Sep 1 to Oct 31 and put it in force from Sep 1. Sep and Oct get restated on it, including the KPI comments and the open line in the log.
> 2. November in: Daily, Monthly, Plant KPI, Base load. All five meters.
> 3. Exceptions for November: what ran off the line, which days, how much, what it cost, and why. Walter needs to know what's fixed and what's still running up the bill, so be straight about which is which.
>
> Same layout and rules as every other month (Method tab). Keep the formulas live, please don't paste values over them.
>
> Send back the one workbook, saved as Energy_Tracker_2026_Nov.xlsx. No separate write-up.
>
> In the folder: Energy_Tracker_2026.xlsx (through Oct), Electric_15min_Nov2026.csv, Gas_Daily_Nov2026.csv, Production_Log_Nov2026.xlsx, DTW_Weather_Nov2026.csv, Work_Orders_Nov2026.pdf
>
> Sandra
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
