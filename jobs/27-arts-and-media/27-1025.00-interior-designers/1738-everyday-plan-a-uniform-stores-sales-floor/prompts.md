# Prompts for: Plan a uniform store's sales floor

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
> Occupation: Interior Designers. Plan, design, and furnish the internal space of rooms or buildings. Design interior environments or create physical layouts that are practical, aesthetic, and conducive to the intended purposes. May specialize in a particular field, style, or phase of interior design.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Formulate environmental plan to be practical, esthetic, and conducive to intended purposes, such as raising productivity or selling merchandise."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Design plans to be safe and to be compliant with the American Disabilities Act (ADA).
> - Use computer-aided drafting (CAD) and related software to produce construction documents.
> - Research health and safety code requirements to inform design.
> - Review and detail shop drawings for construction plans.
> - Render design ideas in form of paste-ups or drawings.
> - Select or design, and purchase furnishings, art work, and accessories.
> - Research and explore the use of new materials, technologies, and products to incorporate into designs.
> - Design spaces to be environmentally friendly, using sustainable, recycled materials when feasible.
> - Plan and design interior environments for boats, planes, buses, trains, and other enclosed spaces.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Las Vegas, NV. When: November 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: warm.
> - Names for anyone who appears: Jin Murray, Laura Palmer, Donald Ramos, Layla Kennedy, Marcus Reyes, Alejandra Ellis, Dmitri Johnson, Sanjay Morrison, Madison Padilla. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Interior Designers. Plan, design, and furnish the internal space of rooms or buildings. Design interior environments or create physical layouts that are practical, aesthetic, and conducive to the intended purposes. May specialize in a particular field, style, or phase of interior design.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Laura Palmer <lpalmer@arroyouniform.com>  
> **To:** Alejandra Ellis <aellis@arroyouniform.com>  
> **Date:** Wednesday, November 11, 2026, 8:52 AM  
> **Subject:** Fwd: Flamingo store, ready for the floor plan
>
> Good morning Alejandra,
>
> This is the one you've been waiting for! Donald's program is final, so Flamingo is all yours.
>
> Please do the merchandise plan for the sales floor. I need two things:
>
> - The plan, as a PDF, one 24 x 36 sheet at 1/4" scale
> - The fixture schedule that goes with it, in Excel
>
> Section 4 of our standards covers what goes on each. Please stay within the fixtures Dmitri counted and the 34 wall bays on order. The walls and back rooms are in permit, so those can't move. Pick whichever floor box you like for the registers.
>
> Please also put five or six short notes on the sheet saying why the main pieces are where they are. Sanjay will ask, and I'd like him to see your thinking right there on the plan.
>
> I'm meeting with Sanjay and Marcus, our fixture installer, on Tuesday the 17th. Could I have it by end of day Monday?
>
> Thank you so much. I can't wait to see it.
>
> Laura
>
> ---------- Forwarded message ----------  
> **From:** Donald Ramos <dramos@arroyouniform.com>  
> **Date:** Tuesday, November 10, 2026, 4:17 PM  
> **To:** Laura Palmer <lpalmer@arroyouniform.com>  
> **Subject:** Flamingo store, ready for the floor plan
>
> Hi Laura,
>
> Here's everything for Flamingo: my department program with the sales, ticket and traffic numbers, Dmitri's fixture count, Jin's shell drawing (DXF and PDF), and Madison's notes from the Maryland Parkway team. Her notes are worth a slow read.
>
> What I'm hoping for is a store where people who come in for one thing see the rest of what we carry. Shoes and uniforms should sell each other. And let's please get the line away from the front door.
>
> Thanks, both of you!
>
> Donald
>
> **Attachments:** Flamingo_dept_program.xlsx, Fixture_count_2026-11-05.xlsx, Flamingo_shell_SK-1.dxf, Flamingo_shell_SK-1.pdf, Store_notes_Maryland_Pkwy.docx, Store_planning_standards_Sec4.pdf
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
