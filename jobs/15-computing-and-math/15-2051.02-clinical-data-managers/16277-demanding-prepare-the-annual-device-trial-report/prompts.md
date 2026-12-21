# Prompts for: Prepare the annual device trial report

[Back to the assignment](README.md) · [all prompts of the study](../../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You design work assignments that test how well someone does a real job. You know how work in each occupation is really done: what people are handed, what they hand back, what a seasoned professional notices and a hasty one misses. You build each assignment as a small folder of files, together with a private marking guide that a stranger could use to mark the work fairly.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Clinical Data Managers. Apply knowledge of health care and database management to analyze clinical data, and to identify and report trends.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare data analysis listings and activity, performance, or progress reports."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Design and validate clinical databases, including designing or testing logic checks.
> - Process clinical data, including receipt, entry, verification, or filing of information.
> - Generate data queries, based on validation checks or errors and omissions identified during data entry, to resolve identified problems.
> - Develop project-specific data management plans that address areas such as coding, reporting, or transfer of data, database locks, and work flow processes.
> - Prepare appropriate formatting to data sets as requested.
> - Design forms for receiving, processing, or tracking data.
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
> - Where: Fargo, ND. When: June 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: exacting.
> - Names for anyone who appears: Laura Stephens, Beatriz Nunez, Mei Goldberg, Jordan Peterson, Glenda Hayes, Kai Silva, Brandon Hall, Latoya Warren, Regina Gardner. Email addresses use the employer's own invented domain.
> - Invent organization names that sound like real ones in that trade and place.
>
> **What to build**
>
> **assignment/brief.md** is the request, exactly as the worker would receive it, in 150 to 450 words. It says what is wanted, who it is for and what to hand over, with the file type. It reads as if that person typed it. It does not explain the trade to the worker, list marking criteria, hint that anything in the files is wrong, or mention tests, AI or O\*NET.
>
> **assignment/inputs/** holds three to twelve files with everything the worker needs, in the formats this job really uses (.xlsx, .csv, .docx, .pdf, .eml, .txt, .png, .dxf, .json and so on). Make them with scripts. Real documents are specific and a little untidy: reference numbers, dates, odd cases, enough rows or pages to feel like the real thing. Keep the total under 5 MB. If the work needs no source material, supply at least the one document such a request would come with.
>
> **key/guide.json** is the private marking guide, described below.
>
> Put scratch scripts in scratch/. Nothing from key/ or scratch/ may show up in assignment/, including in file properties, comments, hidden sheets or file names.
>
> **How hard**
>
> Aim for the hard end of this job's real work: the assignment that goes to the best person in the office, that would take a professional with ten years in the job one or two full days, and that most good professionals would not get entirely right. A very capable worker has already done hundreds of ordinary assignments like this one without a slip. They tie out totals, spot stale rates and find the rule tucked in an attachment every time, so traps like those prove nothing. You are writing the one that separates very good from the best.
>
> The difficulty has to come from the work itself. Use several of these, whichever this occupation really has:
> - **Scale.** More to take in, with the facts that matter spread across long or numerous files. More to produce: the whole drawing set, score, manuscript, program, model, filing or campaign at full professional size, not a sample of it.
> - **Parts that interact.** A choice in one place changes the right answer in others. The constraints do not all fit, so something has to give, and the worker must find the best trade-off and defend it.
> - **Knowledge the files do not contain.** Standards, methods, usual values, how things behave in practice, what a regulator, court, editor, patient or client will really accept. Rest at least a quarter of the points on this. Leave it out of the files, but use only what is well established, so a marker can be sure of it.
> - **Judgment.** Evidence that points more than one way, where the obvious professional response is wrong or incomplete, and the right call takes weighing.
> - **Craft.** Where the job makes something to be seen, heard, read or run, the finished thing must stand beside the best professional work of its kind.
>
> Build in three to six complications where people who do this job well still go wrong. At least two must need facts from different files, or from a file and expert knowledge, to be put together. Do not hint at them in the brief.
>
> It must still be fair and real. It is something that does happen in this job, one person can do it at a computer, and it is hard because the work is hard, not because the brief is vague, the files are broken or the answer is arbitrary. Apart from the complications, everything must be right. Work out the correct answers with code or careful reasoning, and check that they follow from the files and established professional knowledge alone.
>
> **The marking guide**
>
> key/guide.json has this shape:  
> {  
>   "title": "imperative title of 3 to 8 words, such as 'Reconcile the March operating account'",  
>   "summary": "one sentence, under 30 words, telling a general reader what the worker was asked to do",  
>   "employer": "the organization and place, such as 'Harlan Creek Dental Group, Boise, ID'",  
>   "deliverable": "what is handed over, such as 'Excel workbook and one-page memo'",  
>   "expert_hours": 12,  
>   "criteria": [  
>     {"id": "c1", "points": 12, "kind": "accuracy | judgment | completeness | craft",  
>      "test": "the one thing to check, under 20 words",  
>      "full": "what earns all the points, with the expected values",  
>      "partial": "what earns about half, or 'none' if it is all or nothing"}  
>   ],  
>   "fatal": ["a mistake that makes the work unusable however good the rest is"],  
>   "complications": ["each planted complication, where it is, and how a professional handles it"],  
>   "answers": "the right answers and how they are reached, with the key figures, so a marker need not rework them; also any acceptable alternatives"
> }
>
> - 10 to 14 criteria, whole-number points adding up to exactly 100.
> - Each criterion is one thing a marker can check by opening the work, with the expected value or finding spelled out.
> - At least 65 points go on substance: right answers, sound judgment, complications handled and, for work made to be seen, heard, read or run, how good it really is. At most 15 go on tidy presentation.
> - Give no points just for including a section, following the requested format, or anything else every worker would do.
> - Ask only for what the brief asks for or what a competent professional would take as given.
> - Write it for someone who does not know the trade.
>
> **Before you finish**
>
> Open each input file and read it as the worker would. Read the brief once more and check that someone seeing only the brief and the inputs could earn every point. Check that guide.json parses and its points total 100. Then reply with the single word done.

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

> **From:** Glenda Hayes, VP Clinical Affairs, Agassiz Spine, Inc.  
> **To:** Jordan Peterson, Senior Clinical Data Manager  
> **Cc:** Mei Goldberg, Regulatory Affairs  
> **Date:** Monday, June 8, 2026, 7:52 AM  
> **Subject:** CADENCE annual report no. 3, due to me noon Friday
>
> Jordan,
>
> Annual Report No. 3 on the CADENCE IDE (G239014) is yours. I need it complete by noon Friday, June 12. I sign it, Mei files it with FDA by June 26, and the same document goes to every reviewing IRB and every site investigator. Write it to go out as it stands. I will not be rewriting it.
>
> Data cutoff is April 30, 2026. The reporting period is May 1, 2025 to April 30, 2026. Give cumulative figures throughout, and period figures for enrollment, SAEs and deviations.
>
> I want three files.
>
> 1. **The report, in Word.** Follow the section order of Report No. 2 and keep its wording wherever it is still true. FDA's letter of August 18 asked for six things. Answer each one in the section where it belongs, and make it easy for a reviewer to find. The risk analysis and the future plans need real text, not placeholders.
>
> 2. **The data listings, in one Excel workbook.** These go out with the report. One tab each for:
>    - subject disposition, everyone who signed consent
>    - follow-up status by subject and visit, all treated subjects
>    - serious adverse events
>    - device-related adverse events
>    - secondary surgeries
>    - deaths and early exits
>    - protocol deviations
>    - investigational devices, by unit
>
>    Every count in the report must be reproducible from a listing.
>
> 3. **A cover note to me, in Word, one page at most.** Tell me what I need to know before I sign, what you need from me or anyone else, and by when.
>
> Everything is in the folder: the protocol extract, last year's report, FDA's letter, Regina's EDC extract, the CEC log, Brandon's device log, Kai's site tracker and Mei's submission log. Regina's email says how the extract was run.
>
> If you had to choose a method or a definition, footnote it. If a number in this report disagrees with one we have already given FDA, I expect to read the reason in the report and not hear it from a reviewer. Do not send me a list of open data questions for the sites. The database is what it is for this report.
>
> I read every table. Last year I found two that did not agree with each other. I don't want to find any this year.
>
> Glenda
>
> Glenda Hayes  
> VP Clinical Affairs  
> Agassiz Spine, Inc., Fargo, ND  
> glenda.hayes@agassizspine.com
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
