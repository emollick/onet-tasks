# Prompts for: Write the detention billing stored procedure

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
> Occupation: Data Warehousing Specialists. Design, model, or implement corporate data warehousing activities. Program and configure warehouses of database information and provide support to warehouse users.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Implement business rules via stored procedures, middleware, or other technologies."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop data warehouse process models, including sourcing, loading, transformation, and extraction.
> - Verify the structure, accuracy, or quality of warehouse data.
> - Map data between source systems, data warehouses, and data marts.
> - Develop and implement data extraction procedures from other systems, such as administration, billing, or claims.
> - Design and implement warehouse database structures.
> - Develop or maintain standards, such as organization, structure, or nomenclature, for the design of data warehouse elements, such as data architectures, models, tools, and databases.
> - Write new programs or modify existing programs to meet customer requirements, using current programming languages and technologies.
> - Design, implement, or operate comprehensive data warehouse systems to balance optimization of data access with batch loading and resource utilization factors, according to customer requirements.
> - Perform system analysis, data analysis or programming, using a variety of computer languages and procedures.
> - Create supporting documentation, such as metadata and diagrams of entity relationships, business processes, and process flow.
> - Create or implement metadata processes and frameworks.
> - Review designs, codes, test plans, or documentation to ensure quality.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Tupelo, MS. When: August 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: laid-back.
> - Names for anyone who appears: Matthew Fox, Rosa Ramos, Emma Hudson, Jin Diaz, Tammy Yoshida, Kwame Soto, George Mendoza, Carlos Reyes, Michael Coleman. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Data Warehousing Specialists. Design, model, or implement corporate data warehousing activities. Program and configure warehouses of database information and provide support to warehouse users.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Carlos Reyes <creyes@pontotocridge.com>  
> **Date:** Wednesday, August 12, 2026, 8:17 AM  
> **Subject:** FW: detention out of the warehouse
>
> Morning. This one's yours. Tammy's note is below and her rules are in the Word doc. Rosa has signed off on them.
>
> Need a stored procedure, `etl.usp_load_fact_detention_charge`, that fills `dw.fact_detention_charge` for a range of stop dates. Table's already there. Build it the way Jin built the fuel surcharge one (attached): same parameters, logging and rerun behavior. Rates and free time should come out of the ref tables so nobody has to open the proc when a contract changes. Give me one .sql file I can run in SSMS, SQL Server 2019.
>
> Also send the July lines in Excel so Tammy can hold them up against her spreadsheet before we turn it on. Same columns as the table, plus customer name. Skip detention_key, run id and load time, and invoice_no will just be blank. Your dev login still isn't fixed, so I dumped July to csv. Load it into whatever you like to get the numbers.
>
> Friday's fine. I want it in the job before the August close.
>
> Carlos
>
> ---
>
> **From:** Tammy Yoshida <tyoshida@pontotocridge.com>  
> **Sent:** Tuesday, August 11, 2026, 4:42 PM  
> **To:** Carlos Reyes  
> **Subject:** detention out of the warehouse
>
> Hey Carlos,
>
> The new detention rules started July 1 and we're still figuring every one by hand. It took two of us most of last week to get through July. Can the warehouse just do it?
>
> Rules are attached. Contract terms are all loaded in your tables and I checked them last week. I'd like to see the ones we waive and the ones on hold too, not just what we bill, since George keeps asking what late trucks cost us.
>
> Thanks!  
> Tammy  
> Billing, Pontotoc Ridge Transport
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
