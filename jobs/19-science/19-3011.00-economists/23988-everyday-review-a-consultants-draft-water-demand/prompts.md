# Prompts for: Review a consultant's draft water demand study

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
> Occupation: Economists. Conduct research, prepare reports, or formulate plans to address economic problems related to the production and distribution of goods and services or monetary and fiscal policy. May collect and process economic and statistical data using sampling techniques and econometric methods.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Review documents written by others."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Study economic and statistical data in area of specialization, such as finance, labor, or agriculture.
> - Compile, analyze, and report data to explain economic phenomena and forecast market trends, applying mathematical models and statistical techniques.
> - Study the socioeconomic impacts of new public policies, such as proposed legislation, taxes, services, and regulations.
> - Formulate recommendations, policies, or plans to solve economic problems or to interpret markets.
> - Conduct research on economic issues, and disseminate research findings through technical reports or scientific articles in journals.
> - Develop economic guidelines and standards, and prepare points of view used in forecasting trends and formulating economic policy.
> - Forecast production and consumption of renewable resources and supply, consumption, and depletion of non-renewable resources.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Tampa, FL. When: March 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: formal.
> - Names for anyone who appears: Gloria Marshall, Soo-ah Lewis, Patricia Friedman, Christian Davis, Robert Stallworth, Hannah Freeman, Christine Bennett, Kayla Kowalski, Andrea Olson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Economists. Conduct research, prepare reports, or formulate plans to address economic problems related to the production and distribution of goods and services or monetary and fiscal policy. May collect and process economic and statistical data using sampling techniques and econometric methods.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Gloria Marshall, Director, Regulatory Economics <gmarshall@calusagulfwater.com>  
> **To:** Christian Davis, Senior Economist <cdavis@calusagulfwater.com>  
> **Cc:** Patricia Friedman, Regulatory Counsel <pfriedman@calusagulfwater.com>  
> **Date:** Monday, March 16, 2026  
> **Subject:** Review of Larkmoor draft elasticity and repression study
>
> Dear Christian,
>
> Larkmoor has delivered its draft report on residential price elasticity and the repression adjustment. Ms. Friedman intends to file the final version as an exhibit to our rate petition. Before that happens, I need your technical review of the draft.
>
> Please review the economics and the econometrics, check the reported figures against Larkmoor's workpapers and our own billing determinants and rate history, and confirm that the report delivers what Task Order No. 7 requires.
>
> Please prepare a review memorandum in Word, addressed to Ms. Lewis at Larkmoor, which I will send as the Company's consolidated comments. It should open with your overall assessment, including whether the draft is fit to file and what matters most. The numbered comments should follow the format in Section 6 of the Task Order. For each comment, state the problem and the change you are requesting. Where a figure is wrong, or where you have re-run an estimate, give your result and enough of the working for Larkmoor to reproduce it.
>
> Ms. Friedman will also read the memorandum, so the opening assessment should be clear to a reader who is not an economist. Six pages or so should be sufficient. Please do not rewrite the report itself. The revisions are Larkmoor's responsibility.
>
> The following are attached:
>
> - Larkmoor's draft report, workpapers and transmittal email
> - Task Order No. 7
> - Test-year billing determinants (Ms. Olson's Revision 2)
> - Residential rate history, 2019 to 2025
>
> I would appreciate having the memorandum by noon on Thursday, March 19, so that it can reach Larkmoor on Friday.
>
> Sincerely,
>
> Gloria Marshall  
> Director, Regulatory Economics  
> Calusa Gulf Water Company
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
