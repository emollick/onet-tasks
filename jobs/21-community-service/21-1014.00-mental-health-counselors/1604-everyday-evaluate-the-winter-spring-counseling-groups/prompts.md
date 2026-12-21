# Prompts for: Evaluate the winter–spring counseling groups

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
> Occupation: Mental Health Counselors. Counsel and advise individuals and groups to promote optimum mental and emotional health, with an emphasis on prevention. May help individuals deal with a broad range of mental health issues, such as those associated with addictions and substance abuse; family, parenting, and marital problems; stress management; self-esteem; or aging.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Evaluate the effectiveness of counseling programs on clients' progress in resolving identified problems and moving towards defined objectives."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Maintain confidentiality of records relating to clients' treatment.
> - Fill out and maintain client-related paperwork, including federal- and state-mandated forms, client diagnostic records, and progress notes.
> - Prepare and maintain all required treatment records and reports.
> - Evaluate clients' physical or mental condition, based on review of client information.
> - Refer patients, clients, or family members to community resources or to specialists as necessary.
> - Gather information about community mental health needs or resources that could be used in conjunction with therapy.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: New York, NY. When: May 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: formal.
> - Names for anyone who appears: Benjamin Freeman, Olga Hill, Katherine Nichols, Anita Long, Roger Moretti, Silvia Pruitt, Aaron Evans, Justin Flores, Alice Padilla. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Mental Health Counselors. Counsel and advise individuals and groups to promote optimum mental and emotional health, with an emphasis on prevention. May help individuals deal with a broad range of mental health issues, such as those associated with addictions and substance abuse; family, parenting, and marital problems; stress management; self-esteem; or aging.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Katherine Nichols, LCSW-R, Clinical Supervisor <k.nichols@harborlinetransit.org>  
> **To:** Aaron Evans, LMHC, Staff Counselor <a.evans@harborlinetransit.org>  
> **Cc:** Olga Hill, LCSW-R, Director, Employee Assistance Program <o.hill@harborlinetransit.org>  
> **Date:** Monday, May 11, 2026, 9:12 AM  
> **Subject:** Evaluation of the Winter–Spring 2026 counseling groups
>
> Dear Mr. Evans,
>
> The winter–spring cycle of our counseling groups has closed, and I would ask you to prepare the evaluation. It covers both programs: Steady Route, which ran as a daytime group at Varick Street and a new evening group in the Bronx, and After the Incident.
>
> Please establish how far clients progressed on the problems and objectives they came in with, whether each program met its targets, and what accounts for the results. The targets and definitions are in the Group Program Plan. Please use the same headings as Mr. Flores's Fall 2025 report and compare this cycle with that one. Both of his recommended changes were made in this cycle, and Ms. Hill would like to know whether they worked.
>
> The report is for Ms. Hill and the three facilitators, who meet on Thursday, May 21. Ms. Hill will settle the fall schedule at that meeting. We will again have facilitator hours for three groups, and the fall pick takes effect on Sunday, September 13. Your recommendations should allow her to decide which groups to run, when and where, and with what changes.
>
> Please send me two files by noon on Monday, May 18:
>
> 1. The evaluation report, in Word, four to six pages.
> 2. An Excel workbook with the client-by-client scoring behind the report's figures.
>
> Please identify clients by case number only. Both files will remain within the clinical unit.
>
> I attach the following:
>
> - Group_Program_Plan_2025-26.docx
> - Group_Evaluation_Fall2025.docx
> - Group_Roster_Attendance_WS2026.xlsx
> - Measures_Export_WS2026.csv
> - Client_Objectives_WS2026.xlsx
> - Facilitator_Closing_Notes_WS2026.docx
> - Client_Feedback_WS2026.xlsx
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Katherine Nichols, LCSW-R  
> Clinical Supervisor, Employee Assistance Program  
> Harborline Transit Authority  
> 90 Varick Street, New York, NY
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
