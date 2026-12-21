# Prompts for: Format the July lab transfer file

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
> Occupation: Clinical Data Managers. Apply knowledge of health care and database management to analyze clinical data, and to identify and report trends.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare appropriate formatting to data sets as requested."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Design and validate clinical databases, including designing or testing logic checks.
> - Process clinical data, including receipt, entry, verification, or filing of information.
> - Generate data queries, based on validation checks or errors and omissions identified during data entry, to resolve identified problems.
> - Develop project-specific data management plans that address areas such as coding, reporting, or transfer of data, database locks, and work flow processes.
> - Design forms for receiving, processing, or tracking data.
> - Prepare data analysis listings and activity, performance, or progress reports.
> - Perform quality control audits to ensure accuracy, completeness, or proper usage of clinical systems and data.
> - Analyze clinical data using appropriate statistical tools.
> - Evaluate processes and technologies, and suggest revisions to increase productivity and efficiency.
> - Develop technical specifications for data management programming and communicate needs to information technology staff.
> - Write work instruction manuals, data capture guidelines, or standard operating procedures.
> - Track the flow of work forms, including in-house data flow or electronic forms transfer.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Missoula, MT. When: July 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: warm.
> - Names for anyone who appears: Alexis Moretti, Piotr Richardson, Andre Gordon, Cheryl Carlson, Victoria Reynolds, Ruben Tran, Jose Crawford, Kyle Yazzie, Keith Torres. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Clinical Data Managers. Apply knowledge of health care and database management to analyze clinical data, and to identify and report trends.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#cvn-118-202-transfers**, Tuesday, July 7, 2026
>
> **Alexis Moretti** 8:47 AM  
> Good morning Cheryl! Hope you got up to the lake over the long weekend 🙂 It's Corvane time again. The July cumulative lab transfer for CVN-118-202 is due Friday, and it's the first one on the new v2.0 spec. Could you put the data set into their format for me?
>
> **Kyle Yazzie** 8:52 AM  
> Morning! The LIS extract is in the folder, pulled yesterday, everything since the first screening draw. It's raw, all versions and all tests. My transfer program still writes the old v1.0 layout and I won't have it rewritten until August, so sorry, this one has to be built outside the LIS.
>
> **Alexis Moretti** 8:55 AM  
> Everything else is in there too: the signed spec, its appendices workbook, Keith and Ruben's requisition correction log, and the blank notification form.
>
> What I need back:
> - the data file, CSV, cut-off June 30, named the way the spec says
> - the Data Transfer Notification filled in to go with it, Word is fine
>
> Andre will do the QC read on Thursday, so please leave his signature line and the release line blank. I'll post both files to the portal once he's happy.
>
> Victoria's team at Corvane loads the file straight into their study database, so the layout has to match the spec exactly. Jose is sending the restricted lipid file separately, so you don't need to do anything for that one.
>
> **Alexis Moretti** 8:57 AM  
> The site still hasn't answered Keith on that one open log item, and Victoria knows. Just handle it the way the spec says and we'll fix it in August.
>
> Thank you so much, I really appreciate you taking this on. Coffee's on me Friday ☕
>
> ---
>
> Files in `inputs/`:
> - LIS_extract_CVN-118-202_20260706.csv
> - CVN-118-202_Data_Transfer_Specification_v2.0.pdf
> - CVN-118-202_DTS_v2.0_Appendices_A-F.xlsx
> - CVN-118-202_Requisition_Correction_Log.xlsx
> - DS-014_Data_Transfer_Notification_blank.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
