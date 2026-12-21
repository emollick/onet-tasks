# Prompts for: Bring the cargo register up to date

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
> Occupation: Freight Forwarders. Research rates, routings, or modes of transport for shipment of products. Maintain awareness of regulations affecting the international movement of cargo. Make arrangements for additional services, such as storage or inland transportation.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Keep records of goods dispatched or received."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Arrange for special transport of sensitive cargoes, such as livestock, food, or medical supplies.
> - Arrange for applicable duties, taxes, or paperwork for customs clearance.
> - Inform clients of factors such as shipping options, timelines, transfers, or regulations affecting shipments.
> - Prepare shipping documentation, such as bills of lading, packing lists, dock receipts, or certificates of origin.
> - Complete customs paperwork.
> - Prepare invoices or cost quotations for freight transportation.
> - Select shipment routes, based on nature of goods shipped, transit times, or security needs.
> - Calculate weight, volume, or cost of goods to be moved.
> - Arrange delivery or storage of goods at destinations.
> - Arrange for transport, using a variety of modes, such as rail, short sea shipping, air, or roadways, to minimize carbon emissions or other environmental impacts.
> - Determine efficient and cost-effective methods of moving goods from one location to another.
> - Pay or arrange for payment of freight or insurance fees or other charges.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Cleveland, OH. When: March 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: plain and specific.
> - Names for anyone who appears: Evelyn McDonald, Vernon Boyd, Aisha Burns, Vikram Pruitt, Yasmin Thibodeaux, Hassan Li, Leilani Cooper, Madison Mendoza, Ingrid Daniels. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Freight Forwarders. Research rates, routings, or modes of transport for shipment of products. Maintain awareness of regulations affecting the international movement of cargo. Make arrangements for additional services, such as storage or inland transportation.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Evelyn McDonald <emcdonald@oldrivermarine.com>  
> **To:** Vikram Pruitt <vpruitt@oldrivermarine.com>  
> **Date:** Monday, March 16, 2026, 8:12 AM  
> **Subject:** FW: Dock paperwork, March 2 to 13
>
> Vikram,
>
> Hassan's paperwork for the last two weeks is below. Please bring the cargo register up to close of business Friday, March 13. It was last posted through February 27.
>
> - Received, Dispatched and OS&D carry on from the last row.
> - On Hand and Count Check get replaced with the March 13 versions, same layout as now.
> - Posting Notes has how we do it, if you need to look something up.
>
> I send the On Hand tab to Lorain & Superior and to Conneaut Transit on Tuesday morning so their people can plan fit-out. Keep each fleet on its own page, and make sure it prints clean.
>
> If the count and the book don't agree on something, put it in Count Check with what you think happened. Hassan will recount from that.
>
> Send me back the one Excel workbook, saved as ORMF_Cargo_Register_2026-03-13.xlsx.
>
> Thanks,  
> Evelyn
>
> ---------- Forwarded message ----------  
> **From:** Hassan Li <hli@oldrivermarine.com>  
> **To:** Evelyn McDonald <emcdonald@oldrivermarine.com>  
> **Date:** Friday, March 13, 2026, 5:52 PM  
> **Subject:** Dock paperwork, March 2 to 13
>
> Evelyn,
>
> Scans for the two weeks:
>
> - Warehouse receipts 0073 to 0099
> - Delivery tickets 035 to 049
> - Tonight's floor count, done after the last truck
> - The PO list from both fleets, current as of today
>
> Ticket 049 is loaded on Truck 2 for Erie. Vernon leaves with it Monday morning, so it isn't signed yet. We counted those cartons on the truck.
>
> Hassan
>
> **Attachments:** ORMF_Cargo_Register_2026.xlsx, Warehouse_Receipts_0073-0099.pdf, Delivery_Tickets_035-049.pdf, Floor_Count_2026-03-13.xlsx, Fleet_PO_List_2026-03-13.csv
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
