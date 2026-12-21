# Prompts for: Compare costs and benefits of canal improvements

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
> Occupation: Water Resource Specialists. Design or implement programs and strategies related to water resource issues such as supply, quality, and regulatory compliance issues.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Conduct cost-benefit studies for watershed improvement projects or water management alternatives."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Perform hydrologic, hydraulic, or water quality modeling.
> - Analyze storm water systems to identify opportunities for water resource improvements.
> - Develop strategies for watershed operations to meet water supply and conservation goals or to ensure regulatory compliance with clean water laws or regulations.
> - Conduct technical studies for water resources on topics such as pollutants and water treatment options.
> - Review or evaluate designs for water detention facilities, storm drains, flood control facilities, or other hydraulic structures.
> - Develop plans to protect watershed health or rehabilitate watersheds.
> - Write proposals, project reports, informational brochures, or other documents on wastewater purification, water supply and demand, or other water resource subjects.
> - Compile and maintain documentation on the health of a body of water.
> - Compile water resource data, using geographic information systems (GIS) or global position systems (GPS) software.
> - Recommend new or revised policies, procedures, or regulations to support water resource or conservation goals.
> - Identify methods for distributing purified wastewater into rivers, streams, or oceans.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Riverside, CA. When: December 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: exacting.
> - Names for anyone who appears: Brenda Rojas, Brian Welch, Victoria Hanson, Maria Gonzales, Sergio Graham, Patricia Freeman, Linh Coleman, Diana Contreras, Michael Edwards. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Water Resource Specialists. Design or implement programs and strategies related to water resource issues such as supply, quality, and regulatory compliance issues.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Brenda Rojas <brojas@hawardenbenchwater.com>  
> **To:** Linh Coleman <lcoleman@hawardenbenchwater.com>  
> **Date:** Monday, December 7, 2026, 7:52 AM  
> **Subject:** Lower Lateral cost-benefit study for the January 12 Board meeting
>
> Linh,
>
> I need the cost-benefit study on the Lower Lateral finished by Friday, December 18. The Board will decide on January 12 whether to reline the canal, pipe Reaches 3 to 5, pipe all of it, or leave it alone. Everything you need is attached.
>
> I want two things from you:
>
> 1. An Excel workbook with the full analysis: all three alternatives against No Project, year by year, with the incremental comparison and the sensitivity runs. Live formulas throughout. Michael Edwards will change the inputs himself and expects the results to move.
> 2. A memo to the Board in Word, over my name, two pages at most. Put the recommendation first, then one table comparing the alternatives, then what could change the answer. Patricia Freeman and the rest of the Board are growers. They know the canal well, but they don't read present value tables.
>
> Follow the Board's evaluation guidelines to the letter. Two directors questioned the method last time and I won't go through that again. The base year is 2026. Use 2021 to 2025 for the water records and the ledger. The ledger export has Upper Lateral work orders in it, and those don't belong in this study.
>
> The guidelines don't ask for this, but Michael will: how far above our base-case path would Cajalco's rate have to run, every year, before piping the rest of the lateral pays for itself? Put that in both documents.
>
> Every number in the memo must match the workbook. Check it before it reaches me.
>
> Brenda
>
> **Attached:**
> - Economic_Evaluation_Guidelines_Res_2024-07.docx
> - Hanson_Tully_Lower_Lateral_Cost_Opinion_2026-10-23.pdf
> - Lower_Lateral_Ponding_Tests_Jan2026.xlsx
> - Water_Records_2021-2025.xlsx
> - Lateral_Maintenance_Ledger_2021-2025.csv
> - Cajalco_MWD_Wholesale_Rates_2027-2029.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
