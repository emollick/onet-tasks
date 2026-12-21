# Prompts for: Build the October kitchen service calendar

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
> "Arrange for equipment maintenance and repairs, and coordinate a variety of services, such as waste removal and pest control."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Establish standards for personnel performance and customer service.
> - Keep records required by government agencies regarding sanitation or food subsidies.
> - Monitor budgets and payroll records, and review financial transactions to ensure that expenditures are authorized and budgeted.
> - Estimate food, liquor, wine, and other beverage consumption to anticipate amounts to be purchased or requisitioned.
> - Order and purchase equipment and supplies.
> - Review work procedures and operational problems to determine ways to improve service, performance, or safety.
> - Record the number, type, and cost of items sold to determine which items may be unpopular or less profitable.
> - Plan menus and food utilization, based on anticipated number of guests, nutritional value, palatability, popularity, and costs.
> - Review menus and analyze recipes to determine labor and overhead costs, and assign prices to menu items.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: San Francisco, CA. When: September 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: friendly and a little scattered.
> - Names for anyone who appears: Anna Vandenberg, Keisha Whitfield, Arthur Simmons, Lisa Watkins, Joyce Pena, Astrid Turner, Nicholas White, Jerry Morris, Carl Washington. Email addresses use the employer's own invented domain.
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

> **From:** Keisha Whitfield, Director of Food Services  
> **To:** Astrid Turner, Food Service Manager  
> **Date:** Thursday, September 24, 2026  
> **Subject:** October vendor calendar (and the repair tickets!)
>
> Hi Astrid,
>
> Hope the van situation sorted itself out this morning. Can you put together the October service calendar for our five kitchens? I know it's that time again, sorry!
>
> The register has when everything was last done. Please book anything that comes due through Saturday, November 7, because the November calendar won't be out in time to catch those. At least one has slipped already, so get that in as early as you can. Vendor rules, kitchen hours and the dates to stay away from are all in the folder, along with notes from Nicholas, Anna and Bay Crest.
>
> Oh, and the open repair tickets. Work those in too. If something can ride along with a visit we're already paying for, great. If it can't wait for October, get it going tomorrow and tell the kitchen what to do in the meantime.
>
> Two things from you, please:
>
> 1. **The calendar, in Excel.** Every visit with date, time, kitchen, vendor, what's being done, who meets them, and what the kitchen has to do to get ready. The leads tape their own page to the wall, so give each kitchen a page that prints nicely. Put the repairs in there as well, so I can see every open ticket has a home.
> 2. **The messages, in one Word document.** One to each vendor with everything they need to book us, and one to Nicholas. I'll read them over and you can send them tomorrow.
>
> The usual rule: nobody misses a meal because a vendor is standing in the kitchen.
>
> Could I have both by end of day? The Anniversary Dinner is what I'm most nervous about, so please keep Turk Street in good shape for that.
>
> Thank you, you're the best!  
> Keisha
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
