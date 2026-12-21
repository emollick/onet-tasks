# Prompts for: Review business park rents against market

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
> Occupation: Property, Real Estate, and Community Association Managers. Plan, direct, or coordinate the selling, buying, leasing, or governance activities of commercial, industrial, or residential real estate properties. Includes managers of homeowner and condominium associations, rented or leased housing units, buildings, or land (including rights-of-way).
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Review rents to ensure that they are in line with rental markets."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare detailed budgets and financial reports for properties.
> - Solicit and analyze bids from contractors for repairs, renovations, and maintenance.
> - Prepare and administer contracts for provision of property services, such as cleaning, maintenance, and security services.
> - Purchase building and maintenance supplies, equipment, or furniture.
> - Maintain records of sales, rental or usage activity, special permits issued, maintenance and operating costs, or property availability.
> - Determine and certify the eligibility of prospective tenants, following government regulations.
> - Analyze information on property values, taxes, zoning, population growth, and traffic volume and patterns to determine if properties should be acquired.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Omaha, NE. When: June 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: exacting.
> - Names for anyone who appears: Gloria Alexander, Betty Fox, Rebecca Schmidt, Virginia Rogers, Fatima Fernandez, Oscar Reid, Carmen Gardner, Kathryn Perkins, Terrence Aguilar. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Property, Real Estate, and Community Association Managers. Plan, direct, or coordinate the selling, buying, leasing, or governance activities of commercial, industrial, or residential real estate properties. Includes managers of homeowner and condominium associations, rented or leased housing units, buildings, or land (including rights-of-way).
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Virginia Rogers, Managing Member, Millard Junction Partners, LLC  
> **To:** Gloria Alexander, Senior Property Manager, Papio Ridge Commercial Real Estate (galexander@papioridgecre.com)  
> **Date:** Thursday, June 4, 2026  
> **Subject:** 2026 annual rent review, Millard Junction Business Park
>
> Gloria,
>
> The annual rent review for Millard Junction is due under Exhibit D of our management agreement. Oscar prepared last year's. This will be your first, so I am attaching everything I have, including what Betty, Terrence and Kathryn sent me this week, so that we work from the same copies.
>
> Please send me:
>
> 1. The review workbook (Excel), with working formulas. I will trace the numbers back to the leases in Terrence's survey, so show every comparable, every adjustment, and the reason for anything you left out. I want all 26 suites tested against market, a proposed rent for each of the nine tenancies covered by D-8, and asking rents for 107 and 304.
> 2. The letter to me (Word or PDF), two pages at most. I will hand it to Carmen Gardner and Rebecca Schmidt, who will not open the workbook. They need to know which rents are out of line, what you propose to charge, what that adds per year, and what we have to do by which date.
>
> For the amount added per year, compare your proposed first-year rent with the net rent in effect when each lease ends. Keep the two vacant suites out of that total and show them separately.
>
> Tri-River in 205 is paying more than its neighbors and knows it. Tell me plainly what you would offer and how low you would go.
>
> Last year's adjustment factors stand unless you show me a reason to change one.
>
> I need both by the end of the day on Wednesday, June 17. The partners meet on June 23.
>
> Virginia Rogers
>
> Attachments:
> - Exhibit_D_Annual_Rent_Review.docx
> - MJBP_2025_Rent_Review_Letter.pdf
> - MJBP_Rent_Roll_2026-06-01.xlsx
> - MJBP_Lease_Abstracts_2026-27.pdf
> - MJBP_Market_Survey_Q2-2026.xlsx
> - MJBP_2026_NNN_Estimate.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
