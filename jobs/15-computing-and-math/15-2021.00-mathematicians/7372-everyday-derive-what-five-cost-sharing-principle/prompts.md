# Prompts for: Derive what five cost-sharing principle packages imply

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
> Occupation: Mathematicians. Conduct research in fundamental mathematics or in application of mathematical techniques to science, management, and other fields. Solve problems in various fields using mathematical methods.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Assemble sets of assumptions, and explore the consequences of each set."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Develop new principles and new relationships between existing mathematical principles to advance mathematical science.
> - Perform computations and apply methods of numerical analysis to data.
> - Address the relationships of quantities, magnitudes, and forms through the use of numbers and symbols.
> - Conduct research to extend mathematical knowledge in traditional areas, such as algebra, geometry, probability, and logic.
> - Develop mathematical or statistical models of phenomena to be used for analysis or for computational simulation.
> - Apply mathematical theories and techniques to the solution of practical problems in business, engineering, the sciences, or other fields.
> - Develop computational methods for solving problems that occur in areas of science and engineering or that come from applications in business or industry.
> - Design, analyze, and decipher encryption systems designed to transmit military, political, financial, or law-enforcement-related information in code.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Manchester, NH. When: September 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: formal.
> - Names for anyone who appears: Nadia Howard, Pedro Richardson, Jamal Spencer, Adam Fisher, Tiffany Garza, Delia Collins, Luis Delgado, Marvin Abernathy, Paul Garcia. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Mathematicians. Conduct research in fundamental mathematics or in application of mathematical techniques to science, management, and other fields. Solve problems in various fields using mathematical methods.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Delia Collins, Chair, Sanborn Valley Regional Wastewater Committee  
> **To:** Dr. Nadia Howard, Millyard Allocation Research, LLC, Manchester, NH <nhoward@millyardallocation.com>  
> **Date:** Monday, September 14, 2026  
> **Subject:** Principles for dividing the regional system cost: technical note requested
>
> Dear Dr. Howard:
>
> Thank you for agreeing to assist the Committee. Our five towns are drafting the agreement for a joint wastewater system and must settle the rule by which its cost will be divided. The delegates have put forward five packages of principles. We ask you to determine what each package leads to.
>
> I enclose three documents:
>
> - Working Paper No. 4, which states the principles, the packages and, in Section 4, the questions we ask you to answer
> - the Engineer's Table 6, Revision C, with the cost of every grouping of the towns
> - the Engineer's letter of July 24, which explains the table
>
> Please provide:
>
> 1. A technical note (PDF) that puts each principle in exact mathematical form and answers the questions in Section 4 for all five packages, with proofs.
> 2. The workbook (Excel) behind the charges in the note, so that Mr. Abernathy can check them against his table.
>
> The delegates will read the results, and Attorney Adam Fisher will draft from them, so kindly state each result in plain terms before its proof. Penhallow has engaged a mathematician of its own to review the note, so the proofs should be complete. You may cite published theorems. Where a package cannot be met, however, please show the conflict by figures that a reader can check by hand.
>
> The Committee has not chosen among the packages and does not ask you to do so.
>
> We should be grateful to have both documents by Friday, September 25, for circulation before our meeting on Thursday, October 1.
>
> Respectfully,
>
> Delia Collins  
> Chair, Sanborn Valley Regional Wastewater Committee
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
