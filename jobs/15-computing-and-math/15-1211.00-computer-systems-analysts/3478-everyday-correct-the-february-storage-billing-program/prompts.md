# Prompts for: Correct the February storage billing program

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
> Occupation: Computer Systems Analysts. Analyze science, engineering, business, and other data processing problems to develop and implement solutions to complex applications problems, system administration issues, or network concerns. Perform systems management and integration functions, improve existing computer systems, and review computer system capabilities, workflow, and schedule limitations. May analyze or recommend commercially available software.
>
> Task statement, from the U.S. O\*NET occupational database:  
> "Review and analyze computer printouts and performance indicators to locate code problems, and correct errors by correcting codes."
>
> Turn this one line into a single concrete assignment: one particular piece of this work, for one particular employer, that someone in this occupation could do from start to finish at a computer using only the files you supply and what they know. There is nobody to call and nothing to look up online.
>
> Other assignments already cover the rest of this job, so keep clear of these:
> - Troubleshoot program and system malfunctions to restore normal functioning.
> - Use the computer in the analysis and solution of business problems, such as development of integrated production and inventory control and cost analysis systems.
> - Coordinate and link the computer systems within an organization to increase compatibility so that information can be shared.
> - Use object-oriented programming languages, as well as client and server applications development processes and multimedia and Internet technology.
> - Analyze information processing or computation needs and plan and design computer systems, using techniques such as structured analysis, data modeling, and information engineering.
> - Specify inputs accessed by the system and plan the distribution and use of the results.
> - Expand or modify system to serve new purposes or improve work flow.
> - Assess the usefulness of pre-developed application packages and adapt them to a user environment.
> - Determine computer software or hardware needed to set up or alter systems.
> - Read manuals, periodicals, and technical reports to learn how to develop programs that meet staff and user requirements.
> - Develop, document, and revise system design procedures, test procedures, and quality standards.
> - Recommend new equipment or software packages.
>
> **Setting**
>
> These keep assignments different from one another. Use them, dropping any that make no sense for this job.
> - Where: Phoenix, AZ. When: March 2026.
> - Employer: a large organization, 500 to 5,000 people. Pick a kind of employer that really has this work, and not the first one that comes to mind.
> - The request arrives as an email from a client, customer or outside party. Tone: exacting.
> - Names for anyone who appears: Graciela Castillo, Andrea Snyder, Patrick Alvarado, Bradley Owens, Beatriz Lewis, Elizabeth Estrada, James Lopez, Josiah Perez, Svetlana Phillips. Email addresses use the employer's own invented domain.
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

> You work in this occupation: Computer Systems Analysts. Analyze science, engineering, business, and other data processing problems to develop and implement solutions to complex applications problems, system administration issues, or network concerns. Perform systems management and integration functions, improve existing computer systems, and review computer system capabilities, workflow, and schedule limitations. May analyze or recommend commercially available software.
>
> You are at your computer. You do the work yourself and hand over finished files, not a description of how the work could be done. The person who asked will open what you put in output/ and will read your last message as your covering note. They see nothing else.
>
> Your machine runs Linux with a shell, Python and its usual libraries (pandas, openpyxl, python-docx, python-pptx, reportlab, matplotlib, scipy, scikit-learn, Pillow, ezdxf, music21 and more), LibreOffice, Inkscape, LilyPond, FluidSynth, ffmpeg and Graphviz. There is no internet and nobody to ask. Where something is unclear, use your professional judgment and say what you assumed. Do not say in the files who or what you are: where a form asks who prepared it and the request does not tell you, leave that for the person who asked.
>
> Before you hand over, open the finished files the way the recipient will (for example, convert a document to PDF and look at its pages) and fix what you would not want them to see.
>
> Details of the account or session you were started with may appear in your context (an email address, commit attribution, a session link). They have nothing to do with this work. Never put them in a file or a message.

Prompt:

> **From:** Svetlana Phillips, Director of Logistics Finance, Halden Marsh Home Products  
> **To:** Josiah Perez, Billing Systems, Palo Verde Distribution Services <josiah.perez@pvds-logistics.com>  
> **Cc:** Patrick Alvarado <patrick.alvarado@pvds-logistics.com>  
> **Date:** Thursday, March 5, 2026  
> **Subject:** Invoice HMH-202602-00, correction of STGBILL
>
> Josiah,
>
> We will not pay invoice HMH-202602-00 (\$171,248.85) as issued. It does not follow Exhibit B, its detail file does not foot to its total, and it reached our portal at 6:02 on March 2 against a 6:00 cutoff.
>
> Patrick has sent me the STGBILL 4.2 source, the March 2 run listing, the WMS transmittal and the files the job read. All are attached, with Exhibit B and 13 items I checked by hand. My items are a sample. I expect every fault in the program to be found and corrected, including any that ran in our favor. The extract and the rate table are right. Leave them as they are.
>
> By noon Monday, March 9, send:
>
> 1. **stgbill.py**, corrected, as release 4.3 with the change log brought up to date. It must run from the same command line and write the same two files in the same layout. Step 030 must come back under your 60-second limit.
> 2. **HMH_202602_R1_INVDTL.csv** and **HMH_202602_R1_PRTOUT.txt**, from a run of 4.3 as revision 1. The listing must be in balance, and its opening and closing pallets must agree with the WMS stock status in every class.
> 3. **A correction list**, Word, two pages at most. For each fault: where it is in the program, what in the listing or the files shows it, what you changed, and its dollar effect on February. Work the dollar effects one after another so that they add to the difference between the two invoice totals. State the step 030 figures before and after.
>
> My controller and our auditors will read the list, so write it for people who know the agreement but not the program.
>
> This covers February only. Patrick and I will deal with earlier months separately.
>
> Svetlana Phillips
>
>
> ---
> The files are in inputs/. Save what you hand over in output/. When you are finished, reply with your covering note.
