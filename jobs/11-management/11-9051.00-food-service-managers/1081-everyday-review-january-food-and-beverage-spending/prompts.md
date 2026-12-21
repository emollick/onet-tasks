# Prompts for: Review January food and beverage spending against budget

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
> Occupation: Food Service Managers. Plan, direct, or coordinate activities of an organization or department that serves food and beverages.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Monitor budgets and payroll records, and review financial transactions to ensure that expenditures are authorized and budgeted."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Establish standards for personnel performance and customer service.
> - Keep records required by government agencies regarding sanitation or food subsidies.
> - Estimate food, liquor, wine, and other beverage consumption to anticipate amounts to be purchased or requisitioned.
> - Order and purchase equipment and supplies.
> - Review work procedures and operational problems to determine ways to improve service, performance, or safety.
> - Arrange for equipment maintenance and repairs, and coordinate a variety of services, such as waste removal and pest control.
> - Record the number, type, and cost of items sold to determine which items may be unpopular or less profitable.
> - Plan menus and food utilization, based on anticipated number of guests, nutritional value, palatability, popularity, and costs.
> - Review menus and analyze recipes to determine labor and overhead costs, and assign prices to menu items.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Knoxville, TN. When: February 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Arthur Williams, Ngozi Garcia, Betty Alexander, Ronald Park, Hector Ruiz, Lisa Burke, Jessica Hollis, Jin Howard, Glenda Chavez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Food Service Managers. Plan, direct, or coordinate activities of an organization or department that serves food and beverages.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **SEQUOYAH COVE BOAT CLUB, INC. | CLUB WORK ORDER SYSTEM**
>
> | | |
> |---|---|
> | Work order | WO-2026-0147 |
> | Opened | Wednesday, February 4, 2026, 9:10 AM |
> | Requested by | Betty Alexander, Controller |
> | Assigned to | Ngozi Garcia, Food & Beverage Manager |
> | Copy | Arthur Williams, General Manager |
> | Category | Month-end close, Dept 40 |
> | Due | Tuesday, February 10, 2026, 12:00 noon |
>
> **Subject: January 2026 budget and expenditure review, Food & Beverage**
>
> Ms. Garcia,
>
> January remains open pending your department review under Policy 3.4. Please examine the January expense entries and both January payrolls against the approvals on file and the 2026 budget, and return one Excel workbook (.xlsx) containing:
>
> 1. The January budget statement for Dept 40, by account: budget, general ledger balance, corrections, corrected actual, and variance in dollars and percent, with the written explanations the policy requires.
> 2. The expense entries, each marked as accepted, corrected, or an exception, with the reason for anything not accepted.
> 3. The payroll review, including any pay corrections to be made on the next open payroll.
> 4. The correcting and month-end entries for me to post, with accounts and amounts. Please include the inventory, transfer and staff meal entries.
> 5. The list of exceptions for Mr. Williams to ratify.
>
> The Finance Committee meets on Thursday, February 12. The budget statement and its explanations will go into the committee packet as you submit them, so please write them for members who do not work in the club.
>
> Sales have been agreed to the point-of-sale reports and require no further review. The daily sales file is attached for your explanations.
>
> Respectfully,
>
> Betty Alexander  
> Controller  
> balexander@sequoyahcoveboatclub.org
>
> **Attachments (7):** FB_Budget_2026_Dept40.xlsx; GL_Detail_Dept40_2026-01.xlsx; Approvals_PO_Card_Log_Jan2026.xlsx; Payroll_Dept40_Jan2026.xlsx; Inventory_Transfers_Jan2026.xlsx; Daily_Sales_Jan2026.csv; Policy_3-4_Spending_Authority.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
