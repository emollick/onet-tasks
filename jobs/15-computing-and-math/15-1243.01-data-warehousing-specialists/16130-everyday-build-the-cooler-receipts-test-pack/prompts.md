# Prompts for: Build the cooler receipts test pack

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
> "Create plans, test files, and scripts for data warehouse testing, ranging from unit to integration testing."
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
> - Where: Miami, FL. When: November 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: laid-back.
> - Names for anyone who appears: Samantha Romero, Mary Willis, Duane Scott, Luz Webb, Lucas Freeman, Olga Dunn, Kyle Valdez, Winona Bradley, Nancy Perry. Email addresses use the employer's own invented domain.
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

> **MEMO**
>
> **To:** Lucas Freeman, Data Warehouse QA  
> **From:** Samantha Romero, Data Warehouse Manager  
> **Date:** Thursday, November 12, 2026  
> **Re:** Test pack for DW-412, cooler receipts
>
> Hi Lucas,
>
> Kyle's cooler receipts load lands in TEST on Tuesday the 17th, and I'd like the test pack sitting there waiting for it. So write it from the spec, not from his code. You won't have anything to run it against yet, and that's fine.
>
> Three things please:
>
> 1. **Test plan, in Word.** Unit tests for each of the three steps, then integration: the full nightly chain, two nights back to back, and a rerun. Put the case list in there with the expected results. Nancy Perry signs it for Receiving and she doesn't read SQL, so keep the plan in plain English.
> 2. **Test files for the unit cases.** CSVs in the real feed layouts, small, made up for the purpose.
> 3. **The SQL scripts** that run the cases and log pass or fail through Olga's qa helper.
>
> For the two-night run, use the November 3 and 4 extracts as they are (real nights, names and phones scrambled). Work out the expected numbers from the spec ahead of time and put them in the scripts: row counts per step, rejects by code, customer rows, and the summary totals, after each night.
>
> Zip it all up laid out the way it'll sit in /dw/test/packs/DW-412. Olga will drop it on the server and Kyle will run it Tuesday morning, hopefully without having to call you, so include whatever he needs to kick it off in the right order.
>
> Skip performance and security. Olga's doing those separately.
>
> End of day Monday is plenty of time.
>
> Thanks!  
> Samantha
>
> Attached:
> - DW-412_load_spec_v1.2.docx
> - cooler_receipts_ddl.sql
> - TEST_environment_notes.txt
> - TEST_seed_data.xlsx
> - CUST_20261103.csv, CUST_20261104.csv
> - COOLRCPT_20261103.csv, COOLRCPT_20261104.csv
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
