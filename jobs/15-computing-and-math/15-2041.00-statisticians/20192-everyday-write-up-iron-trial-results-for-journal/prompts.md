# Prompts for: Write up iron trial results for journal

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
> Occupation: Statisticians. Develop or apply mathematical or statistical theory and methods to collect, organize, interpret, and summarize numerical data to provide usable information. May specialize in fields such as biostatistics, agricultural statistics, business statistics, or economic statistics. Includes mathematical and survey statisticians.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Report results of statistical analyses in peer-reviewed papers and technical manuals."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze and interpret statistical data to identify significant differences in relationships among sources of information.
> - Evaluate the statistical methods and procedures used to obtain data to ensure validity, applicability, efficiency, and accuracy.
> - Report results of statistical analyses, including information in the form of graphs, charts, and tables.
> - Determine whether statistical methods are appropriate, based on user needs or research questions of interest.
> - Prepare data for processing by organizing information, checking for inaccuracies, and adjusting and weighting the raw data.
> - Develop and test experimental designs, sampling techniques, and analytical methods.
> - Identify relationships and trends in data, as well as any factors that could affect the results of research.
> - Design research projects that apply valid scientific techniques, and use information obtained from baselines or historical data to structure uncompromised and efficient analyses.
> - Adapt statistical methods to solve specific problems in many fields, such as economics, biology, and engineering.
> - Evaluate sources of information to determine any limitations, in terms of reliability or usability.
> - Process large amounts of data for statistical modeling and graphic analysis, using computers.
> - Develop software applications or programming for statistical modeling and graphic analysis.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Memphis, TN. When: April 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: exacting.
> - Names for anyone who appears: Sara Shaw, Joe Wong, Joseph Woods, Earl Mendez, Monique Tran, Kenneth Guzman, Keisha Jones, Elizabeth Parker, Theresa Morales. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Statisticians. Develop or apply mathematical or statistical theory and methods to collect, organize, interpret, and summarize numerical data to provide usable information. May specialize in fields such as biostatistics, agricultural statistics, business statistics, or economic statistics. Includes mathematical and survey statisticians.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Elizabeth Parker <eparker@riverbluffblood.org>  
> **To:** Monique Tran <mtran@riverbluffblood.org>  
> **Cc:** Kenneth Guzman <kguzman@riverbluffblood.org>  
> **Date:** Tuesday, April 14, 2026, 8:12 AM  
> **Subject:** MIRD primary paper: statistical analysis, Results, tables and figures
>
> Monique,
>
> Dr. Guzman's draft v4 of the MIRD paper is ready for our part. I need the following, complete and in final wording, by noon on Friday, April 17:
>
> 1. The Statistical analysis subsection of Methods, including sample size.
> 2. The full Results section.
> 3. Table 1 (baseline), Table 2 (primary and secondary outcomes), Table 3 (adverse events).
> 4. Figure 1 (participant flow) and Figure 2 (ferritin by visit), with legends.
> 5. Table S1 for the supplement: the sensitivity and subgroup analyses of the primary outcome.
>
> Send it as one Word file that he can drop into the draft. Number any new references on from his list.
>
> The outputs are final and have been through QC. Report from them; do not rerun or add analyses. SAP version 2.0 governs what was prespecified. The ferritin below 12 analysis was Dr. Guzman's request on April 2. He wants it in the paper, and it goes in as what it is.
>
> Hemotherapy & Donor Medicine sent our last paper back unreviewed over its statistical reporting. Follow Part C of their instructions to the letter, including the word limits and the number formats. Every number in the text must match the tables, and every number in the tables must trace to an output.
>
> Leave the Introduction, the rest of Methods and the Discussion alone. Dr. Guzman writes the Discussion from your Results, so keep interpretation out of them.
>
> Attached: draft v4, SAP v2.0, model output, descriptive tables, Joe Wong's lock memo, and the journal's Part C.
>
> Elizabeth
>
> Elizabeth Parker, PhD  
> Director of Biostatistics  
> River Bluff Community Blood Center, Memphis, TN
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
