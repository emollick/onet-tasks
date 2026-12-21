# Prompts for: Update the June materials tracker and market report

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
> Occupation: Purchasing Agents, Except Wholesale, Retail, and Farm Products. Purchase machinery, equipment, tools, parts, supplies, or services necessary for the operation of an establishment. Purchase raw or semifinished materials for manufacturing. May negotiate contracts.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Monitor changes affecting supply and demand, tracking market conditions, price trends, or futures markets."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Monitor and follow applicable laws and regulations.
> - Purchase the highest quality merchandise at the lowest possible price and in correct amounts.
> - Formulate policies and procedures for bid proposals and procurement of goods and services.
> - Prepare purchase orders, solicit bid proposals, and review requisitions for goods and services.
> - Write and review product specifications, maintaining a working technical knowledge of the goods or services to be purchased.
> - Analyze price proposals, financial reports, and other data and information to determine reasonable prices.
> - Research and evaluate suppliers, based on price, quality, selection, service, support, availability, reliability, production and distribution capabilities, and the supplier's reputation and history.
> - Evaluate and monitor contract performance to ensure compliance with contractual obligations and to determine need for changes.
> - Study sales records and inventory levels of current stock to develop strategic purchasing programs that facilitate employee access to supplies.
> - Maintain and review computerized or manual records of purchased items, costs, deliveries, product performance, and inventories.
> - Monitor shipments to ensure that goods come in on time, and resolve problems related to undelivered goods.
> - Arrange the payment of duty and freight charges.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Tucson, AZ. When: June 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: friendly and a little scattered.
> - Names for anyone who appears: Sophia Sorensen, Piotr Roberts, Selam Thibodeaux, Danielle Okafor, Jason Vandenberg, Judith Gonzales, Douglas McDonald, Gabriel Petrov, Clyde Nunez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Purchasing Agents, Except Wholesale, Retail, and Farm Products. Purchase machinery, equipment, tools, parts, supplies, or services necessary for the operation of an establishment. Purchase raw or semifinished materials for manufacturing. May negotiate contracts.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **MEMO**
>
> **To:** Selam Thibodeaux, Purchasing  
> **From:** Judith Gonzales  
> **cc:** Doug McDonald, Clyde Nunez  
> **Date:** Monday, June 15, 2026  
> **Re:** June materials update (and copper!)
>
> Hi Selam,
>
> It's that time again. Could you do the June materials market update? Same as May: bring the tracker up to date (.xlsx) and write the update for Doug, Clyde and me (Word, about two pages, with the copper chart). Doug and I sit down with quotes Wednesday morning, so end of day Tuesday would be perfect.
>
> I grabbed the usual downloads Friday after close, copper and silver, the futures curve and the producer prices. The newsletter is in there too. The supplier letters are all in one PDF because the scanner was behaving for once.
>
> A few things on my mind, in no order:
>
> - Everybody seems to be raising prices at the same time. For each letter, tell me whether the market backs it up, and yes or no on buying ahead. If yes, how much and what it saves us. Clyde counted Friday and typed it on the Stock tab.
> - What is this June 30 copper business? My brother-in-law says fill the shop with wire now. I remember last July and I'm not so sure. Give me your read, in plain English please.
> - Doug needs to know which rates on his sheet change. Put the new ones on the Quote rates tab as well, effective tomorrow.
> - Clyde would like his floor back. The burnt copper is up to four gaylords. Haul it this week or hang on to it?
>
> Put anything I have to decide near the top, I will be reading this standing up. If something means going past my 60 days, just say so and I'll give you an answer.
>
> Oh, and the swamp cooler guy is coming Thursday, so ignore the banging.
>
> Thanks so much,  
> Judith
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
