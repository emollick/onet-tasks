# Prompts for: Write the Year 3 mitigation monitoring report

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
> Occupation: Biologists. Research or study basic principles of plant and animal life, such as origin, relationship, development, anatomy, and functions.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare technical and research reports, such as environmental impact reports, and communicate the results to individuals in industry, government, or the general public."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Program and use computers to store, process, and analyze data.
> - Review reports and proposals, such as those relating to land use classifications and recreational development, for accuracy, adequacy, or adherence to policies, regulations, or scientific standards.
> - Write grant proposals to obtain funding for biological research.
> - Prepare requests for proposals or statements of work.
> - Prepare plans for management of renewable resources.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Los Angeles, CA. When: February 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a note left by a colleague who is handing the work over. Tone: friendly and a little scattered.
> - Names for anyone who appears: Delia Wheeler, Terry Vandenberg, Rosa Hicks, Christopher Zhou, Bonnie Hamilton, Wei Kennedy, Martha Marshall, Bobby Warren, Tammy Alexander. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Biologists. Research or study basic principles of plant and animal life, such as origin, relationship, development, anatomy, and functions.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Elsie Canyon: it's yours now!**
>
> Hi! I'm on the reservoir job full time from Monday, so you're getting Elsie Canyon. Thank you, really.
>
> What's left is the Year 3 annual mitigation monitoring report (calendar 2025). It goes to Martha Marshall at CDFW under our streambed agreement, with copies to the Corps and the Regional Board. It's due March 1, which is a Sunday, so Bonnie Hamilton wants it out Friday the 27th. She needs your version by Friday, February 20 to review. Please make it the full, finished report in Word (.docx). Bonnie writes her own cover letter, so just the report.
>
> Everything's in the folder: agreement excerpt, the HMMP sections you need, my data workbook, Bobby's maintenance log, my visit notes, and Martha's letter with what she wants to see this year. I never got to working up the zone means.
>
> Other bits, in no order:
>
> - We didn't hit every standard this year. Say so plainly and say what we'll do about it.
> - For fixes, Bonnie has OK'd up to 300 container plants plus seed for the next planting window (Nov 2026 to Jan 2027), and six extra crew days in 2026 on top of the monthly visits. How you split those is up to you.
> - She also OK'd leaving the buffer irrigation on through October 31, 2026. She knows that pushes back final sign-off for the buffer. Spell out what it does to the timeline.
> - Tammy's site map (Figure 2) is done, so drop it in. She's adding the vicinity map (Figure 1), the photo pages (Appendix B) and the scanned datasheets (Appendix C) when the PDF gets made. Just refer to those. Appendix A is free if you want it for species lists or the long tables.
> - Credits: me and Wei Kennedy for fieldwork, "Environmental Compliance Section" as preparer, Bonnie as reviewer.
>
> The willows look amazing, by the way. Go see them.
>
> Rosa Hicks  
> District Biologist, Tujunga Narrows Municipal Water District  
> rhicks@tujunganarrowswater.org
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
