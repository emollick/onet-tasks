# Prompts for: Arrange passenger cabins for ferry refit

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
> Occupation: Marine Engineers and Naval Architects. Design, develop, and evaluate the operation of marine vessels, ship machinery, and related equipment, such as power supply and propulsion systems.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Design layout of craft interior, including cargo space, passenger compartments, ladder wells, and elevators."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Design complete hull and superstructure according to specifications and test data, in conformity with standards of safety, efficiency, and economy.
> - Conduct analyses of ships, such as stability, structural, weight, and vibration analyses.
> - Study design proposals and specifications to establish basic characteristics of craft, such as size, weight, speed, propulsion, displacement, and draft.
> - Prepare technical reports for use by engineering, management, or sales personnel.
> - Establish arrangement of boiler room equipment and propulsion machinery, heating and ventilating systems, refrigeration equipment, piping, and other functional equipment.
> - Prepare plans, estimates, design and construction schedules, and contract specifications, including any special provisions.
> - Analyze data to determine feasibility of product proposals.
> - Determine conditions under which tests are to be conducted, as well as sequences and phases of test operations.
> - Review work requests and compare them with previous work completed on ships to ensure that costs are economically sound.
> - Maintain records of engineering department activities, including expense records and details of equipment maintenance and repairs.
> - Procure materials needed to repair marine equipment and machinery.
> - Schedule machine overhauls and the servicing of electrical, heating, ventilation, refrigeration, water, and sewage systems.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: San Antonio, TX. When: August 2026.
> - Employer: a very large organization, over 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a ticket or work order in the organization's system. Tone: formal.
> - Names for anyone who appears: Dmitri Parker, Marisol Kowalski, Eric Gonzales, Alejandra West, Steven Hart, Larry Choi, Justin Perez, Emma Nunez, Frances Pena. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Marine Engineers and Naval Architects. Design, develop, and evaluate the operation of marine vessels, ship machinery, and related equipment, such as power supply and propulsion systems.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **WORK ORDER WO-26-04417**  
> **Opened:** 17 August 2026  
> **Requested by:** Marisol Kowalski, Director, Passenger Services  
> **Assigned by:** Frances Pena, Manager, Fleet Engineering, San Antonio  
> **Assigned to:** Naval Architect, Fleet Engineering  
> **Vessel:** M/V ESPIRITU SANTO (BPG Hull 14)  
> **Subject:** Passenger cabin arrangement, main and upper decks  
> **Due:** 28 August 2026
>
> The vessel enters the yard in January 2027, and both passenger cabins will be stripped. Please prepare the new interior arrangement, drawing BPG14-102-01, Rev -, for issue to the yard and to Structural.
>
> The arrangement is to provide:
>
> 1. Positions for the full certificate of 149 passengers. Benches B1 to B3 on the upper aft deck remain and carry 24. The two cabins are to carry at least 125: 121 fixed seats and 4 wheelchair spaces.
> 2. One new interior stair between the cabins, replacing the existing ladder.
> 3. One Tarrant ML-1400 elevator serving both decks.
> 4. An enclosed baggage room on the main deck, loaded through the starboard sideport (D2), holding four carts and one parcel rack.
> 5. The remaining items on the attached equipment list.
>
> The arrangement is to comply with ENG-STD-210, Rev 6. The shell, exterior doors, windows, toilets, engine room trunks and house-top equipment do not change.
>
> Please build the drawing on the attached Rev C background, which was corrected to the August ship check. Blank sheets with the title block are in the same file. Leave the checked and approved blocks open; Steven Hart will check.
>
> **Deliver:** one drawing set, as a DXF file and as a PDF plotted to scale, with the content listed in Section 8 of the standard.
>
> Structural design, weights and electrical are covered by separate work orders and will take their information from this drawing.
>
> **Attachments:** BPG14-101-01 Rev C (DXF and PDF); SC-26-031; ENG-STD-210 Rev 6; Tarrant ML-1400 data sheet; cabin equipment list
>
> F. Pena  
> frances.pena@balconespassenger.com
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
