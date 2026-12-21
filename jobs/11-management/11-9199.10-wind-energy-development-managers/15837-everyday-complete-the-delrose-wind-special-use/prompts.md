# Prompts for: Complete the Delrose Wind special use application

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
> Occupation: Wind Energy Development Managers. Lead or manage the development and evaluation of potential wind energy business opportunities, including environmental studies, permitting, and proposals. May also manage construction of projects.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare or assist in the preparation of applications for environmental, building, or other required permits."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Create wind energy project plans, including project scope, goals, tasks, resources, schedules, costs, contingencies, or other project information.
> - Develop scope of work for wind project functions, such as design, site assessment, environmental studies, surveying, or field support services.
> - Provide verbal or written project status reports to project teams, management, subcontractors, customers, or owners.
> - Update schedules, estimates, forecasts, or budgets for wind projects.
> - Review or evaluate proposals or bids to make recommendations regarding awarding of contracts.
> - Prepare wind project documentation, including diagrams or layouts.
> - Review civil design, engineering, or construction technical documentation to ensure compliance with applicable government or industrial codes, standards, requirements, or regulations.
> - Prepare requests for proposals (RFPs) for wind project construction or equipment acquisition.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Chicago, IL. When: April 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: laid-back.
> - Names for anyone who appears: Douglas Singh, Gerald Alvarado, Robert Oliver, Svetlana Matthews, Homer Schmidt, Dmitri Garcia, Shirley Schultz, Alejandra Lopez, Raul Stephens. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Wind Energy Development Managers. Lead or manage the development and evaluation of potential wind energy business opportunities, including environmental studies, permitting, and proposals. May also manage construction of projects.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Douglas Singh <dsingh@wabansiawind.com>  
> **Date:** Monday, April 13, 2026, 8:52 AM  
> **Subject:** Fwd: Delrose Wind - special use filing
>
> Morning! Homer's note is below. Can you take the county application for Delrose and fill the whole thing out? That means every part of the SU-W, including the project narrative and the statements on the six standards. Those go straight to the ZBA members, who are mostly farmers, so keep them plain and specific.
>
> Send me back the completed form as one Word file by Friday the 17th. That gives Svetlana the weekend with it before we sign.
>
> Attached: the blank form, Article 14, Raul's GIS workbook and site plan, the sound/flicker report, the DPV summary, and our project facts sheet. Everything you need should be in there.
>
> A few things:
>
> - Leave the signature, date and notary lines blank. Print Svetlana's name and title.
> - Shirley is building the exhibit binder, so just refer to exhibits by letter and fill in the checklist. You don't need to make any.
> - We're fine with the flicker shutdown on T2 and all the IDNR asks. Write them in as commitments.
>
> Thanks, I owe you a coffee.
>
> Doug
>
> ---------- Forwarded message ----------  
> **From:** Homer Schmidt, Zoning Administrator, Mackinaw County  
> **Date:** Friday, April 10, 2026, 3:17 PM  
> **To:** Douglas Singh  
> **Subject:** Delrose Wind - special use filing
>
> Doug,
>
> Good to see you at the pre-app meeting. If I have a complete SU-W by noon on Friday, April 24, you're on the ZBA docket for Thursday, May 28. Form and Article 14 attached.
>
> I can't docket one with blanks, so put N/A and a reason where something doesn't fit. In Part 6, please list every house and the church, not just the close ones. The board will go down it line by line.
>
> Expect questions on drain tile, who fixes 800 East, and flicker at the Oliver place. It would help to see those answered in the write-up.
>
> Two checks please, filing fee and deposit separate.
>
> Homer
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
