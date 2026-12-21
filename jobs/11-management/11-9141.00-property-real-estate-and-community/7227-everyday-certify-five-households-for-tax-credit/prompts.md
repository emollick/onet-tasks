# Prompts for: Certify five households for tax credit apartments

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
> "Determine and certify the eligibility of prospective tenants, following government regulations."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare detailed budgets and financial reports for properties.
> - Solicit and analyze bids from contractors for repairs, renovations, and maintenance.
> - Prepare and administer contracts for provision of property services, such as cleaning, maintenance, and security services.
> - Review rents to ensure that they are in line with rental markets.
> - Purchase building and maintenance supplies, equipment, or furniture.
> - Maintain records of sales, rental or usage activity, special permits issued, maintenance and operating costs, or property availability.
> - Analyze information on property values, taxes, zoning, population growth, and traffic volume and patterns to determine if properties should be acquired.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Houston, TX. When: April 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: warm.
> - Names for anyone who appears: Emily Oliver, Deborah Vandenberg, Jennifer Porter, Walter Park, Patrick Gardner, Diana Carpenter, Ethan Schultz, Monique Jones, Ruth Hayes. Email addresses use the employer's own invented domain.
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

> **From:** Emily Oliver, Regional Housing Manager <eoliver@trinitygulfservices.org>  
> **To:** Monique Jones, Community Manager, Sims Bend Apartments <mjones@trinitygulfservices.org>  
> **Date:** Tuesday, April 14, 2026, 8:52 AM  
> **Subject:** FW: Five move-in files ready to certify
>
> Good morning Monique,
>
> Welcome back! I hope you got some real rest. Ethan took great care of things while you were out, and his note is below. Could you certify these five, please?
>
> What I need back by end of day Thursday:
>
> - A completed Tenant Income Certification for each household, on our Excel form with the worksheet tab filled in (five .xlsx files). I'll review them Friday morning, then Ethan can book the signings.
> - For anyone who doesn't qualify for the unit we're holding, the denial letter in Word, dated Friday, April 17 and ready for you to sign.
>
> The desk guide and the current rent schedule are attached along with the blank form. Screening is finished on all five, so it's just income, assets and student status left.
>
> Thank you so much. I'm really glad you're back.
>
> Emily
>
> ---------- Forwarded message ----------  
> **From:** Ethan Schultz <eschultz@trinitygulfservices.org>  
> **To:** Emily Oliver  
> **Date:** Monday, April 13, 2026, 4:37 PM  
> **Subject:** Five move-in files ready to certify
>
> Hi Emily,
>
> All the verifications are in for the households moving in between April 24 and May 1. Each one is scanned as a single PDF with my cover sheet on top:
>
> - 0108 Walter Park
> - 0317 Deborah Vandenberg
> - 0412 Jennifer Porter
> - 0605 Ruth Hayes
> - 0723 Patrick Gardner and Diana Carpenter
>
> They have all been lovely to work with, and Mr. Park has already picked out his curtains.
>
> Ethan
>
> **Attachments:** five applicant files (PDF); TG-TIC_blank_rev_01-2026.xlsx; Sims_Bend_Income_and_Rent_Schedule_2026.xlsx; HTC-07_Certification_Desk_Guide_2026.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
