# Prompts for: Book the week's outbound freight carriers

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
> Occupation: Shipping, Receiving, and Inventory Clerks. Verify and maintain records on incoming and outgoing shipments involving inventory. Duties include verifying and recording incoming merchandise or material and arranging for the transportation of products. May prepare items for shipment.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Contact carrier representatives to make arrangements or to issue instructions for shipping and delivery of materials."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare documents, such as work orders, bills of lading, or shipping orders, to route materials.
> - Record shipment data, such as weight, charges, space availability, damages, or discrepancies, for reporting, accounting, or recordkeeping purposes.
> - Determine shipping methods, routes, or rates for materials to be shipped.
> - Compute amounts, such as space available, shipping, storage, or demurrage charges, using computer or price list.
> - Compare shipping routes or methods to determine which have the least environmental impact.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Birmingham, AL. When: June 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Hassan Cole, Barbara Perez, Monique Robinson, Leticia Thibodeaux, Floyd Lewis, Kathleen Vega, Judith White, Kathryn Hunt, Hannah Gutierrez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Shipping, Receiving, and Inventory Clerks. Verify and maintain records on incoming and outgoing shipments involving inventory. Duties include verifying and recording incoming merchandise or material and arranging for the transportation of products. May prepare items for shipment.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Work Order WO-26-1184**  
> **Queue:** Shipping and Receiving, Birmingham  
> **Opened:** Thursday, June 11, 2026, 8:40 a.m.  
> **Requested by:** Kathleen Vega, Transportation Supervisor  
> **Assigned to:** Floyd Lewis, Shipping Clerk  
> **Due:** Friday, June 12, 2026, 9:00 a.m.  
> **Subject:** Carrier bookings and delivery instructions, week of June 15
>
> Mr. Lewis,
>
> Please prepare the carrier bookings for next week's outbound freight. The release has 14 shipments and one return, RMA-2618. Carriers are assigned and the bills of lading are cut. Nothing has been booked.
>
> Please set the pickup day, time and door for each carrier, and write the messages that book the trucks and give the delivery instructions for every site. There are five carriers and each representative is to receive one message covering all of that carrier's freight for the week. Follow SP-07.
>
> Please return two files:
>
> 1. **Carrier_Messages_Wk25.docx**: the five messages, complete and ready to send, each starting on a new page with its To and Subject lines. Sign them as yourself. I will release them from the shipping mailbox at 9:30 on Friday, ahead of the noon cutoffs.
> 2. **Dock_Calendar_Wk25.xlsx**: Mr. Cole's calendar with every pickup entered on the week grid and on the Pickup List. His crew will load from it. Leave the confirmation numbers blank until the carriers reply.
>
> We are closed on Friday, June 19, so all freight must leave by Thursday, June 18.
>
> Ms. Gutierrez's email of this morning has site changes that came in after the delivery sheets were printed. Ms. Robinson's email has the volume quote for the Greenville shipment.
>
> Attached:
>
> - Outbound_Release_Wk25.xlsx
> - Carrier_Contact_Sheet.xlsx
> - Site_Delivery_Sheets_Wk25.pdf
> - Site_changes_2026-06-11.eml
> - Dogwood_volume_quote_2026-06-10.eml
> - Dock_Calendar_Wk25.xlsx
> - SP-07_Booking_Carriers.docx
>
> Kathleen Vega  
> Transportation Supervisor
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
