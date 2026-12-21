# Prompts for: Update the Catoma Supply model and note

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
> "Perform or evaluate research, such as detailed company or industry analyses, to inform financial forecasting, decision making, or valuation."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Manage investment funds to maximize return on client investments.
> - Select specific investments or investment mixes for purchase by an investment fund.
> - Monitor financial or operational performance of individual investments to ensure portfolios meet risk goals.
> - Develop or implement fund investment policies or strategies.
> - Develop, implement, or monitor security valuation policies.
> - Prepare for and respond to regulatory inquiries.
> - Evaluate the potential of new product developments or market opportunities, according to factors such as business plans, technologies, or market potential.
> - Monitor regulatory or tax law changes to ensure fund compliance or to capitalize on development opportunities.
> - Analyze acquisitions to ensure conformance with strategic goals or regulatory requirements.
> - Verify regulatory compliance of transaction reporting.
> - Review offering documents or marketing materials to ensure regulatory compliance.
> - Identify group or individual target investors for a specific fund.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Macon, GA. When: March 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: warm.
> - Names for anyone who appears: Marcus Barnes, Igor Gray, Joe Richardson, Selam Alvarez, Barbara Harvey, Dmitri Turner, Caleb Sanchez, Earl Santos, Jin Gardner. Email addresses use the employer's own invented domain.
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

> **From:** Barbara Harvey <bharvey@vinevilletrust.com>  
> **To:** Jin Gardner <jgardner@vinevilletrust.com>  
> **Date:** Friday, March 6, 2026, 9:14 AM  
> **Subject:** Catoma (CTMA) for Thursday's committee
>
> Good morning Jin,
>
> Thank you for picking up Catoma from Igor. He says his model is in good order and that he's glad it went to you.
>
> Catoma is on the agenda for the Investment Committee on Thursday, March 12. We don't own it. The stock is down about 13% since Igor's November note, and Earl Santos has asked me whether it has become cheap or is just worth less. I'd like us to answer him with our own numbers.
>
> Could you please send me two things by end of day Tuesday?
>
> 1. **The updated model (.xlsx).** Work in Igor's November file and keep his layout. Put in fourth quarter actuals, then forecast 2026 by quarter and 2027 and 2028 by year, and bring the valuation up to date. Please keep the formulas live, since I like to change an input and see what happens.
>
> 2. **A research note for the committee (.docx).** Same shape as Igor's: about two pages, with exhibits behind. They'll want to know what changed since November, what you expect from here and how that compares with guidance and the Street, what the shares are worth in base, bear and bull cases, and the price at which we should get interested.
>
> The forecasts are yours. If you disagree with management or with Igor, say so and tell us why. Position size is a separate conversation, so leave that out.
>
> Attached:
> - CTMA_model_2025-11-14.xlsx
> - CTMA_note_2025-11-14.docx
> - CTMA_4Q25_earnings_release.pdf
> - CTMA_4Q25_call_transcript.pdf
> - CTMA_FY2025_10-K_excerpts.pdf
> - CTMA_market_data_2026-03-05.xlsx (peers, consensus, price history and our house inputs for the quarter; use the March 5 close)
>
> I'm looking forward to reading it. Thank you, Jin.
>
> Barbara
>
> Barbara Harvey  
> Chief Investment Officer  
> Vineville Trust Company, Macon, GA
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
