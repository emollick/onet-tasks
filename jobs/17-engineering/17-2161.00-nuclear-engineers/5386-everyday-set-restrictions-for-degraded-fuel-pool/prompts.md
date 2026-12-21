# Prompts for: Set restrictions for degraded fuel pool racks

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
> Occupation: Nuclear Engineers. Conduct research on nuclear engineering projects or apply principles and theory of nuclear science to problems concerned with release, control, and use of nuclear energy and nuclear waste disposal.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Recommend preventive measures to be taken in the handling of nuclear technology, based on data obtained from operations monitoring or from evaluation of test results."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Design or develop nuclear equipment, such as reactor cores, radiation shielding, or associated instrumentation or control mechanisms.
> - Write operational instructions to be used in nuclear plant operation or nuclear fuel or waste handling and disposal.
> - Prepare technical reports of findings or recommendations, based on synthesized analyses of test results.
> - Prepare environmental impact statements, reports, or presentations for regulatory or other agencies.
> - Develop or contribute to the development of plans to remediate or restore environments affected by nuclear radiation, such as waste disposal sites.
> - Design fuel cycle models or processes to reduce the quantity of radioactive waste generated from nuclear activities.
> - Keep abreast of developments and changes in the nuclear field by reading technical journals or by independent study and research.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: New York, NY. When: May 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: plain and specific.
> - Names for anyone who appears: Heather Richards, Donna Hansen, Russell Wong, Jeanette Burton, Kelly Pruitt, Amanda Richardson, Miguel Foster, Wanda Peterson, Abigail Abernathy. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Nuclear Engineers. Conduct research on nuclear engineering projects or apply principles and theory of nuclear science to problems concerned with release, control, and use of nuclear energy and nuclear waste disposal.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Work order WO-26-0183**  
> **Project:** CNA-2-SPS-26, Sable Point Unit 2, Region 2 Boraflex racks  
> **Requested by:** Heather Richards, Project Manager  
> **Opened:** Monday, May 11, 2026  
> **Due:** Monday, May 18, 2026, to Donna Hansen for review  
> **Client due date:** May 22, 2026
>
> **Request**
>
> The April BADGER campaign on modules R5 and R6 is reduced and checked, and Donna's RACKLIFE case is done. Please evaluate the results under EP-12 and prepare the client package for Russell Wong, Reactor Engineering, Sable Point. The interval is to the next campaign in May 2029.
>
> Deliver two files:
>
> 1. **Excel workbook (.xlsx)**
>    - Adjusted loss for all 356 panels, at May 2026 and May 2029
>    - Disposition for all 160 cells: category at both dates, controlling panel, whether the fuel in it passes, and the restriction to apply
>    - Fuel move list: assembly, from, to, when, and the check that the receiving cell is acceptable
>    - A cell map of R5 and R6 showing the May 2029 categories, which Russell can print on one page for the fuel handling crew
>
> 2. **Letter of recommended measures to Russell Wong (.docx), two pages at most**
>    - Number the measures. Give the data behind each one, who at the plant should do it, and by when.
>    - Lead with anything that can't wait for the August window.
>    - Answer the three questions in his May 7 email: the RO run, the backfill rule and the 2029 panel list.
>    - Set it up for my signature. Leave the signature blank.
>
> Russell's plant review committee will work from the letter, so it has to stand on its own without the workbook.
>
> **Attachments**
>
> - BADGER_results_SPS2_2026.xlsx
> - RACKLIFE_R5_R6_panel_loss.csv
> - SFP_inventory_R5_R6_2026-05-04.xlsx
> - SFP_chemistry_2024-2026.xlsx
> - CNA-CALC-2214_R2_extract.pdf
> - Rack_map_R5_R6.pdf
> - EP-12_Rev4_rack_cell_disposition.docx
> - Wong_email_2026-05-07.eml
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
