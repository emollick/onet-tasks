# Prompts for: Write up customer's bagging controller change requests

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
> Occupation: Sales Representatives, Wholesale and Manufacturing, Technical and Scientific Products. Sell goods for wholesalers or manufacturers where technical or scientific knowledge is required in such areas as biology, engineering, chemistry, and electronics, normally obtained from at least 2 years of postsecondary education.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Provide feedback to product design teams so that products can be tailored to clients' needs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare and submit sales contracts for orders.
> - Maintain customer records, using automated systems.
> - Quote prices, credit terms, or other bid specifications.
> - Compute customer's installation or production costs and estimate savings from new services, products, or equipment.
> - Prepare sales presentations or proposals to explain product specifications or applications.
> - Complete expense reports, sales reports, or other paperwork.
> - Verify that delivery schedules meet project deadlines.
> - Inform customers of estimated delivery schedules, service contracts, warranties, or other information pertaining to purchased products.
> - Study documentation or other information for new scientific or technical products.
> - Arrange for installation and testing of products or machinery.
> - Verify accuracy of materials lists.
> - Verify customer credit ratings.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Spokane, WA. When: August 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: harried, written between meetings.
> - Names for anyone who appears: Bruce Ivanova, Emma Griffin, Dylan Harper, Regina Martin, Evelyn Lynch, Peter Snyder, Jordan Abernathy, Charles Rios, Opal Jackson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Sales Representatives, Wholesale and Manufacturing, Technical and Scientific Products. Sell goods for wholesalers or manufacturers where technical or scientific knowledge is required in such areas as biology, engineering, chemistry, and electronics, normally obtained from at least 2 years of postsecondary education.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Regina Martin, Operations Manager, Steptoe Ridge Pulse & Seed  
> **To:** Charles Rios, Latah Creek Scale & Controls, Spokane <charles.rios@latahcreekscale.com>  
> **Date:** Monday, August 17, 2026, 11:52 AM  
> **Subject:** LC-420 trial: what we need changed
>
> Charles,
>
> Two minutes before my next meeting so this is quick.
>
> The LC-420 demo is off Bagger 2 and the crew wants to keep it, but not as is. You said your design people look at customer requests Thursday the 20th and want them on your PMR form. Please fill that in for us from what's attached and send it back as a Word file. I'll read it Wednesday night to make sure you've got us right, then it goes to Peter Snyder and his group.
>
> Attached:
> - Bagger2_LC-420_trial_log.csv: every bag, June 22 to July 17. TEST is test weights, ABORT is a bag we stopped
> - LC-420_trial_notes.docx: Opal and Evelyn's notes, some of Dylan's
> - Bagger_1-2_requirements.xlsx: our weight limits, SKUs, I/O and PLC tags
> - SRP-E-104_bagging_room_plan.pdf: the room
> - LC-420_data_sheet_DS-420F.pdf and PMR_form_ENG-07_blank.docx: yours, the ones you sent me
>
> What we can't live without: it has to be legal in that room, hold our weights, talk to the PLC without that gateway, and run in January. The rest we'd really like, but I won't hold up an order for it. If something is already on your options list or is just us not setting it up right, say so. I don't want to wait on engineers for a thing you already sell.
>
> We're looking at two, one each for Baggers 1 and 2. The line is down the week of November 9 and that's when they'd go in. Maybe a third next year if these work out.
>
> I'd rather have real numbers in there than "customer says it runs heavy." Dylan says the log has it all.
>
> Running,  
> Regina
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
