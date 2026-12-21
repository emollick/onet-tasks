# Prompts for: Run July stock check and buy list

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
> Occupation: Procurement Clerks. Compile information and records to draw up purchase orders for procurement of materials and services.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Determine if inventory quantities are sufficient for needs, ordering more materials when necessary."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Track the status of requisitions, contracts, and orders.
> - Prepare purchase orders and send copies to suppliers and to departments originating requests.
> - Calculate costs of orders, and charge or forward invoices to appropriate accounts.
> - Compare prices, specifications, and delivery dates to determine the best bid among potential suppliers.
> - Approve and pay bills.
> - Maintain knowledge of all organizational and governmental rules affecting purchases, and provide information about these rules to organization staff members and to vendors.
> - Prepare, maintain, and review purchasing files, reports and price lists.
> - Review requisition orders to verify accuracy, terminology, and specifications.
> - Respond to customer and supplier inquiries about order status, changes, or cancellations.
> - Compare suppliers' bills with bids and purchase orders to verify accuracy.
> - Prepare invitation-of-bid forms, and mail forms to supplier firms or distribute forms for public posting.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: New York, NY. When: June 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: brisk.
> - Names for anyone who appears: Ruben Wallace, John Simpson, Alan Burton, Marvin Sims, Bryan Daniels, Christian Cruz, Dennis Rogers, Bobby Novak, Soo-ah Richards. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Procurement Clerks. Compile information and records to draw up purchase orders for procurement of materials and services.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Alan Burton <alan@allenstreetespresso.com>  
> **To:** Soo-ah Richards <soo-ah@allenstreetespresso.com>  
> **Date:** Monday, June 29, 2026, 9:14 AM  
> **Subject:** July stock check and buy list
>
> Soo-ah,
>
> Bobby and Christian finished the count Friday night. Nothing has come in or gone out since. Marvin's PM schedule through July 31 is final. I need to know what we're short of and what to buy.
>
> Run the stock check the usual way, per the stockroom sheet, for June 29 through July 31. Send me one Excel workbook with:
>
> 1. **Stock check.** Every part on the parts list, with the working across the row: available, on order, PM need, repair allowance, projected, min, max, order quantity. I want to be able to follow any number back.
> 2. **Buy list.** Grouped by supplier, with pieces, packs, cost, supplier total and the date it lands. If you had to add something to make a supplier's minimum, mark it.
> 3. **Short visits.** Any booked PM we can't fully supply before the order lands: date, account, part, how many short. Say whether a rush gets it here in time or the visit has to move. Marvin will call the customers from this list.
>
> All the POs go out tomorrow, Tuesday June 30, so figure delivery dates from that. Don't write the POs yet. I'll go through the buy list first.
>
> Bellandi emailed Friday about PO 2221. It's attached. Use his dates, not the ones on the open PO report.
>
> I need it by end of day.
>
> Alan
>
> Attached: stock count, parts list and suppliers, PM schedule, stockroom sheet, open PO lines, repair parts issued March to May, Bellandi email
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
