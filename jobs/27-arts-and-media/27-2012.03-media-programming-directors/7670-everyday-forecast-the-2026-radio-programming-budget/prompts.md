# Prompts for: Forecast the 2026 radio programming budget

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
> Occupation: Media Programming Directors. Direct and coordinate activities of personnel engaged in preparation of radio or television station program schedules and programs, such as sports or news.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop budgets for programming and broadcasting activities and monitor expenditures to ensure that they remain within budgetary limits."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Check completed program logs for accuracy and conformance with Federal Communications Commission (FCC) rules and regulations and resolve program log inaccuracies.
> - Monitor and review programming to ensure that schedules are met, guidelines are adhered to, and performances are of adequate quality.
> - Prepare copy and edit tape so that material is ready for broadcasting.
> - Develop promotions for current programs and specials.
> - Plan and schedule programming and event coverage, based on broadcast length, time availability, and other factors, such as community needs, ratings data, and viewer demographics.
> - Monitor network transmissions for advisories concerning daily program schedules, program content, special feeds, or program changes.
> - Develop ideas for programs and features that a station could produce.
> - Select, acquire, and maintain programs, music, films, and other needed materials and obtain legal clearances for their use as necessary.
> - Evaluate new and existing programming to assess suitability and the need for changes, using information such as audience surveys and feedback.
> - Review information about programs and schedules to ensure accuracy and provide such information to local media outlets.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Dayton, OH. When: March 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Crystal Butler, Terrence Yang, Clyde Sullivan, Svetlana Moretti, Donald Dominguez, Emma Le, Sergio Ramos, Denise Valdez, Randy Ray. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Media Programming Directors. Direct and coordinate activities of personnel engaged in preparation of radio or television station program schedules and programs, such as sports or news.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Stillwater Broadcasting Company, Dayton, OH**  
> **Work Order FIN-2026-0147**
>
> **Opened:** Tuesday, 10 March 2026  
> **Requested by:** Denise Valdez, Controller (dvaldez@stillwaterbroadcasting.com)  
> **Assigned to:** Terrence Yang, Director of Programming  
> **Copy:** Randy Ray, President and General Manager  
> **Due:** Tuesday, 17 March 2026, 5:00 p.m.  
> **Subject:** Department 20 Programming: February budget review and 2+10 forecast
>
> February is closed. Please prepare the Programming department's budget review and full-year forecast for our four stations and the shared programming account.
>
> Please return one Excel workbook (.xlsx) containing:
>
> 1. A one-page summary for Mr. Ray, who will use it at the budget meeting on Thursday, 19 March. He needs to see where the department stands, what is driving the year, and what you propose.
> 2. February and year-to-date actual against budget, by station and account, with the explanations required by FP-12.
> 3. The 2+10 forecast by month, by station and account, with department totals.
> 4. The posting corrections you need Accounting to make in March. Crystal Butler will enter them from your list.
> 5. If the forecast is over the approved total, the actions you propose to bring the department back to it, and the forecast after those actions.
> 6. New station requests that are not in the forecast, with their cost.
>
> The station managers have returned their input forms. They have not been told which of the reductions on their forms will be used. That choice is yours to recommend.
>
> Please keep the account numbers and station order used in the approved budget, and leave formulas live so that we can load the forecast and trace it.
>
> **Attachments**
>
> - FP-12_Forecast_Instructions_2+10.pdf
> - 2026_Approved_Budget_Dept20.xlsx
> - GL_Detail_Dept20_2026-01_to_2026-02.csv
> - Dept20_Agreements_and_Commitments.xlsx
> - Dept20_Staffing_2026.xlsx
> - Streaming_Performances_2025-2026.csv
> - Station_Forecast_Input_Forms_2+10.docx
>
> Denise Valdez  
> Controller
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
