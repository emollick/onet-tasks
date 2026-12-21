# Prompts for: Select biodegradable net and thread for blankets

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
> Occupation: Supply Chain Managers. Direct or coordinate production, purchasing, warehousing, distribution, or financial forecasting services or activities to limit costs and improve accuracy, customer service, or safety. Examine existing procedures or opportunities for streamlining activities to meet product distribution needs. Direct the movement, storage, or processing of inventory.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Locate or select biodegradable, non-toxic, or other environmentally friendly raw materials for manufacturing processes."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Determine appropriate equipment and staffing levels to load, unload, move, or store materials.
> - Select transportation routes to maximize economy by combining shipments or consolidating warehousing and distribution.
> - Define performance metrics for measurement, comparison, or evaluation of supply chain factors, such as product cost or quality.
> - Develop procedures for coordination of supply chain management with other functional areas, such as sales, marketing, finance, production, or quality assurance.
> - Analyze inventories to determine how to increase inventory turns, reduce waste, or optimize customer service.
> - Analyze information about supplier performance or procurement program success.
> - Monitor suppliers' activities to assess performance in meeting quality or delivery requirements.
> - Monitor forecasts and quotas to identify changes and predict effects on supply chain activities.
> - Develop or implement procedures or systems to evaluate or select suppliers.
> - Document physical supply chain processes, such as workflows, cycle times, position responsibilities, or system flows.
> - Diagram supply chain models to help facilitate discussions with customers.
> - Evaluate and select information or other technology solutions to improve tracking and reporting of materials or products distribution, storage, or inventory.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Grand Junction, CO. When: December 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: plain and specific.
> - Names for anyone who appears: Caleb Collins, Shirley Burke, Reggie Williams, Lorraine Mason, Silvia Sandoval, Daniel Willis, Dmitri Morgan, Margaret Brown, Charles Hart. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Supply Chain Managers. Direct or coordinate production, purchasing, warehousing, distribution, or financial forecasting services or activities to limit costs and improve accuracy, customer service, or safety. Examine existing procedures or opportunities for streamlining activities to meet product distribution needs. Direct the movement, storage, or processing of inventory.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Shirley Burke, Director of Supply Chain  
> **To:** Daniel Willis, Supply Chain Manager  
> **Date:** Friday, December 11, 2026, 8:12 AM  
> **Subject:** FW: BioNet net and thread, need a pick for the 17th
>
> Daniel,
>
> Please take this one. Quotes, supplier sheets and lab results are all in. I need two things by end of day Tuesday the 15th:
>
> 1. The PUR-22 form, filled in (Word). It goes to the Sourcing Committee on Thursday the 17th. Leave the approval block blank.
> 2. The comparison workbook behind it (Excel). Check every quoted item against RMS-114, and show landed cost to Grand Junction per MSF of net or per 1,000 yd of thread, and per blanket roll.
>
> Pick a primary and a backup for both net and thread. The lowest landed cost that meets every line of RMS-114 is the primary. If the committee approves, POs go out Friday, December 18, so size the first orders and show how we cover the March builds.
>
> Shirley
>
> ---------- Forwarded message ----------  
> **From:** Margaret Brown, Product Manager, BioNet <mbrown@plateaucreekrp.com>  
> **To:** Shirley Burke <sburke@plateaucreekrp.com>  
> **Date:** Thursday, December 10, 2026, 3:47 PM  
> **Subject:** BioNet net and thread, need a pick for the 17th
>
> Shirley,
>
> BioNet replaces our plastic net and polyester thread with materials that break down in soil and don't trap snakes. BLM offices and two county road departments have it in their spring reseeding specs, so the first build on March 1 can't move.
>
> My price list works if net and thread together average \$19.00 or less per SB-20 roll over 2027. The other blankets have more room, so I set no target for them.
>
> I'll be asked what is in the net and thread and how we know it is safe to leave by a creek. Please make sure the form answers that.
>
> Margaret
>
> **Attachments:** RMS-114 specification, RFQ-26-118 quotes, supplier documents, lab results, BioNet 2027 build plan and BOM, PUR-22 blank form
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
