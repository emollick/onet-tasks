# Prompts for: Classify two weeks of dry milk lots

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
> Occupation: Food Science Technicians. Work with food scientists or technologists to perform standardized qualitative and quantitative tests to determine physical or chemical properties of food or beverage products. Includes technicians who assist in research and development of production technology, quality control, packaging, processing, and use of foods.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Analyze test results to classify products or compare results with standard tables."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Maintain records of testing results or other documents as required by state or other governing agencies.
> - Record or compile test results or prepare graphs, charts, or reports.
> - Compute moisture or salt content, percentages of ingredients, formulas, or other product factors, using mathematical and chemical procedures.
> - Order supplies needed to maintain inventories in laboratories or in storage facilities of food or beverage processing plants.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Salina, KS. When: February 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: harried, written between meetings.
> - Names for anyone who appears: Ryan George, Ruth Haddad, Floyd Gardner, Margaret Reid, Abigail Armstrong, Clyde Hart, Scott Simmons, Robert Hansen, Jacqueline Salazar. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Food Science Technicians. Work with food scientists or technologists to perform standardized qualitative and quantitative tests to determine physical or chemical properties of food or beverage products. Includes technicians who assist in research and development of production technology, quality control, packaging, processing, and use of foods.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Work Order QA-26-0317**  
> **Iron Mound Dairy Ingredients, Inc., Salina Plant**
>
> | | |
> |---|---|
> | Opened | Wed 02/18/2026, 10:52 AM |
> | Requested by | Margaret Reid, QA Manager (mreid@ironmounddairy.com) |
> | Assigned to | QA Lab, food science technician |
> | Copies to | Clyde Hart, Customer Service; Robert Hansen, Warehouse |
> | Priority | High |
> | Due | Thu 02/19/2026, noon |
>
> **Subject: Grade and heat class, NFDM lots 02/02 to 02/14, and match to open orders**
>
> Between meetings so this is quick. Lab results are in on all 37 NFDM lots from 2/2 through 2/14 except Salmonella on the last day's lots. Floyd's powder grading is done too. I need every lot classified: heat class, grade, status, product code, and whether it gets retagged. Go by QA-214. It was a rough two weeks on the dryer so don't assume they came out the way they were run.
>
> Then match them to the five open orders Clyde pulled this morning. First truck is Friday. If an order comes up short, put it on the sheet so Clyde can call the customer before they call us.
>
> Fill in the blank QF-214 workbook, both tabs, and send it back as .xlsx. Robert retags and stages from it and Clyde books trucks from it, so it has to be usable as is. No write-up needed.
>
> Attached:
> - LIMS export (csv)
> - Powder grading bench sheet, QF-209
> - WPNI table, curve 26-01
> - QA-214 rev 6
> - Open orders and customer specs
> - QF-214 blank, lots and locations already filled in
>
> Not on the sheets: nothing older than 2/2 is available, it's all shipped or spoken for.
>
> Margaret
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
