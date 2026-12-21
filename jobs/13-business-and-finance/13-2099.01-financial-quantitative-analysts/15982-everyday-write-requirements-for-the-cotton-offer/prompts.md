# Prompts for: Write requirements for the cotton offer sheet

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
> Occupation: Financial Quantitative Analysts. Develop quantitative techniques to inform securities investing, equities investing, pricing, or valuation of financial instruments. Develop mathematical or statistical models for risk management, asset optimization, pricing, or relative value analysis.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare requirements documentation for use by software developers."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Apply mathematical or statistical techniques to address practical issues in finance, such as derivative valuation, securities trading, risk management, or financial market regulation.
> - Research or develop analytical tools to address issues such as portfolio construction or optimization, performance measurement, attribution, profit and loss measurement, or pricing models.
> - Interpret results of financial analysis procedures.
> - Develop core analytical capabilities or model libraries, using advanced statistical, quantitative, or econometric techniques.
> - Define or recommend model specifications or data collection methods.
> - Produce written summary reports of financial research results.
> - Maintain or modify all financial analytic models in use.
> - Provide application or analytical support to researchers or traders on issues such as valuations or data.
> - Devise or apply independent models or tools to help verify results of analytical systems.
> - Collaborate in the development or testing of new analytical software to ensure compliance with user requirements, specifications, or scope.
> - Research new financial products or analytics to determine their usefulness.
> - Identify, track, or maintain metrics for trading system operations.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Lubbock, TX. When: July 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: brisk.
> - Names for anyone who appears: Bryan Hunt, Paul Spencer, Abigail Morrison, Peter Bradley, Julia Kelley, Wei Peterson, Luz Yang, Anthony Rojas, Joyce Jordan. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Financial Quantitative Analysts. Develop quantitative techniques to inform securities investing, equities investing, pricing, or valuation of financial instruments. Develop mathematical or statistical models for risk management, asset optimization, pricing, or relative value analysis.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Bryan Hunt <bhunt@yhcotton.coop>  
> **To:** Luz Yang <lyang@yhcotton.coop>  
> **Date:** Thursday, July 16, 2026, 2:12 PM  
> **Subject:** FW: Price Floor offer sheet - need requirements before we can start
>
> Luz,
>
> This one's yours. Write the requirements document for the offer sheet build, in Word, on IT's template. With it, an Excel workbook of acceptance tests: the full July 16 sheet, all five regions, worked under the new rules, plus the boundary and failure cases.
>
> Paul's workbook is how we do it now. Tuesday's session notes are how we want it. Where they differ, the notes win. Two items are parked at the end of the notes; carry them as open.
>
> I need both by noon Wednesday, July 22. Peter, Anthony and I sign off, then his team builds.
>
> Bryan
>
> ---------- Forwarded message ----------  
> **From:** Peter Bradley <pbradley@yhcotton.coop>  
> **To:** Bryan Hunt  
> **Cc:** Abigail Morrison  
> **Date:** Thursday, July 16, 2026, 11:24 AM
>
> Bryan,
>
> The sprint starts July 27. Neither of my developers has worked with options, and they shouldn't have to dig formulas out of a spreadsheet. Before then I need a document that tells us:
>
> - what to read from each file and table, in what units, and what to do when it's missing or wrong
> - the calculation, step by step, with the rounding
> - what gets written to PFC_OFFER, and who can do what
> - tests with inputs and expected numbers we can automate
>
> We'll build from that document and nothing else.
>
> Attached:
>
> - PFC_Offer_Sheet_v3.2.xlsx (Paul's, as of this morning)
> - Session_notes_2026-07-14.docx
> - IT-T07_SRS_template.docx
> - Vendor_file_layout_rev4.1.pdf
> - CTSETL_20260715_F.csv and TSOFR_20260715.csv (last night's settlements and the matching rates)
> - GCS_tables_20260716.xlsx
> - Price_Floor_Contract_terms_2026.pdf
>
> Peter
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
