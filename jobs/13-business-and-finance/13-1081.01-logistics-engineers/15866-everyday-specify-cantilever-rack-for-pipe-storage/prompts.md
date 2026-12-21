# Prompts for: Specify cantilever rack for pipe storage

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
> Occupation: Logistics Engineers. Design or analyze operational solutions for projects such as transportation optimization, network modeling, process and methods analysis, cost containment, capacity enhancement, routing and shipment optimization, or information management.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop specifications for equipment, tools, facility layouts, or material-handling systems."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Identify cost-reduction or process-improvement logistic opportunities.
> - Analyze or interpret logistics data involving customer service, forecasting, procurement, manufacturing, inventory, transportation, or warehousing.
> - Prepare logistic strategies or conceptual designs for production facilities.
> - Develop logistic metrics, internal analysis tools, or key performance indicators for business units.
> - Identify or develop business rules or standard operating procedures to streamline operating processes.
> - Apply logistics modeling techniques to address issues, such as operational process improvement or facility design or layout.
> - Design plant distribution centers.
> - Review contractual commitments, customer specifications, or related information to determine logistics or support requirements.
> - Evaluate the use of inventory tracking technology, Web-based warehousing software, or intelligent conveyor systems to maximize plant or distribution center efficiency.
> - Propose logistics solutions for customers.
> - Develop or maintain cost estimates, forecasts, or cost models.
> - Prepare or validate documentation on automated logistics or maintenance-data reporting or management information systems.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: San Diego, CA. When: November 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: harried, written between meetings.
> - Names for anyone who appears: Gregory Taylor, Dmitri Cook, Justin Mills, Kathleen Yazzie, Hector Petrov, Donna Owens, Nathan Aguilar, Delia Carroll, Robert Alvarez. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Logistics Engineers. Design or analyze operational solutions for projects such as transportation optimization, network modeling, process and methods analysis, cost containment, capacity enhancement, routing and shipment optimization, or information management.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Gregory Taylor, Director of Operations  
> **To:** Delia Carroll, Logistics Engineer  
> **Date:** Tuesday, November 17, 2026, 11:52 AM  
> **Subject:** FW: Bay C cantilever rack, need the spec
>
> Delia,
>
> See Kathleen's note below. This one is yours. Between meetings so quick:
>
> - Write the purchase spec on our form (ENG-12), Word. Number is ES-041, Rev 0. I sign for Operations, Donna for Facilities.
> - One 11x17 drawing sheet to go with it, PDF: rack plan in Bay C plus elevations of each bay type with the level heights on them.
> - Everything on Justin's list goes in there except what he marked as not for Bay C. Put in the spec which items go on which levels, so we know it fits.
> - Leave at least 10% of the levels open, long bays and short bays each. We always grow.
> - All three bidders have to be able to price it as written and quote the same thing. Don't write it around one of them.
>
> I need both by Friday morning so I can read them before they go out.
>
> Greg
>
> ---------- Forwarded message ----------  
> **From:** Kathleen Yazzie, Purchasing Manager  
> **To:** Gregory Taylor  
> **Date:** Tuesday, November 17, 2026, 9:20 AM  
> **Subject:** Bay C cantilever rack
>
> Greg,
>
> I can't send the rack out for bid without a spec. I want it out Monday, November 23. Bids are due to me Wednesday, December 9 at 2:00 PM, award December 18. The yard lease ends April 30, so the rack has to be installed, through City final and ready to load by Friday, April 9, 2027.
>
> One supplier for rack, freight, permit and install. Please have them price freight, permit work and installation as separate lines. Questions from bidders come to me: kyazzie@cabrillopipemetals.com, 619-555-0148.
>
> Attached: Justin's stock list, Hector's floor notes, Donna's facility data and floor plan (PDF and DXF), the LT-07 truck sheet, the standard sizes I got from the bidders by phone (internal only), and the blank form.
>
> Kathleen
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
