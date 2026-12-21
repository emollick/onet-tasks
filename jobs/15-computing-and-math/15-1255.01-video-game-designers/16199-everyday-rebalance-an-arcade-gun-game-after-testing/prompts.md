# Prompts for: Rebalance an arcade gun game after testing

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
> Occupation: Video Game Designers. Design core features of video games. Specify innovative game and role-play mechanics, story lines, and character biographies. Create and maintain design documentation. Guide and collaborate with production staff to produce games as designed.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Balance and adjust gameplay experiences to ensure the critical and commercial success of the product."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Devise missions, challenges, or puzzles to be encountered in game play.
> - Create core game features, including storylines, role-play mechanics, and character biographies for a new video game or game franchise.
> - Develop and maintain design level documentation, including mechanics, guidelines, and mission outlines.
> - Document all aspects of formal game design, using mock-up screenshots, sample menu layouts, gameplay flowcharts, and other graphical devices.
> - Provide feedback to designers and other colleagues regarding game design features.
> - Create and manage documentation, production schedules, prototyping goals, and communication plans in collaboration with production staff.
> - Provide feedback to production staff regarding technical game qualities or adherence to original design.
> - Create gameplay prototypes for presentation to creative and technical staff and management.
> - Prepare two-dimensional concept layouts or three-dimensional mock-ups.
> - Review or evaluate competitive products, film, music, television, and other art forms to generate new game design ideas.
> - Determine supplementary virtual features, such as currency, item catalog, menu design, and audio direction.
> - Prepare and revise initial game sketches using two- and three-dimensional graphical design software.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Macon, GA. When: April 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a memo. Tone: formal.
> - Names for anyone who appears: Ama Jackson, Deborah Knight, William Carpenter, Janice King, Kavita Kelley, Homer White, Carolyn Ruiz, Samantha Rodriguez, Joseph Payne. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Video Game Designers. Design core features of video games. Specify innovative game and role-play mechanics, story lines, and character biographies. Create and maintain design documentation. Guide and collaborate with production staff to produce games as designed.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **FALL LINE AMUSEMENT MANUFACTURING, INC.**  
> Macon, Georgia
>
> **MEMORANDUM**
>
> **To:** Joseph Payne, Senior Game Designer  
> **From:** Deborah Knight, Director of Game Development  
> **Cc:** Carolyn Ruiz, Engineering; Homer White, Sales  
> **Date:** Monday, 13 April 2026  
> **Subject:** Altamaha After Dark: tuning pass for build 0.9.3
>
> The four-week location test of build 0.9.2 has closed. First credits are ending too early, most of them in Stage 2, and too few players are paying to continue. Please carry out the tuning pass for build 0.9.3, which returns to the same three sites on 27 April.
>
> Kindly bring the game within every projected target in Design Standard FL-DS-014, observing the standard's rules for a tuning pass and the limits in Ms. Ruiz's email of 10 April.
>
> Please deliver one Excel workbook, `altamaha_tuning_v093.xlsx`, consisting of:
>
> 1. The existing tuning tabs, with the new values entered and the History tab brought up to date, ready for import.
> 2. A **Projection** tab showing, for one and two players, the measured 0.9.2 results, the estimate for 0.9.2 and the estimate for 0.9.3 against each target. Please build it with live formulas linked to the tuning tabs, so that we may try other values during the review. Supporting tabs may be added as you need them.
> 3. A **Change Log** tab with one row for each value changed: old value, new value, the evidence for the change, the effect you expect, and the reading in the next test that would lead us to reconsider it. Mr. White will read this tab, so please write it for someone who does not work in the tuning file.
>
> I should be obliged to have the workbook by noon on Friday, 17 April. We will review it on Monday, 20 April, and Ms. Ruiz will import it the following day.
>
> The tuning file, test data, location test report, design standard and Ms. Ruiz's email are attached.
>
> Deborah Knight
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
