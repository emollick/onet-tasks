# Prompts for: Fix defects in a website release candidate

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
> Occupation: Web Administrators. Manage web environment design, deployment, development and maintenance activities. Perform testing and quality assurance of web sites and web applications.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Correct testing-identified problems, or recommend actions for their resolution."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Monitor systems for intrusions or denial of service attacks, and report security breaches to appropriate personnel.
> - Identify or document backup or recovery plans.
> - Back up or modify applications and related data to provide for disaster recovery.
> - Identify, standardize, and communicate levels of access and security.
> - Determine sources of Web page or server problems, and take action to correct such problems.
> - Implement updates, upgrades, and patches in a timely manner to limit loss of service.
> - Implement Web site security measures, such as firewalls or message encryption.
> - Test issues such as system integration, performance, and system security on a regular schedule or after any major program modifications.
> - Document application and Web site changes or change procedures.
> - Track, compile, and analyze Web site usage data.
> - Test backup or recovery plans regularly and resolve any problems.
> - Recommend Web site improvements, and develop budgets to support recommendations.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Fort Wayne, IN. When: September 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a note left by a colleague who is handing the work over. Tone: brisk.
> - Names for anyone who appears: Raul Tucker, Grace Stallworth, Stephen Zhou, Soo-ah Harvey, Yolanda Romero, Joseph Lawson, Nathan Rahman, Carl Martin, Ann Reed. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Web Administrators. Manage web environment design, deployment, development and maintenance activities. Perform testing and quality assurance of web sites and web applications.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **SHIP-26.09 handover: rc1 defects**
>
> I'm on the careers site cutover from tomorrow, so the Shipper Resources release is yours. Soo-ah Harvey finished testing rc1 yesterday and logged 25 defects. Nothing has been started. She begins the retest Monday morning, 9/14, and go-live is Thursday, 9/17.
>
> What I need you to do:
>
> - Fix everything that's ours to fix, in the files in the rc1 zip. The page generator is off, so edit the built files directly.
> - For anything that isn't ours, write up what should happen and who has to do it. Don't guess at prices or other people's content.
> - Fill in the log for every defect, Status column onward. Soo-ah retests straight from it, so be exact about what you changed and where.
>
> Hand over to Soo-ah, copy Grace Stallworth:
>
> 1. `SHIP-26.09-rc2.zip`, the full corrected build
> 2. `SHIP-26.09_defect-log.xlsx`, the same workbook with your columns filled in. Leave the rc2 result column on the redirect tab for Soo-ah.
>
> In the folder:
>
> - `SHIP-26.09-rc1.zip`: the build. Start with BUILD.txt.
> - `SHIP-26.09_defect-log.xlsx`: defects, redirect checks, run summary
> - `link-crawl_rc1_2026-09-08.csv` and `axe-results_rc1_2026-09-08.json`: test output
> - `SHIP-214_transit-times_375px.png`: phone screenshot
> - `terminal-master_2026-09-01.csv`: Carl Martin's terminal list
> - `DS-STD-014_Web-Release-Standards_v3.2.docx`: standards, including who owns what and how to close out the log
>
> Soo-ah only sampled the terminal directory. Check every row.
>
> Nathan Rahman  
> Web Administration, Thursday 9/10
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
