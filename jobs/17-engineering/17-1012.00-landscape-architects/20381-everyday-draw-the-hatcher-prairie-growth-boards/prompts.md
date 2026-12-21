# Prompts for: Draw the Hatcher Prairie growth boards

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
> Occupation: Landscape Architects. Plan and design land areas for projects such as parks and other recreational facilities, airports, highways, hospitals, schools, land subdivisions, and commercial, industrial, and residential sites.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Prepare conceptual drawings, graphics, or other visual representations of land areas to show predicted growth or development of land areas over time."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Analyze data on conditions such as site location, drainage, or structure location for environmental reports or landscaping plans.
> - Prepare site plans, specifications, or cost estimates for land development.
> - Integrate existing land features or landscaping into designs.
> - Prepare graphic representations or drawings of proposed plans or designs.
> - Create landscapes that minimize water consumption such as by incorporating drought-resistant grasses or indigenous plants.
> - Develop planting plans to help clients garden productively or to achieve particular aesthetic effects.
> - Develop marketing materials, proposals, or presentations to generate new work opportunities.
> - Identify and select appropriate sustainable materials for use in landscape designs, such as recycled wood or recycled concrete boards for structural elements or recycled tires for playground bedding.
> - Research latest products, technology, or design trends to stay current in the field.
> - Design and integrate rainwater harvesting or gray and reclaimed water systems to conserve water into building or land designs.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Tampa, FL. When: October 2026.
> - Employer: a mid-sized organization, 50 to 500 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: friendly and a little scattered.
> - Names for anyone who appears: Olivia Price, Anita Reynolds, Wayne Luna, Opal Hughes, Malia Lynch, Lawrence Harrison, Priya Duncan, Stephen Brooks, Luis Harvey. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Landscape Architects. Plan and design land areas for projects such as parks and other recreational facilities, airports, highways, hospitals, schools, land subdivisions, and commercial, industrial, and residential sites.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Wayne Luna <wluna@bayheadlandco.com>  
> **To:** Malia Lynch <mlynch@bayheadlandco.com>  
> **Date:** Tuesday, October 20, 2026, 8:47 AM  
> **Subject:** FW: "What's going in behind my house?" boards for Nov 12
>
> Morning Malia! This one's yours if you can take it. Anita's note is below.
>
> I'm picturing four boards, 24 x 36 landscape: end of 2026, 2030, 2034 and 2038 (build-out). Same map in the same spot on each, so people can walk down the row of easels and watch the place fill in. Built, under construction, and not started yet.
>
> Oh, and along the bottom of each one, the boulevard section (L-501) with the trees at the size they'll be that year. Keep it to scale, and put a person in there. Luis sent his growth rates, so use those.
>
> On the side: homes moved in, park acres open (parks only, not the amenity centers), trail miles open. Plus a short "new since the last board" list. The first board can just say what's here so far.
>
> Stephen's Rev 11 schedule is the current one. The base is in CAD, and the key map tells you which parcel is which. Opal's standards cover colors, wording and the title block.
>
> One PDF, four pages, print-ready. It goes to the printer Thursday the 29th, and the same file gets shrunk to 11 x 17 for the packet. Thanks, you're the best!
>
> Wayne
>
> ---------- Forwarded message ----------  
> **From:** Anita Reynolds <areynolds@bayheadlandco.com>  
> **To:** Wayne Luna  
> **Date:** Monday, October 19, 2026, 4:12 PM  
> **Subject:** "What's going in behind my house?"
>
> Hi Wayne, the Hatcher Prairie residents' open house is November 12 at The Packing House. Every week I get the same two questions: what's going in behind my house and when, and when will the boulevard trees look like something? Could your group make something for the easels that shows how it all grows in over the years? Most folks won't read a schedule, they just want to find their street and look.
>
> Thank you!! Anita
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
