# Prompts for: Quote air freight for eight overseas shipments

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
> "Estimate freight or postal rates and record shipment costs and weights."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Determine method of shipment and prepare bills of lading, invoices, and other shipping documents.
> - Track delivery progress of shipments.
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
> - Where: Bakersfield, CA. When: October 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: warm.
> - Names for anyone who appears: Peggy Johnston, Teresa Shaw, Samir Richardson, Linda Cox, Adam Turner, Laura Carpenter, Gloria Valdez, William Romero, Richard Mejia. Email addresses use the employer's own invented domain.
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

> **WORK ORDER WO-26-4471**  
> **Queue:** Rate Desk, Air Export  
> **Opened by:** Teresa Shaw, Account Manager  
> **Opened:** Thursday, October 15, 2026, 9:20 am  
> **Needed by:** Friday, October 16, noon  
> **Customer:** Round Mountain Pump & Supply Co. (RMP-027)  
> **Subject:** Air freight quote, eight November stocking shipments
>
> Good morning, and thank you for taking this one!
>
> Richard Mejia at Round Mountain has eight shipments going out to their overseas service centers, all ready for pickup on Monday, November 2. He'd like air freight prices from his door to each arrival airport, with Aberdeen priced both standard and express. His email and packing lists are attached, and William Romero's dock crew has already measured and weighed everything.
>
> Could you please put together:
>
> 1. The quote to Richard on our AX-Q form, saved as a PDF. Please date it Friday the 16th. I'd like to forward it to him as soon as I have it, so it should be ready to send.
> 2. The air export register, with this quote added, as an Excel file. Gloria Valdez in Accounting uses our estimated costs and weights from there.
>
> The current Harbor Gateway rate sheet and Samir's October pricing guide are attached too. Everything goes through Harbor Gateway this time.
>
> Richard raises a separate PO for each service center, so he'll be reading the quote one line at a time. He's a lovely customer and a careful reader, and he really does check the math!
>
> Thanks so much. I appreciate you.
>
> Teresa
>
> **Attachments**
> - Mejia_email_2026-10-14.eml
> - RMP_packing_lists_PL-2611.xlsx
> - HGC_LAX-2610_net_rates.pdf
> - Air_Export_Pricing_Guide_2026-10.pdf
> - Form_AX-Q_Air_Export_Quotation.docx
> - Air_Export_Register_2026Q4.xlsx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
