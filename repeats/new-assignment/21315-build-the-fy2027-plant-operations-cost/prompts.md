# Prompts for: Build the FY2027 plant operations cost budget

[Back to the assignment](README.md) · [all prompts of the study](../../../prompts/README.md)

Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.

## 1. The AI that wrote the assignment

System prompt:

> You write work assignments that are just like the real work of an occupation. You know how work in each occupation is really done: what people are handed, what they hand back, and what an ordinary week of it looks like. You build each assignment as a small folder of files.
>
> You work in the current directory with a shell, Python (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, Pillow, ezdxf, music21 and similar) and LibreOffice. There is no internet. Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **The task**
>
> Occupation: Financial Managers. Plan, direct, or coordinate accounting, investing, banking, insurance, securities, and other financial activities of a branch, office, or department of an establishment.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Evaluate data pertaining to costs to plan budgets."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Establish procedures for custody or control of assets, records, loan collateral, or securities to ensure safekeeping.
> - Develop or analyze information to assess the current or future financial status of firms.
> - Approve, reject, or coordinate the approval or rejection of lines of credit or commercial, real estate, or personal loans.
> - Prepare financial or regulatory reports required by laws, regulations, or boards of directors.
> - Examine, evaluate, or process loan applications.
> - Evaluate financial reporting systems, accounting or collection procedures, or investment activities and make recommendations for changes to procedures, operating systems, budgets, or other financial control functions.
> - Prepare operational or risk reports for management analysis.
> - Review collection reports to determine the status of collections and the amounts of outstanding balances.
> - Review reports of securities transactions or price lists to analyze market conditions.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Atlanta, GA. When: August 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: plain and specific.
> - Names for anyone who appears: Raul Coleman, Winona Bryant, Malia Olson, Nicole Tanaka, Folake Armstrong, Dwight Snyder, Jeremy Howard, Diane Jenkins, Miguel Schmidt. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Financial Managers. Plan, direct, or coordinate accounting, investing, banking, insurance, securities, and other financial activities of a branch, office, or department of an establishment.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Malia Olson <malia.olson@ormewoodtextile.com>  
> **To:** Folake Armstrong <folake.armstrong@ormewoodtextile.com>  
> **Date:** Wednesday, August 19, 2026, 8:52 AM  
> **Subject:** FW: Plant changes for FY27 budget
>
> Folake,
>
> Please build the FY27 Plant Operations cost budget, by account and by month. Dwight's changes for next year are below. The guidelines and source files are attached.
>
> I need one Excel workbook with:
>
> - the monthly budget
> - the comparison to FY25, the FY26 budget and the FY26 forecast, with reasons for the big moves
> - the schedules behind the numbers
>
> Keep the formulas live, because Dwight and I will change assumptions as we go through it on Tuesday, September 1. Please also show where we land against the \$76.00 per cwt target.
>
> I need it by end of day Friday, August 28.
>
> Thanks,  
> Malia
>
> ---------- Forwarded message ----------  
> **From:** Dwight Snyder <dwight.snyder@ormewoodtextile.com>  
> **To:** Malia Olson  
> **Date:** Tuesday, August 18, 2026, 4:17 PM  
> **Subject:** Plant changes for FY27 budget
>
> Malia,
>
> Here is what changes at the plant next year. Everything else runs as it does now.
>
> 1. Alcovy Regional Hospital starts January 4. I need four more production operators on second shift at \$16.25 plus the shift differential, and one route driver at \$23.50. All five start January 4. We also lease one more truck, which is on the lease list.
> 2. The new small-piece folder goes live March 1. We have 6 temps now and keep them through February. From March on we need 3.
> 3. Budget overtime at 7% of straight time for production, 8% for engineering and 10% for delivery. That is how we run in a normal month. June and July this year were the World Cup.
> 4. Raul Coleman has a \$46,000 quote to replace the press membrane on the tunnel washer. We will do it in May. It is an outside service repair, not capital.
> 5. The Boiler 2 retube is finished and will not come up again in FY27.
>
> Dwight
>
> **Attachments:** FY27_Budget_Guidelines_PlantOps.docx, GL_PlantOps_FY25-FY26_thru_Jul26.xlsx, Pounds_by_Customer_FY25-FY27.xlsx, Roster_PlantOps_2026-08-14.csv, Utility_Usage_FY25-FY26.csv, Leases_and_Commitments_Aug26.xlsx, Tidewell_Price_Letter_2026-08-06.pdf, Crestline_Renewal_Summary_FY27.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
