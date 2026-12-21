# Prompts for: Write design criteria for an invert rod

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
> Occupation: Surveyors. Make exact measurements and determine property boundaries. Provide data relevant to the shape, contour, gravitation, location, elevation, or dimension of land or land features on or near the earth's surface for engineering, mapmaking, mining, land evaluation, construction, and other purposes.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop criteria for the design and modification of survey instruments."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare and maintain sketches, maps, reports, and legal descriptions of surveys to describe, certify, and assume liability for work performed.
> - Write descriptions of property boundary surveys for use in deeds, leases, or other legal documents.
> - Verify the accuracy of survey data, including measurements and calculations conducted at survey sites.
> - Search legal records, survey records, and land titles to obtain information about property boundaries in areas to be surveyed.
> - Compute geodetic measurements and interpret survey data to determine positions, shapes, and elevations of geomorphic and topographic features.
> - Calculate heights, depths, relative positions, property lines, and other characteristics of terrain.
> - Develop criteria for survey methods and procedures.
> - Conduct research in surveying and mapping methods, using knowledge of photogrammetric map compilation and electronic data processing.
> - Determine specifications for equipment to be used for aerial photography, as well as altitudes from which to photograph terrain.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Eugene, OR. When: May 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: brisk.
> - Names for anyone who appears: Angela Marquez, Ngozi Hunter, Kenneth Watson, Denise Gilbert, Samantha Anderson, Patrick Hughes, Gabriel Medina, Benjamin Nguyen, Dylan Silva. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Surveyors. Make exact measurements and determine property boundaries. Provide data relevant to the shape, contour, gravitation, location, elevation, or dimension of land or land features on or near the earth's surface for engineering, mapmaking, mining, land evaluation, construction, and other purposes.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Angela Marquez  
> **To:** Patrick Hughes  
> **Date:** Tuesday, May 12, 2026, 7:48 AM  
> **Subject:** FW: Invert rod for the FY27 list
>
> Patrick,
>
> See below. IR-1 won't do this job, so we're having the shop modify it or replace it. Write the criteria sheet for the new rod, IR-2. Dylan has to be able to quote and draw from it without calling us.
>
> I need two files by Friday:
>
> 1. Criteria sheet, Word, set up the way 7.5 of the manual says, with the sketch in it.
> 2. Error budget, Excel, live formulas, showing IR-2 meets 7.2 at its longest setting and across the depths and leans on Denise's list. Put IR-1 through the same budget so we can see where it falls down.
>
> Two things to settle in the sheet:
>
> - Ken wants 360 prisms. Yes or no, and why.
> - Which parts of IR-1 we keep.
>
> It has to work with RTS-3 and RTS-4 and the two-prism routine as they are. Pick from what Dylan has on the rack. I sign it, then it goes to him.
>
> Attached: Denise's list, the IR-1 drawing and yard test, Ken's notes, Dylan's email on what the shop can do, Gabriel's equipment card, manual Section 7.
>
> Angela Marquez, PLS  
> Survey Manager, McKenzie Forks Utility District
>
> ---------- Forwarded message ----------  
> **From:** Ngozi Hunter  
> **To:** Angela Marquez  
> **Cc:** Denise Gilbert  
> **Date:** Monday, May 11, 2026, 4:15 PM  
> **Subject:** Invert rod for the FY27 list
>
> Angela,
>
> The FY27 invert list is final. Every structure on it that isn't already down for entry gets shot from the street. I'm not paying for confined space crews to read inverts. Field work starts July 6. Will your rod reach all of them and hold the manual's accuracy? If not, get one that does before then.
>
> Ngozi Hunter, PE  
> Wastewater Collection Engineering Manager
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
