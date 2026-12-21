# Prompts for: Source parts for a 40-board pilot build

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
> Occupation: Electrical and Electronic Engineering Technologists and Technicians. Apply electrical and electronic theory and related knowledge, usually under the direction of engineering staff, to design, build, repair, adjust, and modify electrical components, circuitry, controls, and machinery for subsequent evaluation and use by engineering staff in making engineering design decisions.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Research equipment or component needs, sources, competitive prices, delivery times, or ongoing operational costs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review electrical engineering plans to ensure adherence to design specifications and compliance with applicable electrical codes and standards.
> - Maintain system logs or manuals to document testing or operation of equipment.
> - Compile and maintain records documenting engineering schematics, installed equipment, installation or operational problems, resources used, repairs, or corrective action performed.
> - Calculate design specifications or cost, material, and resource estimates, and prepare project schedules and budgets.
> - Select electronics equipment, components, or systems to meet functional specifications.
> - Review existing electrical engineering criteria to identify necessary revisions, deletions, or amendments to outdated material.
> - Produce electronics drawings or other graphics representing industrial control, instrumentation, sensors, or analog or digital telecommunications networks, using computer-aided design (CAD) software.
> - Design or modify engineering schematics for electrical transmission and distribution systems or for electrical installation in residential, commercial, or industrial buildings, using computer-aided design (CAD) software.
> - Review, develop, or prepare maintenance standards.
> - Interpret test information to resolve design-related problems.
> - Conduct statistical studies to analyze or compare production costs for sustainable or nonsustainable designs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Scranton, PA. When: January 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: harried, written between meetings.
> - Names for anyone who appears: Brian Graham, Winona Stone, Patrick Hill, Bonnie Perez, Terry Alvarado, Emma Taylor, Scott Lawrence, Madison Day, Logan Hernandez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Electrical and Electronic Engineering Technologists and Technicians. Apply electrical and electronic theory and related knowledge, usually under the direction of engineering staff, to design, build, repair, adjust, and modify electrical components, circuitry, controls, and machinery for subsequent evaluation and use by engineering staff in making engineering design decisions.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Winona Stone <wstone@stourbridgesignal.com>  
> **To:** Logan Hernandez <lhernandez@stourbridgesignal.com>  
> **Date:** Wednesday, January 21, 2026, 10:52 AM  
> **Subject:** FW: XLD-4 pilot parts
>
> Logan, between meetings so quick. Patrick's pilot is yours to source. Emma pulled price and availability from our three distributors yesterday and Terry ran the crib list. Everything's attached. Follow WI-014.
>
> I need one Excel workbook: the sourced BOM on the first sheet, then a filled-in PUR-208 for each distributor on its own tab. Put the total, cost per board and anything Patrick has to know at the top of the BOM sheet, short. He'll read that and nothing else.
>
> Friday noon please. Emma releases POs Monday the 26th.
>
> Winona
>
> ---
>
> **From:** Patrick Hill  
> **Sent:** Wednesday, January 21, 2026, 9:37 AM  
> **To:** Winona Stone  
> **Cc:** Emma Taylor; Bonnie Perez  
> **Subject:** XLD-4 pilot parts
>
> Winona,
>
> Rev C of the lamp driver (8140-0226) is released and we're building 40 for the Carbondale crossing trial. SMT line is booked for Wednesday, Feb 18, so I need everything on the dock by Friday, Feb 13 to kit it. Bare boards are already on order.
>
> What I need back:
>
> - what we buy, from whom, at what price, and when it lands
> - anything that won't make the 13th, and what that does to the build
> - any part with a factory lead time over 20 weeks, or going away. Bonnie has the 300-piece production release penciled in for July and I don't want to find out in June.
>
> Bonnie has \$3,500 in the pilot budget for purchased parts, freight included, not counting the bare boards. Tell me if we're over. Charge number is 26-1107.
>
> Thanks,  
> Patrick
>
> **Attachments:** 8140-0226_RevC_BOM.xlsx, Harbeck_BOMtool_export_20260120.xlsx, Lehigh_Quote_LQ-60417.pdf, Norvane_PA_8140-0226_20260120.csv, EngLab_crib_onhand_20260120.csv, ENG-WI-014_RevF_Sourcing.docx, PUR-208_requisition_form.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
