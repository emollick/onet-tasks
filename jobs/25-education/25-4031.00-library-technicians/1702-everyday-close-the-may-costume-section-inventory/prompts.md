# Prompts for: Close the May costume section inventory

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
> Occupation: Library Technicians. Assist librarians by helping readers in the use of library catalogs, databases, and indexes to locate books and other materials; and by answering questions that require only brief consultation of standard reference. Compile records; sort and shelve books or other media; remove or repair damaged books or other media; register patrons; and check materials in and out of the circulation process. Replace materials in shelving area (stacks) or files. Includes bookmobile drivers who assist with providing services in mobile libraries.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Compile and maintain records relating to circulation, materials, and equipment."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Enter and update patrons' records on computers.
> - Conduct reference searches, using printed materials and in-house and online databases.
> - Compile data and create statistical reports on library usage.
> - Review subject matter of materials to be classified and select classification numbers and headings according to classification systems.
> - Order all print and non-print library materials, checking prices, figuring costs, preparing order slips, and making payments.
> - Send out notices about lost or overdue books.
> - Retrieve information from central databases for storage in a library's computer.
> - Verify bibliographical data for materials, including author, title, publisher, publication date, and edition.
> - Claim missing issues of periodicals and journals.
> - Compose explanatory summaries of contents of books and other reference materials.
> - Compile bibliographies and prepare abstracts on subjects of interest to particular organizations or groups.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Los Angeles, CA. When: May 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: exacting.
> - Names for anyone who appears: Tuan Hanson, Adaeze Cook, Ingrid McDonald, Maria Sanchez, Janet Pierce, James Munoz, Lawrence Bergstrom, Randy Day, Ravi Henry. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Library Technicians. Assist librarians by helping readers in the use of library catalogs, databases, and indexes to locate books and other materials; and by answering questions that require only brief consultation of standard reference. Compile records; sort and shelve books or other media; remove or repair damaged books or other media; register patrons; and check materials in and out of the circulation process. Replace materials in shelving area (stacks) or files. Includes bookmobile drivers who assist with providing services in mobile libraries.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Ingrid McDonald <imcdonald@lankershimcostumelibrary.org>  
> **To:** Tuan Hanson <thanson@lankershimcostumelibrary.org>  
> **Date:** Thursday, May 28, 2026, 8:52 AM  
> **Subject:** FW: GT scan is done
>
> Tuan,
>
> GT is scanned and the equipment is counted. Please close the section. I need two things from you by 4:00 tomorrow:
>
> 1. One Excel workbook, `GT_inventory_2026-05.xlsx`, with the tabs Items, Equipment, Changes and For IM, as set out in section 6 of the standing instructions.
> 2. The shelf sheet as a PDF, `GT_shelf_sheet_2026-05.pdf`. Adaeze carries it along Range 4 and the folio cabinet on Monday morning, so it has to make sense to someone standing at the shelf with a book in her hand.
>
> Ravi loads the Items tab on Monday at 10:00, over the live records; GT is frozen at the desk until he has. A wrong status goes straight into the catalog, so every status must rest on something in the files. Do not withdraw anything, and do not edit titles, authors or call numbers.
>
> Ravi ran the item export and the open loans at 8:00 this morning. The export is all of GT, plus the record for anything else that turned up in the scan. The loan file is the whole library. Randy's log is current to last night. Date your Notes today and initial them.
>
> Ingrid
>
> ---------- Forwarded message ----------  
> **From:** Adaeze Cook <acook@lankershimcostumelibrary.org>  
> **To:** Ingrid McDonald  
> **Date:** Wednesday, May 27, 2026, 5:06 PM  
> **Subject:** GT scan is done
>
> Hi Ingrid,
>
> Stacks were done yesterday morning, folio and the lobby case this morning, equipment this afternoon. The scanner file is attached, in the order the books are sitting, with the shelf label scanned first each time. My sheet has the ones that would not scan and the equipment count. I left everything where I found it.
>
> Adaeze
>
> **Attachments:** GT_scan_0526-0527.txt, GT_scan_day_sheet_AC.docx, item_records_GT_export_2026-05-28.xlsx, open_loans_2026-05-28.csv, mending_and_service_log_2026.xlsx, equipment_register.xlsx, section_inventory_instructions.docx
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
