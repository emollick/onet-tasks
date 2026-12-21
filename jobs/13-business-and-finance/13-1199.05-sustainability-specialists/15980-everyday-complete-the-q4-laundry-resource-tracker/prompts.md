# Prompts for: Complete the Q4 laundry resource tracker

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
> Occupation: Sustainability Specialists. Address organizational sustainability issues, such as waste stream management, green building practices, and green procurement plans.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Monitor or track sustainability indicators, such as energy usage, natural resource usage, waste generation, and recycling."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop sustainability project goals, objectives, initiatives, or strategies in collaboration with other sustainability professionals.
> - Assess or propose sustainability initiatives, considering factors such as cost effectiveness, technical feasibility, and acceptance.
> - Review and revise sustainability proposals or policies.
> - Develop reports or presentations to communicate the effectiveness of sustainability initiatives.
> - Create or maintain plans or other documents related to sustainability projects.
> - Collect information about waste stream management or green building practices to inform decision makers.
> - Research or review regulatory, technical, or market issues related to sustainability.
> - Identify or create new sustainability indicators.
> - Create marketing or outreach media, such as brochures or Web sites, to communicate sustainability issues, procedures, or objectives.
> - Identify or procure needed resources to implement sustainability programs or projects.
> - Write grant applications, rebate applications, or project proposals to secure funding for sustainability projects.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Tulsa, OK. When: December 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: exacting.
> - Names for anyone who appears: Bonnie Fowler, Tuan Weber, Jose Tanaka, Kai Tesfaye, Christina Castro, Kwame Evans, Luz Chapman, Alexander Hicks, Jacqueline Valdez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Sustainability Specialists. Address organizational sustainability issues, such as waste stream management, green building practices, and green procurement plans.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Bonnie Fowler, General Manager, Red Fork Linen Service  
> **To:** Kai Tesfaye <kai.tesfaye@redforklinen.com>  
> **Date:** Monday, December 14, 2026  
> **Subject:** FW: Q4 resource tracker, Red Fork Linen, due December 18
>
> Kai,
>
> Jacqueline's Q4 request is below. Her tracker, the bills, the Crosstimbers tickets, the fuel card export, the production export and Alexander's plant log are in the folder. Send me the finished workbook and I'll pass it on. Keep our other customers' names and pounds out of it. She gets plant totals and her own pounds only.
>
> Bonnie
>
> ---
>
> **From:** Jacqueline Valdez, Supplier Performance, Cimarron Ridge Health  
> **To:** Bonnie Fowler
>
> Bonnie,
>
> Please return the attached Supplier Resource Tracker, completed for September, October and November 2026, by noon on Friday, December 18. This submission closes contract year 2, so I also need the CY2 result and the change against CY1 on every row.
>
> Luz Chapman will review it line by line, as she has the last three. Specifically:
>
> 1. Follow the Instructions sheet as written. It has not changed since Q3.
> 2. Do not alter anything already submitted for December through August.
> 3. Calculated rows must be live formulas. Typed-in results will be sent back.
> 4. Add a sheet named Workings. For each electric, gas and water bill, show the read dates, days, usage, daily average and the days assigned to each month. Show how the monthly figures for pounds, reuse water, diesel and waste were reached. Luz must be able to re-perform every entry without calling you.
> 5. Give every result past an action level its own line on the Exceptions sheet. State the actual cause, what was done and the date it was corrected, and cite the record. "Operational issue" is not a cause.
> 6. Complete the Q4 line of the Submission Log, except the review and acceptance columns.
>
> Return one Excel file named CRH_Resource_Tracker_CY2_Red_Fork_Q4.xlsx. No cover letter or separate report is needed.
>
> Jacqueline Valdez  
> Cimarron Ridge Health
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
