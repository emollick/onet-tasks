# Prompts for: Recommend reinvestment of \$5 million in reserves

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
> Occupation: Financial Risk Specialists. Analyze and measure exposure to credit and market risk threatening the assets, earning capacity, or economic state of an organization. May make recommendations to limit risk.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Interpret data on price, yield, stability, future investment-risk trends, economic influences, and other factors affecting investment programs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze areas of potential risk to the assets, earning capacity, or success of organizations.
> - Analyze new legislation to determine impact on risk exposure.
> - Conduct statistical analyses to quantify risk, using statistical analysis software or econometric models.
> - Consult financial literature to ensure use of the latest models or statistical techniques.
> - Contribute to development of risk management systems.
> - Determine potential environmental impacts of new products or processes on long-term growth and profitability.
> - Develop contingency plans to deal with emergencies.
> - Develop or implement risk-assessment models or methodologies.
> - Devise scenario analyses reflecting possible severe market events.
> - Devise systems or processes to monitor validity of risk assessments.
> - Document, and ensure communication of, key risks.
> - Draw charts and graphs, using computer spreadsheets, to illustrate technical reports.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Amarillo, TX. When: January 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: exacting.
> - Names for anyone who appears: Sven Wilson, Gregory Kaplan, Carolyn Tesfaye, Abebe Garrett, Cynthia Rose, Duane Sullivan, Ryan Goldberg, Harold West, Logan Hudson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Financial Risk Specialists. Analyze and measure exposure to credit and market risk threatening the assets, earning capacity, or economic state of an organization. May make recommendations to limit risk.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Carolyn Tesfaye, Director of Finance and Investment Officer, Canadian Breaks Water Authority  
> **To:** Sven Wilson <swilson@rimrockpfa.com>  
> **Cc:** Gregory Kaplan <gkaplan@rimrockpfa.com>  
> **Date:** Thursday, January 15, 2026, 4:52 PM  
> **Subject:** \$5,000,000 reinvestment: recommendation due Tuesday, 10:00 a.m.
>
> Mr. Wilson,
>
> One agency matured Monday and another was called yesterday. \$5,000,000 of the proceeds is idle in the pool. I need your written recommendation for investing it. Attached are our holdings, investment policy, Mr. Garrett's cash forecast, and this afternoon's offerings from three dealers. Use the dealers' prices as given, and your own rate sheet as of today's close.
>
> I expect two files.
>
> **1. An Excel workbook**, formulas live, because I check them:
>
> - All 18 offerings: your own yield to maturity and yield to worst, bond-equivalent, to three decimals, worked from price for settlement Wednesday, January 21. Add the spread in basis points to the Treasury curve, interpolated straight-line to maturity, and whether policy permits the purchase, with the section number.
> - The purchase list: dealer line number, par, principal, accrued interest, total. Cash out the door, accrued included, may not exceed \$5,000,000. Anything you do not spend stays in the pool.
> - The portfolio after purchase against each policy limit, and projected month-end overnight balances through December 2027.
>
> **2. A letter to me in Word**, three pages at most, that I can hand to the Investment Committee unedited. State what to buy and why, over the alternatives, including those with higher stated yields. The pool pays 3.74% today. Mr. West, who chairs the committee, will ask why we should leave it, particularly for anything yielding less. Answer him with the rate evidence and a break-even, not a slogan. Say where you think rates are headed and what would change your recommendation.
>
> I will place the trades Tuesday morning, so I need both files by 10:00 a.m. on January 20. Please do not send me a menu of options. I want one recommendation.
>
> Carolyn Tesfaye  
> Canadian Breaks Water Authority  
> 806-555-0164
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
