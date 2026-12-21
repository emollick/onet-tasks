# Prompts for: Build the weekly swing schedule and station sheets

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
> Occupation: Gambling Managers. Plan, direct, or coordinate gambling operations in a casino. May formulate house rules.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare work schedules and station arrangements and keep attendance records."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Maintain familiarity with all games used at a facility, as well as strategies or tricks employed in those games.
> - Establish policies on issues, such as the type of gambling offered and the odds, the extension of credit, or the serving of food and beverages.
> - Review operational expenses, budget estimates, betting accounts, or collection reports for accuracy.
> - Monitor credit extended to players.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: San Jose, CA. When: April 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: plain and specific.
> - Names for anyone who appears: Luis Marquez, Layla Vandenberg, Selam Pierce, Tuan Abernathy, Monique Patel, Sean Chavez, Adaeze Boyd, Julia Castillo, Scott Weber. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Gambling Managers. Plan, direct, or coordinate gambling operations in a casino. May formulate house rules.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Monique Patel <mpatel@guadalupeplayers.com>  
> **To:** Sean Chavez <schavez@guadalupeplayers.com>  
> **Date:** Tuesday, April 14, 2026, 10:12 AM  
> **Subject:** Swing schedule and station sheets, April 27 to May 3
>
> Sean,
>
> Please build the swing schedule at Coyote Creek for Monday, April 27 through Sunday, May 3, and the station sheets for all seven nights. I need them by noon Thursday so I can read them before they post on Friday.
>
> Julia Castillo sent the club's table plan yesterday. It is heavier than usual from Friday on because of their Golden Week baccarat promotion. Use Rev 2, which is attached.
>
> Send me one Excel workbook:
>
> - The first tab is the week's schedule for the whole crew, leads included.
> - After that, one station sheet tab per night, Monday to Sunday. The leads use these for sign-in, so leave the in, out and initials columns blank.
>
> Set every tab to print on one letter page. They go on the board in the break room.
>
> A few things about this week:
>
> - Adaeze still does not have Jerome Whitfield's new badge. Schedule as if it will not arrive. If it does, we will add him later.
> - All the approved leave and swaps in the log stand, including Layla's Friday.
> - I am not approving overtime. The full-time lines and the part-timers are enough to cover every table.
> - Section 6 of the manual applies as written. If two part-timers could both fill a shift, the choice is yours.
>
> Attached:
>
> - CCCC_Table_Plan_0427-0503_Rev2.xlsx
> - CCCC_Floor_Plan_CalGames.pdf
> - Swing_Roster_Availability.xlsx
> - TimeOff_Swap_Log.csv
> - Swing_Attendance_Log_2026.xlsx
> - Ops_Manual_Sec6_Scheduling.docx
>
> Thanks,  
> Monique
>
> Monique Patel  
> Director of Site Operations  
> Guadalupe Player Services, LLC
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
