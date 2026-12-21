# Prompts for: Test farm sales against new tax election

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
> Occupation: Investment Fund Managers. Plan, direct, or coordinate investment strategy or operations for a large pool of liquid assets supplied by institutional investors or individual investors.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Monitor regulatory or tax law changes to ensure fund compliance or to capitalize on development opportunities."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Manage investment funds to maximize return on client investments.
> - Select specific investments or investment mixes for purchase by an investment fund.
> - Monitor financial or operational performance of individual investments to ensure portfolios meet risk goals.
> - Develop or implement fund investment policies or strategies.
> - Perform or evaluate research, such as detailed company or industry analyses, to inform financial forecasting, decision making, or valuation.
> - Develop, implement, or monitor security valuation policies.
> - Prepare for and respond to regulatory inquiries.
> - Evaluate the potential of new product developments or market opportunities, according to factors such as business plans, technologies, or market potential.
> - Analyze acquisitions to ensure conformance with strategic goals or regulatory requirements.
> - Verify regulatory compliance of transaction reporting.
> - Review offering documents or marketing materials to ensure regulatory compliance.
> - Identify group or individual target investors for a specific fund.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Rapid City, SD. When: April 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as notes typed up after a meeting, with this as the action item. Tone: plain and specific.
> - Names for anyone who appears: Jeremy Tidwell, Mark Lockhart, Kimberly Davis, Kathryn Cooper, Pedro King, Sean Le, Carmen Palmer, Eric Jordan, Delia Thompson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Investment Fund Managers. Plan, direct, or coordinate investment strategy or operations for a large pool of liquid assets supplied by institutional investors or individual investors.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Elk Vale Land Partners, LLC**  
> **Fund I sales meeting, Tuesday, April 21, 2026, 9:00 a.m., Rapid City office**  
> Present: Kathryn Cooper, Pedro King, Delia Thompson, Mark Lockhart, Sean Le  
> Notes: Kathryn
>
> **Discussed**
>
> - Seven Fund I properties are left to sell. Pedro has offers on all of them and nothing is signed.
> - Carmen's alert on section 1062: partners can pay the tax on farmland sold to a farmer over four years. We have not checked any of our sales against it.
> - Some farmer offers are lower than the other offer on the same land. We don't know if the tax timing makes up the difference.
>
> **Action item: Sean, by Monday, April 27**
>
> Go through the sale list against section 1062 and tell us which offer to take on each property. Two files:
>
> 1. **Memo to the partners of the firm (Word, two pages or so).** We will decide from it on the 28th. For each property: does the sale qualify, which offer to take, and what has to change in the closing date or the contract for our investors to get the election. Include what the purchase agreements need to say, and who here has to do what by when.
> 2. **Workbook behind it (Excel, live formulas).** For every offer: the qualification tests, gain, tax, what the four payments are worth to our investors, and what they keep after tax. For each property that can qualify, also show the most we could come down in price for a farmer who signs the covenant before our investors as a group are worse off. Pedro will negotiate from that number.
>
> Judge the offers for the investors as a group. Show separately what each choice does to the IRAs, the foundation and the other tax-exempt partners, since they get nothing from the election.
>
> Use Delia's planning assumptions and the rates in Carmen's email. Hay Creek closed last November, so just say in a line whether it counts.
>
> Files: Pedro's sale list and offers, Delia's tax basis and partners, Mark's lease history, Carmen's alert, Carmen's email of April 20.
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
