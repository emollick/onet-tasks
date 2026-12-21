# Prompts for: Program the ferritin assay precision analysis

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
> Occupation: Biostatisticians. Develop and apply biostatistical theory and methods to the study of life sciences.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Write program code to analyze data with statistical analysis software."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Draw conclusions or make predictions, based on data summaries or statistical analyses.
> - Analyze clinical or survey data, using statistical approaches such as longitudinal analysis, mixed-effect modeling, logistic regression analyses, and model-building techniques.
> - Write detailed analysis plans and descriptions of analyses and findings for research protocols or reports.
> - Calculate sample size requirements for clinical studies.
> - Prepare tables and graphs to present clinical data or results.
> - Review clinical or other medical research protocols and recommend appropriate statistical analyses.
> - Develop or implement data analysis algorithms.
> - Determine project plans, timelines, or technical objectives for statistical aspects of biological research studies.
> - Prepare statistical data for inclusion in reports to data monitoring committees, federal regulatory agencies, managers, or clients.
> - Prepare articles for publication or presentation at professional conferences.
> - Write research proposals or grant applications for submission to external bodies.
> - Design or maintain databases of biological data.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Utica, NY. When: November 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: formal.
> - Names for anyone who appears: Marvin Patterson, Tuan Pruitt, Dakota Schultz, Leticia Cooper, Lori Reed, Regina Haddad, Yasmin Castillo, Joe Jacobs, Anna Tanaka. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Biostatisticians. Develop and apply biostatistical theory and methods to the study of life sciences.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Regina Haddad, Director, Clinical Affairs, Hollis Point Diagnostics, Inc.  
> **To:** Joe Jacobs, Principal Biostatistician <j.jacobs@allenmoorlabs.com>  
> **Cc:** Dakota Schultz, Clinical Data Management <d.schultz@allenmoorlabs.com>  
> **Date:** Monday, November 16, 2026, 9:12 AM  
> **Subject:** HPD-FER-014 ferritin study: analysis program and Lot 1 results
>
> Dear Joe Jacobs,
>
> Testing of the first reagent lot (F2608A) under protocol HPD-FER-014 is complete, and Dakota Schultz released the locked data to us on November 12. On behalf of Hollis Point Diagnostics, I would like to request the statistical analysis program for this study, together with the results for Lot 1.
>
> Please write one program that reads the three data files for a lot and carries out the precision and method comparison analyses in Section 9 of the protocol. The output layout is in the data specification. Testing of Lots 2 and 3 will finish in January, and Leticia Cooper will run the same program here on those files. The lot number and the file locations should therefore be settings she can change without editing the analysis code. She will also review the code for our design history file, so please comment it accordingly.
>
> We do not hold a SAS license. Our validated computer has R 4.4 and Python 3.12, with the usual packages for each; either language is acceptable.
>
> Kindly send us:
>
> 1. The program, as a single .R or .py file
> 2. The Lot 1 results workbook (.xlsx) written by the program
> 3. The Lot 1 run log (.txt) written by the program
>
> We will prepare the figures and the report text ourselves from the workbook, so neither is needed from you.
>
> I attach the protocol sections, the data specification, and the Lot 1 precision, method comparison and deviation log files. We would be grateful to have the package by Friday, November 20.
>
> Yours sincerely,
>
> Regina Haddad  
> Director, Clinical Affairs  
> Hollis Point Diagnostics, Inc.  
> Latham, New York
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
