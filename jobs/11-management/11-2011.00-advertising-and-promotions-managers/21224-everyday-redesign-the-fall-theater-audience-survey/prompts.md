# Prompts for: Redesign the fall theater audience survey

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
> "Devise or evaluate methods and procedures for collecting data, such as surveys, opinion polls, and questionnaires."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Inspect layouts and advertising copy, and edit scripts, audio, video, and other promotional material for adherence to specifications.
> - Develop communications materials, advertisements, presentations, or public relations initiatives to promote awareness of products and services.
> - Develop comprehensive marketing strategies, using knowledge of products and technologies, markets, and regulations.
> - Prepare budgets and submit estimates for program costs as part of campaign plan development.
> - Maintain portfolios of marketing campaigns, strategies, and other marketing products or ideas.
> - Analyze the effectiveness of marketing tactics or channels.
> - Conduct research on consumer opinions and buying habits, and identify target audiences for products, services, or technologies.
> - Track program budgets, expenses, and campaign response rates to evaluate each campaign, based on program objectives and industry norms.
> - Analyze marketing or sales trends to forecast future conditions.
> - Monitor and analyze sales promotion results to determine cost effectiveness of promotion campaigns.
> - Read trade journals and professional literature to stay informed on trends, innovations, and changes that affect media planning.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Atlanta, GA. When: June 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: plain and specific.
> - Names for anyone who appears: Justin Park, Sandra Santiago, Sara Rojas, Andre Peterson, Selam Lucas, Cheyenne Morgan, Noah Hunt, Peggy Butler, Helen Harris. Email addresses use the employer's own invented domain.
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

> **From:** Justin Park <justin@houselightpubs.com>  
> **To:** Advertising and Promotions  
> **Date:** Tuesday, June 9, 2026  
> **Subject:** FW: Audience page for the 2027 kit
>
> Sandra's note is below. Please put together this fall's survey. Last year's ran 24 questions and many people quit before side two.
>
> I need two files by Tuesday, June 16:
>
> 1. **The questionnaire, in Word, ready to print.** One letter sheet, both sides, black ink, 15 questions at most, nothing under 11 point. The same sheet goes to all five theaters. Last year's questions 3, 6 and 11 stay word for word, answer choices included, because the kit compares them year to year. No prize drawing this time.
>
> 2. **The field plan, in Excel.** Which performances we go to, how many sheets go out at each, how many usable ones to expect back, and how to hand them out and collect them. Cheyenne and Noah will work from it on the night. Add a tab showing what you did with each of last year's 24 questions and why, because Sandra will ask.
>
> I can pay Cheyenne and Noah for 12 performances, both of them at each one, finished by October 25. I want at least 400 usable sheets in total and at least 75 from every theater, which is the fewest we'll quote a number on. Figure on the usable rate we got last year on the nights the two of them handed sheets out. Get at least one matinee at every theater. Last year was all Friday and Saturday nights.
>
> Last year's form and returns, the fall calendar, Noah's house notes and Sandra's page are attached.
>
> Justin
>
> ---------- Forwarded message ----------  
> **From:** Sandra Santiago <sandra@houselightpubs.com>  
> **Date:** Monday, June 8, 2026  
> **Subject:** Audience page for the 2027 kit
>
> Justin,
>
> Here is the audience page with my notes. Every XX needs a number from the new survey. If it isn't on the page, I don't need it asked.
>
> Some advertisers buy only one theater, so I need each theater on its own as well as all five together. It goes to the printer November 16.
>
> Sandra
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
