# Prompts for: Update the 2027 farmland market conditions addendum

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
> Occupation: Appraisers and Assessors of Real Estate. Appraise real estate, exclusively, and estimate its fair value. May assess taxes in accordance with prescribed schedules.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Collect and analyze relevant data to identify real estate market trends."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Compute final estimation of property values, taking into account such factors as depreciation, replacement costs, value comparisons of similar properties, and income potential.
> - Prepare written reports that estimate property values, outline methods by which the estimations were made, and meet appraisal standards.
> - Search public records for transactions such as sales, leases, and assessments.
> - Obtain county land values and sales information about nearby properties to aid in establishment of property values.
> - Maintain familiarity with aspects of local real estate markets.
> - Review information about transfers of property to ensure its accuracy, checking basic information on buyers, sellers, and sales prices and making corrections as necessary.
> - Analyze trends in sales prices, construction costs, and rents, to assess property values or determine the accuracy of assessments.
> - Check building codes and zoning bylaws to determine any effects on the properties being appraised.
> - Verify legal descriptions of properties by comparing them to county records.
> - Examine income records and operating costs of income properties.
> - Estimate building replacement costs, using building valuation manuals and professional cost estimators.
> - Draw land diagrams to be used in appraisal reports to support findings.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: a small town in eastern Oregon. When: December 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: harried, written between meetings.
> - Names for anyone who appears: Gerald Clark, Priya Carter, Jacqueline Bryant, Lauren Bradley, Folake Wheeler, Lawrence Berry, Sven Washington, Frank Nelson, Ashley Ferguson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Appraisers and Assessors of Real Estate. Appraise real estate, exclusively, and estimate its fair value. May assess taxes in accordance with prescribed schedules.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Jacqueline Bryant <jbryant@auburncreekfrm.com>  
> **To:** Priya Carter <pcarter@auburncreekfrm.com>  
> **Cc:** Frank Nelson <fnelson@auburncreekfrm.com>  
> **Date:** Friday, December 11, 2026, 7:42 AM  
> **Subject:** market conditions update for 2027
>
> Priya,
>
> Between a lease signing and a ditch board meeting, so quick. It's time to redo the market conditions addendum. It goes in the back of every land appraisal we do from January 1, and last year's rates run out then. Can you take it this year? Frank did the last one.
>
> Two things back from you:
>
> 1. The sales log (.xlsx), brought up to date. Ashley's last five verification sheets haven't been keyed in, and nobody has coded class or use on any 2026 sale. Add your trend work on new tabs in the same file so Frank and I can follow the numbers.
> 2. The new addendum (.docx), effective January 1, 2027. Same sections, same tables and same sale rules as last year's, with the chart. Run everything from January 2022 through November 2026 so we have close to five full years.
>
> Look hard at irrigated. Last year we said level since mid-2024. Gerald Clark tells me his irrigated listings are just sitting, but that's one broker talking, and I want to know what our sales say. If the rate needs to change, change it and tell the reader why. Lawrence Berry at Grande Ronde Ag Credit will go to that page first, and Frank needs the irrigated rate for a pivot place at Haines.
>
> If you think meadow and range are still right where we had them, leave them, but show the support.
>
> Attached: the log, Ashley's sheets, Gerald's listing pull from Monday, Folake's rates and prices sheet, and last year's addendum.
>
> I'd like to read it over the weekend, so end of day today if you can.
>
> Thanks,  
> Jacqueline
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
