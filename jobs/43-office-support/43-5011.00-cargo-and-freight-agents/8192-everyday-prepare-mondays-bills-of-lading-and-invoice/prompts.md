# Prompts for: Prepare Monday's bills of lading and invoice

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
> Occupation: Cargo and Freight Agents. Expedite and route movement of incoming and outgoing cargo and freight shipments in airline, train, and trucking terminals and shipping docks. Take orders from customers and arrange pickup of freight and cargo for delivery to loading platform. Prepare and examine bills of lading to determine shipping charges and tariffs.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Determine method of shipment and prepare bills of lading, invoices, and other shipping documents."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Track delivery progress of shipments.
> - Estimate freight or postal rates and record shipment costs and weights.
> - Keep records of all goods shipped, received, and stored.
> - Notify consignees, passengers, or customers of freight or baggage arrival and arrange for delivery.
> - Prepare manifests showing numbers of airplane passengers and baggage, mail, and freight weights, transmitting data to destinations.
> - Arrange insurance coverage for goods.
> - Check import or export documentation to determine cargo contents and use tariff coding system to classify goods according to fee or tariff group.
> - Contact vendors or claims adjustment departments to resolve shipment problems or contact service depots to arrange for repairs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Columbia, SC. When: December 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: friendly and a little scattered.
> - Names for anyone who appears: Peggy Diaz, Michelle Jones, Benjamin Garza, Daniel Gonzalez, Jack Esposito, Dakota Hollis, Ebony Drummond, Tyler Shaw, Marvin Smith. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Cargo and Freight Agents. Expedite and route movement of incoming and outgoing cargo and freight shipments in airline, train, and trucking terminals and shipping docks. Take orders from customers and arrange pickup of freight and cargo for delivery to loading platform. Prepare and examine bills of lading to determine shipping charges and tariffs.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Ticket TRF-20931** | Queue: Traffic Desk | Priority: Normal  
> **Opened:** Fri 12/11/2026, 1:42 PM  
> **From:** Michelle Jones, Shipping Supervisor, Columbia DC  
> **Assigned to:** Dakota Hollis  
> **Needed by:** Mon 12/14/2026, 7:00 AM  
> **Subject:** Monday's outbound: ship methods and paperwork
>
> Hi Dakota,
>
> Happy Friday! Monday's release is out, 8 orders, and everything on it is picked and staged. Could you work out how each one ships and get the paperwork ready so the dock can start handing it to drivers Monday morning?
>
> What I need back:
>
> 1. The bills of lading, filled in on our Form 210, all in one PDF in BOL number order. One copy of each is fine, the dock runs the extras.
> 2. The commercial invoice for the Norwell order (that's the one going to Canada), on Form 316, as a PDF.
> 3. The ship method sheet, in Excel, one row per shipment. Marvin likes this one on the wall by the dock doors, so please make sure it prints on one page.
>
> Next open number in the BOL log is 604418. Date everything 12/14.
>
> Oh, and Merridale sent their routing for the Lakeland load yesterday, so that e-mail is attached. And the Dallas hospital order is a real rush. Tyler promised them Wednesday, and I've already okayed the extra cost, so don't worry about that part.
>
> The routing guide is the current one (Rev. 14). Everything on the staging report has been checked against the floor, so those counts and dims are good to use.
>
> Thank you!! I owe you a coffee.
>
> Michelle
>
> **Attachments:**
> - Order_Release_2026-12-14.xlsx
> - Staging_Report_2026-12-14.csv
> - Item_Shipping_Data.xlsx
> - Outbound_Routing_Guide_Rev14.pdf
> - RE_Merridale_load_MLD-338106.eml
> - Form_210_Bill_of_Lading.docx
> - Form_316_Commercial_Invoice.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
