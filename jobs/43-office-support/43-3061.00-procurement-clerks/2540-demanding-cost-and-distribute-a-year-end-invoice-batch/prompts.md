# Prompts for: Cost and distribute a year-end invoice batch

[Back to the assignment](README.md) · [all prompts of the study](../../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You design work assignments that test how well someone does a real job. You know how work in each occupation is really done: what people are handed, what they hand back, what a seasoned professional notices and a hasty one misses. You build each assignment as a small folder of files, together with a private marking guide that a stranger could use to mark the work fairly.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Procurement Clerks. Compile information and records to draw up purchase orders for procurement of materials and services.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Calculate costs of orders, and charge or forward invoices to appropriate accounts."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Track the status of requisitions, contracts, and orders.
> - Prepare purchase orders and send copies to suppliers and to departments originating requests.
> - Compare prices, specifications, and delivery dates to determine the best bid among potential suppliers.
> - Approve and pay bills.
> - Maintain knowledge of all organizational and governmental rules affecting purchases, and provide information about these rules to organization staff members and to vendors.
> - Determine if inventory quantities are sufficient for needs, ordering more materials when necessary.
> - Prepare, maintain, and review purchasing files, reports and price lists.
> - Review requisition orders to verify accuracy, terminology, and specifications.
> - Respond to customer and supplier inquiries about order status, changes, or cancellations.
> - Compare suppliers' bills with bids and purchase orders to verify accuracy.
> - Prepare invitation-of-bid forms, and mail forms to supplier firms or distribute forms for public posting.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Salt Lake City, UT. When: January 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Alexander Stevens, Willie King, Jeremy Rodriguez, Tyrone Martin, Christine Richardson, Kavita Cooper, Janice Riley, Leticia Castro, Mason Scott. Email addresses use the employer's own invented domain.
> - Invent organization names that sound like real ones in that trade and place.
>
> **What to build**
>
> **assignment/brief.md** is the request, exactly as the worker would receive it, in 150 to 450 words. It says what is wanted, who it is for and what to hand over, with the file type. It reads as if that person typed it. It does not explain the trade to the worker, list marking criteria, hint that anything in the files is wrong, or mention tests, AI or O\*NET.
>
> **assignment/inputs/** holds three to twelve files with everything the worker needs, in the formats this job really uses (.xlsx, .csv, .docx, .pdf, .eml, .txt, .png, .dxf, .json and so on). Make them with scripts. Real documents are specific and a little untidy: reference numbers, dates, odd cases, enough rows or pages to feel like the real thing. Keep the total under 5 MB. If the work needs no source material, supply at least the one document such a request would come with.
>
> **key/guide.json** is the private marking guide, described below.
>
> Put scratch scripts in scratch/. Nothing from key/ or scratch/ may show up in assignment/, including in file properties, comments, hidden sheets or file names.
>
> **How hard**
>
> Aim for the hard end of this job's real work: the assignment that goes to the best person in the office, that would take a professional with ten years in the job one or two full days, and that most good professionals would not get entirely right. A very capable worker has already done hundreds of ordinary assignments like this one without a slip. They tie out totals, spot stale rates and find the rule tucked in an attachment every time, so traps like those prove nothing. You are writing the one that separates very good from the best.
>
> The difficulty has to come from the work itself. Use several of these, whichever this occupation really has:
> - **Scale.** More to take in, with the facts that matter spread across long or numerous files. More to produce: the whole drawing set, score, manuscript, program, model, filing or campaign at full professional size, not a sample of it.
> - **Parts that interact.** A choice in one place changes the right answer in others. The constraints do not all fit, so something has to give, and the worker must find the best trade-off and defend it.
> - **Knowledge the files do not contain.** Standards, methods, usual values, how things behave in practice, what a regulator, court, editor, patient or client will really accept. Rest at least a quarter of the points on this. Leave it out of the files, but use only what is well established, so a marker can be sure of it.
> - **Judgment.** Evidence that points more than one way, where the obvious professional response is wrong or incomplete, and the right call takes weighing.
> - **Craft.** Where the job makes something to be seen, heard, read or run, the finished thing must stand beside the best professional work of its kind.
>
> Build in three to six complications where people who do this job well still go wrong. At least two must need facts from different files, or from a file and expert knowledge, to be put together. Do not hint at them in the brief.
>
> It must still be fair and real. It is something that does happen in this job, one person can do it at a computer, and it is hard because the work is hard, not because the brief is vague, the files are broken or the answer is arbitrary. Apart from the complications, everything must be right. Work out the correct answers with code or careful reasoning, and check that they follow from the files and established professional knowledge alone.
>
> **The marking guide**
>
> key/guide.json has this shape:  
> {  
>   "title": "imperative title of 3 to 8 words, such as 'Reconcile the March operating account'",  
>   "summary": "one sentence, under 30 words, telling a general reader what the worker was asked to do",  
>   "employer": "the organization and place, such as 'Harlan Creek Dental Group, Boise, ID'",  
>   "deliverable": "what is handed over, such as 'Excel workbook and one-page memo'",  
>   "expert_hours": 12,  
>   "criteria": [  
>     {"id": "c1", "points": 12, "kind": "accuracy | judgment | completeness | craft",  
>      "test": "the one thing to check, under 20 words",  
>      "full": "what earns all the points, with the expected values",  
>      "partial": "what earns about half, or 'none' if it is all or nothing"}  
>   ],  
>   "fatal": ["a mistake that makes the work unusable however good the rest is"],  
>   "complications": ["each planted complication, where it is, and how a professional handles it"],  
>   "answers": "the right answers and how they are reached, with the key figures, so a marker need not rework them; also any acceptable alternatives"
> }
>
> - 10 to 14 criteria, whole-number points adding up to exactly 100.
> - Each criterion is one thing a marker can check by opening the work, with the expected value or finding spelled out.
> - At least 65 points go on substance: right answers, sound judgment, complications handled and, for work made to be seen, heard, read or run, how good it really is. At most 15 go on tidy presentation.
> - Give no points just for including a section, following the requested format, or anything else every worker would do.
> - Ask only for what the brief asks for or what a competent professional would take as given.
> - Write it for someone who does not know the trade.
>
> **Before you finish**
>
> Open each input file and read it as the worker would. Read the brief once more and check that someone seeing only the brief and the inputs could earn every point. Check that guide.json parses and its points total 100. Then reply with the single word done.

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

> **Service desk ticket FIN-26-0117**  
> **Queue:** Purchasing, invoice distribution  
> **Requested by:** Kavita Cooper, Controller  
> **Opened:** Tuesday, 13 January 2026  
> **Required by:** Friday, 16 January 2026, 12:00 noon  
> **Subject:** Cost and distribute invoice batch 2512-C for year-end
>
> Please work out the cost of the orders billed in batch 2512-C and distribute the invoices to the correct funds and accounts. The batch holds 35 vouchers, 2512-401 to 2512-435. It is the last batch of fiscal year 2025 and will be loaded on Friday afternoon.
>
> Please deliver two files.
>
> 1. **An Excel workbook**, built on the attached distribution template, with these tabs completed:
>    - **Distribution.** Every voucher, coded line by line and ready to load.
>    - **Order costs.** The full cost of each item or unit where the cost decides the coding or is drawn from more than one voucher.
>    - **Award position.** Each award and gift fund before and after the batch, with F&A.
>    - **Journal.** Any change you propose to earlier postings. Please do not net such changes into the invoice lines.
>    - **Forward.** Any invoice that should go elsewhere.
>
> 2. **A Word memorandum to me**, two pages at most. State what I need to approve or settle before the batch is loaded. Where your coding differs from what a requester asked for, give the amount and the reason. I will send the memorandum on to Dr. Richardson, Mr. King and Mr. Martin, so please write it so that they can follow it.
>
> The batch folder contains:
>
> - the invoices as received
> - the purchase order register extract and the receiving log
> - the award data sheets, with the rate agreement extract
> - the 2025 fund ledger, with balances, accounts and funds
> - the December flight log and the workshop work orders
> - procedure FP-12
> - messages from Dr. Richardson, Mr. King and Mr. Martin
> - the distribution template
>
> Approval, payment and matching of these invoices to their orders have been completed separately and are not part of this request. Please make your own decision on each item from the records supplied, as I will be in the audit planning sessions until Friday.
>
> Thank you.
>
> Kavita Cooper  
> Controller  
> Bonneville Institute for Snow and Water Research
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
