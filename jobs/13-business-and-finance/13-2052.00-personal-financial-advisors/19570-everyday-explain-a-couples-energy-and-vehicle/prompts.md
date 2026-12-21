# Prompts for: Explain a couple's energy and vehicle benefits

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
> Occupation: Personal Financial Advisors. Advise clients on financial plans using knowledge of tax and investment strategies, securities, insurance, pension plans, and real estate. Duties include assessing clients' assets, liabilities, cash flow, insurance coverage, tax status, and financial objectives. May also buy and sell financial assets for clients.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Inform clients about tax benefits, government rebates, or other financial benefits of alternative-fuel vehicle purchases or energy-efficient home construction, improvements, or remodeling."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze financial information obtained from clients to determine strategies for meeting clients' financial objectives.
> - Review clients' accounts and plans regularly to determine whether life changes, economic changes, environmental concerns, or financial performance indicate a need for plan reassessment.
> - Manage client portfolios, keeping client plans up-to-date.
> - Recommend to clients strategies in cash management, insurance coverage, investment planning, or other areas to help them achieve their financial goals.
> - Recommend financial products, such as stocks, bonds, mutual funds, or insurance.
> - Implement financial planning recommendations, or refer clients to someone who can assist them with plan implementation.
> - Prepare or interpret for clients information, such as investment performance reports, financial document summaries, or income projections.
> - Investigate available investment opportunities to determine compatibility with client financial plans.
> - Monitor financial market trends to ensure that client plans are responsive.
> - Devise debt liquidation plans that include payoff priorities and timelines.
> - Open accounts for clients, and disburse funds from accounts to creditors as agent for clients.
> - Recommend environmentally responsible investments, such as cleantech, alternative energy, or conservation technologies, companies, or funds.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: St. Louis, MO. When: November 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: exacting.
> - Names for anyone who appears: Abebe Richardson, Gary Fox, Kevin Soto, Janice Hicks, Selam Arnold, Ethan Fuller, Tyrone Collins, Heather Williamson, Piotr Park. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Personal Financial Advisors. Advise clients on financial plans using knowledge of tax and investment strategies, securities, insurance, pension plans, and real estate. Duties include assessing clients' assets, liabilities, cash flow, insurance coverage, tax status, and financial objectives. May also buy and sell financial assets for clients.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Teams: Member Financial Planning, Carondelet Bluffs Credit Union**  
> Monday, November 9, 2026
>
> **Janice Hicks** 8:42 AM  
> Selam, I need the Collins/Williamson energy and vehicle letter from you by noon Thursday. It's dated and mailed Friday, November 13, over Abebe's signature. Tyrone's message and everything we hold on it are in the folder.
>
> **Janice Hicks** 8:44 AM  
> Two files.
> 1. The letter, in Word, on our letter template. Two pages at most. Behind it, in the same file, a one-page enclosure: a schedule with a line for every project and vehicle he mentions, done or planned. Date, cost, what they get, the dollar amount, how it's claimed and by when.
> 2. An Excel workbook with the calculations behind every figure, live formulas. That one stays in our file.
>
> **Janice Hicks** 8:47 AM  
> Answer every question he asked, in his order. Where the answer is nothing, say nothing is available and say why. Dollar amounts, not ranges. Keep three things apart: what they already have, what they still have to claim, and what 2027 would bring. Do not roll those into one big number.
>
> **Abebe Richardson** 8:53 AM  
> Tyrone will read every line. Heather will read the first paragraph, so put what they need to do, and the dates, up there. Neither one is a tax person.
>
> **Selam Arnold** 8:55 AM  
> Income for 2026?
>
> **Janice Hicks** 8:58 AM  
> Ethan's projection, as it stands. For the car, count interest for the full year and assume the November and December payments go through on schedule. For the law, use the desk reference. It's current.
>
> **Janice Hicks** 9:01 AM  
> Piotr Park gets a copy. He prepares the returns, we don't, so wherever he has to do something give him the form and the year.
>
> **Abebe Richardson** 9:04 AM  
> My block for the signature: Abebe Richardson, CFP®, Senior Financial Planner, 314-555-0146, abebe.richardson@carondeletbluffscu.org
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
