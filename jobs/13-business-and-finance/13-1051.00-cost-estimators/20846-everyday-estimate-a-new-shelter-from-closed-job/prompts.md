# Prompts for: Estimate a new shelter from closed job history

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
> Occupation: Cost Estimators. Prepare cost estimates for product manufacturing, construction projects, or services to aid management in bidding on or determining price of product or service. May specialize according to particular service performed or type of product manufactured.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Collect historical cost data to estimate costs for current or future products."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze blueprints and other documentation to prepare time, cost, materials, and labor estimates.
> - Assess cost effectiveness of products, projects or services, tracking actual costs relative to bids as the project develops.
> - Prepare estimates for use in selecting vendors or subcontractors.
> - Prepare estimates used by management for purposes such as planning, organizing, and scheduling work.
> - Set up cost monitoring and reporting systems and procedures.
> - Review material and labor requirements to decide whether it is more cost-effective to produce or purchase components.
> - Prepare cost and expenditure statements and other necessary documentation at regular intervals for the duration of the project.
> - Prepare and maintain a directory of suppliers, contractors and subcontractors.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Los Angeles, CA. When: April 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: formal.
> - Names for anyone who appears: Tyler Andrews, Paul Perry, Brenda Gilbert, Caleb Hunter, Emeka Bailey, Brandon Russell, Regina Gibson, Bernice Le, Mary Miller. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Cost Estimators. Prepare cost estimates for product manufacturing, construction projects, or services to aid management in bidding on or determining price of product or service. May specialize according to particular service performed or type of product manufactured.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Regina Gibson, Director of Estimating  
> **To:** Emeka Bailey, Cost Estimator  
> **Cc:** Paul Perry, Tyler Andrews  
> **Date:** Friday, April 17, 2026  
> **Subject:** FW: MR-14 cost needed, Puente Hills Transit District
>
> Mr. Bailey,
>
> Please prepare the estimate Mr. Russell requests below. The MR-14 is a new length in the Meridian family, and our closed jobs since 2022 should support it fully. Please collect the Meridian cost history, bring it to current cost, and build the MR-14 estimate from it under EP-07.
>
> I would like one Excel workbook, with formulas left live, containing:
>
> - a one-page estimate on the front sheet, suitable to send to Mr. Russell
> - the jobs considered and the family rates developed from them
> - the supporting job history, arranged so that we can use it again for the next Meridian inquiry
>
> The job cost detail, job register, rates and indices, EP-07 and Mr. Perry's product definition sheet are attached. Please let me have the workbook by Wednesday, April 22.
>
> Regards,  
> Regina Gibson
>
> ---------- Forwarded message ----------  
> **From:** Brandon Russell, Director of Transit Sales  
> **To:** Regina Gibson  
> **Date:** Thursday, April 16, 2026  
> **Subject:** MR-14 cost needed, Puente Hills Transit District
>
> Ms. Gibson,
>
> Puente Hills Transit District has asked us to quote 36 Meridian shelters in a 14-foot length, which we have not built before. Each is to have two end panels, one bench and our standard solar lighting.
>
> May I have our manufacturing cost per shelter and for the lot of 36, with the one-time cost of introducing the new length shown separately? I would also like to know how far the unit cost could reasonably run either way, based on past jobs.
>
> We expect the order in June. Engineering, tooling and all purchasing would take place in July through September, and the shop would build the 36 as a single lot from August through October. Logistics is quoting freight separately.
>
> Respectfully,  
> Brandon Russell  
> brussell@alondrashelter.com
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
