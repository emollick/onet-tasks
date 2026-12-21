# Prompts for: Update the June validation tracking database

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
> Occupation: Validation Engineers. Design or plan protocols for equipment or processes to produce products meeting internal and external purity, safety, and quality requirements.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Create, populate, or maintain databases for tracking validation activities, test results, or validated systems."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Study product characteristics or customer requirements to determine validation objectives and standards.
> - Analyze validation test data to determine whether systems or processes have met validation criteria or to identify root causes of production problems.
> - Develop validation master plans, process flow diagrams, test cases, or standard operating procedures.
> - Prepare detailed reports or design statements, based on results of validation and qualification tests or reviews of procedures and protocols.
> - Communicate with regulatory agencies regarding compliance documentation or validation results.
> - Prepare, maintain, or review validation and compliance documentation, such as engineering change notices, schematics, or protocols.
> - Recommend resolution of identified deviations from established product or process standards.
> - Design validation study features, such as sampling, testing, or analytical methodologies.
> - Prepare validation or performance qualification protocols for new or modified manufacturing processes, systems, or equipment for production of pharmaceuticals, electronics, or other products.
> - Resolve testing problems by modifying testing methods or revising test objectives and standards.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Los Angeles, CA. When: July 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: plain and specific.
> - Names for anyone who appears: Peggy Tanaka, Oscar Gray, Emma Torres, Josiah Huang, Arthur Lynch, Adaeze Carroll, Frank Dominguez, Folake Nelson, Julie Vargas. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Validation Engineers. Design or plan protocols for equipment or processes to produce products meeting internal and external purity, safety, and quality requirements.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Adaeze Carroll  
> **To:** Emma Torres  
> **Date:** Monday, July 6, 2026, 8:42 AM  
> **Subject:** FW: June packets for the validation database
>
> Emma,
>
> Please bring the Validation Tracking Database up to date as of June 30. Frank's note is below and everything he mentions is attached, along with the May 31 issue and QA-SOP-031. Please follow the SOP.
>
> One improvement this time. On the Systems tab we have been typing Last Qualified, Last Activity ID, Next Due and Status by hand every month. Please make those four columns formulas that run off the Activities tab and the as-of date on the Cover, so I can change the date and see the list roll forward. The status counts on the Cover should follow. The Due List can stay a plain list as of June 30.
>
> Keep the same tabs and columns. If you need helper columns, put them at the far right.
>
> Send me one Excel workbook, VTD-001_2026-06-30.xlsx, by end of day Wednesday. Peggy Tanaka is taking the Systems tab and Due List into the AATB pre-inspection meeting on Thursday, and Josiah will book third quarter work from the Due List.
>
> Thanks,  
> Adaeze
>
> ---
>
> **From:** Frank Dominguez  
> **To:** Adaeze Carroll  
> **Date:** Thursday, July 2, 2026, 3:15 PM  
> **Subject:** June packets for the validation database
>
> Adaeze,
>
> Here are the June validation packets (one PDF, summary pages, with the WSH-01 extension and Julie's deviation extract at the back) and Josiah's equipment change log.
>
> Not finished as of June 30: MST-01 is with Julie for review, DSE-03 is still incubating, and SLR-05 has IQ and OQ done but no PQ yet. I have nothing for INC-04.
>
> Two fixes to existing records:
>
> - VA-26-007 should show report VR-26-009. It was typed as VR-26-090.
> - REF-02 serial number should be 1048327. Josiah read it off the plate.
>
> Frank Dominguez  
> Document Control  
> Glassell Tissue Services  
> fdominguez@glasselltissue.org
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
