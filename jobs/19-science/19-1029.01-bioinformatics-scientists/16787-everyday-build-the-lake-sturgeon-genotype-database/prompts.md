# Prompts for: Build the lake sturgeon genotype database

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
> Occupation: Bioinformatics Scientists. Conduct research using bioinformatics theory and methods in areas such as pharmaceuticals, medical technology, biotechnology, computational biology, proteomics, computer information science, biology and medical informatics. May design databases and develop algorithms for processing and analyzing genomic information, or other biological information.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop data models and databases."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Provide statistical and computational tools for biologically based activities, such as genetic analysis, measurement of gene expression, or gene function determination.
> - Analyze large molecular datasets, such as raw microarray data, genomic sequence data, or proteomics data, for clinical or basic research purposes.
> - Create novel computational approaches and analytical tools as required by research goals.
> - Compile data for use in activities, such as gene expression profiling, genome annotation, or structural bioinformatics.
> - Test new and updated bioinformatics tools and software.
> - Design and apply bioinformatics algorithms including unsupervised and supervised machine learning, dynamic programming, or graphic algorithms.
> - Develop new software applications or customize existing applications to meet specific scientific project needs.
> - Manipulate publicly accessible, commercial, or proprietary genomic, proteomic, or post-genomic databases.
> - Improve user interfaces to bioinformatics software and databases.
> - Recommend new systems and processes to improve operations.
> - Prepare summary statistics of information regarding human genomes.
> - Create or modify web-based bioinformatics tools.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Detroit, MI. When: October 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: laid-back.
> - Names for anyone who appears: Arthur Rodriguez, Minh Webb, Jamal Elliott, Earl Carpenter, Reggie Maldonado, Karen Peters, Justin Vandenberg, Sergio Franklin, Logan Chavez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Bioinformatics Scientists. Conduct research using bioinformatics theory and methods in areas such as pharmaceuticals, medical technology, biotechnology, computational biology, proteomics, computer information science, biology and medical informatics. May design databases and develop algorithms for processing and analyzing genomic information, or other biological information.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Corktown Conservation Genetics: Lab Tickets**
>
> **Ticket:** LAB-412  
> **Opened:** Tue Oct 6, 2026  
> **From:** Minh Webb  
> **Type:** Data / database  
> **Needed by:** Fri Oct 16  
> **Subject:** Get the sturgeon data out of spreadsheets and into a real database
>
> Hey,
>
> Time to do the thing we keep saying we'll do. Three seasons of lake sturgeon samples and genotypes are spread over a sample log, two CSVs and a stack of GeneMapper exports, and every time a client asks about one fish somebody loses an afternoon.
>
> Can you design a SQLite database for it and load everything we have, 2024 through now? It needs to follow a fish from capture to tube to DNA plate to run to allele call, and it has to cope with recaptures and reruns without anybody doing it by hand.
>
> Karen and I wrote up how we count things and the four views people need. That's in `database_notes.docx`. Table design is your call.
>
> What I'd like back:
>
> - `sturgeon.sqlite`, loaded, with the views working
> - `schema.sql`, which builds the same thing empty
> - `data_dictionary.pdf`, with a diagram of the tables on one page, then each table and view with its columns, types, units and what they mean
>
> Reggie is going to write the loader for new runs against your schema, and Karen will be querying it directly, so the dictionary is for the two of them.
>
> In the folder:
>
> - `sample_log_2024-2026.xlsx` (a tab per year, and yes, the columns drifted)
> - `extraction_log.csv`
> - `genotyping_runs.csv`
> - `genemapper_export_2024.txt`, `_2025.txt`, `_2026.txt`
> - `lab_reference.xlsx` (loci, sites, projects, staff)
> - `database_notes.docx`
>
> The last juvenile plate hasn't been run and the September fish haven't been extracted, so those will look unfinished. That's right, they are.
>
> Thanks, I owe you a coney.
>
> Minh
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
