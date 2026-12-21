# Prompts for: Choose storage architecture for the client portal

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
> Occupation: Web Developers. Develop and implement websites, web applications, application databases, and interactive web interfaces. Evaluate code to ensure that it is properly structured, meets industry standards, and is compatible with browsers and devices. Optimize website performance, scalability, and server-side code and processes. May develop website infrastructure and integrate websites with other computer applications.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Research, document, rate, or select alternatives for Web architecture or technologies."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Write supporting code for Web applications or Web sites.
> - Design, build, or maintain Web sites, using authoring or scripting languages, content creation tools, management tools, and digital media.
> - Back up files from Web sites to local directories for instant recovery in case of problems.
> - Select programming languages, design tools, or applications.
> - Evaluate code to ensure that it is valid, is properly structured, meets industry standards, and is compatible with browsers, devices, or operating systems.
> - Develop databases that support Web applications and Web sites.
> - Perform Web site tests according to planned schedules, or after any Web site or product revision.
> - Analyze user needs to determine technical requirements.
> - Respond to user email inquiries, or set up automated systems to send responses.
> - Renew domain name registrations.
> - Communicate with network personnel or Web site hosting agencies to address hardware or software issues affecting Web sites.
> - Document test plans, testing procedures, or test results.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Orlando, FL. When: May 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: brisk.
> - Names for anyone who appears: Walter Tran, Frank Thomas, Nancy Fields, Pedro Stone, Harold Baker, David Rodriguez, Wanda Oliver, Patrick Boudreaux, Katherine Wilson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Web Developers. Develop and implement websites, web applications, application databases, and interactive web interfaces. Evaluate code to ensure that it is properly structured, meets industry standards, and is compatible with browsers and devices. Optimize website performance, scalability, and server-side code and processes. May develop website infrastructure and integrate websites with other computer applications.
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
> **To:** Katherine Wilson, Web Developer  
> **From:** Patrick Boudreaux, Operations Manager  
> **Cc:** Wanda Oliver  
> **Date:** Monday, May 11, 2026  
> **Re:** Where the portal's files live: options paper
>
> Katherine,
>
> The portal's file disk is nearly full, the server plan ends June 30, and video downloads keep dying on clients. We need to decide where the files live and how they get to clients. Four options are on the table, A to D. The quotes are in.
>
> Two things from you by end of day Thursday, May 14:
>
> 1. **An options paper (Word, 3 to 5 pages).** It goes to Wanda, who will sign the orders from it. She isn't technical, so lead with the recommendation and what it costs. Then:
>    - what is wrong today, with numbers from the April log
>    - all four options against the must-haves, the costs and the scores
>    - why the winner wins, and what we give up by choosing it
>    - a diagram of how a download will work, from log-in to file
>    - how we move over, with dates and your hours, and how we back out if it goes wrong
>
> 2. **The workbook behind it (Excel).** Month-by-month cost for each option and the scoring sheet, with live formulas, so I can change the growth rate or a weight and see what happens.
>
> Use the must-haves, costing basis and weights in the requirements document as they stand. We settled those on the 7th. Wanda will ask whether the answer changes if cost counts for 40% instead of 25%, with the other weights cut in proportion. Answer that in the paper.
>
> Gulfline and Stratobin both need to hear from us by May 29. Don't contact the vendors. Work from the quotes as written.
>
> Files:
>
> - `storage_requirements_and_scoring.docx`
> - `quote_A_gulfline_GH-26-1187.pdf`
> - `quote_B_C_stratobin_Q-50418.pdf`
> - `quote_D_deposhelf_DS-3306.pdf`
> - `portal_usage_2025-05_to_2026-04.xlsx`
> - `portal_downloads_2026-04.csv`
> - `portal_system_notes.md` (yours, for reference)
>
> Patrick
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
