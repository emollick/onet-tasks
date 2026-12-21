# Prompts for: Update the Cell 2 robot manual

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
> Occupation: Robotics Engineers. Research, design, develop, or test robotic applications.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Document robotic application development, maintenance, or changes."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Review or approve designs, calculations, or cost estimates.
> - Process or interpret signals or sensor data.
> - Debug robotics programs.
> - Create back-ups of robot programs or parameters.
> - Design end-of-arm tooling.
> - Design robotic systems, such as automatic vehicle control, autonomous vehicles, advanced displays, advanced sensing, robotic platforms, computer vision, or telematics systems.
> - Design software to control robotic systems for applications, such as military defense or manufacturing.
> - Design automated robotic systems to increase production volume or precision in high-throughput operations, such as automated ribonucleic acid (RNA) analysis or sorting, moving, or stacking production materials.
> - Write algorithms or programming code for ad hoc robotic applications.
> - Make system device lists or event timing charts.
> - Design or program robotics systems for environmental clean-up applications to minimize human exposure to toxic or hazardous materials or to improve the quality or speed of clean-up operations.
> - Design robotics applications for manufacturers of green products, such as wind turbines or solar panels, to increase production time, eliminate waste, or reduce costs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Dallas, TX. When: November 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: friendly and a little scattered.
> - Names for anyone who appears: Randy Schultz, Karen Adams, Russell Ryan, Jacob Ivanova, Kayla Sorensen, Steven Romero, Silvia Stallworth, Betty Reyes, Paul Haddad. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Robotics Engineers. Research, design, develop, or test robotic applications.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Randy Schultz <rschultz@mockingbirdyearbooks.com>  
> **To:** Robotics Engineering  
> **Date:** Monday, November 16, 2026, 8:12 AM  
> **Subject:** Fwd: Cell 2 manual is still Rev C
>
> Morning! Karen's right, this one got away from us (her note is below). Jacob has been changing Cell 2 since March and the manual never moved. Could you do Rev D? The whole manual, same Word document, brought up to what the cell runs today and ready for Silvia and me to sign.
>
> You should have everything:
>
> - the Rev C manual
> - Jacob's printouts of the programs and of the registers and I/O, from last Thursday. If you're wondering what's current, go by these
> - the Cell 2 change log
> - Silvia's safety change record for the pad drawer
> - the new layout drawing, just swap the picture
> - Jacob's email on the pad station, which he says is "basically the manual already." It isn't, but it's good
>
> Pads and padded covers are both new since Rev C, so those need a proper write-up. The new packers will be running both from day one.
>
> Date it November 20 and leave the signature boxes empty for us. I need the .docx by end of day Friday the 20th. No PDF, Karen makes that once it's signed. Gripper drawing GP-02 is in the drawing system already, so just point to it.
>
> Thanks, I owe you a coffee, or a yearbook. We have a few.
>
> Randy
>
> ---------- Forwarded message ----------  
> **From:** Karen Adams <kadams@mockingbirdyearbooks.com>  
> **To:** Randy Schultz  
> **Cc:** Betty Reyes, Steven Romero  
> **Date:** Friday, November 13, 2026, 3:41 PM  
> **Subject:** Cell 2 manual is still Rev C
>
> Hi Randy,
>
> Betty was about to print ENG-RB02-01 for the seasonal packer class on November 30. Steven looked it over and says it still has people clearing the count on the pendant for a short last carton, and there's nothing in it about pads.
>
> Can we get a Rev D before then? The usual rules are in section 1.3. Betty's training sheets point to the section numbers, so please keep those where they are.
>
> Thanks,  
> Karen  
> Document Control
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
