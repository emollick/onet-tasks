# Prompts for: Schedule the fall materials release shipments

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
> Occupation: First-Line Supervisors of Helpers, Laborers, and Material Movers, Hand. Directly supervise and coordinate the activities of helpers, laborers, or material movers, hand.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Schedule times of shipment and modes of transportation for materials."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Inform designated employees or departments of items loaded or problems encountered.
> - Prepare and maintain work records and reports of information such as employee time and wages, daily receipts, or inspection results.
> - Estimate material, time, and staffing requirements for a given project, based on work orders, job specifications, and experience.
> - Recommend or initiate personnel actions, such as promotions, transfers, or disciplinary measures.
> - Quote prices to customers.
> - Provide assistance in balancing books, tracking, monitoring, or projecting a unit's budget needs, and in developing unit policies and procedures.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Anchorage, AK. When: September 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: harried, written between meetings.
> - Names for anyone who appears: Gloria Smith, Yuki Schultz, Latoya Nichols, Justin Stone, Soo-ah Guerrero, Mei Dubois, Raul Lucas, Bruce Cooper, Nicholas Richardson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: First-Line Supervisors of Helpers, Laborers, and Material Movers, Hand. Directly supervise and coordinate the activities of helpers, laborers, or material movers, hand.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Latoya Nichols <lnichols@tikchikcivil.com>  
> **To:** Raul Lucas, Yard & Shipping <rlucas@shipcreekpipe.com>  
> **Cc:** Soo-ah Guerrero, Inside Sales <sguerrero@shipcreekpipe.com>  
> **Date:** Wed, September 9, 2026, 11:52 AM  
> **Subject:** Release 14 shipping schedule, need it today
>
> Raul,
>
> Between meetings so this is quick. Release 14 is final: 48 lines, six jobs. I need the shipping schedule for all of it so I can get it to my supers tonight.
>
> Soo-ah says the pick status, your dock board, and the barge, air and truck/rail sheets are in the folder with my release list. Her weights and dims are as packed.
>
> How I want it run:
>
> - Cheapest way that makes the on-site date. If it can float, float it.
> - Last barges are leaving, so if it's ready for an earlier boat, put it on the earlier boat.
> - Ship complete by line. Put lines together where it saves money.
> - Early is fine everywhere except Soldotna. Nobody's there before 9/21.
>
> Send me one Excel workbook:
>
> 1. The schedule, in date order, one row per shipment: site, what's on it, pieces and weight, mode, carrier and voyage/flight/truck, the day and slot it loads at your dock (work around what's already on your board), carrier cutoff, departure, when my guys can have it, and the freight cost.
> 2. All 48 release lines, each showing which shipment it's on and when it's available against my on-site date.
>
> If hazmat papers are due somewhere, put the due date on the shipment. Same if something needs to stay warm. If a shipment has no slack, say so on that row.
>
> The supers will print this and tape it up in the job trailer, so it has to read on paper.
>
> Bethel is the hot one. Those clamps can't miss.
>
> Back in meetings till 4.
>
> Latoya
>
> Latoya Nichols  
> Project Manager, Tikchik Civil Constructors  
> 907-555-0126
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
