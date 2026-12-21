# Prompts for: Answer a fermenter builder's technical queries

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
> Occupation: Bioengineers and Biomedical Engineers. Apply knowledge of engineering, biology, chemistry, computer science, and biomechanical principles to the design, development, and evaluation of biological, agricultural, and health systems and products, such as artificial organs, prostheses, instrumentation, medical information systems, and health management and care delivery systems.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Communicate with suppliers regarding the design or specifications of bioproduction equipment, instrumentation, or materials."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Prepare technical reports, data summary documents, or research articles for scientific publication, regulatory submissions, or patent applications.
> - Maintain databases of experiment characteristics or results.
> - Develop statistical models or simulations, using statistical or modeling software.
> - Read current scientific or trade literature to stay abreast of scientific, industrial, or technological advances.
> - Develop models or computer simulations of human biobehavioral systems to obtain data for measuring or controlling life processes.
> - Write documents describing protocols, policies, standards for use, maintenance, and repair of medical equipment.
> - Communicate with bioregulatory authorities regarding licensing or compliance responsibilities.
> - Collaborate with manufacturing or quality assurance staff to prepare product specification or safety sheets, standard operating procedures, user manuals, or qualification and validation reports.
> - Prepare project plans for equipment or facility improvements, including time lines, budgetary estimates, or capital spending requests.
> - Recommend process formulas, instrumentation, or equipment specifications, based on results of bench or pilot experimentation.
> - Analyze new medical procedures to forecast likely outcomes.
> - Review existing manufacturing processes to identify opportunities for yield improvement or reduced process variation.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Las Vegas, NV. When: September 2026.
> - Employer: a small organization, 10 to 50 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as a forwarded email with a note on top. Tone: friendly and a little scattered.
> - Names for anyone who appears: Jessica Ross, Nicholas Rivera, Angela Lopez, Roy Carpenter, Denise Burke, Harold Smith, Bradley Dunn, Jose Taylor, Jacqueline Howard. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Bioengineers and Biomedical Engineers. Apply knowledge of engineering, biology, chemistry, computer science, and biomechanical principles to the design, development, and evaluation of biological, agricultural, and health systems and products, such as artificial organs, prostheses, instrumentation, medical information systems, and health management and care delivery systems.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Denise Burke <denise@calicoridgemicrobials.com>  
> **To:** Nicholas Rivera  
> **Date:** Tuesday, September 15, 2026, 8:22 AM  
> **Subject:** Fwd: Job 26-1147, FV-301, technical queries
>
> Morning Nick!
>
> Bradley's questions on the new fermenter are in, see below. Can you answer them for us? All 16, plus the nozzle and utility tabs. Please fill in his workbook (keep it .xlsx, his layout, our columns only) so it can go straight back to him.
>
> I'd also like the reply email to him, as a Word doc. Put the places where we're changing what he quoted up front, since those are the ones that could move the price or the ship date, and ask him what they do to both. One page is plenty.
>
> I think everything is in the folder. Harold finished his utility survey, Angela pulled three good GT-7 batches off FV-201, and Roy's room drawing is current. Harold's parts list for FV-201 is there too, plus your spec and the medium sheet. It's the same process as FV-201, just three times the size, so go by how that tank really runs.
>
> Oh, and Harold says please please no 480 volt surprises. Bradley needs it by Friday, I'd love to see it Thursday.
>
> Thanks!!  
> Denise
>
> ---------- Forwarded message ----------  
> **From:** Bradley Dunn <bdunn@morainesanitary.com>  
> **Date:** Monday, September 14, 2026, 3:41 PM  
> **To:** Denise Burke  
> **Subject:** Job 26-1147, FV-301, technical queries
>
> Denise,
>
> Attached are our preliminary general arrangement, 26-1147-GA-01 Rev P1, and Issue 1 of the technical query list. Where we had to assume something to keep moving, the list shows what we carried.
>
> We would like the answers by Friday, September 18. The heads and the agitator go on order the following week, and I will issue Rev 0 for your approval from your replies. Please mark every item A, C or I so nothing is left open.
>
> Regards,  
> Bradley Dunn  
> Project Engineer, Moraine Sanitary Vessels, Inc.
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
