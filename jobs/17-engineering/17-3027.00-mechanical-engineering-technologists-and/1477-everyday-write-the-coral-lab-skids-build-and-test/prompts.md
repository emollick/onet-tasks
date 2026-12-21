# Prompts for: Write the coral lab skid's build and test plan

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
> Occupation: Mechanical Engineering Technologists and Technicians. Apply theory and principles of mechanical engineering to modify, develop, test, or adjust machinery and equipment under direction of engineering staff or physical scientists.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Review project instructions and specifications to identify, modify and plan requirements fabrication, assembly and testing."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Interpret engineering sketches, specifications, or drawings.
> - Calculate required capacities for equipment of proposed system to obtain specified performance and submit data to engineering personnel for approval.
> - Review project instructions and blueprints to ascertain test specifications, procedures, and objectives, and test nature of technical problems such as redesign.
> - Draft detail drawing or sketch for drafting room completion or to request parts fabrication by machine, sheet or wood shops.
> - Prepare specifications, designs, or sketches for machines, components, or systems related to the generation, transmission, or use of mechanical or fluid energy.
> - Design molds, tools, dies, jigs, or fixtures for use in manufacturing processes.
> - Design specialized or customized equipment, machines, or structures.
> - Prepare layouts of machinery, tools, plants, or equipment.
> - Prepare equipment inspection schedules, reliability schedules, work plans, or other records.
> - Evaluate tool drawing designs by measuring drawing dimensions and comparing with original specifications for form and function using engineering skills.
> - Analyze energy requirements and distribution systems to maximize the use of intermittent or inflexible renewable energy sources, such as wind or nuclear.
> - Prepare parts sketches and write work orders and purchase requests to be furnished by outside contractors.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Miami, FL. When: August 2026.
> - Employer: a very small outfit, under 10 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: friendly and a little scattered.
> - Names for anyone who appears: Nathan Riley, Wayne Reynolds, Amanda Kelly, Ryan Wells, Nicole Tucker, Keith Williams, Jose Torres, Layla Montgomery, Logan Patel. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Mechanical Engineering Technologists and Technicians. Apply theory and principles of mechanical engineering to modify, develop, test, or adjust machinery and equipment under direction of engineering staff or physical scientists.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Amanda Kelly, Facilities Manager, Soldier Key Coral Laboratory  
> **To:** Logan Patel <logan.patel@rickenbackeraquatic.com>  
> **Cc:** Wayne Reynolds <wayne.reynolds@rickenbackeraquatic.com>  
> **Date:** Monday, August 10, 2026, 8:52 AM  
> **Subject:** Bay 3 skid, build and test plan please!
>
> Hi Logan,
>
> Good talking to you all Thursday. The PO is signed, so now I need the build and test plan for the Bay 3 skid, the one in clause 1.4 of our spec. Nathan won't let anybody cut metal until he's been through it, you know how he is. The spec and the write-up from our call are both in with this.
>
> Wayne showed me the one you did for the turtle clinic and that layout is fine with us. One Excel workbook, same three parts: the operations with dates, the material list, and the blank test sheets. Please make it ours, though, not theirs. Layla is serious about the copper and zinc.
>
> Wayne says everything on your side is in the job folder (drawing, parts and stock, vendor sheets, who's where and when), so you shouldn't need anything more from me.
>
> Dates, before I forget:
>
> - I'd like the plan by Friday the 14th. You'll have our answer Tuesday the 18th.
> - I want to be there for the pressure test, and Layla and I both want to see the pumps run. I'm away September 14 to 16. Layla teaches Monday, Wednesday and Friday, so she can only do a Tuesday or Thursday. Put in the plan when you'll be sending us notice for each one.
> - The skid has to be on our dock by Thursday, October 1. The corals move the week after, and Layla has divers booked.
>
> Oh, and the door to Bay 3 did get measured, it's 40 inches, so we're good there.
>
> Nathan and Layla will both be reading this, so it should stand on its own. Send it to me and I'll pass it along.
>
> Thanks so much! Come see the spawning tanks sometime, it's the right month for it.
>
> Amanda
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
