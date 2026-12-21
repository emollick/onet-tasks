# Prompts for: Write a voucher holder's housing action plan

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
> Occupation: Credit Counselors. Advise and educate individuals or organizations on acquiring and managing debt. May provide guidance in determining the best type of loan and explain loan requirements or restrictions. May help develop debt management plans or student financial aid packages. May advise on credit issues, or provide budget, mortgage, bankruptcy, or student financial aid counseling.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Create action plans to assist clients in obtaining permanent housing via rent or mortgage programs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Create debt management plans, spending plans, or budgets to assist clients to meet financial goals.
> - Assess clients' overall financial situations by reviewing income, assets, debts, expenses, credit reports, or other financial information.
> - Calculate clients' available monthly income to meet debt obligations.
> - Recommend strategies for clients to meet their financial goals, such as borrowing money through loans or loan programs, declaring bankruptcy, making budget adjustments, or enrolling in debt management plans.
> - Maintain or update records of client account activity, including financial transactions, counseling session notes, correspondence, document images, or client inquiries.
> - Estimate time for debt repayment, given amount of debt, interest rates, and available funds.
> - Prioritize client debt repayment to avoid dire consequences, such as bankruptcy or foreclosure or to reduce overall costs, such as by paying high-interest or short-term loans first.
> - Recommend educational materials or resources to clients on matters, such as financial planning, budgeting, or credit.
> - Review changes to financial, family, or employment situations to determine whether changes to existing debt management plans, spending plans, or budgets are needed.
> - Prepare written documents to establish contracts with or communicate financial recommendations to clients.
> - Refer clients to social service or community resources for needs beyond those of credit or debt counseling.
> - Conduct research to help clients avoid repossessions or foreclosures or remove levies or wage garnishments.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Indianapolis, IN. When: October 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: plain and specific.
> - Names for anyone who appears: Yasmin Huang, Stephen Bishop, Dakota Martin, Willie Morgan, Guadalupe Ramirez, Amy Medina, David Patel, Judy Gibson, Kai Olson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Credit Counselors. Advise and educate individuals or organizations on acquiring and managing debt. May provide guidance in determining the best type of loan and explain loan requirements or restrictions. May help develop debt management plans or student financial aid packages. May advise on credit issues, or provide budget, mortgage, bankruptcy, or student financial aid counseling.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#housing-counseling-indy**, Tuesday, October 20, 2026
>
> **Yasmin Huang** 9:12 AM  
> Judy, please take over Dakota Martin (HC-26-1187) from Stephen. He starts at the Fort Wayne office tomorrow. She has a voucher, and she has to be out of Brookside House by December 31. Her plan meeting is Thursday at 4:00 and the Housing Action Plan still has to be written.
>
> **Stephen Bishop** 9:15 AM  
> Intake and spending plan are done. My notes, her voucher packet and her screening report are in the folder. I have not picked homes or worked out any dates.
>
> **Willie Morgan** 9:21 AM  
> My unit list is in there too, current as of yesterday. Ten leads, not all good ones. I can drive her to see places this Friday and Saturday.
>
> **Judy Gibson** 9:24 AM  
> Got it. What do you want from me before Thursday?
>
> **Yasmin Huang** 9:31 AM  
> The HC-12, filled in, as a Word file. Use the blank form in the folder. It should have:
> - the homes she should go after, in order, with what she would pay at each one
> - the cash she needs to move in, and where it comes from
> - who does what by what date, from this week until she has keys
> - what we do if the first choice falls through or the dates slip
>
> Dakota takes it home and works from it, so write it to her, in plain words. It should be ready for the two of you to sign on Thursday. Leave the signature lines blank.
>
> The move-in help sheet has the fund rules. You can put me down for approving the fund requests, and Willie for the visits.
>
> **Yasmin Huang** 9:32 AM  
> Send it to me by noon tomorrow so I can read it first. Just the HC-12, nothing else.
>
> **Judy Gibson** 9:33 AM  
> Will do.
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
