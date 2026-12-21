# Prompts for: Prepare the Fall Tire Event budget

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
> Occupation: Advertising and Promotions Managers. Plan, direct, or coordinate advertising policies and programs or produce collateral materials, such as posters, contests, coupons, or giveaways, to create extra interest in the purchase of a product or service for a department, an entire organization, or on an account basis.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare budgets and submit estimates for program costs as part of campaign plan development."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Inspect layouts and advertising copy, and edit scripts, audio, video, and other promotional material for adherence to specifications.
> - Develop communications materials, advertisements, presentations, or public relations initiatives to promote awareness of products and services.
> - Develop comprehensive marketing strategies, using knowledge of products and technologies, markets, and regulations.
> - Maintain portfolios of marketing campaigns, strategies, and other marketing products or ideas.
> - Analyze the effectiveness of marketing tactics or channels.
> - Conduct research on consumer opinions and buying habits, and identify target audiences for products, services, or technologies.
> - Track program budgets, expenses, and campaign response rates to evaluate each campaign, based on program objectives and industry norms.
> - Analyze marketing or sales trends to forecast future conditions.
> - Monitor and analyze sales promotion results to determine cost effectiveness of promotion campaigns.
> - Devise or evaluate methods and procedures for collecting data, such as surveys, opinion polls, and questionnaires.
> - Read trade journals and professional literature to stay informed on trends, innovations, and changes that affect media planning.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Louisville, KY. When: May 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: exacting.
> - Names for anyone who appears: Glenda Collins, Tuan Price, Jorge Tanaka, Alan Tucker, Diane Mitchell, Andrew Tidwell, Malia Huang, Paul Reyes, Jerry Griffin. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Advertising and Promotions Managers. Plan, direct, or coordinate advertising policies and programs or produce collateral materials, such as posters, contests, coupons, or giveaways, to create extra interest in the purchase of a product or service for a department, an entire organization, or on an account basis.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Marketing Work Order MWO-26-0418**
>
> | | |
> |---|---|
> | **Opened** | Tuesday, May 12, 2026 |
> | **Requested by** | Glenda Collins, VP Marketing (gcollins@beargrasstire.com) |
> | **Assigned to** | Advertising and Promotions Manager |
> | **Due** | Tuesday, May 19, 2026, noon |
> | **Type** | Campaign budget |
> | **Subject** | Fall Tire Event 2026: budget and funding request |
>
> **Request**
>
> Prepare the full budget for the Fall Tire Event and the funding request that goes with it. Both go to Alan Tucker in Finance Planning on the 19th, and to Diane Mitchell and the budget committee on the 21st.
>
> The campaign plan is approved. Price it exactly as written, from the attached rates and quotes.
>
> The ceiling is **\$475,000 net cost to Beargrass**, after Corvane money and including contingency. If the plan as written comes in above that, decide what to reduce and request an amount at or under the ceiling. Section 8 of the plan lists what may not be touched. I want to see both versions, and I want to see what each reduction really saves us.
>
> **Hand over**
>
> 1. **Budget workbook (.xlsx).** Line-item estimate, as planned and as requested. In-store kit quantities. Corvane co-op calculation. Requested amount by account and by month. Live formulas throughout.
> 2. **Form MKT-12 (.docx).** Complete every section on the attached form. Leave the signatures and signature dates blank.
>
> Follow the instructions at the back of MKT-12. Alan returns requests that do not. The totals on the form must match the workbook.
>
> **Attachments**
>
> - Fall_Tire_Event_2026_Campaign_Plan_v3.docx
> - Media_rates_Fall_2026.xlsx
> - Shelby_Park_Printing_Quote_Q-26-2291.pdf
> - Portland_Canal_Creative_Estimate_PCC-1187_r2.pdf
> - Corvane_Coop_Letter_and_Terms_2026-05-06.pdf
> - Store_fixture_list_2026-05-08.xlsx
> - Fall_2025_final_cost_report.xlsx
> - MKT-12_Campaign_Funding_Request_form.docx
>
> G. Collins
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
