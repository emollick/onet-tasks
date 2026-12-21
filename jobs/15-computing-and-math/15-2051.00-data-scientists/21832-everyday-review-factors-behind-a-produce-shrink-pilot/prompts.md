# Prompts for: Review factors behind a produce-shrink pilot result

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
> Occupation: Data Scientists. Develop and implement a set of techniques or analytics applications to transform raw data into meaningful information using data-oriented programming languages and visualization software. Apply data mining, data modeling, natural language processing, and machine learning to extract and analyze information from large structured and unstructured datasets. Visualize, interpret, and report data findings. May create dynamic data reports.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Identify relationships and trends or any factors that could affect the results of research."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze, manipulate, or process large sets of data using statistical software.
> - Create graphs, charts, or other visualizations to convey the results of data analysis using specialized software.
> - Test, validate, and reformulate models to ensure accurate prediction of outcomes of interest.
> - Recommend data-driven solutions to key stakeholders.
> - Identify business problems or management objectives that can be addressed through data analysis.
> - Compare models using statistical performance metrics, such as loss functions or proportion of explained variance.
> - Clean and manipulate raw data using statistical software.
> - Identify solutions to business problems, such as budgeting, staffing, and marketing decisions, using the results of data analysis.
> - Apply feature selection algorithms to models predicting outcomes of interest, such as sales, attrition, and healthcare use.
> - Write new functions or applications in programming languages to conduct analyses.
> - Read scientific articles, conference papers, or other sources of research to identify emerging analytic trends and technologies.
> - Propose solutions in engineering, the sciences, and other fields using mathematical theories and techniques.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Los Angeles, CA. When: August 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: plain and specific.
> - Names for anyone who appears: Nadia Dean, Douglas Lee, Martha Jordan, Reggie Santos, Emma Watkins, Hannah Whitfield, Daniel Yazzie, Willie Austin, Jennifer Graham. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Data Scientists. Develop and implement a set of techniques or analytics applications to transform raw data into meaningful information using data-oriented programming languages and visualization software. Apply data mining, data modeling, natural language processing, and machine learning to extract and analyze information from large structured and unstructured datasets. Visualize, interpret, and report data findings. May create dynamic data reports.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Douglas Lee, Merchandising Analytics <douglas.lee@figueroamarkets.com>  
> **To:** Daniel Yazzie <daniel.yazzie@figueroamarkets.com>  
> **Cc:** Hannah Whitfield  
> **Date:** Tuesday, August 4, 2026, 8:47 AM  
> **Subject:** Fwd: PAO pilot, 20-week number
>
> Daniel,
>
> Martha's note is below. Before Hannah runs the final estimate, I need a factor review on this pilot.
>
> Find out what else moves produce shrink besides PAO, and which of those things differ between the 14 pilot stores and the other 30. Look at store differences and at the trend over all 72 weeks. For each factor, give the evidence, which way it pushes Martha's 2.04 points, roughly how much, and whether Hannah should adjust for it, exclude weeks, or leave it alone. Include the ones you checked that turned out not to matter.
>
> Please send:
>
> 1. A Word document, about 4 to 6 pages with charts and tables. Martha and Hannah will both read it, so put the main findings first and in plain words.
> 2. An Excel workbook with the numbers behind each factor, plus a list of the store-weeks Hannah should exclude or flag, with the reason for each.
>
> Hannah owns the final pilot effect, and the steering group decides on rollout. You don't need to cover either one.
>
> I need both by Monday, August 10. The steering group meets Thursday the 13th.
>
> The weekly shrink file, store list (field notes are on the second tab), event log, weather, pilot plan and Martha's readout are attached.
>
> Douglas
>
> ---------- Forwarded message ----------  
> **From:** Martha Jordan, Produce Operations  
> **To:** Douglas Lee  
> **Date:** Friday, July 31, 2026, 11:20 AM  
> **Subject:** PAO pilot, 20-week number
>
> Douglas,
>
> The 20 weeks are done. PAO stores averaged 6.32% produce shrink and the other stores 8.36%, so PAO stores are 2.04 points lower. My sheet is attached.
>
> Nadia wants to know if that number will hold up. I know our pilot stores are bigger, and it has been a hot summer inland. Can your team check what else is in there before the 13th?
>
> Martha
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
