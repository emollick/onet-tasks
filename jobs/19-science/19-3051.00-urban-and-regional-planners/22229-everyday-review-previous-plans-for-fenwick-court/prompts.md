# Prompts for: Review previous plans for Fenwick Court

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
> Occupation: Urban and Regional Planners. Develop comprehensive plans and programs for use of land and physical facilities of jurisdictions, such as towns, cities, counties, and metropolitan areas.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Research, compile, analyze and organize information from maps, reports, investigations, and books for use in reports and special projects."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Create, prepare, or requisition graphic or narrative reports on land use data, including land area maps overlaid with geographic variables, such as population density.
> - Recommend approval, denial, or conditional approval of proposals.
> - Evaluate proposals for infrastructure projects or other development for environmental impact or sustainability.
> - Keep informed about economic or legal issues involved in zoning codes, building codes, or environmental regulations.
> - Assess the feasibility of land use proposals and identify necessary changes.
> - Determine the effects of regulatory limitations on land use projects.
> - Review and evaluate environmental impact reports pertaining to private or public planning projects or programs.
> - Develop plans for public or alternative transportation systems for urban or regional locations to reduce carbon output associated with transportation.
> - Identify opportunities or develop plans for sustainability projects or programs to improve energy efficiency, minimize pollution or waste, or restore natural systems.
> - Investigate property availability for purposes of development.
> - Prepare reports, using statistics, charts, and graphs, to illustrate planning studies in areas such as population, land use, or zoning.
> - Prepare, develop and maintain maps and databases.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: St. Louis, MO. When: May 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a short chat message thread. Tone: friendly and a little scattered.
> - Names for anyone who appears: Samir Gordon, Sanjay Scott, Ebony Johnson, Luis Hunt, Amber Hayes, Malia Williamson, Alejandra Crawford, Christian Adams, Svetlana Jordan. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Urban and Regional Planners. Develop comprehensive plans and programs for use of land and physical facilities of jurisdictions, such as towns, cities, counties, and metropolitan areas.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **#fenwick-plan** | Tuesday, May 12, 2026
>
> **Malia Williamson** 9:14 AM  
> hi hi! ok so for the Fenwick Court plan I need the previous plans review done. everything's in the folder: five plans/studies (just the excerpts), the boundary map, the city's project list, and Luis's notes from the agency call last week
>
> **Malia Williamson** 9:17 AM  
> two things please:
> 1. Excel matrix. One row per recommendation that applies to our study area: plan, rec number, page, what it says, where, who leads, Housing / People / Neighborhood (pick the main one), status today, and where you got the status
> 2. Word doc, Section 2.3 "Previous Plans and Studies" for the existing conditions chapter. 4 to 6 pages ish. Short bit on each plan, then what they agree on, where they contradict each other, what's actually been built, and what's still open that our plan should pick up
>
> **Malia Williamson** 9:19 AM  
> oh and "applies" = inside the boundary or touching it (both sides of a boundary street count), plus anything areawide or citywide that covers us. for the ones that are all outside, just list them on a second tab so nobody asks me where they went
>
> **Luis Hunt** 9:24 AM  
> heads up, the city list is as of April 24. my notes are newer, so go with those where they differ
>
> **Malia Williamson** 9:26 AM  
> yes! and for status just use Complete / Under way / Not started / Superseded / Not confirmed. partly built = Under way, say which part. programs still running = Under way too. Superseded = a later plan or event overtook it. if nothing in the folder tells you, it's Not confirmed, no need to chase anyone
>
> **Malia Williamson** 9:27 AM  
> Word piece goes in the steering committee packet (residents + agency folks) so plain english pls. Friday would be great, thank you!! 🙏
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
