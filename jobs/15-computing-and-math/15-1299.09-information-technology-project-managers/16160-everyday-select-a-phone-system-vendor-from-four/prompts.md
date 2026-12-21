# Prompts for: Select a phone system vendor from four proposals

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
> Occupation: Information Technology Project Managers. Plan, initiate, and manage information technology (IT) projects. Lead and guide the work of technical staff. Serve as liaison between business and technical aspects of projects. Plan project stages and assess business implications for each stage. Monitor progress to assure deadlines, standards, and cost targets are met.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Identify, review, or select vendors or consultants to meet project needs."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Monitor or track project milestones and deliverables.
> - Submit project deliverables, ensuring adherence to quality standards.
> - Initiate, review, or approve modifications to project plans.
> - Develop implementation plans that include analyses such as cost-benefit or return on investment (ROI).
> - Identify need for initial or supplemental project resources.
> - Develop or update project plans for information technology projects including information such as project objectives, technologies, systems, information specifications, schedules, funding, and staffing.
> - Perform risk assessments to develop response strategies.
> - Prepare project status reports by collecting, analyzing, and summarizing information and trends.
> - Develop and manage annual budgets for information technology projects.
> - Develop and manage work breakdown structure (WBS) of information technology projects.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Philadelphia, PA. When: September 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: exacting.
> - Names for anyone who appears: Evelyn Hansen, Carolyn Reed, Keisha Campbell, Arthur Hudson, Tuan Bergstrom, Kelly Holmes, Julie Contreras, Julia Snyder, Angela Robinson. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Information Technology Project Managers. Plan, initiate, and manage information technology (IT) projects. Lead and guide the work of technical staff. Serve as liaison between business and technical aspects of projects. Plan project stages and assess business implications for each stage. Monitor progress to assure deadlines, standards, and cost targets are met.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Evelyn Hansen, Chief Financial Officer, Mill Creek Family Health Centers  
> **To:** Tuan Bergstrom, Senior IT Project Manager, Two Rivers Health Center Network (tbergstrom@tworivershcn.org)  
> **Date:** Monday, September 14, 2026, 8:12 a.m.  
> **Subject:** MCF-2026-03 phone system: evaluation and recommendation, due Thursday noon
>
> Tuan,
>
> Clarifications and reference calls are closed, so please finish the evaluation of the four proposals. I need two files by noon on Thursday, September 17. The Finance Committee packet goes out Friday for the September 22 meeting.
>
> 1. **Evaluation workbook (.xlsx).** It should contain:
>    - Each mandatory requirement, pass or fail, for each vendor.
>    - The 36-month cost for all four, line by line and side by side, on the Section 5 basis. Show how you get from each vendor's own total to yours.
>    - The scoring under Section 6. Give a reason for every rating you assign.
>
>    Give the document and page for each price and each pass or fail finding. Leave the formulas live. I will check them.
>
> 2. **Recommendation memo (.docx), two pages at most.** Address it to the Finance Committee, attention Carolyn Reed, Treasurer, from Two Rivers. It should name the vendor, the 36-month cost and the scores, and say why the others were not chosen. It should also list what must be settled before I sign on October 2, with the position we should take on each point.
>
> Use the RFP rules as written. Do not adjust the weights. If a vendor fails a mandatory requirement, do not score it, but still show its cost. The Committee will ask.
>
> Last year a vendor's "total" turned out not to be the total. I do not want to explain that to Carolyn twice.
>
> Attached:
> - RFP, conformed, with Addendum 1
> - Exhibit A, Revision 2
> - Proposals from Brandywine, Corvant, HarborLine and Schuylkill
> - Demonstration panel scores
> - Julia Snyder's record of clarifications and reference calls
>
> Evelyn Hansen
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
