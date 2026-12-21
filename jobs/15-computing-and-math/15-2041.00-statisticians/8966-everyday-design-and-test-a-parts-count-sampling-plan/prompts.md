# Prompts for: Design and test a parts-count sampling plan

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
> Occupation: Statisticians. Develop or apply mathematical or statistical theory and methods to collect, organize, interpret, and summarize numerical data to provide usable information. May specialize in fields such as biostatistics, agricultural statistics, business statistics, or economic statistics. Includes mathematical and survey statisticians.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop and test experimental designs, sampling techniques, and analytical methods."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze and interpret statistical data to identify significant differences in relationships among sources of information.
> - Evaluate the statistical methods and procedures used to obtain data to ensure validity, applicability, efficiency, and accuracy.
> - Report results of statistical analyses, including information in the form of graphs, charts, and tables.
> - Determine whether statistical methods are appropriate, based on user needs or research questions of interest.
> - Prepare data for processing by organizing information, checking for inaccuracies, and adjusting and weighting the raw data.
> - Identify relationships and trends in data, as well as any factors that could affect the results of research.
> - Design research projects that apply valid scientific techniques, and use information obtained from baselines or historical data to structure uncompromised and efficient analyses.
> - Adapt statistical methods to solve specific problems in many fields, such as economics, biology, and engineering.
> - Evaluate sources of information to determine any limitations, in terms of reliability or usability.
> - Process large amounts of data for statistical modeling and graphic analysis, using computers.
> - Develop software applications or programming for statistical modeling and graphic analysis.
> - Report results of statistical analyses in peer-reviewed papers and technical manuals.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Chattanooga, TN. When: December 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as notes typed up after a meeting, with this as the action item. Tone: laid-back.
> - Names for anyone who appears: Arjun Herrera, Regina Greene, Soo-ah Berry, William Papadakis, Katherine Payne, Marvin Larson, Maria Allen, Justin Wheeler, Martha Hunter. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Statisticians. Develop or apply mathematical or statistical theory and methods to collect, organize, interpret, and summarize numerical data to provide usable information. May specialize in fields such as biostatistics, agricultural statistics, business statistics, or economic statistics. Includes mathematical and survey statisticians.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **MRO year-end count: notes from Thursday 12/10**  
> Regina Greene (typing), Maria Allen, Marvin Larson, Soo-ah Berry
>
> Nobody wants to do last year's count again. Three days, 11,100 lines, nine storerooms, and it moved the books about half a percent. William at Hollis Brandt is OK with us sampling this year. His list of what he needs is in the attached email.
>
> What we settled:
>
> - Maria's crews count Tue 12/29 and Wed 12/30. She can cover 800 lines total, tops. Fewer is nice, but not if it makes the numbers shaky.
> - Draw from Marvin's 12/9 on-hand file. Owned stock only, consignment is out.
> - Storerooms lock at close on Sun 12/27 and nothing moves until 1/4. Marvin re-pulls book qty and cost for every line at the lock. Lines stay in whatever stratum they were drawn in. Any line added after 12/9 just gets counted (he expects a handful).
> - Every storeroom should have at least some lines on the list. We don't need a number for each one.
> - Counts are blind, so no book quantities or dollars on anything the crews see.
>
> **Action item: Soo-ah, by Wed 12/16**
>
> Work out the sample design, try it out on last year's full count, and draw the sample. Two files please:
>
> 1. **Sampling plan (Word)**, a few pages, goes to William for his file and to me. Cover the points in his email, including how the test on last year's count came out and how we get from the counts to the total afterward.
> 2. **Workbook (Excel)** with the strata and allocation, the test results, and the selected lines with stratum and weight. Plus a count list tab Maria can split off and hand out: sorted by storeroom and bin, with item, description and unit, and blanks for count and initials.
>
> If you have to make a judgment call, make it and say so in the plan.
>
> Attached: Marvin's 12/9 on-hand file, the final December 2025 count, William's email.
>
> Thanks all. Regina
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
