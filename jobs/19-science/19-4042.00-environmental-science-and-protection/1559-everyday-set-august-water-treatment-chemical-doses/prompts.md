# Prompts for: Set August water treatment chemical doses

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
> Occupation: Environmental Science and Protection Technicians, Including Health. Perform laboratory and field tests to monitor the environment and investigate sources of pollution, including those that affect health, under the direction of an environmental scientist, engineer, or other specialist. May collect samples of gases, soil, water, and other materials for testing.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Determine amounts and kinds of chemicals to use in destroying harmful organisms or removing impurities from purification systems."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Record test data and prepare reports, summaries, or charts that interpret test results.
> - Maintain files, such as hazardous waste databases, chemical usage data, personnel exposure information, or diagrams showing equipment locations.
> - Make recommendations to control or eliminate unsafe conditions at workplaces or public facilities.
> - Calculate amount of pollutant in samples or compute air pollution or gas flow in industrial processes, using chemical and mathematical formulas.
> - Develop testing procedures.
> - Perform statistical analysis of environmental data.
> - Analyze potential environmental impacts of production process changes, and recommend steps to mitigate negative impacts.
> - Initiate procedures to close down or fine establishments violating environmental or health regulations.
> - Distribute permits, closure plans, or cleanup plans.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Phoenix, AZ. When: July 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: exacting.
> - Names for anyone who appears: Ebony Garza, Olivia Yoshida, Amy Whitfield, Michael Murray, Dylan Carroll, George Simpson, Gary Grant, Lauren Alvarez, Donna Harris. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Environmental Science and Protection Technicians, Including Health. Perform laboratory and field tests to monitor the environment and investigate sources of pollution, including those that affect health, under the direction of an environmental scientist, engineer, or other specialist. May collect samples of gases, soil, water, and other materials for testing.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Olivia Yoshida <olivia.yoshida@palobreawater.com>  
> **To:** Dylan Carroll <dylan.carroll@palobreawater.com>  
> **Cc:** Donna Harris <donna.harris@palobreawater.com>  
> **Date:** Friday, July 31, 2026, 10:12 AM  
> **Subject:** August feed settings and chemical order
>
> Dylan,
>
> I need the August chemical feed settings and the August order for all six sites by the end of today. Gary and Michael change the pumps on Monday, August 3, and Donna has to have the order in to Sonoran Ridge by noon that day.
>
> Send me two things:
>
> 1. An Excel workbook with the dose, product, dilution if any, pump setting and expected August use for every feed point, and the order. I check these line by line, so leave the formulas live and show where each number comes from. Lay out the order by delivery date and site, with containers, prices and charges, so Donna can type the PO straight from it. Show deposits separately.
>
> 2. The feed cards, one per site on our PB-12 form, all in one PDF. Gary and Michael will have the card in front of them and nothing else.
>
> Follow the feed standards, rev. 6. The July readings, site data book, your bench tests, this morning's count and the Sonoran Ridge quote are attached.
>
> If a setting moves by more than 20 percent of what it is now, give the reason in one or two sentences in the workbook. I don't want to find out from a customer why we tripled something. Baseline has complained about taste three times this month, so I expect that one to be right. Quail Wash is still blinding filters, and I want your jar test used.
>
> Leave the "Set by" line on the cards blank for the operators.
>
> Olivia
>
> Olivia Yoshida  
> Operations Manager, Palo Brea Water Operations, LLC  
> Phoenix, AZ
>
> Attachments: Chemical_feed_standards_rev6.docx, Site_data_book_2026.xlsx, July_2026_field_readings.csv, Bench_tests_July_2026.pdf, Chemical_count_2026-07-31.xlsx, Sonoran_Ridge_quote_SR-26-0714.pdf, Form_PB-12_feed_card.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
