# Prompts for: Triage 39 failures from a nightly test run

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
> Occupation: Software Quality Assurance Analysts and Testers. Develop and execute software tests to identify software problems and their causes. Test system modifications to prepare for implementation. Document software and application defects using a bug tracking system and report defects to software or web developers. Create and maintain databases of known defects. May participate in software design reviews to provide input on functional requirements, operational characteristics, product designs, and schedules.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Perform initial debugging procedures by reviewing configuration files, logs, or code pieces to determine breakdown source."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Identify, analyze, and document problems with program function, output, online screen, or content.
> - Document software defects, using a bug tracking system, and report defects to software developers.
> - Develop testing programs that address areas such as database impacts, software scenarios, regression testing, negative testing, error or bug retests, or usability.
> - Design test plans, scenarios, scripts, or procedures.
> - Document test procedures to ensure replicability and compliance with standards.
> - Provide feedback and recommendations to developers on software usability and functionality.
> - Install, maintain, or use software testing programs.
> - Test system modifications to prepare for implementation.
> - Create or maintain databases of known test defects.
> - Develop or specify standards, methods, or procedures to determine product quality or release readiness.
> - Monitor bug resolution efforts and track successes.
> - Update automated test scripts to ensure currency.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Birmingham, AL. When: May 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a note left by a colleague who is handing the work over. Tone: exacting.
> - Names for anyone who appears: Julia Wheeler, Daniel Griffin, Anita Sims, Lisa Stone, Tyler Bryant, Guadalupe Larson, Wanda Snyder, Wei Thomas, Billy Turner. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Software Quality Assurance Analysts and Testers. Develop and execute software tests to identify software problems and their causes. Test system modifications to prepare for implementation. Document software and application defects using a bug tracking system and report defects to software or web developers. Create and maintain databases of known defects. May participate in software design reviews to provide input on functional requirements, operational characteristics, product designs, and schedules.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Handover: nightly triage, run of Tuesday 12 May 2026**
>
> From: Tyler Bryant, QA, Shades Valley Motor Lines, Birmingham  
> To: whoever has the nightly from today
>
> I moved to the driver app this morning. Last night was the first nightly on DockLine 4.18.0-rc2 and it went badly: 39 of 190 tests did not pass. Monday's run on rc1 had 4. I have not started on it.
>
> Find out what broke each one. Hand back `triage_2026-05-12_rc2.xlsx`, filled in to the same layout as Monday's `triage_2026-05-11_rc1.xlsx` (the Routing tab stays as it is). Julia Wheeler takes it into the 14:00 triage call, and the people on the Routing tab work straight from it.
>
> In the folder:
>
> - `results_2026-05-12.xml`: test results
> - `dockline-app_2026-05-12.log`: application log, from the deploy to the end of the run
> - `deploy_2026-05-11.log`: Monday evening's deploy
> - `dockline-qa_rev40.yaml`, `dockline-qa_rev41.yaml`: QA config under rc1 and rc2
> - `rc1_to_rc2.patch`: every code change between the two builds
> - Monday's triage workbook
>
> How I keep it, and how I want it kept:
>
> - One row per test that failed or errored. No grouping, no "various".
> - A source is the thing that has to be corrected, not the message the test printed. Forty tests do not mean forty sources.
> - If a test would still fail after its source is corrected, put the second source under Also.
> - Evidence is a file and a line, a config key or a request ID. Someone should be able to open it and see it.
> - "Correct before rerun" is the actual change: which key, which value, which line, which script.
> - Where the files only point to a source and do not prove it, say so in that row and say what would settle it.
> - If a source would follow the build into production, say so and copy Wanda Snyder.
>
> Do not correct anything yourself. QA stays as it is until the call.
>
> Tyler
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
