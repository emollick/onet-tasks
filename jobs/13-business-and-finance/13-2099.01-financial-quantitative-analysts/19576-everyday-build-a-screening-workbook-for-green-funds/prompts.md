# Prompts for: Build a screening workbook for green funds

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
> Occupation: Financial Quantitative Analysts. Develop quantitative techniques to inform securities investing, equities investing, pricing, or valuation of financial instruments. Develop mathematical or statistical models for risk management, asset optimization, pricing, or relative value analysis.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop tools to assess green technologies or green financial products, such as green hedge funds or social responsibility investment funds."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Apply mathematical or statistical techniques to address practical issues in finance, such as derivative valuation, securities trading, risk management, or financial market regulation.
> - Research or develop analytical tools to address issues such as portfolio construction or optimization, performance measurement, attribution, profit and loss measurement, or pricing models.
> - Interpret results of financial analysis procedures.
> - Develop core analytical capabilities or model libraries, using advanced statistical, quantitative, or econometric techniques.
> - Define or recommend model specifications or data collection methods.
> - Produce written summary reports of financial research results.
> - Maintain or modify all financial analytic models in use.
> - Provide application or analytical support to researchers or traders on issues such as valuations or data.
> - Devise or apply independent models or tools to help verify results of analytical systems.
> - Collaborate in the development or testing of new analytical software to ensure compliance with user requirements, specifications, or scope.
> - Research new financial products or analytics to determine their usefulness.
> - Identify, track, or maintain metrics for trading system operations.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Jackson, MS. When: October 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: laid-back.
> - Names for anyone who appears: Joyce McCoy, Brandon Maldonado, Madison Mitchell, Roger Schmidt, William Harris, Rosa Coleman, Caleb Walsh, Kai Robinson, Paul Reynolds. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Financial Quantitative Analysts. Develop quantitative techniques to inform securities investing, equities investing, pricing, or valuation of financial instruments. Develop mathematical or statistical models for risk management, asset optimization, pricing, or relative value analysis.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** William Harris <wharris@oldtracefund.org>  
> **To:** Madison Mitchell <mmitchell@oldtracefund.org>  
> **Cc:** Caleb Walsh <cwalsh@oldtracefund.org>  
> **Date:** Tuesday, October 13, 2026, 9:12 AM  
> **Subject:** Green fund workbook
>
> Morning Madison,
>
> The committee's thinking about moving some of the pool into a green sleeve, and Rosa wants to know which of these "green" funds really are. I'd like a workbook that answers that now and that we can keep using every quarter.
>
> Caleb pulled 9/30 holdings for the five candidates, plus Covenant Values (we already own it) and the Stonefield 200 ETF, our benchmark. Each tab is the way the fund company posts it, so they don't line up. You've also got fund facts and returns, the Cairnstone climate file with its field guide, and the guidelines the committee adopted in June. The tests and the measuring rules are all in the guidelines, so go by those.
>
> What I'm after is one Excel file (.xlsx) with:
>
> - A front page that prints on one sheet. All six funds side by side with the benchmark: every measure, pass or fail on each test, whether the fund qualifies and by which route. Put a few plain lines under it on what stands out, since Rosa will hand this page around.
> - The detail for each fund: excluded names, names with no climate data, and the ten biggest contributors to carbon intensity.
> - The working behind it in live formulas, so I can click on a number and follow it back.
>
> I want to change the limits in one place and watch the front page update, because somebody will ask "what if it was 2%?" And in January Caleb will be pasting in 12/31 holdings, probably with another fund or two, so leave room for that and give him a short how-to tab. No macros please, Paul's laptop blocks them.
>
> Committee meets Thursday the 29th. If I could have it by the 22nd I'd have time to poke at it first.
>
> Thanks!  
> William
>
> Attached: fund_holdings_2026-09-30.xlsx, fund_facts_and_returns.xlsx, cairnstone_issuer_climate_2026Q3.csv, cairnstone_field_guide.pdf, green_sleeve_guidelines_2026-06-18.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
