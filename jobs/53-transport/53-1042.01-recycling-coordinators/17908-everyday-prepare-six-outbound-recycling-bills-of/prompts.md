# Prompts for: Prepare six outbound recycling bills of lading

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
> Occupation: Recycling Coordinators. Supervise curbside and drop-off recycling programs for municipal governments or private firms.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare bills of lading, statements of shipping records, or customer receipts related to recycling or hazardous material services."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Maintain logs of recycling materials received or shipped to processing companies.
> - Review customer requests for service to determine service needs and deploy appropriate resources to provide service.
> - Identify or investigate new opportunities for materials to be collected and recycled.
> - Assign truck drivers or recycling technicians to routes.
> - Create or manage recycling operations budgets.
> - Coordinate shipments of recycling materials with shipping brokers or processing companies.
> - Schedule movement of recycling materials into and out of storage areas.
> - Coordinate recycling collection schedules to optimize service and efficiency.
> - Develop community or corporate recycling plans and goals to minimize waste and conform to resource constraints.
> - Prepare grant applications to fund recycling programs or program enhancements.
> - Design community solid and hazardous waste management programs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Cheyenne, WY. When: March 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: exacting.
> - Names for anyone who appears: Raymond Carter, Roy Butler, Jeremy Richards, Susan Jensen, Evelyn Weaver, Julie Castro, Terry Hansen, Brenda Sorensen, Reggie Espinoza. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Recycling Coordinators. Supervise curbside and drop-off recycling programs for municipal governments or private firms.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **MEMORANDUM**
>
> **Medicine Bow Grocers Cooperative, Inc.**  
> Transportation Compliance
>
> **To:** Julie Castro, Recycling Coordinator  
> **From:** Susan Jensen, Director, Transportation Compliance  
> **Date:** Monday, March 23, 2026  
> **Re:** Bills of lading for week 13 recycling loads
>
> Six recycling loads leave the Cheyenne dock between Tuesday morning and Friday. Prepare the bill of lading for each one. I need the full set by 3:00 pm today, because the first trailer pulls at 7:00 am tomorrow.
>
> Use form TR-07 and follow SC-14. Number the bills 26-0214 through 26-0219 in the order the loads appear on Evelyn Weaver's schedule. Put a TR-07A packing list behind each bill whose receiver requires one.
>
> Counts and weights come from Reggie Espinoza's tag tally and Terry Hansen's staging sheets. Both were closed out Friday afternoon, and nothing has moved since. Receiver names, addresses and paperwork terms are on the receiver sheets.
>
> I expect the following:
>
> - Every bill ready for signature. The only blanks are the ones SC-14 leaves for the dock.
> - Totals that agree with the tally and the staging sheets to the pound.
> - Complete shipping descriptions on the regulated loads. In February a driver was held four hours at the port of entry over one incomplete line, and I will not have that repeated.
>
> Send me two files:
>
> 1. An Excel workbook with the completed forms, one tab for each bill and one for each packing list, in number order.
> 2. A PDF of the same set, in the same order, one form to a page on letter paper. The dock prints from this file.
>
> I will review the set this afternoon and release it to the dock myself. Do not send drafts or partial sets.
>
> S. Jensen  
> susan.jensen@medbowgrocers.com
>
> **Attached:** outbound_schedule_wk13.xlsx, tag_tally_wk13.xlsx, staging_sheets_SC-21.pdf, receiver_sheets.docx, SC-14_bill_of_lading_procedure.pdf, TR-07_bill_of_lading_form.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
