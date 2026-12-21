# Prompts for: Screen analytics requests and write problem statements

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
> "Identify business problems or management objectives that can be addressed through data analysis."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze, manipulate, or process large sets of data using statistical software.
> - Create graphs, charts, or other visualizations to convey the results of data analysis using specialized software.
> - Test, validate, and reformulate models to ensure accurate prediction of outcomes of interest.
> - Recommend data-driven solutions to key stakeholders.
> - Compare models using statistical performance metrics, such as loss functions or proportion of explained variance.
> - Clean and manipulate raw data using statistical software.
> - Identify solutions to business problems, such as budgeting, staffing, and marketing decisions, using the results of data analysis.
> - Apply feature selection algorithms to models predicting outcomes of interest, such as sales, attrition, and healthcare use.
> - Identify relationships and trends or any factors that could affect the results of research.
> - Write new functions or applications in programming languages to conduct analyses.
> - Read scientific articles, conference papers, or other sources of research to identify emerging analytic trends and technologies.
> - Propose solutions in engineering, the sciences, and other fields using mathematical theories and techniques.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Flagstaff, AZ. When: November 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from the person's boss. Tone: formal.
> - Names for anyone who appears: Danielle Gonzales, Emma Price, Clyde Mensah, Carmen Sims, Benjamin Ross, Dmitri Carpenter, Marilyn Jacobs, Luis Chavez, Donna Rojas. Email addresses use the employer's own invented domain.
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

> **From:** Danielle Gonzales, Vice President, Finance & Planning <d.gonzales@kendrickpeakpropane.com>  
> **To:** Emma Price, Data Scientist <e.price@kendrickpeakpropane.com>  
> **Date:** Monday, November 9, 2026  
> **Subject:** October analytics intake: register and problem statements for the Planning Committee
>
> Emma,
>
> The October intake has closed with 14 requests from seven departments. The Planning Committee meets on Thursday, November 19, and will choose the three projects that Analytics will begin in January. Please review the requests and prepare the Committee's papers.
>
> I would like two files:
>
> 1. The opportunity register, as an Excel workbook (.xlsx). Please cover every request, along with any FY2027 objective that no one has raised and that our data could help with. The Committee will want to see how each dollar figure was reached.
> 2. The problem statements for the three projects that rank highest, as one Word document (.docx), one page each.
>
> Please follow the intake guideline (FP-014) for the groups, the data tests, the valuation and the contents of both papers. Several requests ask for a particular tool. I would ask that you look past the tool to the problem the department is trying to solve, and state that in terms the Committee will recognize.
>
> I have attached:
>
> - the requests as submitted
> - my notes from the department meetings
> - the FY2027 management objectives
> - the guideline
> - Dmitri's data inventory, with code lists
> - the FY2026 operating summary, including Finance's standard costs
> - the FY2026 run-out log from dispatch
>
> The department heads will read the register, so where a request is not going forward, please give the reason plainly and courteously and say who should take it up.
>
> No modeling is needed at this stage. The Committee is deciding which problems to work on, and the methods can follow in January.
>
> I would be grateful to have both files by the end of the day on Monday, November 16, so that I may read them before they are circulated.
>
> Thank you,
>
> Danielle Gonzales  
> Vice President, Finance & Planning  
> Kendrick Peak Propane Company, Flagstaff, Arizona
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
