# Prompts for: Build a construction testing fee budget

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
> Occupation: Civil Engineering Technologists and Technicians. Apply theory and principles of civil engineering in planning, designing, and overseeing construction and maintenance of structures and facilities under the direction of engineering staff or physical scientists.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Develop project budgets by estimating the cost of project activities."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Calculate dimensions, square footage, profile and component specifications, and material quantities, using calculator or computer.
> - Read and review project blueprints and structural specifications to determine dimensions of structure or system and material requirements.
> - Draft detailed dimensional drawings and design layouts for projects to ensure conformance to specifications.
> - Analyze proposed site factors and design maps, graphs, tracings, and diagrams to illustrate findings.
> - Prepare reports and document project activities and data.
> - Develop plans and estimate costs for installation of systems, utilization of facilities, or construction of structures.
> - Respond to public suggestions and complaints.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Omaha, NE. When: August 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: warm.
> - Names for anyone who appears: Peggy OBrien, Teresa Thibodeaux, Anthony Khoury, Jeffrey Gray, Jessica Robertson, Daniel Lynch, Jordan Dubois, Regina Kaplan, Duane Morgan. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Civil Engineering Technologists and Technicians. Apply theory and principles of civil engineering in planning, designing, and overseeing construction and maintenance of structures and facilities under the direction of engineering staff or physical scientists.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **Work order CMT-26-1187**
>
> - **Office:** Fontenelle Engineering & Testing, Omaha
> - **Opened:** Tuesday, August 18, 2026
> - **Requested by:** Teresa Thibodeaux, P.E., CMT Department Manager
> - **Assigned to:** Jessica Robertson, Engineering Technologist
> - **Copied:** Peggy OBrien (Contracts), Duane Morgan (Field)
> - **Needed by:** Tuesday, August 25, end of day
> - **Subject:** Exhibit B fee budget, Westmark Schools Transportation and Grounds Facility, proposal P-26-0542
>
> Hi Jessica,
>
> Good news: Regina Kaplan at Westmark has asked us to propose on testing and special inspection for their new bus facility. You did such a nice job with the Station 3 budget that I'd love for you to take this one too.
>
> Please build the full fee budget, from the pre-construction meeting through the final letter. Regina's letter lists what the District needs to see in it. Work from the spec section, the contractor's schedule and pour plan, and Bluestem's quantities, and use Duane's guide for hours and staffing. The site is 14 miles from our lab, so it's Zone 2. Our 2026 and 2027 rates are both in the fee schedule.
>
> What I need back:
>
> 1. **An Excel workbook** with Exhibit B and the visit list behind it, with live formulas so I can adjust a count if Regina asks. On the backup side, add a line showing where the base budget and the not-to-exceed land against the \$100,000 the District is carrying. That one is for me, not for the District.
> 2. **A PDF of Exhibit B only**, ready for Peggy to attach to the proposal. Please follow the look of the Station 3 exhibit, with the quarterly billing added.
>
> I'll write the proposal letter myself, so no need for that. Duane has agreed to look over the visit list on Wednesday morning before it goes out.
>
> Thank you so much. I really appreciate you picking this up!
>
> Teresa
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
