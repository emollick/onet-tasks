# Prompts for: Find why the caster forks are breaking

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
> Occupation: Materials Engineers. Evaluate materials and develop machinery and processes to manufacture materials for use in products that must meet specialized design and performance specifications. Develop new uses for known materials. Includes those engineers working with composite materials or specializing in one type of material, such as graphite, metal and metal alloys, ceramics and glass, plastics and polymers, and naturally occurring materials. Includes metallurgists and metallurgical engineers, ceramic engineers, and welding engineers.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Analyze product failure data and laboratory test results to determine causes of problems and develop solutions."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review new product plans, and make recommendations for material selection, based on design objectives such as strength, weight, heat resistance, electrical conductivity, and cost.
> - Evaluate technical specifications and economic factors relating to process or product design objectives.
> - Solve problems in a number of engineering fields, such as mechanical, chemical, electrical, civil, nuclear, and aerospace.
> - Determine appropriate methods for fabricating and joining materials.
> - Perform managerial functions, such as preparing proposals and budgets, analyzing labor costs, and writing reports.
> - Replicate the characteristics of materials and their components, using computers.
> - Design processing plants and equipment.
> - Write for technical magazines, journals, and trade association publications.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Detroit, MI. When: November 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: harried, written between meetings.
> - Names for anyone who appears: Vikram Edwards, Tunde White, Vincent Young, Jacqueline Austin, Arthur Hoffman, Lisa Morris, Mary Murphy, Eric Howard, Sandra Crawford. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Materials Engineers. Evaluate materials and develop machinery and processes to manufacture materials for use in products that must meet specialized design and performance specifications. Develop new uses for known materials. Includes those engineers working with composite materials or specializing in one type of material, such as graphite, metal and metal alloys, ceramics and glass, plastics and polymers, and naturally occurring materials. Includes metallurgists and metallurgical engineers, ceramic engineers, and welding engineers.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Jacqueline Austin, Manager, Materials Engineering <jaustin@kerchevalfloor.com>  
> **To:** Mary Murphy, Materials Engineer <mmurphy@kerchevalfloor.com>  
> **Sent:** Monday, November 16, 2026, 11:52 AM  
> **Subject:** Caster fork breakage, need the failure report by Thursday
>
> Mary,
>
> Between meetings, so quick. The rear caster forks on the Stratas (41-20877) keep snapping in the field, October was the worst month yet, and Vincent wants an answer at Friday's 9:00 review. Vikram's lab data came in last week, so you have everything now. Please write the failure analysis report.
>
> One Word document, to me by end of day Thursday. I'm sending it straight on to Vincent (VP Operations), Lisa in Field Service, Tunde in Molding, Eric in Purchasing and Sandra in Quality. Put the charts and tables in it so nobody has to open a spreadsheet.
>
> It needs to settle:
>
> - Why the forks are breaking, and what rules out the other explanations.
> - Which molding lots are bad, how many forks that is, and where they are now. Lisa needs it lot by lot.
> - Whether Lisa should replace the ones already out there or wait for them to break. And what we do with the stock.
> - Eric has a claim against Marquette half drafted because he thinks it's the resin. Does he send it or not?
> - What has to change so we don't do this again. Real numbers and a name against each one, please. Tunde will ask what goes on the process sheet.
>
> Attached:
>
> - caster_claims_2026.xlsx, Lisa's claims through Friday. All caster claims, not just forks
> - fork_T1187_production_2026.xlsx, molding log, plus where each lot is now
> - ML-26-0388_lab_data_report.pdf, Vikram's data
> - KMS-212_RevD.docx, our material standard
> - PS-1187_RevF_process_sheet.pdf, what the presses run to
> - dryer_history_D2_D3.csv, hourly off the dryer controllers
> - dryer_work_orders_2026.xlsx, from Arthur in Maintenance
> - Marquette_COAs_2026.pdf
>
> I'm in budget meetings until Wednesday, so just go with your judgment.
>
> Jacqueline
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
