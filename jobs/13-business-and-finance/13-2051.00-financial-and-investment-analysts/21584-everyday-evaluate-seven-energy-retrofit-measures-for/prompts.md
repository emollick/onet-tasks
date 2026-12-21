# Prompts for: Evaluate seven energy retrofit measures for investment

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
> Occupation: Financial and Investment Analysts. Conduct quantitative analyses of information involving investment programs or financial data of public or private institutions, including valuation of businesses.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Conduct financial analyses related to investments in green construction or green retrofitting projects."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze financial or operational performance of companies facing financial difficulties to identify or recommend remedies.
> - Create client presentations of plan details.
> - Determine the prices at which securities should be syndicated and offered to the public.
> - Draw charts and graphs, using computer spreadsheets, to illustrate technical reports.
> - Employ financial models to develop solutions to financial problems or to assess the financial or capital impact of transactions.
> - Evaluate and compare the relative quality of various securities in a given industry.
> - Evaluate capital needs of clients and assess market conditions to inform structuring of financial packages.
> - Inform investment decisions by analyzing financial information to forecast business, industry, or economic conditions.
> - Interpret data on price, yield, stability, future investment-risk trends, economic influences, and other factors affecting investment programs.
> - Monitor developments in the fields of industrial technology, business, finance, and economic theory.
> - Monitor fundamental economic, industrial, and corporate developments by analyzing information from financial publications and services, investment banking firms, government agencies, trade publications, company sources, or personal interviews.
> - Perform securities valuation or pricing.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Los Angeles, CA. When: April 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a note left by a colleague who is handing the work over. Tone: warm.
> - Names for anyone who appears: James Rivera, Carl Walsh, Harold King, Jennifer Perkins, Bryan Vega, Zachary Bergstrom, Amanda Burns, Matthew Vargas, Danielle McCoy. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Financial and Investment Analysts. Conduct quantitative analyses of information involving investment programs or financial data of public or private institutions, including valuation of businesses.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> Monday, April 20, 2026
>
> Hi Matthew,
>
> Thank you so much for picking up Wexler Plaza while I'm out. My last day is Friday, and I feel much better knowing it's with you.
>
> We have an energy audit with seven retrofit measures, firm contractor pricing, rebate reservations and Zach's answer on the solar credit. What's left is the part that matters: working out which measures are worth doing for the partnership, given who actually keeps the savings under each lease. James is taking it to Jennifer and the Investment Committee on Thursday, May 14.
>
> Please put together:
>
> 1. **The analysis workbook (.xlsx)**, with every measure in both views, the lease split, the recommended package and the downside runs.
> 2. **The committee memo (.docx, two pages at most)**, addressed to the Investment Committee, from James, with our recommendation and the dollars we're asking for.
>
> Our underwriting standards cover the method and what goes in each, so follow those. A few things that aren't written down anywhere else:
>
> - Construction would be released by June 1 and finish by mid-December 2026, so 2027 is the first full year.
> - The like-for-like rooftop units and the basic re-roof are already approved in the 2026 capital plan. They happen either way. We're only asking for new money on top of those.
> - There's \$1.6 million of uncommitted room in the plan this year, so please don't feel you have to fill it or squeeze under it.
>
> James would like to read both by Wednesday, April 29, which leaves time for his comments before packets go out on May 7.
>
> Everything is in the folder: the audit, 2024 and 2025 utility bills, the April rent roll, Amanda's lease abstracts, Kingsway's pricing with the rebates, Zach's email and the standards. Carl knows the building inside out and is excited about this one, so do tell him how it turns out.
>
> I really appreciate it. You'll do a lovely job with this.
>
> Warmly,  
> Danielle
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
