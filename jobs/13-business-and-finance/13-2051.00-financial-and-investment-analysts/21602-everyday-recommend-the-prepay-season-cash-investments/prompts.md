# Prompts for: Recommend the prepay-season cash investments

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
> "Recommend investments and investment timing to companies, investment firm staff, or the public."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze financial or operational performance of companies facing financial difficulties to identify or recommend remedies.
> - Conduct financial analyses related to investments in green construction or green retrofitting projects.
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
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Fargo, ND. When: November 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: warm.
> - Names for anyone who appears: Jose Flores, Ama Arnold, Bonnie Richards, Margaret Hunt, Bruce Le, Hassan Park, Priya Hanson, Liam Mendez, Charlotte Wells. Email addresses use the employer's own invented domain.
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

> **MEMORANDUM**
>
> **To:** Priya Hanson, Investment Analyst  
> **From:** Margaret Hunt, Treasurer  
> **Date:** Monday, November 16, 2026  
> **Re:** Investing this season's prepay cash
>
> Priya,
>
> It's that time of year again. Members are starting to bring in their prepay checks, and the Finance and Investment Committee meets Wednesday at 8:30 to decide how we invest the money until the supplier bills come due.
>
> Please write the recommendation. Tell them what to buy, how much and when. Start with the purchases to settle this Thursday, November 19, then lay out the ones to make as the December and early January receipts arrive. Their approval will cover every purchase through January 15, so this one memo has to carry the season. For the later purchases, give the type of security, amount, settlement date, maturity and the lowest yield we should accept, so Liam can act without coming back to them.
>
> Charlotte will ask why we don't just leave it all in the money fund. Bonnie will ask whether to buy before the December Fed meeting or wait. Please answer both, using the market path on Hassan's sheet.
>
> I need two things by noon tomorrow:
>
> 1. The memo to the Committee, in Word, about two pages, with the purchase schedule in it. It goes out from you and me together.
> 2. The Excel workbook behind it, with the weekly cash position after your purchases, the yields on one basis and the policy check. Liam will update it as receipts come in, so please leave the formulas live.
>
> Everything is in the folder:
>
> - Liam's cash forecast, as of this morning
> - Our holdings at Friday's close
> - Hassan Park's offering sheet and market note from Nordby Lisle
> - Liam's email on the Red River Commerce term deposit and his trading notes
> - The investment policy, FP-14
>
> You did such a nice job with the October report, and Charlotte mentioned it to me twice. Thank you for taking this on in a short week. My door is open if you'd like to talk any of it through.
>
> Margaret
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
