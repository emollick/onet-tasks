# Prompts for: Classify 36 new foodservice items for import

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
> Occupation: Customs Brokers. Prepare customs documentation and ensure that shipments meet all applicable laws to facilitate the import and export of goods. Determine and track duties and taxes payable and process payments on behalf of client. Sign documents under a power of attorney. Represent clients in meetings with customs officials and apply for duty refunds and tariff reclassifications. Coordinate transportation and storage of imported goods.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Classify goods according to tariff coding system."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Pay, or arrange for payment of, taxes and duties on shipments.
> - Prepare and process import and export documentation according to customs regulations, laws, or procedures.
> - Calculate duty and tariff payments owed on shipments.
> - Obtain line releases for frequent shippers of low-risk commodities, high-volume entries, or multiple-container loads.
> - Request or compile necessary import documentation, such as customs invoices, certificates of origin, and cargo-control documents.
> - Sign documents on behalf of clients, using powers of attorney.
> - Post bonds for the products being imported or assist clients in obtaining bonds.
> - Prepare papers for shippers to appeal duty charges.
> - Quote duty and tax rates on goods to be imported, based on federal tariffs and excise taxes.
> - Inform importers and exporters of steps to reduce duties and taxes.
> - Arrange for transportation, warehousing, or product distribution of imported or exported products.
> - Apply for tariff concessions or for duty drawbacks and other refunds.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: New York, NY. When: January 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: formal.
> - Names for anyone who appears: Linda Olson, Bonnie Tran, Minh Lewis, Lori Anderson, Yasmin Cunningham, Kavita Ross, Michael Jackson, Jesse Tucker, Ryan Powell. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Customs Brokers. Prepare customs documentation and ensure that shipments meet all applicable laws to facilitate the import and export of goods. Determine and track duties and taxes payable and process payments on behalf of client. Sign documents under a power of attorney. Represent clients in meetings with customs officials and apply for duty refunds and tariff reclassifications. Coordinate transportation and storage of imported goods.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Lori Anderson, Director of Trade Compliance <lori.anderson@dunmorekessler.com>  
> **To:** Jesse Tucker, Licensed Customs Broker <jesse.tucker@dunmorekessler.com>  
> **Cc:** Minh Lewis, Entry Operations; Ryan Powell, Item Master Data  
> **Date:** Tuesday, January 20, 2026, 9:05 AM  
> **Subject:** SP26-01: tariff classification of 36 new items
>
> Jesse,
>
> Please classify the 36 new import items in batch SP26-01 under the 2026 HTSUS. The first containers reach New York on February 12, and the items cannot be released for entry until the subheadings are in the item master.
>
> Please complete the classification record (Form TC-04A) for all 36 lines: the eight-digit subheading, the General Rules applied, the facts you relied on, and your reason, including the nearest alternative you rejected. The second tab has three lines from last fall that show the level of detail I expect. Standard TC-04 governs the form.
>
> You have the following:
>
> - the new item list, with channel, FOB cost and unit of measure
> - the vendor specification sheets
> - Kavita Ross's note of January 16, which answers the open specification points
> - our working extract of the 2026 tariff for these product families
> - Standard TC-04 and the blank form
>
> Duty rates, Chapter 99 and antidumping review are not part of this request. Minh's group will take those up once your classifications are final.
>
> Kindly return the completed Excel workbook to me by noon on Thursday, January 22. I will carry out the second review that afternoon, and Ryan will load the subheadings on Friday from the same file.
>
> Thank you.
>
> Lori Anderson  
> Director of Trade Compliance  
> Dunmore Kessler Foodservice Supply, Inc.  
> New York, NY
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
